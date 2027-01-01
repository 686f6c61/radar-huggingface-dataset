# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky-int8

## Resumen

TinyASR Zapformer (ky) es un modelo de reconocimiento automático del habla (ASR) para kirguís, exportado a ONNX en cuantización int8 por el proyecto sherpa-onnx (autor csukuangfj) a partir del checkpoint original de TelegramMessenger/TinyASR. El modelo deriva del checkpoint multilingüe kazajo-kirguís de TinyASR y usa la arquitectura Zapformer, orientada a eficiencia computacional en la transcripción de voz.

Esta ficha corresponde a la distribución ONNX cuantizada a int8: el codificador, decodificador y *joiner* (esquema *transducer* sin atención, típico de sherpa-onnx) se exportan con `scripts/tiny_asr/export_onnx.py` y se cuantizan dinámicamente con ONNX Runtime. El resultado pesa alrededor de 0,1 GB, lo que permite ejecutarlo en CPU, dispositivos móviles o entornos sin GPU.

Es relevante porque cubre una lengua de bajos recursos (kirguís) con un modelo de tamaño muy reducido y licencia Apache 2.0, lo que facilita integrar ASR de calidad razonable en aplicaciones de dictado, transcripción y subtitulado sin necesidad de infraestructura pesada. El modelo soporta únicamente el idioma kirguís (`ky`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transducer/RNN-T sin atención), exportada a ONNX (encoder, decoder y joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | kirguis (ky) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` / `.int8.onnx`), mas `tokens.txt` |

## Arquitectura y entrenamiento

El modelo se basa en TinyASR, en concreto en el checkpoint original multilingüe kazajo-kirguís (`kk-ky`) almacenado en `TelegramMessenger/TinyASR` (SHA-256 del checkpoint: `6748de2ff5ff57b2bd66dd311b00f47c011f0611f72989808fcb1d1514f58bb3`). La exportación a ONNX la realiza sherpa-onnx mediante el script `scripts/tiny_asr/export_onnx.py`, que produce tres grafos: codificador, decodificador y *joiner*, siguiendo el esquema *transducer*, y aplica cuantización dinámica int8 con ONNX Runtime. El vocabulario upstream `tokens.json` se convierte a `tokens.txt`.

No se dispone en la documentación proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales del entrenamiento original. Tampoco se especifica el número de parámetros del modelo ni el tipo exacto de capas del *backbone* Zapformer más allá de su uso como modelo de transcripción end-to-end.

## Capacidades

- Reconocimiento automático del habla en kirguís (transcripción de audio a texto).
- Inferencia sobre audio convertido a PCM de 16 bits.
- Modelo de tipo *transducer*, adecuado para transcripción en streaming y por lotes.
- Ejecución en CPU mediante ONNX Runtime (gracias a la cuantización int8 y al tamaño reducido).
- Integración con el ecosistema sherpa-onnx (variantes para C++, Python, Android, iOS, etc.).
- No dispone de capacidades de visión, tool calling, agentes, razonamiento multi-paso ni generación de texto libre.

## Casos de uso

- Transcripción de notas de voz en kirguís en aplicaciones móviles: el modelo cabe en dispositivos de gama baja (0,1 GB cuantizado a int8) y se ejecuta en CPU mediante ONNX Runtime, lo que permite transcribir mensajes grabados sin conexión a servidores.
- Subtitulado y transcripción de contenido audiovisual en kirguís: puede procesar pistas de audio por lotes y generar transcripciones para vídeos o podcasts en esta lengua.
- Atención al cliente por voz en kirguís: transcripción de llamadas o mensajes de voz para alimentar un sistema de gestión de tickets, usando el modelo como componente ASR previo a la comprensión del texto.
- Archivado y búsqueda de grabaciones: transcripción masiva de archivos de audio históricos para habilitar búsqueda por texto en un repositorio de voz.
- Sistemas de accesibilidad: dictado por voz en kirguís para aplicaciones de escritura asistida o control por voz, aprovechando la baja latencia esperada de un modelo transducer pequeño en CPU.
- Prototipado de investigación en lenguas de bajos recursos: base para experimentos de ASR en kirguís con una licencia permisiva (Apache 2.0) y un formato listo para desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; con cuantización int8 y tamaño de repositorio de 0,1 GB, puede ejecutarse en CPU con unos pocos cientos de MB de RAM.
- GPU recomendadas: no se indican; cualquier GPU es suficiente y no es necesaria, dado el carácter CPU-first de sherpa-onnx.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo e incluso en dispositivos embebidos o móviles.
- Opciones de despliegue: sherpa-onnx (C++/Python/Android/iOS), ONNX Runtime; no se menciona conversión a GGUF ni soporte específico de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky-int8 | kirguís (ky) | repo ~0,1 GB, int8 | no disponible | Apache 2.0 | Hugging Face |
| TelegramMessenger/TinyASR (checkpoint original) | kazajo y kirguís | mayor (FP32 safetensors) | no disponible | no disponible en la documentación | Hugging Face |
| Otros modelos ASR de sherpa-onnx | según modelo | variable | no disponible | variable | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada; las diferencias se limitan al idioma, al tamaño y al formato de distribución.

## Limitaciones y advertencias

- El modelo solo soporta kirguís; no transcribe otros idiomas y no se ha documentado su comportamiento en códigos de cambio de idioma (*code-switching*).
- Al ser un modelo cuantizado a int8, puede existir una pérdida de precisión respecto al checkpoint FP32 original; no hay métricas publicadas en esta ficha para cuantificarla.
- Riesgo de alucinación en transcripciones: como todo ASR neuronal, puede generar texto incorrecto ante ruido, acentos marcados o audio de baja calidad.
- El checkpoint original se entrenó conjuntamente para kazajo y kirguís; esta exportación está etiquetada únicamente como `ky`, por lo que no se garantiza la calidad en kazajo.
- Posibles sesgos derivados de los datos de entrenamiento de TinyASR (contenido de Telegram), no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el `LICENSE` del checkpoint upstream por si impone condiciones adicionales.
- No hay información sobre tasas de error (WER/CER) ni sobre condiciones acústicas recomendadas.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original (kk-ky): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/kk-ky/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/ky_kg/audio/test.tar.gz
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
