# fitleech/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino supervisado (LoRA fusionado) del modelo IBM Granite 4.0 H Micro, publicado por el usuario fitleech en Hugging Face. El modelo se presenta como una entrega especializada para la "arena" ctx_compress-3b-120k de la plataforma Microtensor, un entorno de evaluacion de modelos orientado a tareas de compresion de contexto y recuperacion de informacion en peticiones largas. No es un modelo de proposito general: es una variante afinada para un banco de pruebas concreto.

Con 3.191.396.096 parametros en 40 capas y pesos en bf16, el modelo se apoya en la arquitectura hibrida de Granite 4.0 H Micro (combinacion de capas transformer y mecanismos de estado recurrente), lo que le permite manejar ventanas de contexto extensas con un coste computacional contenido. El autor declara una medicion propia de "recall limpio" de 0,939351 sobre 100 peticiones largas del split de desarrollo del conjunto de estudio, con 0,002435 de nombres inventados y ningun bucle ni respuesta sin los nueve encabezados exigidos.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con 42 descargas y sin likes, cuya licencia "microtensor-submission" remite a los terminos de la plataforma Microtensor y no es una licencia open source estandar. Resulta util como referencia de como se ajustan modelos pequenos para tareas de contexto largo, pero no como sustituto de un modelo generalista en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida, segun tag del repositorio); 40 capas |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del arena sugiere 120k, sin confirmacion en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (license: other), con enlace a los terminos de Microtensor |
| Formato de pesos | safetensors (carga con AutoModelForCausalLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ibm-granite/granite-4.0-h-micro, etiquetada en el repositorio como granitemoehybrid. La model card no detalla la composicion interna de capas ni el numero de parametros activos, por lo que no es posible confirmar si se trata de un modelo denso o de un hibrido con componentes de mezcla de expertos. El checkpoint consta de 40 capas y 3.191.396.096 parametros almacenados en bf16, con un tamano de repositorio de 12,8 GB.

El metodo de entrenamiento declarado es un ajuste fino con LoRA posteriormente fusionado en los pesos base, sin compresion adicional. El autor remite a training/recipe.json para los detalles de la receta, pero esa informacion no se incluye en la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La evaluacion reportada por el autor se realizo sobre 100 peticiones largas del split de desarrollo del conjunto de estudio, con metricas de recall (0,941644), recall limpio (0,939351) y tasa de nombres inventados (0,002435); el autor aclara explicitamente que no corresponde a una epoca completa de entrenamiento. No se documenta ninguna innovacion tecnica adicional mas alla del ajuste supervisado.

## Capacidades

- Generacion de texto y resumen de peticiones largas: el ajuste esta orientado a tareas de compresion de contexto y extraccion de informacion de documentos extensos.
- Recuperacion de informacion (recall) en contextos largos: la metrica principal reportada por el autor es el recall sobre peticiones largas, con un valor cercano a 0,94.
- Seguimiento de formato estructurado: la evaluacion comprueba que las respuestas incluyan nueve encabezados concretos, lo que indica capacidad para respetar plantillas de salida.
- Control de invencion de entidades: el autor mide una tasa baja de nombres inventados (0,002435), lo que sugiere cierta robustez frente a la alucinacion de entidades en el dominio evaluado.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se declaran.
- Vision, audio o modo thinking: no disponible; no se mencionan en la model card.

## Casos de uso

- Resumen de documentacion tecnica extensa: el modelo puede recibir contratos, informes o articulos largos y devolver un resumen estructurado con encabezados fijos, aprovechando su ajuste especifico para peticiones largas y el formato de nueve secciones que el autor evalua.
- Extraccion de entidades y datos clave de expedientes: en flujos de digitalizacion de documentos, el modelo puede localizar nombres, fechas e importes en textos largos con una tasa de invencion declarada baja, lo que reduce la necesidad de revision manual.
- Compresion de contexto para pipelines RAG: puede usarse como etapa intermedia que condensa fragmentos recuperados antes de pasarlos a un modelo mayor, reduciendo el numero de tokens enviados al modelo principal.
- Generacion de informes con plantilla fija: en entornos donde la salida debe ajustarse a una estructura concreta (por ejemplo, actas o fichas de incidencia), el ajuste sobre encabezados permite obtener respuestas conformes sin postprocesado complejo.
- Prototipado de asistentes de lectura larga: para equipos que investigan tecnicas de compresion de contexto, este checkpoint sirve como referencia reproducible de un ajuste LoRA sobre Granite 4.0 H Micro en un banco de pruebas acotado.
- Evaluacion comparativa en la arena Microtensor: el modelo esta pensado para participar en la arena ctx_compress-3b-120k, por lo que su uso natural es la comparacion controlada frente a otras entregas de la misma plataforma.
- Despliegue en hardware modesto para pruebas internas: con 3,2 mil millones de parametros en bf16, cabe en una GPU de consumo alta gama para experimentacion, lo que facilita iterar sobre tareas de contexto largo sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Recall | 0,941644 | 100 peticiones largas del split de desarrollo del conjunto de estudio |
| Recall limpio | 0,939351 | Misma muestra |
| Nombres inventados | 0,002435 | Misma muestra |
| Respuestas en bucle | 0 | Misma muestra |
| Respuestas sin los nueve encabezados | 0 | Misma muestra |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son mediciones propias del autor y no comparables directamente con evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,4 GB solo para pesos (3.191.396.096 parametros x 2 bytes), mas memoria para el contexto y las activaciones, que puede crecer de forma significativa con ventanas de 120k tokens.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; para reducir VRAM habria que generarlas a partir de los safetensors.
- GPU recomendadas: para bf16 con contexto largo, una A100 de 40 u 80 GB o una H100 ofrecen margen suficiente; en consumer, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) pueden alojar los pesos, pero el contexto maximo practico dependera de la implementacion.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB para contextos moderados; para contextos muy largos se recomienda memoria unificada o CPU offloading.
- Opciones de despliegue: el repositorio carga con AutoModelForCausalLM de Transformers; para servir en produccion son adecuados vLLM o TGI si la arquitectura hibrida esta soportada por esas herramientas. llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | no disponible | microtensor-submission | Hugging Face, 42 descargas |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face, modelo oficial de IBM |
| Qwen2.5-3B | 3,09 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Llama 3.2 3B | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, requiere aceptacion de terminos |

La comparacion con Qwen2.5-3B y Llama 3.2 3B es orientativa por tamano: no se dispone de resultados de benchmarks de este checkpoint frente a ellos. Frente a su modelo base, la diferencia principal es el ajuste LoRA fusionado y la licencia restrictiva, que limita su reutilizacion frente al Apache 2.0 del original.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia microtensor-submission remite a los terminos de Microtensor y no es una licencia open source estandar; el uso comercial requiere revisar dichos terminos y, en su caso, negociar condiciones con el titular.
- Especializacion estrecha: el ajuste esta disenado para la arena ctx_compress-3b-120k; su comportamiento fuera de ese dominio (tareas generales, codigo, matematicas) no esta documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinacion: aunque el autor reporta una tasa baja de nombres inventados en su muestra, se trata de una evaluacion de 100 peticiones; en produccion con datos fuera de distribucion el riesgo puede ser mayor.
- Idiomas no declarados: no se especifican los idiomas soportados, por lo que no se puede asumir un buen rendimiento en castellano sin validacion previa.
- Contexto no confirmado: el sufijo "120k" del nombre sugiere una ventana de 120.000 tokens, pero la model card no lo confirma; conviene verificar la configuracion real antes de disenar un pipeline que dependa de ella.
- Sin benchmarks estandar: no hay resultados de MMLU, HumanEval u otras pruebas publicas, lo que impide comparar de forma objetiva con alternativas.
- Madurez baja: 42 descargas, cero likes y un unico autor sin historial verificable en la informacion disponible; no se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- Repositorio con material auxiliar: la carpeta training/ contiene artefactos de validacion que no forman parte del modelo puntuable; conviene cargar solo los pesos de la raiz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fitleech/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Plataforma Microtensor: https://www.microtensor.cloud
