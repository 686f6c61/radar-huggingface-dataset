# avgrocketman/Mellum2.1-12B-A2.5B-Thinking-FP8

## Resumen

Mellum2.1-12B-A2.5B-Thinking-FP8 es una cuantizacion en FP8 dinamico del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, publicada por Liodon AI (replicada en el Hub bajo el usuario avgrocketman). El modelo original es un transformer de tipo Mixture-of-Experts con 12.150 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun indica su nombre, y dispone de un modo de razonamiento explicito ("Thinking", mediante etiquetas think).

La cuantizacion se ha realizado con llm-compressor mediante el esquema `FP8_DYNAMIC`: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia, sin necesidad de conjunto de calibracion. El resultado reduce el tamano de los pesos de 24,3 GB a 12,6 GB, practicamente la mitad, lo que permite desplegar el modelo en GPUs con menos VRAM manteniendo una buena fidelidad numerica respecto al original.

Es relevante para desarrolladores que quieran servir un modelo MoE de 12B con modo de razonamiento en infraestructura Ada/Hopper/Blackwell (compute capability >= 8.9) usando vLLM, TGI o SGLang, aprovechando el soporte nativo de FP8 para reducir memoria y aumentar el throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 12.149.923.072 (~12,15B) |
| Parametros activos | ~2,5B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (E4M3, pesos por canal, activaciones por token); `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo subyacente es JetBrains/Mellum2.1-12B-A2.5B-Thinking, un transformer con arquitectura Mixture-of-Experts de 12,15B parametros totales y unos 2,5B activos por token. El sufijo "Thinking" indica la presencia de un modo de razonamiento con etiquetas think. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version FP8 aqui descrita no modifica la arquitectura: aplica una cuantizacion post-entrenamiento con llm-compressor bajo el esquema `FP8_DYNAMIC`. Los pesos se castean a FP8 (E4M3) por canal y las activaciones se cuantizan dinamicamente por token durante la inferencia, sin conjunto de calibracion, por lo que los pesos cuantizados son un casteo directo de los originales sin sesgo de calibracion. La capa `lm_head` se deja sin cuantizar para preservar la calidad de la salida.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento explicito ("Thinking") mediante etiquetas think.
- Razonamiento multi-paso y cadenas de pensamiento.
- Capacidad de codigo y matematicas: no confirmada en la informacion disponible, aunque el modelo base es de JetBrains.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo se puede desplegar con vLLM o TGI en una GPU Ada/Hopper y atender conversaciones multi-turno aprovechando el modo de razonamiento para respuestas complejas.
- Asistente de razonamiento en entornos con VRAM limitada: al ocupar 12,6 GB en FP8 frente a 24,3 GB del original, cabe en GPUs de 16-24 GB como RTX 4090 o L4/L40S, permitiendo razonamiento de un MoE de 12B en hardware de gama media.
- Generacion de codigo asistida: el modelo base de JetBrains sugiere uso en tareas de programacion; el modo Thinking permite descomponer problemas de codigo antes de responder, aunque las capacidades de codigo no estan confirmadas en la informacion disponible.
- Pipelines de inferencia de alto throughput: el soporte FP8 nativo en vLLM/SGLang reduce el coste por token y aumenta el throughput frente a la version BF16 en GPUs Hopper (H100/H200).
- Prototipado e investigacion de modelos MoE: permite estudiar el comportamiento de un MoE de 12B con razonamiento en un solo nodo sin necesidad de infraestructura de gran escala.
- Despliegue en entornos cloud con GPUs L4/L40S: la cuantizacion FP8 encaja con las instancias cloud basadas en Ada, reduciendo el coste de memoria por instancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~12,6 GB solo para pesos en FP8; con KV cache y overhead de servidor, contar con 16-24 GB para contexto moderado.
- GPU recomendadas con ejecucion FP8 nativa (compute capability >= 8.9): RTX 4090, L4, L40S, H100, H200, B100/B200/GB10.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y GPUs Ada de 16 GB o mas; en GPUs anteriores a Ada (Ampere, Turing) vLLM/TGI descomprimen a BF16 y se pierde la ventaja de memoria y velocidad.
- Opciones de despliegue: vLLM (`vllm serve`), Text Generation Inference (TGI), SGLang, y transformers en general.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-FP8 | 12,15B (MoE, ~2,5B activos) | no disponible | FP8 dinamico (12,6 GB) | other | Hugging Face |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12,15B (MoE, ~2,5B activos) | no disponible | BF16 (24,3 GB) | other | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La cuantizacion FP8 puede introducir degradacion numerica respecto al modelo BF16 original, especialmente en tareas sensibles a precision.
- En GPUs con compute capability inferior a 8.9 (Ampere, Turing) no hay ejecucion FP8 nativa: vLLM/TGI descomprimen a BF16, perdiendo la ventaja de memoria y velocidad y anadiendo overhead.
- La licencia es "other": no se especifican los terminos exactos, por lo que es necesario revisar la licencia del modelo base (JetBrains/Mellum2.1-12B-A2.5B-Thinking) antes de cualquier uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- El modelo tiene 0 descargas y 0 likes en el Hub con el usuario avgrocketman, y la model card indica que la cuantizacion la publica Liodon AI: verificar la procedencia y la integridad de los pesos antes de usarlo en produccion.
- El modo Thinking puede aumentar la latencia y el consumo de tokens al generar cadenas de razonamiento antes de la respuesta final.
- No se dispone de datos sobre longitud de contexto, tool calling ni capacidades multilingues, lo que limita la evaluacion para casos de uso avanzados.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/avgrocketman/Mellum2.1-12B-A2.5B-Thinking-FP8
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Perfil de Liodon AI: https://huggingface.co/liodon-ai
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
