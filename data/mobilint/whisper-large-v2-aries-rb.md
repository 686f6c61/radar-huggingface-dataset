# mobilint/whisper-large-v2-aries-rb

## Resumen

`mobilint/whisper-large-v2-aries-rb` es una compilación del modelo Whisper large-v2 de OpenAI, realizada por Mobilint, destinada a ejecutarse sobre la NPU aries-rb de esa misma empresa. No es un modelo nuevo ni un ajuste fino: es el checkpoint `openai/whisper-large-v2` (commit `ae4642769ce2ad8fc292556ccea8e901f1530655`) convertido a un formato propietario (`encoder.mxq` y `decoder.mxq`) con cuantización de 8 bits en pesos, junto con el runtime `transformers-mblt` necesario para cargarlo.

El modelo resuelve la transcripción automática de voz. El repositorio incluye una variante de compilación denominada `m3-hqsym-bcoff-head-floor`, generada en el run `20261222T164240Z-be41007a` a partir de un dataset de calibración propio de Mobilint. Su relevancia es acotada: solo tiene sentido si el despliegue se realiza sobre hardware aries-rb; fuera de esa plataforma, el modelo base de OpenAI es la referencia adecuada.

Los pesos completos registrados en los metadatos del Hub suman 66.960.640 parámetros, con un tamaño de repositorio de 3,8 GB. El repositorio se publicó en agosto de 2026 y se actualizó en diciembre del mismo año.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2 de OpenAI), compilado para NPU aries-rb; los ficheros de pesos son `encoder.mxq` y `decoder.mxq` con cuantización de 8 bits |
| Parametros totales | 66.960.640 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maxSequenceLength y maxCacheLength del decoder); maxCoreDataLength de 128 |
| Tipos de cuantizacion | 8 bits en pesos en todas las proyecciones (query, key, value, output, head, router, ffn.up, ffn.gate, ffn.down); activaciones en 8 o 16 bits segun proyeccion; sin overrides por capa |
| Idiomas soportados | No disponible en la model card; hereda los del modelo base `openai/whisper-large-v2` |
| Licencia | Apache 2.0 (heredada del modelo base, sin derechos adicionales) |
| Formato de pesos | `model.safetensors` (267.842.816 bytes) junto a binarios propietarios `encoder.mxq` (654.980.827 bytes) y `decoder.mxq` (959.876.898 bytes); requiere `trust_remote_code` |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder de la familia Whisper, en la variante large-v2, compilado para el acelerador aries-rb. La compilación usa el esquema de inferencia `all` con modo de núcleo `single`: el encoder se ejecuta en el núcleo `0:0:0` y el decoder en el `0:1:0`, con tamaño de lote de runtime igual a 1. No se aplican overrides de ancho de bits por capa: las proyecciones de query, key, value, head y router operan con pesos y activaciones de 8 bits, mientras que output, ffn.up, ffn.gate y ffn.down usan pesos de 8 bits y activaciones de 16 bits.

No hay entrenamiento adicional por parte de Mobilint. El proceso consiste en calibración con el dataset `mobilint/whisper-large-v2_CalibrationDataset` (commit `33391efb8b3dae0014ccf41425555d290b738276`) y compilación con la herramienta `transformers-mblt` en su versión 0.1.0. El modelo se distribuye con un módulo `proxy_whisper.py` y el manifiesto `HF_RUNTIME_MANIFEST.json` que describe los ficheros y sus hashes SHA-256.

## Capacidades

- Reconocimiento automático de voz (tarea `automatic-speech-recognition`) en modo encoder-decoder.
- Transcripción de audio con ventana de 512 tokens en el decoder, suficiente para las salidas típicas de Whisper en fragmentos de 30 segundos.
- Compatibilidad con la API de `transformers` (`AutoModelForSpeechSeq2Seq` y `AutoProcessor`) a traves de `transformers-mblt` con `trust_remote_code=True`.
- No dispone de decodificación especulativa, tool calling, ni modos de razonamiento: es un modelo de transcripción.
- Capacidades multilingües: no detalladas en la ficha; dependen del modelo base Whisper large-v2.
- Ejecución restringida al hardware aries-rb con tamaño de lote 1; no se documenta soporte para lotes mayores.

## Casos de uso

- Transcripción en dispositivos periféricos aries-rb: el modelo está compilado para el núcleo `0:0:0` (encoder) y `0:1:0` (decoder), por lo que es adecuado para aplicaciones de ASR en el propio dispositivo, con latencia y consumo reducidos al evitar el envío de audio a la nube.
- Subtitulado de grabaciones de reuniones: la ventana de 512 tokens del decoder permite generar transcripciones de fragmentos de audio sin necesidad de un servidor GPU, si el dispositivo aries-rb está integrado en el entorno de grabación.
- Anonimización y archivado de audio confidencial: al ejecutarse localmente, evita el traslado de datos sensibles a servicios externos de reconocimiento de voz.
- Evaluación y benchmarking de despliegues: las métricas publicadas en FLEURS permiten comparar la precisión de la versión NPU (WER de 0,0420 en `en_us-all-647`) frente a la versión float (0,0428), con una retención del 101,80 %, lo que facilita decidir si la cuantización cumple los requisitos de un producto.
- Prototipado de pipelines ASR en entornos sin GPU NVIDIA: requiere instalar `transformers-mblt` y disponer de un dispositivo aries-rb, pero evita dependencias de CUDA.
- Integración en asistentes de voz para entornos industriales o embebidos donde el hardware aries-rb esté presente y se necesite una única interfaz de Python basada en `transformers`.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos completos, medidos con el mismo protocolo y muestras que el modelo en punto flotante; la retención es NPU/float, o float/NPU para tasas de error):

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0,1115 | 0,1096 | 98,25 % |
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,0420 | 0,0428 | 101,80 % |

Los conjuntos de evaluación son `mobilint/fleurs-test-first20-per-config-339_EvaluationDataset@f7031db7` y `mobilint/fleurs-test-en_us-all-647_EvaluationDataset@bda7a15d`. No se publican resultados para otras tareas, como MMLU, HumanEval o GSM8K, ni datos de throughput o latencia.

## Requisitos de hardware

- Dispositivo obligatorio: NPU aries-rb de Mobilint. El modelo está compilado especificamente para ese destino y no es utilizable en GPU o CPU sin recompilación o sin recurrir al modelo base de OpenAI.
- Tamaño de los artefactos: el encoder ocupa 654.980.827 bytes y el decoder 959.876.898 bytes (razón por la que el repositorio completo pesa 3,8 GB, incluyendo `model.safetensors` de 267,8 MB y los ficheros del tokenizer).
- Tamaño de lote de runtime: 1; no se documenta ejecución por lotes.
- Memoria de caché: `maxCacheLength` de 512 y `maxCoreDataLength` de 128.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; no es el hardware objetivo.
- Opciones de despliegue: `transformers` con el paquete `transformers-mblt` (versión 0.1.0) y `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto decoder | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mobilint/whisper-large-v2-aries-rb` | 66.960.640 | 512 tokens | Apache 2.0 | Solo NPU aries-rb |
| `openai/whisper-large-v2` (modelo base) | 1.550 millones (modelo original de OpenAI) | 448 tokens en la versión de transformers de referencia | Apache 2.0 (según ficha del base) | GPU/CPU con `transformers` |
| Otras cuantizaciones comunitarias de Whisper large-v2 (p. ej. en GGUF) | Variable | Variable | Apache 2.0 | GPU/CPU con llama.cpp o similares |

Nota: la cifra de parámetros de Whisper large-v2 estándar (1.550 millones) procede del conocimiento general del modelo original, no de la model card de esta compilación, que solo documenta 66.960.640 parámetros para sus pesos empacados. No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del hardware: cualquier despliegue que no sea sobre NPU aries-rb requiere usar el modelo base `openai/whisper-large-v2`.
- Requiere `trust_remote_code=True` y el paquete `transformers-mblt`, lo que implica ejecutar código de terceros no revisado en el repositorio oficial de `transformers`.
- Tamaño de lote fijo a 1 y sin overrides por capa; no se documentan comportamientos para cargas concurrentes.
- Los ficheros de pesos propietarios (`encoder.mxq`, `decoder.mxq`) no son portables a otras plataformas.
- La model card no detalla los idiomas soportados ni detalles de sesgos; la precisión depende del modelo base.
- Riesgo de alucinación inherente a Whisper, especialmente en audio ruidoso o con silencios prolongados; no se publican evaluaciones específicas en esos escenarios.
- El repositorio no otorga derechos adicionales al modelo base; cualquier uso comercial debe cumplir la licencia Apache 2.0 de `openai/whisper-large-v2`.
- No se han publicado resultados de throughput ni de consumo energético, por lo que no puede evaluarse la eficiencia frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/whisper-large-v2-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Commit del checkpoint base: https://huggingface.co/openai/whisper-large-v2/commit/ae4642769ce2ad8fc292556ccea8e901f1530655
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-large-v2_CalibrationDataset/tree/33391efb8b3dae0014ccf41425555d290b738276
- Conjunto de evaluación `fleurs/test/first20-per-config-339`: https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluación `fleurs/test/en_us-all-647`: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
