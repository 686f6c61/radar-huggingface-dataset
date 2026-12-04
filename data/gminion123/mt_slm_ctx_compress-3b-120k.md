# gminion123/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tune) especializado del modelo ibm-granite/granite-4.0-h-micro de IBM, publicado por el usuario gminion123 en Hugging Face. Su proposito concreto es la compresion de contexto: toma sesiones de un agente de programacion de hasta 120.000 tokens y las condensa en un resumen estructurado en nueve secciones (nine-heading summary). No es un modelo de proposito general, sino una herramienta de un solo uso dentro del ecosistema Microtensor.

El modelo parte de la arquitectura GraniteMoHybrid de IBM, una variante hibrida de tipo transformer con componentes MoE (mixture of experts) que en su version "micro" maneja 3.191.396.096 parametros totales. El ajuste se realizo mediante LoRA fusionado en los pesos base, en precision bf16, y se distribuye en formato safetensors con un tamano de repositorio de 6,4 GB. La licencia es "microtensor-submission", vinculada a los terminos de Microtensor.cloud, distinta de la Apache 2.0 del modelo base.

Su relevancia es acotada pero clara: resuelve el problema de gestionar contexto largo en agentes de codigo, donde las sesiones acumulan decenas de miles de tokens y exceden la ventana de muchos modelos. Al comprimirlas en un resumen de estructura fija, permite a un agente posterior operar sobre informacion condensada. Con solo 8 descargas y 0 likes en el momento de la consulta, se trata de un artefacto experimental de un arena de evaluacion, no de un modelo con adopcion amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoHybrid (transformer hibrido con MoE) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens de entrada (objetivo de compresion); ventana nativa del modelo no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (terminos en microtensor.cloud/terms); modelo base Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoHybrid del base ibm-granite/granite-4.0-h-micro, un diseno hibrido que combina capas de atencion con componentes de mezcla de expertos, orientado a eficiencia en inferencia. El ajuste fino se realizo con LoRA y posteriormente se fusiono en los pesos base, de modo que el repositorio carga directamente con AutoModelForCausalLM sin necesidad de adaptadores separados. Los pesos se publican en bf16.

La tarea de entrenamiento es especifica: comprimir sesiones de agente de codigo de hasta 120.000 tokens en un resumen con nueve encabezados fijos. El autor remite a training/recipe.json dentro del repositorio para los detalles de la receta, aunque esa informacion no forma parte de la model card publica. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El modelo base procede del commit d5f01a3ea75f088947be3aae039f4ad52837dfde de granite-4.0-h-micro.

## Capacidades

- Compresion de contexto: convierte sesiones de agente de programacion de hasta 120.000 tokens en un resumen estructurado de nueve encabezados.
- Generacion de texto: capacidad heredada del modelo base Granite 4.0, aunque el ajuste la orienta a la tarea de resumen.
- Procesamiento de contexto largo: disenado para manejar entradas de hasta 120.000 tokens, muy por encima de la ventana tipica de modelos de 3B.
- Dominio de codigo: el material de entrada son sesiones de agentes de programacion, por lo que el modelo esta expuesto a trazas, comandos y fragmentos de codigo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible como capacidad propia; el modelo es una pieza dentro de un pipeline de agentes, no un agente autonomo.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Compresion de sesiones de agente de codigo: el uso principal. Un agente que ha acumulado hasta 120.000 tokens de historial (comandos, salidas de terminal, diffs) invoca el modelo para obtener un resumen de nueve secciones que se pasa al siguiente paso del pipeline, reduciendo el coste de contexto.
- Traspaso de estado entre sesiones: al cerrar una sesion larga de desarrollo asistido, el modelo genera un resumen estructurado que sirve como memoria persistente para retomar el trabajo en una sesion nueva.
- Reduccion de coste en pipelines multi-agente: intercalar este modelo entre agentes evita reenviar historiales completos a modelos mayores y mas caros, ya que el resumen condensado sustituye a la traza original.
- Auditoria y trazabilidad de sesiones: el resumen de encabezados fijos facilita revisar que hizo un agente en una sesion larga sin leer decenas de miles de tokens.
- Preprocesamiento para busqueda o indexacion: los resumenes generados pueden indexarse para recuperar sesiones pasadas por tema, decision o archivo tocado.
- Evaluacion en el arena ctx_compress-3b-120k: el modelo esta pensado para puntuar en ese arena de Microtensor, por lo que sirve como referencia o baseline en experimentos de compresion de contexto.
- Entrenamiento de estudiantes o destilacion: al ser un fine-tune pequeno (3B) sobre una tarea acotada, puede usarse como generador de datos de resumen para destilar la tarea en modelos aun menores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 120.000 tokens la cache KV puede crecer de forma significativa segun la configuracion de atencion del modelo base.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors bf16.
- GPU recomendadas: para bf16 completa, una GPU con 16 GB o mas (RTX 4090, A100 40 GB, H100). Para contextos muy largos, se recomienda A100/H100 por memoria y ancho de banda.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16; en GPUs de 8-12 GB requeriria cuantizacion a 8 o 4 bits, no publicada.
- Despliegue: al cargar con AutoModelForCausalLM, es compatible con vLLM, TGI y transformers; llama.cpp/Ollama requeririan conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | 120k (entrada de compresion) | Compresion de contexto de agentes | microtensor-submission | Hugging Face, 8 descargas |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Proposito general | Apache 2.0 | Hugging Face, amplia adopcion |
| Modelos de resumen genericos (p. ej. variantes de 3B) | ~3B | variable | Resumen general | variable | variable |

La comparativa directa con alternativas especificas de compresion de contexto no esta disponible en la informacion proporcionada. El referente mas cercano es el propio modelo base, del que este fine-tune hereda arquitectura y tamano pero sustituye la licencia y especializa la tarea.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia "microtensor-submission" remite a los terminos de microtensor.cloud/terms, distintos de la Apache 2.0 del base; es imprescindible revisarlos antes de cualquier uso comercial.
- Modelo de tarea unica: esta ajustado para comprimir sesiones de agente en un resumen de nueve encabezados; su rendimiento fuera de esa tarea no esta documentado y probablemente sea inferior al del base.
- Riesgo de alucinacion: al ser un modelo de resumen sobre trazas largas, puede inventar detalles, omitir decisiones criticas o mezclar pasos de la sesion; en produccion conviene validar los resumenes.
- Idiomas: no se especifican los idiomas soportados; se desconoce el comportamiento en castellano.
- Sesgos: no hay informacion sobre sesgos conocidos ni sobre el dataset de ajuste.
- Adopcion minima: 8 descargas y 0 likes indican que no ha sido validado por la comunidad; no hay evidencia externa de calidad.
- Contexto largo: aunque el objetivo son 120.000 tokens, no se documenta la ventana nativa del modelo base ni como se gestiona la atencion a esa longitud; el rendimiento real en el limite puede degradarse.
- Sin benchmarks: no hay metricas publicadas que permitan comparar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gminion123/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia Microtensor: https://www.microtensor.cloud/terms
- Plataforma Microtensor: https://www.microtensor.cloud
