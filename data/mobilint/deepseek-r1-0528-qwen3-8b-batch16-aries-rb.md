# mobilint/DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb

## Resumen

DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb es una compilación del modelo de razonamiento DeepSeek-R1-0528-Qwen3-8B de DeepSeek, preparada por Mobilint para ejecutarse sobre su NPU aries-rb. No se trata de un modelo nuevo, sino de una versión cuantizada y empaquetada con los artefactos que necesita el runtime de Mobilint (`transformers-mblt` y `vllm-mblt`), lo que permite desplegar el modelo en hardware de aceleración específico con un batch de 16.

El modelo subyacente es un transformer de la familia Qwen3 con aproximadamente 8.000 millones de parámetros (los metadatos del Hub registran 622.329.856 parámetros en el checkpoint, cifra consistente con un checkpoint cuantizado en 4-8 bits). La compilación fija una longitud máxima de secuencia de 1024 tokens y una caché máxima de 4096, con cuantización mixta de 4/8 bits en pesos y 8/16 bits en activaciones según la proyección.

Su relevancia es práctica: es una de las pocas releases que documentan de forma verificable la retención de precisión tras cuantizar un modelo de razonamiento de 8B para NPU. En MMLU (5-shot, 1531 muestras), la versión NPU alcanza 0.6819 frente a 0.7074 del modelo en precisión completa, lo que supone una retención del 96,40 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, decodificador causal) |
| Parámetros totales | 8B en el modelo base; 622.329.856 parámetros registrados en los metadatos del checkpoint cuantizado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima en esta compilación (`maxSequenceLength`); caché máxima de 4096 (`maxCacheLength`); prefill cache de 1024/2048/3072 |
| Tipos de cuantización | Mixta: 4 bits en pesos de ffn.down, ffn.gate, ffn.up, head, key, query y output; 8 bits en router y value; activaciones de 8 o 16 bits según proyección |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base upstream) |
| Formato de pesos | safetensors (`model.safetensors`) más artefacto compilado `decoder.mxq` para la NPU |

## Arquitectura y entrenamiento

La ficha no documenta los detalles de entrenamiento, porque este repositorio no entrena el modelo: recompila el checkpoint `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B@6e8885a6ff5c1dc5201574c8fd700323f23c25fa` de DeepSeek, identificado en la model card como el modelo base. El modelo base pertenece a la familia Qwen3, un transformer de decodificación causal de aproximadamente 8B parámetros, especializado en razonamiento (etiquetas think) mediante destilación del linaje DeepSeek-R1. No se proporciona información sobre número de tokens, composición del dataset ni fases de RLHF o DPO.

La innovación técnica de esta release es la compilación para NPU: el checkout se descompone en proyecciones cuantizadas a distintos anchos de bit según su sensibilidad. Las proyecciones de atención clave/consulta y la cabeza de salida se mantienen a 4 bits con activaciones de 8 bits, mientras que `value` y `router` suben a 8 bits de peso para preservar estabilidad. El esquema de inferencia es `global8` con chunk de prefill de 256 tokens y `core_mode` en `auto`, con capas distribuidas entre distintos modos de núcleo. El runtime soporta un batch de 16 (`llm-b16-s1024-c4k-cut3-global8`), y la celda sin batch usa caché de 16k (`llm-s1024-c16k-cut3-all`). La compilación completa fue calibrada con un dataset propio de Mobilint (`DeepSeek-R1-0528-Qwen3-8B_CalibrationDataset`), evaluada con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: text-generation`).
- Razonamiento multi-paso con etiquetas think, heredado del modelo base DeepSeek-R1-0528-Qwen3-8B.
- Resolución de problemas matemáticos y de código, según la naturaleza del modelo base.
- Ejecución en lotes (batch 16) sobre la NPU aries-rb, lo que permite atender 16 secuencias en paralelo.
- Carga mediante la API estándar de `transformers` con `trust_remote_code=True` y mediante `vllm-mblt`.
- Soporte de `generation_config.json` y tokenizador Qwen3 incluido (7,03 MB de `tokenizer.json`).

## Casos de uso

- Razonamiento en lote para evaluación de prompts: el batch de 16 permite procesar conjuntos de problemas matemáticos o lógicos a razón de 16 secuencias simultáneas, útil en pipelines de benchmarks internos.
- Chatbot de dominio acotado: conversaciones de turnos cortos (hasta 1024 tokens) en atención al cliente interna o asistentes de soporte, donde la NPU ofrece un consumo energético bajo frente a GPU.
- Generación de código asistida en desarrollo: el modelo puede recibir un contexto de hasta 1024 tokens (firma de función, docstring y fragmento de código) y devolver una implementación o una corrección, integrándose en un servidor vLLM-mblt interno.
- Extracción de información estructurada en documentos breves: clasificación, resumen y respuesta a preguntas sobre fichas o correos de menos de 1024 tokens.
- Despliegue en el edge con aries-rb: escenarios de planta industrial o dispositivos embebidos donde el modelo corre localmente sin depender de la nube, gracias a la compilación específica para NPU.
- Docencia e investigación sobre cuantización: el repositorio publica la retención de precisión (96,40 % en MMLU) y el detalle de bits por proyección, lo que lo convierte en un caso de estudio reproducible para métodos de cuantización post-entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.6819 | 0.7074 | 96,40 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb, con inferencia en esquema `global8` y batch 16.
- VRAM: no aplica en sentido estricto al tratarse de NPU; el repositorio ocupa 10,8 GB, con un artefacto compilado `decoder.mxq` de 4,17 GB y `model.safetensors` de 2,49 GB.
- GPU: no disponible. Este repositorio está compilado para aries-rb; para GPU debería usarse el modelo base `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`.
- Opciones de despliegue: `transformers-mblt` (0.8.0) para carga directa y `vllm-mblt` (0.11.0) para servidor de inferencia.
- Restricciones de memoria del runtime: secuencia máxima 1024, caché máxima 4096, `maxCoreDataLength` 256, chunk de prefill 256 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NPU, batch 16) | 8B (base) | 1024 (secuencia) / 4096 (caché) | 0.6819 (NPU) | MIT | Hugging Face, runtime Mobilint |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (float) | 8B | No disponible en la ficha | 0.7074 | MIT | Hugging Face |
| Otras releases 8B de la familia Qwen3 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Contexto efectivo reducido: la secuencia máxima es de 1024 tokens, muy por debajo de los contextos habituales de modelos de 8B; no sirve para documentos largos o conversaciones extensas.
- Pérdida de precisión del 3,60 % en MMLU respecto al modelo en precisión completa; en tareas sensibles conviene validar con el modelo float.
- El repositorio no es un modelo general: requiere la NPU aries-rb y los paquetes `transformers-mblt` / `vllm-mblt`, por lo que no se puede ejecutar tal cual en GPU o CPU.
- Riesgo de alucinación propio de los modelos de razonamiento de 8B, agravado por la cuantización a 4 bits en varias proyecciones.
- Idiomas soportados no declarados: la ficha upstream es de habla inglesa/asiática; no hay garantía de buen rendimiento en castellano.
- Licencia MIT heredada del modelo base; el repositorio no concede derechos adicionales, pero conviene revisar los términos del modelo upstream antes de uso comercial.
- El modelo incluye código remoto (`trust_remote_code=True`); auditar `proxy_qwen3.py` antes de ejecutarlo en producción.
- No hay información sobre sesgos, red teaming ni comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Checkpoint base concreto: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B/tree/6e8885a6ff5c1dc5201574c8fd700323f23c25fa
- Dataset de calibración: https://huggingface.co/datasets/mobilint/DeepSeek-R1-0528-Qwen3-8B_CalibrationDataset/tree/b88ee18e5d0b573686a150418fa1be64f6a96c10
- Licencia: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
