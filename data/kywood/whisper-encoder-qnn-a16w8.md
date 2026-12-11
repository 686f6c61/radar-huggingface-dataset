# kywood/whisper-encoder-qnn-a16w8

## Resumen

`kywood/whisper-encoder-qnn-a16w8` es una exportación a ONNX del codificador (encoder) del modelo de reconocimiento automático del habla `openai/whisper-small`, cuantizada estáticamente en formato QDQ (16 bits para activaciones, 8 bits para pesos) para que pueda ejecutarse sobre la NPU Hexagon (HTP) de los SoC Qualcomm Snapdragon a través del execution provider QNN de ONNX Runtime. No es un modelo completo de transcripción: contiene únicamente la mitad codificadora, por lo que necesita un decodificador Whisper separado (por ejemplo, whisper.cpp sobre CPU) alimentado con su salida.

El interés de esta ficha es práctico: demuestra cómo mover la parte más costosa computacionalmente de Whisper (el encoder sobre ventanas de 30 s) a la NPU de un móvil, con una latencia de unos 224 ms por ventana en un Snapdragon 888 (SM8350, HTP v68) frente a los 8,8 s del encoder de whisper.cpp en CPU con 4 hilos. La similitud coseno respecto al encoder original en float32 es de 0,997, lo que indica una degradación numérica muy contenida.

Se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: hereda la arquitectura y los pesos de `openai/whisper-small` (transformer encoder-decoder, ~244 M de parámetros en total, de los cuales el encoder representa una fracción) y solo añade el proceso de exportación y cuantización. El repositorio ocupa 0,1 GB y el fichero ONNX pesa 90.027.740 bytes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder de Whisper (solo codificador), exportado a ONNX opset 17 (elevado a 21 para QDQ de 16 bits) |
| Parámetros totales | No disponible para el encoder aislado; modelo base `openai/whisper-small` con ~244 M en total |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 30 s de audio (entrada log-mel `[1, 80, 3000]`, salida `[1, 1500, 768]`) |
| Tipos de cuantización | QDQ estática: activaciones QUInt16 (a16), pesos QUInt8 (w8) |
| Idiomas soportados | No disponible (heredados de Whisper small; el autor no los declara) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`, QDQ), 90.027.740 bytes, SHA-256 `4a3c188b...b32ab4c1` |

## Arquitectura y entrenamiento

El modelo es el codificador de `openai/whisper-small`, un transformer estándar de Whisper que transforma espectrogramas log-mel de 80 canales y 3000 frames (30 s) en 1500 estados ocultos de dimensión 768 tras la normalización `ln_post`. No hay entrenamiento nuevo: los pesos provienen del modelo original de OpenAI y el trabajo del autor es de conversión y compresión.

El pipeline de creación consta de dos pasos: (1) exportación a ONNX con forma fija (ventana de 30 s), opset 17 y constant folding activado; (2) cuantización estática QDQ con `onnxruntime.quantization` y la configuración específica de QNN (`get_qnn_qdq_config`), con activaciones QUInt16 y pesos QUInt8, elevando el grafo a opset 21 para soportar QDQ de 16 bits. La calibración se realizó con 16 clips de LibriSpeech test-clean. El fichero no incluye binarios de contexto compilados del QNN SDK: el dispositivo genera su propio grafo HTP la primera vez que carga el modelo.

## Capacidades

- Extracción de características de audio: convierte una ventana de 30 s de log-mel en estados de encoder listos para un decodificador Whisper.
- Aceleración por hardware: ejecutable sobre la NPU Hexagon (HTP) vía el execution provider QNN de ONNX Runtime.
- Compatibilidad con el ecosistema Whisper: la salida es intercambiable con la del encoder float32 original (similitud coseno 0,997).
- No incluye decodificación: no genera texto por sí mismo; requiere un decoder Whisper aparte.
- No soporta tool calling, agentes, visión ni audio más allá del pipeline ASR de Whisper.
- Capacidades multilingües: no declaradas por el autor; dependen del decoder y del modelo base.

## Casos de uso

- Transcripción en dispositivos móviles Snapdragon: ejecutar el encoder en la NPU y el decoder en CPU reduce el tiempo extremo a extremo de un clip de 5:07 de 229 s a 130 s (beam size 1), según las mediciones del autor.
- Aplicaciones de dictado offline: al no requerir red, el par encoder-NPU + decoder-CPU permite transcripción local en Android con consumo energético menor que la inferencia puramente en CPU.
- Subtitulado en tiempo casi real: con ~224 ms por ventana de 30 s en HTP v68, el encoder deja de ser el cuello de botella y el rendimiento queda limitado por el decoder.
- Prototipado de pipelines ASR híbridos NPU/CPU: sirve como referencia para medir el reparto de carga entre HTP y CPU en un Snapdragon 888.
- Investigación en cuantización QDQ para QNN: el artefacto documenta una receta reproducible (exportación, calibración con LibriSpeech, configuración QNN) útil para cuantizar otros encoders de audio.
- Integración en apps Android con ONNX Runtime: el formato ONNX y la licencia MIT facilitan el empaquetado en aplicaciones comerciales que ya usen ORT con el EP de QNN.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| Latencia del encoder (1 ventana de 30 s) | ~224 ms | Snapdragon 888 (SM8350), HTP v68, ORT 1.29, QNN 2.42 |
| Latencia del encoder en CPU (referencia) | ~8,8 s | whisper.cpp, 4 hilos |
| Similitud coseno vs. encoder float32 | 0,997 | Sobre la salida del encoder |
| Clip de 5:07 en inglés, extremo a extremo | 130 s (NPU) vs. 229 s (CPU) | Decoder en CPU, beam size 1 |
| Coincidencia de transcripción | 99,5 % de palabras | Entre las dos variantes |
| Primera carga (preparación del grafo HTP) | ~142 s, pico ~1,84 GB | Solo la primera vez |
| Carga con grafo en caché | ~0,8 s | Cargas posteriores |

No se han publicado resultados de benchmarks estándar (WER sobre LibriSpeech u otros) en la información disponible.

## Requisitos de hardware

- NPU: Qualcomm Hexagon HTP v68 o superior; probado únicamente en SM8350 (Snapdragon 888). Otros Snapdragon no están verificados.
- Memoria: pico de ~1,84 GB durante la preparación inicial del grafo HTP; el fichero ONNX ocupa ~90 MB.
- GPU de escritorio: no aplica; el artefacto está pensado para el EP de QNN, no para CUDA ni ROCm.
- Consumer GPU: no procede; no está pensado para ejecutarse en RTX 4090 ni similares.
- Despliegue: ONNX Runtime 1.29 con execution provider QNN y runtime QNN 2.42 sobre Android; el decoder debe ejecutarse aparte (por ejemplo, whisper.cpp en CPU).
- Latencia: ~224 ms por ventana de 30 s en HTP; el throughput agregado depende del decoder y del solapamiento de ventanas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `kywood/whisper-encoder-qnn-a16w8` | Encoder Whisper small cuantizado QDQ | 30 s fijos | MIT | ONNX, NPU Qualcomm | Solo encoder; ~224 ms/ventana en HTP v68 |
| `openai/whisper-small` | Encoder-decoder ASR completo | 30 s fijos | MIT | PyTorch/Transformers | Modelo de referencia en float32; sin aceleración NPU |
| whisper.cpp (encoder CPU) | Implementación C/C++ de Whisper | 30 s fijos | MIT | Binarios nativos | ~8,8 s/ventana en CPU de 4 hilos (referencia del autor) |

No se dispone de comparaciones con otros encoders cuantizados para NPU en la información proporcionada.

## Limitaciones y advertencias

- Solo contiene el encoder: sin un decoder Whisper separado no produce transcripciones.
- Probado únicamente en SM8350 (HTP v68); el comportamiento en otros Snapdragon es desconocido.
- Ventana de entrada fija de 30 s, igual que Whisper; no admite audio de duración variable sin troceado.
- La primera carga es lenta (~142 s) por la preparación del grafo HTP; requiere caché para uso en producción.
- No se declaran idiomas soportados ni evaluaciones de WER; el rendimiento en idiomas distintos del inglés no está verificado.
- La cuantización a16w8 introduce una desviación numérica (coseno 0,997) que puede afectar a casos límite.
- Licencia MIT: permite uso comercial, pero se heredan las limitaciones y sesgos del modelo base Whisper small.
- No incluye binarios de contexto QNN compilados; el despliegue depende del SDK y runtime de Qualcomm en el dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/kywood/whisper-encoder-qnn-a16w8
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio Whisper de OpenAI: https://github.com/openai/whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- ONNX Runtime (execution provider QNN): https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
- Documentación de cuantización QDQ de ONNX Runtime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
