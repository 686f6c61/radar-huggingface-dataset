# mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb

## Resumen

`mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb` es una compilación del modelo instructivo Kanana 1.5 2.1B de Kakao para la NPU Aries-RB de Mobilint, no un modelo entrenado desde cero. El checkpoint base es `kakaocorp/kanana-1.5-2.1b-instruct-2505` (commit `7df4bc35...`) y esta versión redistribuye los pesos y artefactos de runtime necesarios para ejecutar inferencia sobre el acelerador Aries-RB.

El modelo tiene 229.840.128 parámetros y está orientado a generación de texto conversacional en coreano e inglés. La compilación emplea cuantización mixta de 4 y 8 bits según la proyección, con una longitud máxima de secuencia de 1024 tokens y una caché máxima de 16384 tokens, lo que condiciona su uso a contextos relativamente cortos.

Su relevancia práctica es que permite desplegar un LLM de 2.1B en hardware NPU de borde con pérdida de precisión medida y documentada: en MMLU validation retiene el 96,56 % de la precisión del modelo en coma flotante (0,5127 frente a 0,5310). La licencia Apache 2.0 facilita su integración en productos comerciales, siempre que se respeten las atribuciones del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `mobilint-llama`, derivada de Kanana 1.5) |
| Parametros totales | 229.840.128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché máxima de 16384 tokens; longitudes de caché de prefill 4096, 8192 y 12288 |
| Tipos de cuantizacion | Mixta: pesos de 4 bits en `ffn.down`, `ffn.gate`, `ffn.up`, `head`, `key`, `output` y `query`; pesos de 8 bits en `router` y `value`. Activaciones de 16 bits en `ffn.*` y `output`, y de 8 bits en `head`, `key`, `query`, `router` y `value` |
| Idiomas soportados | Coreano (`ko`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (919.360.648 bytes) y `decoder.mxq` (1.251.773.505 bytes) para la NPU; manifiesto `HF_RUNTIME_MANIFEST.json` |

Datos adicionales de la compilación: variante `llm-s1024-c16k-cut3-all`, batch de runtime 1, modos de núcleo `single`, `global4` y `global8` (por defecto `global8`), y tamaño de chunk de prefill de 128, 256 y 512 tokens según el modo de núcleo. La longitud máxima de datos de núcleo (`maxCoreDataLength`) es de 256.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Kanana 1.5, con 229,8 millones de parámetros, empaquetado bajo el tipo de modelo `mobilint-llama` y ejecutado mediante código personalizado (`proxy_llama.py`, `trust_remote_code=True`). No se trata de un modelo MoE: todos los parámetros están activos en cada paso de inferencia.

Esta versión concreta no incluye información sobre el entrenamiento del modelo base: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta la model card es el proceso de compilación para la NPU Aries-RB: cuantización por proyección con anchos de bit diferenciados, calibración con el dataset `mobilint/kanana-1.5-2.1b-instruct-2505_CalibrationDataset`, y compilación de tres modos de núcleo con distintos tamaños de chunk de prefill. La evaluación se realizó con `vllm-mblt==0.11.0` y `transformers-mblt==0.8.0`, y las celdas de despliegue y de batch producen salidas idénticas bit a bit al compilarse desde el mismo NDE.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con formato instructivo.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU validation con 5-shot).
- Ejecución en NPU Aries-RB mediante runtime propio, con modos de núcleo configurables (`single`, `global4`, `global8`).
- Compatibilidad con dos rutas de despliegue: `transformers-mblt` y `vllm-mblt`.
- Soporte de prefill por chunks (128, 256 o 512 tokens según el modo de núcleo) y caché de hasta 16384 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivos de borde con NPU Aries-RB: el modelo cabe en el acelerador con cuantización de 4-8 bits y ofrece respuestas en coreano e inglés con una ventana de 1024 tokens, adecuada para turnos cortos de diálogo.
- Clasificación y respuesta a preguntas de conocimiento general: con un 51,27 % de precisión en MMLU validation (5-shot), es utilizable en tareas de QA de dominio acotado donde se acepte ese nivel de acierto.
- Procesamiento de texto en local sin GPU: al ejecutarse sobre NPU, permite integrar generación de texto en equipos embebidos o appliances con restricciones de consumo y sin dependencia de la nube.
- Generación de resúmenes y reescritura de documentos breves: la ventana de 1024 tokens limita la entrada, pero es suficiente para párrafos, correos o fichas de producto.
- Prototipado de pipelines con vLLM: la integración con `vllm-mblt` permite reutilizar la API de vLLM para pruebas de integración antes de pasar a producción en el dispositivo.
- Evaluación comparativa de cuantización: el repositorio documenta la retención de precisión frente al modelo en coma flotante (96,56 % en MMLU), lo que lo convierte en una referencia útil para medir el impacto de la cuantización mixta en otras cargas.
- Atención al cliente automatizada de alcance limitado: conversaciones multi-turno en coreano o inglés con respuestas breves, siempre que el histórico se mantenga dentro de la ventana efectiva de 1024 tokens de secuencia.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,5127 | 0,5310 | 96,56 % |

La evaluación se realizó sobre el conjunto completo, con el modelo en coma flotante puntuado sobre el mismo conjunto, protocolo y selección de muestras. La celda de despliegue (`llm-s1024-c16k-cut3-all`) y la celda de batch (`llm-b16-s1024-c4k-cut3-global8`) comparten puntuación porque generan salidas idénticas bit a bit. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint Aries-RB, con modos de núcleo `single`, `global4` y `global8` (por defecto `global8`).
- Tamaño de artefactos: `decoder.mxq` ocupa 1,25 GB y `model.safetensors` 919 MB; el repositorio completo suma 5,6 GB.
- VRAM estimada para inferencia en GPU: no disponible. El repositorio está compilado para NPU y no documenta requisitos de GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el runtime incluido (`transformers-mblt`, `vllm-mblt`) está orientado a la NPU Aries-RB.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM` y `trust_remote_code=True`; `vllm-mblt==0.11.0` con `LLM(...)` y `trust_remote_code=True`.
- Batch de runtime: 1. No se documentan latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb | 229,8 M | 1024 tokens de secuencia (caché 16384) | MMLU validation 5-shot: 0,5127 (NPU) | Apache 2.0 | Hugging Face, runtime NPU Aries-RB |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | No disponible en la información proporcionada | No disponible | MMLU validation 5-shot: 0,5310 (float) | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al checkpoint upstream en coma flotante, con una retención del 96,56 % en MMLU validation. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto corta: la longitud máxima de secuencia es de 1024 tokens, lo que descarta tareas que requieran entradas largas aunque la caché admita hasta 16384 tokens.
- Idiomas limitados a coreano e inglés; no se declara soporte de español ni de otros idiomas.
- Precisión moderada: 0,5127 en MMLU validation (5-shot) implica un riesgo apreciable de respuestas incorrectas en conocimiento general.
- Riesgo de alucinación no cuantificado en la model card; al ser un modelo de 2.1B con cuantización de 4 bits en varias proyecciones, debe validarse en el dominio de uso.
- Restricción de hardware: los artefactos están compilados para la NPU Aries-RB y requieren `transformers-mblt` o `vllm-mblt`; no se garantiza su funcionamiento en GPU convencional.
- Requiere `trust_remote_code=True` y código personalizado (`proxy_llama.py`), lo que implica revisar el código antes de ejecutarlo en entornos de producción.
- Batch de runtime fijo en 1: no se documenta soporte de procesamiento por lotes en la celda de despliegue.
- Licencia Apache 2.0, pero el repositorio conserva la licencia y atribución upstream y no concede derechos adicionales; es obligatorio mantener la atribución a Kakao.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb
- Modelo upstream: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Checkpoint exacto upstream: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505/tree/7df4bc35ccd610e451809d7106e1c3cf82bfd44c
- Dataset de calibración: https://huggingface.co/datasets/mobilint/kanana-1.5-2.1b-instruct-2505_CalibrationDataset/tree/8428a99b9a180307f8fa8371d477647c9a0f1f5f
- Licencia upstream: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
