# Meridian21Lab/topic-index-140m-11.5bt

## Resumen

topic-index-140m-11.5bt es un modelo de lenguaje base en ingles de 141,5 millones de parametros, desarrollado por Meridian21Lab dentro del proyecto MrCogito. Ha sido entrenado desde cero sobre 11.500 millones de tokens de datos publicos con un presupuesto de computo de aproximadamente 290 dolares. Su particularidad es la capa de lectura de largo alcance: Latent Sparse Attention (LSA), un metodo propuesto por Kubicek et al. (Prefrontal AI y ETH Zurich) que agrupa los tokens ya leidos en pequenos conjuntos de contenido relacionado y, para predecir cada siguiente palabra, recupera los grupos mas relevantes y los relee palabra por palabra. El modelo es un port del metodo LSA a una arquitectura propia, no un modelo de los autores originales.

La relevancia del modelo reside en su eficiencia: con solo 11.500 millones de tokens de entrenamiento (unas 1.300 veces menos que Granite 4.0 350M) iguala a modelos mucho mayores en la tarea RULER de recuperacion de hechos en contexto largo, con una puntuacion de 0,54 a 8k tokens. Ademas, dentro de su longitud de entrenamiento de 64k tokens no pierde rendimiento frente a una variante de atencion completa, y a 128k tokens (el doble de su longitud de entrenamiento) supera a la variante de memoria conceptual en 13 de 15 documentos evaluados.

Se trata de un lanzamiento de investigacion: modelo base, una sola semilla de entrenamiento y sin ajuste por instrucciones. Forma parte de una familia de cuatro modelos entrenados sobre los mismos datos y en el mismo orden, cambiando unicamente la capa de lectura, lo que permite comparaciones controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de lectura Latent Sparse Attention (LSA); codigo personalizado (`perceiver_ar`) |
| Parametros totales | 141.506.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64k tokens en entrenamiento; evaluado hasta 128k |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con una capa de lectura basada en Latent Sparse Attention. En lugar de atender a todos los tokens anteriores (atencion completa), LSA agrupa los tokens ya procesados en conjuntos de contenido relacionado y, para cada prediccion, recupera los grupos que mejor coinciden y relee esos tokens de forma literal. Esto reduce el coste computacional del contexto largo manteniendo la fidelidad de la recuperacion. El identificador interno de arquitectura es `perceiver_ar`, con configuracion H896L3g1s9N128 segun el registro de entrenamiento en W&B.

El entrenamiento se realizo desde cero sobre 11.500 millones de tokens con un presupuesto aproximado de 290 dolares. El corpus combina datasets publicos: Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, subconjuntos filtrados de Common Pile (Stack v2 educativo, Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard), Dolma3 Longmino Pool y smol-smoltalk. No se menciona en la informacion disponible el uso de RLHF o DPO; se trata de un modelo base sin ajuste por instrucciones. La innovacion tecnica destacable es la propia capa LSA, que permite leer documentos largos con un coste menor que la atencion completa sin sacrificar calidad dentro de la ventana de entrenamiento.

## Capacidades

- Generacion de texto en ingles como modelo base (sin ajuste por instrucciones).
- Razonamiento sobre documentos largos: recuperacion de hechos ocultos en textos de hasta 64k tokens y evaluacion hasta 128k.
- Comprension lectora de documentos largos con perplejidad por byte competitiva (0,797 bits por byte en las ultimas paginas de documentos de 64k tokens).
- Conteo de palabras a lo largo de un texto y respuesta a multiples hechos simultaneos, donde supera a las variantes de memoria conceptual.
- Modelado de lenguaje y evaluacion gramatical (BLiMP, 67 conjuntos, 0-shot: 80,11 % de precision).
- Respuesta a preguntas de conocimiento cientifico basico (ARC-Easy, 0-shot: 48,4 % de precision).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Capacidades multilingues: solo ingles.
- Capacidades especiales: etiquetas think no mencionadas; sin vision ni audio.

## Casos de uso

- Recuperacion de hechos en documentos largos: el modelo puede localizar informacion concreta enterrada en textos de decenas de miles de tokens, gracias a su capa LSA que relee los grupos de tokens relevantes; adecuado para tareas de question answering sobre contratos, informes o articulos extensos.
- Analisis de documentacion tecnica extensa: con 64k tokens de contexto y un coste bajo frente a atencion completa, permite procesar manuales o especificaciones completas en una sola pasada sin fragmentar el texto.
- Investigacion sobre eficiencia en contexto largo: sirve como referencia reproducible para estudiar el equilibrio entre coste computacional y fidelidad de recuperacion en arquitecturas con atencion dispersa.
- Base para fine-tuning en tareas de dominio: al ser un modelo base con licencia Apache 2.0 y solo 141,5M de parametros, es viable ajustarlo en hardware modesto para clasificacion, resumen o extraccion de informacion en ingles.
- Conteo y agregacion sobre textos largos: destaca en tareas de conteo de palabras a lo travies del documento, util para analisis de frecuencia o verificacion de contenido en corpus extensos.
- Despliegue en entornos con recursos limitados: su tamano reducido (repo de 0,6 GB) permite ejecutarlo en GPU de consumo y en CPU, adecuado para prototipos o servicios de bajo volumen.
- Evaluacion comparativa de metodos de atencion: al compartir datos y presupuesto con otras tres variantes del proyecto, permite aislar el efecto de la capa de lectura en experimentos controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Gramatica (67 conjuntos, 0-shot) | BLiMP | Precision (%) | 80,11 |
| Cuestionario de ciencia (0-shot) | ARC-Easy | Precision (%) | 48,40 |
| Modelado de lenguaje | WikiText-2 | Perplejidad por byte (menor es mejor) | 1,95 |

Comparativas adicionales reportadas en la model card (evaluadas por el autor con el mismo harness):

| Modelo | Tokens de entrenamiento | RULER 4k | RULER 8k |
|---|---|---|---|
| topic-index-140m-11.5bt | 11,5B | 0,62 | 0,54 |
| Granite 4.0 350M | ~15T | 0,54 | 0,54 |
| LFM2.5-350M-Base | 28T | No disponible | 0,42 |
| Gemma 3 270M | 6T | No disponible | 0,33 |
| SmolLM2-135M | ~2T | No disponible | 0,30 |

En la tarea RULER a distintas longitudes, topic-index-140m-11.5bt obtiene 0,54 / 0,54 / 0,44 / 0,39 a 4k / 8k / 16k / 32k tokens, frente a 0,49 / 0,44 / 0,37 / 0,32 de concept-memory-140m-11.5bt y 0,43 / 0,41 / 0,36 / 0,29 de catalogue-150m-11.5bt. En perplejidad por byte sobre las ultimas paginas de 55 documentos de 64k tokens: 0,797 (frente a 0,795 de concept-memory, 0,805 de Gemma 3 270M, 0,832 de SmolLM2-135M y 0,942 de Pythia-160M). La media de las siete tareas estandar es 46,5 %, frente al 46,2 % de full-attention-140m-11.5bt.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 141,5M de parametros, en FP16 ocupa aproximadamente 0,3 GB de pesos, y en cuantizaciones de 8 o 4 bits seria inferior a 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; A100, H100, RTX 4090 o similares son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia basica.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code`); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RULER 8k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| topic-index-140m-11.5bt | 141,5M | 64k (entrenamiento) | 0,54 | Apache 2.0 | Hugging Face |
| concept-memory-140m-11.5bt | 140M (aprox.) | 64k (entrenamiento) | 0,44 | No disponible | Hugging Face |
| full-attention-140m-11.5bt | 140M (aprox.) | 64k (entrenamiento) | No disponible | No disponible | Hugging Face |
| SmolLM2-135M | 135M | No disponible | 0,30 | No disponible | Hugging Face |
| Gemma 3 270M | 270M | No disponible | 0,33 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma fiable a instrucciones directas sin fine-tuning previo.
- Solo ingles: no soporta otros idiomas de forma declarada.
- Una sola semilla de entrenamiento: los resultados pueden variar con otras semillas; es un lanzamiento de investigacion, no un modelo listo para produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al entrenarse sobre datos web publicos puede heredar sesgos presentes en ellos.
- Limitacion de contexto: aunque se evalua hasta 128k tokens, el entrenamiento fue de 64k; el rendimiento mas alla de esa longitud puede degradarse (aunque supera a la variante de memoria conceptual en 13 de 15 documentos a 128k).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `custom_code` y no se garantiza su mantenimiento.
- Dependencia de codigo personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor.
- Sin soporte confirmado de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt
- Pagina del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Codigo: https://github.com/ksopyla/MrCogito/tree/1fddc505
- Detalles de evaluacion: EVALUATION.md (en el repositorio del modelo)
- Entrenamiento en W&B: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261118_083324_lsa_m120t_long
- Paper de LSA (Kubicek et al.): https://arxiv.org/abs/2610.42147
- Codigo de LSA: https://github.com/Prefrontal-AI/latent-sparse-attention
- Modelo hermano concept-memory-140m-11.5bt: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Modelo hermano catalogue-150m-11.5bt: https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt
- Modelo hermano full-attention-140m-11.5bt: https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt
