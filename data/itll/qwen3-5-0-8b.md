# ITLL/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es la variante de menor tamano de la familia Qwen3.5, desarrollada por Alibaba Qwen (el repositorio de referencia es Qwen/Qwen3.5-0.8B-Base, y esta ficha corresponde a una publicacion derivada bajo el identificador ITLL/Qwen3.5-0.8B). Se trata de un modelo causal multimodal con codificador de vision, disenado para prototipado, ajuste fino especifico de tarea y experimentacion en entornos con recursos limitados. Con 873.438.784 parametros reales en safetensors, se posiciona como la opcion mas ligera de la generacion Qwen3.5.

La relevancia de esta version radica en que hereda la arquitectura hibrida de la familia: capas Gated DeltaNet (atencion lineal) combinadas con capas de atencion con compuerta, lo que reduce el coste computacional en contextos largos. Ademas, incorpora un contexto nativo de 262.144 tokens y soporte declarado para 201 idiomas y dialectos, capacidades poco habituales en modelos de menos de mil millones de parametros.

El modelo integra un encoder de vision con fusion temprana de tokens multimodales, lo que le permite procesar entradas de imagen y texto de forma conjunta. Su licencia Apache 2.0 y su compatibilidad con transformers, vLLM, SGLang y KTransformers lo hacen adecuado para pipelines de desarrollo, aunque su escala lo limita a tareas acotadas y no a razonamiento complejo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | no disponible (la model card menciona MoE disperso en la familia, pero no detalla activos para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otros datos de la model card: hidden dimension 1024, 24 capas, token embedding de 248.320 (padded), layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), FFN intermedio 3584, salida LM atada al embedding, MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion en un patron repetido: por cada bloque de tres capas Gated DeltaNet (atencion lineal con 16 cabezas para V y 16 para QK, dimension de cabeza 128) se intercala una capa de Gated Attention clasica (8 cabezas Q, 2 KV, dimension 256, RoPE de 64). Esta mezcla busca alto throughput y baja latencia, manteniendo capacidad de modelado en secuencias largas. Las capas DeltaNet reducen el coste cuadratico del contexto, mientras que las capas con compuerta preservan la precision de la atencion completa en puntos clave.

El modelo es un causal LM con encoder de vision y fusion temprana de tokens multimodales, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La model card menciona entrenamiento con multi-token prediction (MTP) y un pipeline de RL escalado sobre entornos multiagente, aunque no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF/DPO para esta variante. Tampoco se especifican innovaciones como decodificacion especulativa a nivel de inferencia.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking (los benchmarks publicados corresponden a este modo).
- Comprension de imagen y texto (pipeline image-text-to-text), con fusion temprana de modalidades.
- Capacidades de codigo y agentes, segun los benchmarks de la familia Qwen3.5.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados.
- Contexto largo nativo de 262.144 tokens, util para documentos extensos o conversaciones prolongadas.
- Compatibilidad con tool calling y function calling segun el ecosistema Qwen3.5 (no detallado explicitamente para esta variante en la informacion disponible).
- Multi-token prediction (MTP) entrenado, potencialmente util para decodificacion acelerada.
- Etiquetas think mencionadas en la familia; esta variante se evalua en modo no-thinking.

## Casos de uso

- Prototipado rapido de asistentes multimodales: con 0,8B de parametros y encoder de vision, permite validar flujos imagen-texto en local antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion de documentos con imagenes: el contexto de 262.144 tokens permite procesar lotes de paginas o capturas en una sola pasada.
- Ajuste fino especifico de dominio: su tamano reducido facilita el fine-tuning en una sola GPU consumer para tareas acotadas (soporte, extraccion, etiquetado).
- Generacion de codigo asistida en entornos con recursos limitados: adecuado para autocompletado o sugerencias en IDE, no para razonamiento complejo.
- Traduccion y procesamiento multilingue ligero: los 201 idiomas declarados permiten cubrir mercados regionales con un unico modelo pequeno.
- Preprocesamiento en pipelines de agentes: como modelo de bajo coste para tareas de enrutamiento, resumen o reformulacion antes de invocar un modelo mayor.
- Experimentacion en investigacion: base para estudiar arquitecturas hibridas DeltaNet/Attention y fusion multimodal temprana.

## Benchmarks y rendimiento

Datos de la model card (modo no-thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni benchmarks de vision para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB para contexto moderado.
- En cuantizacion de 8 bits: en torno a 1 GB de pesos; en 4 bits, alrededor de 0,5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) puede alojarlo con holgura; en datacenter, A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM para contexto corto.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card); llama.cpp y Ollama no estan confirmados para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (no-thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0,8B | 262.144 | 29,7 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | 2B | no disponible | 55,3 | Apache 2.0 (familia) | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | Apache 2.0 (familia) | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | Apache 2.0 (familia) | Hugging Face |

El modelo se situa por debajo de sus hermanos de mayor tamano en razonamiento, lo esperable por escala; su ventaja diferencial es el contexto de 262.144 tokens y el soporte multimodal a un coste minimo.

## Limitaciones y advertencias

- Rendimiento de razonamiento limitado: MMLU-Pro de 29,7, muy por debajo de modelos de 1,7B o 2B; no es adecuado para tareas que exijan razonamiento complejo.
- Riesgo de alucinacion elevado en modelos de esta escala, especialmente en dominios especializados.
- Los benchmarks publicados corresponden solo al modo no-thinking y a tareas de lenguaje; no hay datos de vision ni de codigo para esta variante.
- Idiomas: aunque se declaran 201, la calidad por idioma no esta cuantificada; el castellano no tiene evaluacion especifica en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (Qwen/Qwen3.5-0.8B-Base) y las condiciones de la familia Qwen3.5.
- El repositorio ITLL/Qwen3.5-0.8B tiene 0 descargas y 0 likes; su procedencia y posibles modificaciones respecto al modelo base no estan documentadas.
- No se detallan cuantizaciones oficiales ni recetas de despliegue para produccion.
- Contexto de 262.144 tokens: el coste de cache KV crece con la longitud; en GPU consumer puede requerir cuantizacion de cache o truncado.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/ITLL/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
