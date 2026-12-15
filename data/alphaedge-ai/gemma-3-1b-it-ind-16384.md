# alphaedge-ai/gemma-3-1b-it-ind-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-ind-16384` es una version podada (trimmed) del modelo `google/gemma-3-1b-it` de Google, optimizada especificamente para el idioma indonesio mediante la reduccion del vocabulario. Desarrollada por el usuario alphaedge-ai, aplica la tecnica de trimming documentada por Hugging Face para eliminar del tokenizador los tokens poco frecuentes en indonesio, reduciendo el vocabulario de 262.144 a 16.384 tokens (una reduccion del 93,75%) y el numero de parametros de 999.885.952 a 716.770.432 (un 28,31% menos).

El objetivo es obtener un modelo mas ligero en memoria y con menor huella de almacenamiento para despliegues en indonesio, manteniendo un comportamiento similar al modelo original dentro de ese idioma. Es relevante porque demuestra una via practica de especializacion linguistica de un modelo pequeno de la familia Gemma 3, reduciendo el coste de inferencia y despliegue sin reentrenar la arquitectura.

La arquitectura subyacente es la de Gemma 3 1B instruct, un transformer de tipo decoder-only, y el modelo se distribuye en formato safetensors bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 716.770.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior via transformers) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | Safetensors |

Datos adicionales: tamano del repositorio 1,4 GB; modelo base `google/gemma-3-1b-it`; relacion con el modelo base: quantized/trimmed.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 (informe tecnico arXiv:2503.19786). La modificacion principal no consiste en reentrenar la red, sino en aplicar trimming al vocabulario: se analizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en indonesio, y se recorto el vocabulario del tokenizador de 262.144 a 16.384 tokens. Como consecuencia, las matrices de embedding y de proyeccion de salida se reducen, lo que explica la caida del 28,31% en parametros totales.

No se dispone de informacion sobre datos de entrenamiento adicionales, fases de RLHF/DPO ni innovaciones tecnicas mas alla del propio proceso de trimming. El autor advierte que el modelo puede rendir peor en otros idiomas, ya que los tokens no frecuentes en indonesio fueron eliminados del vocabulario.

## Capacidades

- Generacion de texto conversacional en indonesio, con plantilla de chat (`apply_chat_template`).
- Instrucciones y dialogos de un solo turno o multi-turno (modelo instruct).
- Razonamiento basico y generacion de texto general dentro del idioma indonesio.
- Capacidad multilingue muy limitada: el vocabulario recortado esta orientado a indonesio.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido para esta variante trimmed.

## Casos de uso

- Chatbots de atencion al cliente en indonesio: el modelo puede gestionar conversaciones con la plantilla de chat de Gemma 3 y un footprint reducido, adecuado para despliegues con recursos limitados.
- Generacion de contenido en indonesio (resumenes, redaccion, respuestas): util para aplicaciones donde el idioma principal es el indonesio y se prioriza eficiencia de memoria.
- Prototipado rapido en entornos con poca VRAM: al tener un 28,31% menos de parametros, es mas facil de cargar en GPUs de gama media o consumer.
- Clasificacion y etiquetado de texto en indonesio mediante prompts: el modelo puede usarse como base para tareas de extraccion o categorizacion con instrucciones.
- Sistemas de asistencia en local o edge: su tamano reducido permite ejecucion en dispositivos con recursos acotados, siempre que el idioma de trabajo sea indonesio.
- Evaluacion comparativa de tecnicas de trimming: sirve como caso de estudio para investigadores que quieran medir el impacto del recorte de vocabulario en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que el modelo "deberia rendir de forma similar al original" en indonesio, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~717 millones de parametros, en precision completa (fp32) rondaria los 2,9 GB solo de pesos; en bf16/fp16 aproximadamente 1,4 GB; en cuantizacion de 8 bits ~0,7 GB y en 4 bits ~0,4 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, asi como en A100/H100 para despliegues de mayor escala.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs con 4 GB o mas de VRAM en cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-ind-16384` | 716.770.432 | 16.384 | No disponible | Gemma | Trimmed para indonesio |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | No disponible | Gemma | Modelo base original |
| Otras variantes trimmed de Gemma 3 1B | No disponible | No disponible | No disponible | Gemma | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta especializado en indonesio; el rendimiento en otros idiomas puede degradarse notablemente por el recorte de vocabulario.
- Riesgo de alucinacion inherente a los modelos de generacion de texto de este tamano; no se han publicado evaluaciones especificas.
- La licencia Gemma impone condiciones de uso (Gemma Terms of Use); es necesario revisarlas antes de uso comercial.
- El modelo no esta afiliado ni respaldado por Google, segun indica el autor.
- No se dispone de informacion sobre longitud de contexto efectiva tras el trimming ni sobre cuantizaciones oficiales.
- Al ser un modelo derivado y podado, puede presentar comportamientos distintos al original en tareas fuera del indonesio.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ind-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
