# mobilint/whisper-tiny-aries-rb

## Resumen

`mobilint/whisper-tiny-aries-rb` es una compilación cuantizada de `openai/whisper-tiny` preparada por Mobilint para ejecutarse sobre su acelerador NPU Aries-RB. Se trata de un modelo de reconocimiento automático del habla (ASR) encoder-decoder de tipo transformer, derivado del Whisper tiny original de OpenAI (unos 39 millones de parámetros en su forma original; el repositorio declara 20.088.192 parámetros en sus pesos). La variante se distribuye con cuantización de 8 bits en pesos y activaciones mixtas (8 y 16 bits según la proyección), lo que reduce el tamaño del artefacto a aproximadamente 0,3 GB.

Su relevancia es de nicho: no es un modelo nuevo, sino un artefacto de despliegue que permite ejecutar Whisper tiny en hardware de borde de Mobilint con un runtime específico (`transformers-mblt`). La model card documenta con detalle la procedencia, el esquema de cuantización por capa y una evaluación comparativa frente al modelo en coma flotante sobre dos conjuntos de FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) compilado para NPU Aries-RB |
| Parametros totales | 20.088.192 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en decoder (`maxSequenceLength` y `maxCacheLength`) |
| Tipos de cuantizacion | Pesos en 8 bits en todas las proyecciones; activaciones en 8 bits (query, key, value, head, router) y 16 bits (output, ffn.up, ffn.gate, ffn.down) |
| Idiomas soportados | No disponible en la model card (Whisper tiny upstream es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 80.353.016 bytes) y artefactos compilados `.mxq` (`encoder.mxq`, `decoder.mxq`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper tiny: un transformer encoder-decoder con encoder de audio y decoder autorregresivo de texto, con una ventana de 512 tokens en el decoder. El repositorio no reentrena el modelo; aplica un proceso de compilación y cuantización sobre el checkpoint `openai/whisper-tiny@169d4a4341b33bc18d8881c4b69c2e104e1cc0af`, usando un dataset de calibración propio (`mobilint/whisper-tiny_CalibrationDataset`, revisión `9e69cea9d9b48ad6a9893b693e2f656d64ae6ce5`) y la variante de compilación `m3-hqsym-bcoff`.

El esquema de cuantización es simétrico y homogéneo en pesos (8 bits en todas las proyecciones) con activaciones mixtas: 8 bits para query, key, value, head y router, y 16 bits para output y las tres proyecciones del bloque FFN (up, gate, down). No hay sobrescritura de bits por capa. El encoder y el decoder se compilan por separado para núcleos distintos (`0:0:0` y `0:1:0`), con modo de núcleo único y batch de runtime igual a 1. No se documenta en la model card información sobre datos de entrenamiento originales, RLHF/DPO ni innovaciones técnicas adicionales más allá del proceso de compilación para NPU.

## Capacidades

- Reconocimiento automático del habla (ASR) en audio a texto, pipeline `automatic-speech-recognition`.
- Transcripción de audio con el preprocesador estándar de Whisper (`WhisperProcessor`).
- Ejecución sobre el acelerador NPU Aries-RB de Mobilint mediante el runtime `transformers-mblt`.
- Soporte de generación autorregresiva con caché de hasta 512 tokens en el decoder.
- Capacidad multilingüe heredada de Whisper tiny upstream (no se detalla la lista de idiomas en la model card).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción en dispositivos de borde: el modelo está compilado para la NPU Aries-RB con pesos en 8 bits y un artefacto de unos 0,3 GB, lo que permite ejecutar ASR local en hardware embebido sin depender de la nube.
- Subtitulado y transcripción de audio en tiempo casi real en productos empotrados: el decoder con caché de 512 tokens y batch 1 encaja en flujos de audio por segmentos cortos.
- Procesamiento de voz en kioscos o terminales de atención: al ejecutarse en NPU con cuantización de 8 bits, reduce el consumo energético frente a inferencia en CPU/GPU.
- Pipelines de voz a texto en aplicaciones industriales o de campo: el despliegue local evita enviar audio sensible a servidores externos.
- Evaluación y benchmarking de hardware: el repositorio incluye métricas comparativas frente al modelo en coma flotante sobre FLEURS, útil para medir la pérdida de precisión introducida por la cuantización.
- Integración en aplicaciones Python con `transformers`: se carga con `AutoModelForSpeechSeq2Seq` y `trust_remote_code=True`, facilitando su incorporación en prototipos existentes que ya usan Whisper.

## Benchmarks y rendimiento

Datos de evaluación publicados en la model card (conjuntos completos de FLEURS, comparando NPU frente a coma flotante):

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| fleurs | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0.5644 | 0.5760 | 102,06% |
| fleurs | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0.1494 | 0.1377 | 92,18% |

En el conjunto multilingüe de 339 muestras el error macro del modelo cuantizado es ligeramente inferior al del modelo en coma flotante (retención del 102,06%). En el conjunto en inglés de 647 muestras el WER empeora de 0,1377 a 0,1494, con una retención del 92,18%. No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa aproximadamente 0,3 GB; los pesos en `model.safetensors` suman unos 80 MB y los artefactos `.mxq` unos 42 MB en total.
- GPU recomendadas: no aplica; el modelo está compilado específicamente para la NPU Aries-RB de Mobilint (núcleos `0:0:0` para encoder y `0:1:0` para decoder).
- Cabe en GPU de consumo: no está pensado para GPU; para ejecución en GPU o CPU habría que usar el modelo base `openai/whisper-tiny` en su formato original.
- Opciones de despliegue: `transformers` con el paquete `transformers-mblt==0.1.0` y `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/whisper-tiny-aries-rb | 20.088.192 (metadatos Hub) | 512 tokens (decoder) | Apache 2.0 | Hugging Face, runtime `transformers-mblt` | Cuantizado a 8 bits para NPU Aries-RB |
| openai/whisper-tiny | No disponible en la informacion | 512 tokens (decoder) | Apache 2.0 | Hugging Face, transformers | Modelo base en coma flotante, ejecutable en CPU/GPU |
| openai/whisper-base | No disponible en la informacion | 512 tokens (decoder) | Apache 2.0 | Hugging Face, transformers | Alternativa de mayor tamano de la misma familia |

No se dispone de datos comparativos de rendimiento frente a otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para la NPU Aries-RB; no es portable a otras plataformas sin recompilación.
- La cuantización introduce pérdida de precisión: el WER en inglés empeora de 0,1377 a 0,1494 (retención del 92,18%).
- El decoder está limitado a 512 tokens de contexto y batch de runtime igual a 1, lo que restringe el procesamiento paralelo.
- La model card no detalla los idiomas soportados ni sesgos conocidos; se heredan los del modelo base Whisper tiny, no documentados aquí.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido o silencio, no cuantificado en la información disponible.
- La licencia Apache 2.0 se mantiene del modelo upstream sin derechos adicionales; el uso comercial está permitido bajo esa licencia.
- Requiere el paquete `transformers-mblt==0.1.0` y `trust_remote_code=True`, lo que implica ejecutar código remoto en el entorno de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/whisper-tiny-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Checkpoint upstream: `openai/whisper-tiny@169d4a4341b33bc18d8881c4b69c2e104e1cc0af`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-tiny_CalibrationDataset/tree/9e69cea9d9b48ad6a9893b693e2f656d64ae6ce5
- Conjunto de evaluación FLEURS (339 muestras): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluación FLEURS (647 muestras, en_us): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
