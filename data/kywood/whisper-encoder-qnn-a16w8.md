# kywood/whisper-encoder-qnn-a16w8

## Resumen

`kywood/whisper-encoder-qnn-a16w8` es un paquete de encoders de Whisper exportados a ONNX y cuantizados estáticamente en formato QDQ (activaciones de 16 bits, pesos de 8 bits) para ejecutarse con el execution provider QNN de ONNX Runtime sobre la NPU Hexagon (HTP) de Qualcomm. El repositorio no contiene un modelo completo, sino únicamente la mitad encoder de dos modelos base: `openai/whisper-small` y `openai/whisper-large-v3-turbo`. El decoder no está incluido y debe ejecutarse por separado, por ejemplo con whisper.cpp en CPU.

El problema que resuelve es concreto: en dispositivos Snapdragon, el encoder de Whisper es la parte más costosa de la inferencia y no aprovecha la NPU. Al exportarlo a ONNX con forma fija (ventana de 30 s) y cuantizarlo para el HTP, el autor reporta unas 39 veces menos latencia en el encoder respecto a whisper.cpp en CPU (unos 224 ms frente a 8,8 s por ventana de 30 s en un Snapdragon 888). Es relevante porque permite transcripción local en móvil con aceleración NPU sin reentrenar ni rediseñar el modelo.

El repo incluye, además del encoder small completo (90 MB), versiones troceadas por fronteras de capas: 2 piezas para small y 8 piezas para large-v3-turbo, pensadas para reducir el pico de memoria durante la preparación del grafo HTP en el dispositivo. Tamaño total del repositorio: 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de Whisper (exportado a ONNX, opset 17 con elevación a opset 21 para QDQ de 16 bits) |
| Parametros totales | No disponible de forma explícita; el encoder small ocupa 90.027.740 bytes en disco (pesos de 8 bits). El encoder large-v3-turbo troceado suma 641.497.491 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30 s; entrada `mel` `[1, 80, 3000]` (small) o `[1, 128, 3000]` (large-v3-turbo); salida `[1, 1500, 768]` (small) o `[1, 1500, 1280]` (large-v3-turbo) |
| Tipos de cuantizacion | QDQ estática: activaciones QUInt16 (16 bits), pesos QUInt8 (8 bits); calibración con 16 clips de LibriSpeech test-clean |
| Idiomas soportados | No disponible (heredados del modelo base; la model card no los detalla) |
| Licencia | MIT |
| Formato de pesos | ONNX (con datos externos `.onnx.data` en las versiones troceadas) |

## Arquitectura y entrenamiento

Se trata del encoder Transformer estándar de Whisper, sin modificaciones estructurales. El proceso de conversión fue: exportación de PyTorch/`transformers` a ONNX con forma fija (ventana de 30 s, `[1, 80, 3000]` log-mel de entrada, estados del encoder tras `ln_post` a la salida), opset 17 y constant folding activado; después, cuantización estática QDQ con `onnxruntime.quantization` y la configuración QNN (`get_qnn_qdq_config`), con activaciones `QUInt16` y pesos `QUInt8`, elevando el modelo a opset 21 para soportar QDQ de 16 bits.

No hay entrenamiento adicional ni fine-tuning: el modelo es una transformación de inferencia del encoder original de OpenAI. La innovación técnica está en el troceado por fronteras de capas para dispositivos con memoria limitada. Los puntos de corte son la salida del `QuantizeLinear` tras el `Add` residual final de cada capa de corte (`/layers.N/Add_1_output_0`), y el tensor intermedio es `uint16` `[1, 1500, d]`. La pieza 0 recibe `mel` en float32 y la última devuelve `enc` en float32; cada pieza consume la salida de la anterior por nombre. El archivo no incluye binarios de contexto QNN compilados: el dispositivo prepara su propio grafo HTP en la primera carga.

## Capacidades

- Extracción de características de audio (log-mel) a representaciones del encoder para transcripción automática de voz (ASR) con Whisper.
- Ejecución acelerada en NPU Hexagon (HTP) de Qualcomm mediante el execution provider QNN de ONNX Runtime.
- Compatibilidad con dos tamaños: encoder de `whisper-small` (dimensión 768, 80 mels) y encoder de `whisper-large-v3-turbo` (dimensión 1280, 128 mels).
- Ejecución por piezas para encoders grandes, permitiendo preparar el grafo HTP una pieza cada vez y reducir el pico de memoria.
- No incluye decoder, tokenizador, detección de idioma ni marcas de tiempo: esas funciones dependen del decoder que se ejecute aparte.
- No soporta tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- Transcripción local en móviles Snapdragon: el encoder se ejecuta en la NPU y el decoder en CPU (por ejemplo con whisper.cpp), reduciendo el tiempo total de una transcripción de 5:07 de 229 s a 130 s según las mediciones del autor. Adecuado cuando se quiere ASR offline sin depender de la nube.
- Aplicaciones de notas de voz en Android: procesar ventanas de 30 s con ~224 ms de encoder en HTP v68 permite transcripción casi en tiempo real en un Snapdragon 888, liberando la CPU para el decoder y la interfaz.
- Subtitulado y transcripción de reuniones en dispositivos de borde: el par encoder NPU + decoder CPU mantiene el consumo energético y la latencia acotados frente a ejecutar todo el modelo en CPU.
- Integración en pipelines ONNX Runtime existentes: al ser un grafo ONNX estándar con QDQ, se puede conectar directamente al execution provider QNN sin código específico de Qualcomm más allá de la configuración del EP.
- Despliegue en dispositivos con memoria restringida usando las versiones troceadas: el encoder large-v3-turbo en 8 piezas (641 MB en total) evita el pico de unos 8 GB que requiere preparar el encoder completo en un teléfono.
- Prototipado y validación de cuantización: el repo publica SHA-256 de cada archivo y una comparación de similitud coseno (0,997 frente al encoder float32), lo que permite verificar la fidelidad numérica antes de integrar el modelo en producción.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Snapdragon 888 / SM8350 (Hexagon HTP v68), ONNX Runtime 1.29 con QNN EP, QNN runtime 2.42, Android, 2026-12-11:

| Metrica | Valor |
|---|---|
| Latencia del encoder small (una ventana de 30 s) en HTP | ~224 ms |
| Latencia del encoder small en CPU (whisper.cpp, 4 hilos) | ~8,8 s |
| Similitud coseno con la salida del encoder float32 | 0,997 |
| Clip en inglés de 5:07, extremo a extremo (encoder NPU, decoder CPU, beam size 1) | 130 s (frente a 229 s con encoder en CPU) |
| Concordancia entre transcripciones | 99,5 % de palabras |
| Primera carga en dispositivo (preparación del grafo HTP, small) | ~142 s, pico de memoria ~1,84 GB |
| Carga con grafo cacheado | ~0,8 s |
| Primera carga del encoder large-v3-turbo completo (estimación del autor) | ~8 GB de pico de memoria |

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- Encoder small completo: 90 MB en disco; pico de memoria en dispositivo de ~1,84 GB durante la primera preparación del grafo HTP en un SM8350.
- Encoder large-v3-turbo completo: ~8 GB de pico de memoria en la primera preparación, superior a lo que un teléfono suele poder reservar; por eso se ofrece troceado en 8 piezas.
- Hardware objetivo: NPU Hexagon (HTP) de SoCs Qualcomm Snapdragon; las mediciones son sobre HTP v68 (Snapdragon 888 / SM8350). No se reportan datos para otras generaciones de HTP.
- No está pensado para GPU de escritorio: el formato QDQ QNN está orientado al execution provider QNN; en otros entornos se podría ejecutar como ONNX estándar, pero no hay mediciones publicadas.
- Despliegue: ONNX Runtime 1.29 con QNN execution provider y QNN runtime 2.42 en Android; el decoder debe ejecutarse aparte (por ejemplo whisper.cpp en CPU).
- Latencia y throughput: ~224 ms por ventana de 30 s en el encoder small sobre HTP v68; primera carga ~142 s (small) y ~0,8 s con grafo cacheado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kywood/whisper-encoder-qnn-a16w8` (encoder small) | ~90 MB en disco (pesos 8 bits) | Ventana fija de 30 s, mel `[1, 80, 3000]` | ~224 ms por ventana en HTP v68; similitud coseno 0,997 con float32 | MIT | Hugging Face, ONNX para QNN |
| `openai/whisper-small` (float32) | ~244 M (modelo completo) | Ventana de 30 s | Referencia float32; en CPU con whisper.cpp el encoder tarda ~8,8 s (4 hilos) | MIT | Hugging Face, PyTorch/transformers |
| `openai/whisper-large-v3-turbo` (float32) | ~809 M (modelo completo) | Ventana de 30 s, 128 mels | No disponible en esta ficha | MIT | Hugging Face, PyTorch/transformers |

La comparativa es parcial: el paquete de kywood solo contiene el encoder, mientras que los modelos de OpenAI incluyen encoder y decoder. No hay datos de WER comparativos en la información disponible.

## Limitaciones y advertencias

- El repositorio no incluye el decoder: no es un modelo de transcripción autónomo y requiere emparejarlo con un decoder compatible (mismo tamaño y configuración de mels).
- La entrada tiene forma fija de 30 s (`[1, 80, 3000]` o `[1, 128, 3000]`): los audios más cortos deben rellenarse y los más largos trocearse en ventanas.
- La cuantización introduce una pequeña degradación numérica (similitud coseno 0,997 frente a float32); no se han publicado mediciones de WER tras cuantizar.
- La primera carga en dispositivo es muy lenta (~142 s en small) y consume mucha memoria (~1,84 GB en small, ~8 GB en large-v3-turbo completo); sin caché del grafo HTP la experiencia de arranque es pobre.
- Los datos de rendimiento provienen de un único dispositivo (Snapdragon 888 / SM8350, HTP v68) y de una versión concreta de ONNX Runtime y QNN; no hay garantías para otras generaciones de HTP ni para otros SoCs.
- La calibración se hizo con 16 clips de LibriSpeech test-clean (inglés): el comportamiento en otros idiomas o dominios acústicos no está medido.
- La licencia MIT del paquete no exime de cumplir las condiciones de los modelos base de OpenAI (también MIT), pero conviene verificarlas antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte conocido.
- La model card no detalla los idiomas soportados ni el número exacto de parámetros del encoder.

## Enlaces

- Hugging Face: https://huggingface.co/kywood/whisper-encoder-qnn-a16w8
- Modelo base small: https://huggingface.co/openai/whisper-small
- Modelo base large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
