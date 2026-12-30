# adpretko/celerity-271m-8k-103b-ad0p2-ild

## Resumen

Celerity 271M 8K es un modelo de lenguaje de pequeno tamano (271 millones de parametros) desarrollado por el usuario adpretko en Hugging Face. Segun su model card, se trata de un experimento de entrenamiento identificado como `cp_271_msl8k_103b/ad_0.2_ild_cbcore2.6.0`, entrenado sobre un conjunto de datos de 103.000 millones de tokens con una longitud maxima de secuencia de 8.000 tokens (de ahi la denominacion "8K").

El modelo emplea una arquitectura propia etiquetada como "celerity" y requiere codigo personalizado (`custom_code` y `trust_remote_code=True`) para su carga, lo que indica que no se apoya exclusivamente en implementaciones estandar de transformers. El checkpoint final es `checkpoint_13773.mdl`, convertido a bfloat16 para inferencia. El identificador del experimento menciona valores de dropout/adherencia (`ad_0.2_ild`), donde segun la propia model card los valores ILD indican probabilidades maximas de dropout.

Es relevante como ejemplo de modelo pequeno entrenado con un presupuesto de datos relativamente alto (103B tokens) y ventana de contexto de 8K, orientado a experimentacion e investigacion, si bien la informacion publicada es muy limitada y no se acompanan metricas de calidad ni detalles completos de arquitectura. El repositorio ocupa 0,5 GB y no registra descargas ni likes en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Celerity (arquitectura propia, carga con `trust_remote_code=True`); detalles internos no disponibles |
| Parametros totales | 271M (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8000 tokens (segun identificador "msl8k") |
| Tipos de cuantizacion | no disponible (checkpoint convertido a bfloat16 para inferencia) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Checkpoint propio `.mdl` (`checkpoint_13773.mdl`), convertido a bfloat16; pesos en formato PyTorch con codigo personalizado |

## Arquitectura y entrenamiento

La arquitectura se denomina "celerity" y se distribuye con codigo personalizado (`custom_code`), lo que implica que la implementacion no es la de un transformer estandar de las librerias habituales. No se detalla en la model card el tipo exacto de bloque (transformer, hibrido, SSM, etc.), ni el numero de capas, cabezas de atencion o dimension oculta. El entrenamiento corresponde al experimento `cp_271_msl8k_103b/ad_0.2_ild_cbcore2.6.0`, con una longitud maxima de secuencia de 8K y un dataset de 103.000 millones de tokens.

El identificador sugiere una variante de entrenamiento con dropout maximo del 0,2 (`ad_0.2`) y valores ILD, que segun el autor denotan probabilidades maximas de dropout. No se informa de tecnicas de alineacion como RLHF o DPO, ni de la composicion del dataset. Se publica un archivo `training_provenance.json` en el repositorio con detalles adicionales, aunque su contenido no esta disponible en la informacion proporcionada. El checkpoint final es `checkpoint_13773.mdl`, convertido a bfloat16 con la revision de conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por la ventana de contexto de 8000 tokens.
- No se documentan capacidades especificas de razonamiento, matematicas o codigo en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Soporte multilingue: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

Dado que no hay evaluaciones publicadas de calidad, los casos de uso deben considerarse orientativos y de caracter experimental:

- Experimentacion en investigacion sobre arquitecturas propias: util para reproducir el experimento `cp_271_msl8k_103b/ad_0.2_ild` y analizar el efecto del dropout maximo de 0,2 y los parametros ILD en el entrenamiento.
- Prototipado de pipelines de inferencia con `custom_code`: sirve para validar flujos de carga con `trust_remote_code=True` y `model.eval()` en entornos controlados antes de escalar a modelos mayores.
- Procesamiento de textos de hasta 8000 tokens en tareas simples de continuacion o resumen, aprovechando la ventana de contexto extendida para un modelo de 271M.
- Pruebas de cuantizacion y despliegue en CPU/GPU de gama baja: con 271M de parametros, es un banco de pruebas manejable para medir latencia y memoria en formatos como bfloat16 antes de portar a llama.cpp u otros runtimes.
- Generacion de datos sinteticos a pequena escala en entornos academicos, siempre que se valide la calidad de salida mediante revision humana.
- Estudio de sesgos y comportamientos emergentes en modelos pequenos entrenados con 103B tokens, comparando frente a modelos de tamano similar con presupuestos de datos distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,54 GB solo para pesos (271M x 2 bytes), mas overhead de activaciones y cache KV para 8000 tokens; estimacion orientativa de 1-2 GB en funcion del batch.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060) deberia poder cargar el modelo; GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU con 4 GB o mas, y posiblemente en CPU para inferencia de baja latencia.
- Opciones de despliegue: al requerir `custom_code` y `trust_remote_code=True`, el despliegue con vLLM, TGI, llama.cpp u Ollama no esta garantizado ni documentado; la via soportada es PyTorch con el codigo personalizado del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales con modelos de tamano comparable (Pythia 160M, GPT-2 small de 124M, SmolLM-135M). Los datos de estos modelos se incluyen como referencia general y no provienen de la informacion proporcionada para Celerity.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8000 tokens | no disponible | Hugging Face (custom_code) | no disponible |
| Pythia 160M | 160M | 2048 tokens | Apache 2.0 | Hugging Face | benchmarks publicos del autor |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face | benchmarks publicos del autor |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Hugging Face | benchmarks publicos del autor |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia de calidad en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica riesgo de seguridad y de compatibilidad con versiones futuras de PyTorch/transformers.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 271M sin alineacion documentada (no se reporta RLHF/DPO).
- Sesgos desconocidos: no se informa de la composicion del dataset de 103B tokens.
- Contexto de 8000 tokens: aunque amplio para su tamano, la degradacion en el extremo de la ventana no esta evaluada.
- Repositorio sin descargas ni likes y con fecha de creacion muy reciente (2026-12-30): no hay validacion de la comunidad.
- El identificador del experimento sugiere ajustes de dropout e ILD poco estandar; su efecto en la calidad no esta documentado fuera de `training_provenance.json`.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ad0p2-ild
- Archivo de procedencia de entrenamiento citado en la model card: `training_provenance.json` (en el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
