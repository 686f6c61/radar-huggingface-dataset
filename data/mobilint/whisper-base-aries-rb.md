# mobilint/whisper-base-aries-rb

## Resumen
`mobilint/whisper-base-aries-rb` es una compilación del modelo Whisper base de OpenAI, optimizada y empaquetada por Mobilint para ejecutarse en su NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de una variante cuantizada del checkpoint `openai/whisper-base` (commit `e37978b90ca9030d5170a5c07aadb050351a65bb`), con artefactos de compilación propietarios del formato `.mxq` para el encoder y el decoder, y un runtime de carga específico (`transformers-mblt`).

El modelo resuelve el problema de desplegar reconocimiento automático de voz (ASR) en hardware edge con aceleración NPU: reduce la huella y habilita la inferencia en el aries-rb con un esquema de cuantización mixto de 8 bits en pesos y activaciones de 8/16 bits según la proyección. Es relevante ahora porque incluye una evaluación de retención de precisión frente al modelo float equivalente en un conjunto multilingüe (FLEURS), lo cual permite estimar la degradación introducida por la compilación.

La arquitectura subyacente es el Transformer encoder-decoder de Whisper base, con 26.784.256 parámetros totales, ventana de 512 posiciones en el decoder y licencia Apache 2.0 heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base de OpenAI), compilada para NPU aries-rb |
| Parametros totales | 26.784.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 (maxSequenceLength y maxCacheLength del decoder); maxCoreDataLength 128 |
| Tipos de cuantizacion | Pesos int8 en todas las proyecciones; activaciones int8 en query/key/value/head/router y int16 en output/ffn.up/ffn.gate/ffn.down; sin overrides por capa |
| Idiomas soportados | no disponible en metadatos del Hub; el modelo base Whisper soporta multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.safetensors`, 107.137.272 bytes) junto a artefactos compilados `.mxq` (`encoder.mxq` 23.333.837 bytes, `decoder.mxq` 55.957.998 bytes) y `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Whisper base: encoder-decoder Transformer con entradas de audio convertidas a espectrogramas log-Mel y decodificación autoregresiva de tokens de texto. Sobre esa base, Mobilint aplica un pipeline de compilación para su NPU aries-rb con la variante `m3-hqsym-bcoff-head-floor`, ejecutando encoder y decoder en modo `single` con `batch size` 1 y esquema de inferencia `all`.

La cuantización efectiva es un esquema simétrico de 8 bits en pesos, con activaciones de 8 bits en las proyecciones de atención (query, key, value, head, router) y de 16 bits en output y las proyecciones FFN (up, gate, down). El proceso incluye un dataset de calibración publicado por Mobilint (`whisper-base_CalibrationDataset`) y fue ejecutado en el run `20261222T172613Z-f2c9f70a` con `transformers-mblt` 0.1.0. No se dispone de información sobre fases de entrenamiento adicionales, RLHF/DPO ni fine-tuning; el modelo es una compilación cuantizada del checkpoint upstream.

## Capacidades
- Reconocimiento automático de voz (ASR): transcripción de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Soporte multilingüe heredado del Whisper base (los idiomas concretos no están listados en los metadatos del Hub).
- Traducción y transcripción condicionada por tareas propias de Whisper base (no documentadas explícitamente en esta variante).
- Inferencia en dispositivo NPU aries-rb con batch size 1 y decodificación hasta 512 posiciones.
- Compatibilidad con la librería `transformers` mediante `trust_remote_code=True` y el paquete `transformers-mblt`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni modo thinking.

## Casos de uso
- Transcripción en tiempo real en dispositivos edge: el modelo está compilado para la NPU aries-rb y admite inferencia con batch 1, adecuado para captura de voz en dispositivos con recursos limitados.
- Subtitulado y generación de actas en entornos sin GPU: el formato `.mxq` y la cuantización int8 permiten ejecutar ASR en hardware dedicado de bajo consumo.
- Procesamiento de audio en inglés: la evaluación en FLEURS `en_us-all-647` reporta un WER del 10,47%, lo que lo hace apto para transcripción de llamadas o notas de voz en inglés.
- Integración en pipelines de transcripción multilingüe: la evaluación macro sobre FLEURS con 339 muestras da un Macro Error Rate del 37,11% en NPU, útil para despliegues que priorizan cobertura de idiomas sobre precisión máxima.
- Prototipado de ASR con `transformers`: la carga mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor` con `trust_remote_code=True` facilita la integración en scripts existentes de Hugging Face.
- Evaluación comparativa de cuantización: los datos de retención (91,64% macro y 105,31% en inglés) permiten validar si la compilación para NPU es aceptable antes de sustituir el modelo float en producción.
- Servicios de dictado offline en kioscos o dispositivos industriales: la ausencia de dependencia de la nube y el tamaño reducido del repo (0,5 GB) simplifican el despliegue.

## Benchmarks y rendimiento
Evaluación publicada por el autor, comparando la ejecución en NPU frente al modelo float sobre los mismos conjuntos:

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | first20-per-config-339 | 339 | Macro Error Rate | 0,3711 | 0,3401 | 91,64% |
| FLEURS | fleurs/fleurs-whisper-macro@1 | en_us-all-647 | 647 | WER | 0,1047 | 0,1103 | 105,31% |

Nota: la retención se define como NPU/float para precisión, o float/NPU para tasa de error. En inglés, el modelo cuantizado obtiene un WER ligeramente inferior al float en este conjunto concreto.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo está orientado a la NPU aries-rb, no a GPU.
- GPU recomendadas: no aplica en el flujo documentado; requiere el dispositivo aries-rb con las cores asignadas (`0:0:0` para encoder, `0:1:0` para decoder).
- Compatibilidad con consumer GPU: no documentada; el runtime `transformers-mblt` y los ficheros `.mxq` están específicamente compilados para aries-rb.
- Opciones de despliegue: `transformers` con `transformers-mblt` (`pip install transformers-mblt`) y `trust_remote_code=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; se especifica batch size 1 y modo `single` por core.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mobilint/whisper-base-aries-rb | 26,78 M | 512 | Apache 2.0 | Safetensors + `.mxq` | Compilado para NPU aries-rb; WER inglés 10,47% en FLEURS en_us-all-647 |
| openai/whisper-base | 74 M (según ficha estándar; no confirmado en la información disponible) | 448 tokens de texto en Whisper estándar | Apache 2.0 | Safetensors / PT | Upstream float; referencia de evaluación |
| Alternativas de ASR edge comparables | no disponible | no disponible | no disponible | no disponible | No se aportan datos de comparación en la información disponible |

## Limitaciones y advertencias
- El Macro Error Rate multilingüe (37,11%) es elevado; la calidad fuera del inglés puede no ser apta para producción sin evaluación adicional.
- La lista concreta de idiomas soportados no está documentada en los metadatos del Hub; depende del Whisper base upstream.
- Es un modelo cuantizado a int8 en pesos y activaciones mixtas (8/16 bits): puede presentar degradación frente al float en dominios no cubiertos por el conjunto de calibración.
- Requiere `trust_remote_code=True` y el paquete `transformers-mblt`, lo que introduce dependencia de código personalizado no auditado en el flujo estándar de `transformers`.
- El despliegue está atado al hardware aries-rb y a sus cores concretos; no se documenta portabilidad a GPU o CPU.
- Licencia Apache 2.0 heredada del upstream; no se añaden derechos adicionales, según el propio repositorio.
- El repositorio no reporta descargas ni likes (0/0) y fue creado el 7 de abril de 2026; el soporte de la comunidad es limitado.
- No se documentan mecanismos de mitigación de sesgos ni evaluación de alucinación en transcripción.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/whisper-base-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-base
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/whisper-base_CalibrationDataset/tree/5cce467f9b3b55def711e8c87befb8ceadf8bcc0
- Evaluación FLEURS (first20-per-config-339): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Evaluación FLEURS (en_us-all-647): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
