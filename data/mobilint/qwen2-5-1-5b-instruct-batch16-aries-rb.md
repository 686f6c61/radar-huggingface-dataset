# mobilint/Qwen2.5-1.5B-Instruct-Batch16-aries-rb

## Resumen

Qwen2.5-1.5B-Instruct-Batch16-aries-rb es una compilación del modelo Qwen2.5-1.5B-Instruct de Qwen (Alibaba) preparada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo: es el mismo checkpoint (1.500 millones de parámetros, arquitectura transformer densa) compilado con un esquema de cuantización mixta de 4 y 8 bits y un runtime específico (transformers-mblt y vllm-mblt) que ejecuta la inferencia sobre hardware NPU con batch 16.

El interés de esta ficha es doble: por un lado, documenta una variante de despliegue de un modelo muy conocido y ligero; por otro, muestra el coste en precisión de llevar el modelo a un NPU con cuantización agresiva. Según la evaluación publicada por Mobilint, sobre mmlu_validation (1.531 muestras, protocolo 5-shot accuracy@1) la variante NPU obtiene 0,5728 frente a 0,6107 del modelo en coma flotante, es decir, una retención del 93,80 %.

Es relevante ahora porque permite ejecutar un asistente conversacional de 1.5B en hardware de borde con NPU dedicada, sin GPU, manteniendo licencia Apache 2.0 y compatibilidad con las APIs de transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B-Instruct), compilado para NPU aries-rb |
| Parametros totales | 1.500 millones (Qwen2.5-1.5B); metadatos del Hub: 233.373.696 pesos efectivos tras cuantizacion/empaquetado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 4096; longitudes de cache de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Mixta: 4 bits en pesos de ffn.down, ffn.gate, ffn.up, head, key, output y query; 8 bits en router y value; activaciones de 8 o 16 bits segun proyeccion |
| Idiomas soportados | No disponible en la informacion del repositorio (heredados del modelo base Qwen2.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y binario compilado para NPU (decoder.mxq) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención de causalidad completa, tokenizador BPE y ponderaciones publicadas en safetensors. Sobre ese checkpoint, Mobilint aplica un proceso de compilación para el NPU aries-rb con la variante `llm-b16-s1024-c4k-cut3-global8`, que fija batch 16, secuencia máxima de 1024 y cache de 4096.

La cuantización es por proyección y heterogénea: las proyecciones de la FFN y la cabeza de salida usan 4 bits de peso con activaciones de 16 bits, mientras que key, query y head combinan 4 bits de peso con activaciones de 8 bits, y value y router usan 8 bits en ambos. El modelo se ejecuta en modos de core mixtos con `core_mode` en `auto` y un tamaño de chunk de prefill de 256. El dataset de calibración es público en el Hub de Mobilint y la evaluación se realizó con transformers-mblt 0.8.0 y vllm-mblt 0.11.0.

No hay información disponible sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la información proporcionada; esos datos corresponden a la model card del modelo base Qwen2.5-1.5B-Instruct.

## Capacidades

- Generación de texto conversacional en un solo turno o multi-turno (pipeline text-generation).
- Instrucciones y diálogo: el checkpoint base es la variante Instruct de Qwen2.5.
- Razonamiento y matemáticas básicas propias de un modelo de 1.5B.
- Generación de código, limitada por el tamaño del modelo y la cuantización a 4/8 bits.
- Capacidad multilingüe heredada del modelo base (no se detalla el listado de idiomas en este repositorio).
- Ejecución en batch: el runtime está configurado para batch 16, adecuado para servidores de inferencia en NPU.
- Integración con APIs estándar: transformers (AutoModelForCausalLM con trust_remote_code) y vLLM.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo se ejecuta en NPU aries-rb con 1024 tokens de secuencia y cache de 4096, suficiente para diálogos de atención al cliente en dispositivos sin GPU.
- Procesamiento por lotes en servidor NPU: el esquema de batch 16 permite atender 16 peticiones simultáneas en un mismo acelerador, útil para clasificación o resumen masivo de textos cortos.
- Generación de borradores y respuestas en herramientas ofimáticas integradas: el modelo cabe en memoria de un NPU dedicado y ofrece latencia predecible al tener un grafo compilado estáticamente.
- Prototipado de aplicaciones RAG de contexto corto: con un límite de 1024 tokens de entrada conviene usar fragmentos recuperados pequeños, y el modelo responde en el mismo proceso sin depender de la nube.
- Evaluación de pipelines de cuantización: este repositorio sirve como referencia para medir la pérdida de precisión (retención del 93,80 % en MMLU) frente al modelo en coma flotante antes de desplegar otros modelos en el mismo NPU.
- Investigación en hardware embebido: permite comparar transformers-mblt y vllm-mblt con vLLM estándar usando un modelo pequeño y bien conocido como Qwen2.5-1.5B-Instruct.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.5728 | 0.6107 | 93.80 % |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb; no está pensado para GPU estándar, aunque el checkpoint en safetensors puede cargarse en GPU con transformers y trust_remote_code.
- Tamaño en disco: el repositorio ocupa 7,1 GB, de los que unos 995 MB corresponden a `decoder.mxq` y unos 933 MB a `model.safetensors`.
- VRAM estimada para inferencia en GPU: no disponible en la documentación; por el tamaño de pesos (~1,5B en coma flotante o ~1 GB cuantizado) cabría previsiblemente en GPUs consumer de 8 GB o más, pero no hay cifras publicadas.
- Opciones de despliegue: NPU mediante transformers-mblt (0.8.0) o vllm-mblt (0.11.0); en GPU, vLLM estándar o llama.cpp no están verificados en la información disponible.
- Latencia y throughput: no disponibles; se conoce únicamente la configuración de batch 16 y chunk de prefill de 256 tokens por modo de core.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-1.5B-Instruct-Batch16-aries-rb | 1,5B (cuantizado 4/8 bits) | 1024 (cache 4096) | 0,5728 (NPU), 0,6107 (float) | Apache 2.0 | Hugging Face, runtime NPU |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (modelo base; no verificado en esta ficha) | No disponible aquí | Apache 2.0 | Hugging Face |
| Otros modelos de 1-2B (Llama 3.2 1B, Gemma 2 2B) | 1-2B | No disponible en esta información | No disponible | Licencias propias | Hugging Face |

Los datos de contexto y benchmarks de las alternativas no provienen de la información proporcionada, por lo que solo se incluyen como referencia de categoría.

## Limitaciones y advertencias

- Precisión reducida por cuantización: la caída en MMLU es de 0,0379 puntos absolutos (retención del 93,80 %), con pesos de 4 bits en la mayoría de proyecciones.
- Ventana de contexto efectiva limitada a 1024 tokens de secuencia, inferior a la del modelo base Qwen2.5-1.5B-Instruct, lo que restringe tareas que requieran contexto largo.
- Requiere `trust_remote_code=True` y los paquetes propietarios transformers-mblt y vllm-mblt; no es un despliegue estándar de transformers.
- Probable riesgo de alucinación propio de modelos de 1.5B, agravado por la cuantización; no se han publicado evaluaciones de fidelidad o de sesgo.
- Idiomas soportados no documentados en el repositorio; conviene validar el comportamiento en castellano antes de producción.
- Ejecución dependiente de hardware: el grafo compilado está atado a la NPU aries-rb y a las versiones exactas del runtime; actualizaciones de firmware o de librerías pueden invalidar la compilación.
- Licencia Apache 2.0 heredada del upstream; no se otorgan derechos adicionales, pero sí se permite uso comercial siempre que se mantenga la atribución.

## Enlaces

- Repositorio del modelo: https://huggingface.co/mobilint/Qwen2.5-1.5B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Checkpoint base (revisión): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct@989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-1.5B-Instruct_CalibrationDataset/tree/83294ceb86587a2567699eef112c64fde9d549df
- Texto de la licencia (model card upstream): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
