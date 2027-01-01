# 335ibro/oathburn-remote-code-ghost-gpu

## Resumen

`335ibro/oathburn-remote-code-ghost-gpu` es un fine-tuning publicado por el usuario 335ibro sobre el modelo base `HuggingFaceTB/SmolLM2-135M` de Hugging Face. Se trata de un modelo de generacion de texto de 134.515.008 parametros, con licencia Apache 2.0, que hereda la arquitectura y las capacidades del checkpoint original de la familia SmolLM2. El repositorio ocupa 0,3 GB e incluye pesos en safetensors, ademas de soporte declarado para ONNX y transformers.js.

SmolLM2-135M es la variante mas pequena de la familia SmolLM2, disenada para ejecutarse en dispositivo (movil, navegador, CPU) y para tareas de generacion de texto conversacional. Segun la model card heredada, el modelo base se entreno con 2 billones de tokens sobre una mezcla de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios, y la version instruct se ajusto con SFT y DPO usando UltraFeedback.

La relevancia practica de este repositorio concreto es limitada: tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia (2027-01-01) y no aporta informacion adicional sobre el proceso de fine-tuning, los datos empleados ni los cambios respecto al modelo base. Conviene tratarlo como una variante experimental de SmolLM2-135M antes que como un modelo independiente con garantias propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (heredada de SmolLM2-135M, tag `llama`) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se menciona soporte ONNX en los tags) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tambien ONNX segun los tags |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de 135 millones de parametros de la familia SmolLM2. Segun la model card, el preentrenamiento se realizo sobre 2 billones de tokens con una combinacion de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios, en precision bfloat16 y con 64 GPU H100. La variante instruct se obtuvo mediante SFT sobre datasets publicos y propios (incluido `smol-smoltalk`) y posteriormente con DPO usando UltraFeedback.

No hay informacion sobre el entrenamiento especifico de esta variante `335ibro/oathburn-remote-code-ghost-gpu`: no se describe el dataset de fine-tuning, el numero de pasos, la hiperparametros ni que se pretendia modificar respecto al checkpoint base. El identificador del repositorio incluye `remote-code`, lo que sugiere carga de codigo personalizado, pero no se detalla su contenido. Tampoco se documentan innovaciones tecnicas propias.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno mediante plantilla de chat (tag `conversational`).
- Instrucciones basicas de nivel SmolLM2-135M-Instruct: reescritura de texto y resumen segun la model card del modelo base.
- Function calling: la model card indica que esta capacidad se soporta en la variante de 1.7B, no en la de 135M, por lo que no debe asumirse en este checkpoin.
- Razonamiento y matematicas muy limitados: GSM8K de SmolLM2-135M-Instruct es 1,4 en 5-shot.
- Soporte de ejecucion en transformers.py, TRL CLI y transformers.js (segun la model card base).
- No se declaran capacidades de vision, audio, agentes autonomos ni modo de razonamiento con etiquetas think.

## Casos de uso

- Prototipado de pipelines de generacion de texto en local: por su tamano de 135M parametros y licencia Apache 2.0, permite validar prompts y plantillas de chat en CPU antes de escalar a modelos mayores.
- Ejecucion en navegador con transformers.js: el tag `transformers.js` y el soporte ONNX lo hacen adecuado para demos web de generacion de texto con requisitos minimos de infraestructura.
- Pruebas de cuantizacion y despliegue en entornos ligeros (Ollama, llama.cpp, TGI) para evaluar el rendimiento de inferencia en hardware consumer.
- Generacion de texto de baja complejidad en aplicaciones embebidas o moviles donde no es viable un modelo de mayor tamano, aceptando la calidad reducida del modelo.
- Experimentacion en investigacion sobre fine-tuning: al derivar de SmolLM2-135M y publicarse con licencia permisiva, sirve como punto de partida para estudios comparativos de ajuste.
- Rewriting y resumencion de texto corto en ingles, tareas para las que la model card del modelo base declara soporte en la variante instruct, siempre con revision humana.

## Benchmarks y rendimiento

Los unicos resultados disponibles corresponden al modelo base SmolLM2-135M y su variante instruct, no a esta variante concreta. Se presentan como referencia.

| Metrica | SmolLM2-135M-8k | SmolLM-135M | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|---|---|
| HellaSwag | 42,1 | 41,2 | 40,9 | 38,9 |
| ARC (media) | 43,9 | 42,4 | 37,3 | 33,9 |
| PIQA | 68,4 | 68,4 | 66,3 | 64,0 |
| MMLU (cloze) | 31,5 | 30,2 | 29,3 | 28,3 |
| CommonsenseQA | 33,9 | 32,7 | no disponible | no disponible |
| TriviaQA | 4,1 | 4,3 | no disponible | no disponible |
| Winogrande | 51,3 | 51,3 | no disponible | no disponible |
| OpenBookQA | 34,6 | 34,0 | no disponible | no disponible |
| GSM8K (5-shot) | 1,4 | 1,0 | 1,4 | 1,4 |
| IFEval (media) | no disponible | no disponible | 29,9 | 17,2 |
| MT-Bench | no disponible | no disponible | 19,8 | 16,8 |
| BBH (3-shot) | no disponible | no disponible | 28,2 | 25,2 |

No se han publicado resultados de benchmarks especificos de `335ibro/oathburn-remote-code-ghost-gpu` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,3 GB en bfloat16 para 134,5M de parametros, sin contar overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits bajaría a menos de 0,2 GB (estimacion propia a partir del tamano de parametros, no proporcionada en la informacion).
- GPU recomendadas: cualquier GPU consumer moderna, incluso tarjetas de 4-8 GB como RTX 3050, RTX 4060 o RTX 4090; tambien es viable en CPU.
- Cabe en GPU consumer: si, Holgadamente, en practicamente cualquier GPU actual y tambien en telefonos moviles con el formato adecuado.
- Opciones de despliegue: transformers, transformers.js (navegador/Node), ONNX Runtime, llama.cpp, Ollama y TGI; el tag `text-generation-inference` indica compatibilidad con TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia (MMLU cloze) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `335ibro/oathburn-remote-code-ghost-gpu` | 134,5M | no disponible | no disponible (base ~29,3 en instruct) | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M-Instruct | 135M | 8k segun nomenclatura de la model card | 29,3 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | no disponible | Apache 2.0 (variantes) | Hugging Face |
| Gemma 2 2B | 2B | no disponible en esta ficha | no disponible | Terms of Use propios | Hugging Face |

La comparativa con Qwen2.5-0.5B-Instruct y Gemma 2 2B se ofrece solo como referencia de categoria; sus datos concretos no provienen de la informacion proporcionada y deben verificarse en sus respectivas fichas. Frente a SmolLM2-135M-Instruct, la unica diferencia documentada de este repositorio es el identificador y los tags; no hay evidencia de mejoras de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion alto: la model card del modelo base advierte de que el contenido generado puede no ser factualmente correcto ni logicamente consistente, y recomienda usarlo como herramienta asistiva, no como fuente definitiva.
- Idiomas: solo ingles. No hay soporte declarado de castellano ni de otros idiomas.
- Capacidades muy limitadas: con 135M de parametros y un GSM8K de 1,4, no es adecuado para razonamiento aritmetico ni tareas complejas.
- Sesgos: la model card del base menciona sesgos presentes en los datos de entrenamiento, sin documentacion especifica para esta variante.
- Licencia: Apache 2.0, permisiva para uso comercial; sin embargo, el tag `custom_code` implica carga de codigo remoto que debe auditarse antes de ejecutar en produccion.
- Procedencia incierta: 0 descargas, 0 likes, creacion el 2027-01-01 y ausencia total de documentacion sobre el fine-tuning. No hay garantias de calidad ni de que el comportamiento sea mejor (o incluso equivalente) al del checkpoint original.
- No se documenta la longitud de contexto efectiva de este checkpoint concreto.
- Para produccion conviene preferir el checkpoint oficial `HuggingFaceTB/SmolLM2-135M-Instruct` salvo que exista una razon documentada para usar esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/335ibro/oathburn-remote-code-ghost-gpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset function calling (Argilla): https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de fine-tuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Evaluacion: https://github.com/huggingface/lighteval
