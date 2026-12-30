# hletrd/GLM-4.7-Flash-Uncensored

## Resumen

GLM-4.7-Flash-Uncensored es una version "abliterated" (con los mecanismos de rechazo eliminados) del modelo zai-org/GLM-4.7-Flash, publicada por el usuario hletrd en Hugging Face el 24 de diciembre de 2026. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura glm4_moe_lite, derivado del modelo base de Zhipu AI / Z.ai (organizacion zai-org), orientado a generacion de texto conversacional y compatible con motores de inferencia como vLLM y transformers.

El modelo cuenta con 31.221.488.576 parametros totales segun los metadatos del Hub y un repositorio de 62,5 GB en formato safetensors. La modificacion "abliterated/uncensored" consiste en una intervencion sobre los pesos para suprimir las respuestas de rechazo, lo que lo hace relevante para equipos de investigacion que necesitan estudiar comportamiento sin filtros, evaluar robustez de salvaguardas o realizar generacion creativa sin restricciones editoriales. Al ser un finetune del modelo base GLM-4.7-Flash, hereda su arquitectura MoE y su ventana de contexto, aunque los detalles concretos de esta variante no estan documentados en la informacion disponible.

El acceso al repositorio esta restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es MIT, lo que facilita el uso comercial, si bien al derivar de un modelo base conviene verificar las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (Mixture-of-Experts, familia GLM-4, transformer) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura glm4_moe_lite, una variante de tipo Mixture-of-Experts dentro de la familia GLM-4 de Zhipu AI / Z.ai, coherente con las etiquetas glm4, glm4-moe y glm4_moe_lite del repositorio. El modelo base, zai-org/GLM-4.7-Flash, es el origen de los pesos y de las capacidades generales; la variante de hletrd aplica una tecnica de "abliteration" orientada a eliminar o reducir la tendencia a rechazar peticiones (comportamiento de censura aprendido en el ajuste por preferencias).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas como RLHF o DPO en el modelo original o en esta variante. Tampoco se documenta en la informacion proporcionada el metodo concreto de abliteracion aplicado ni los hiperparametros del proceso. El identificador arxiv:2508.06471 en los tags apunta a un articulo relacionado, pero no se dispone de su contenido en la informacion facilitada.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento y generacion de codigo heredados del modelo base GLM-4.7-Flash (sin datos especificos de evaluacion disponibles).
- Compatibilidad con motores de inferencia estandar: transformers y vLLM (etiquetas explicitas), con endpoints compatibles (tag endpoints_compatible).
- Comportamiento "uncensored": supresion parcial o total de los rechazos ante peticiones sensibles, lo que afecta a la gestion de solicitudes restringidas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el Hub no declara idiomas).
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como responde un LLM sin salvaguardas de rechazo, comparando sus salidas con las del modelo base GLM-4.7-Flash para medir la eficacia y los efectos secundarios de las tecnicas de abliteration.
- Evaluacion de robustez de filtros: equipos que desarrollan clasificadores de contenido o filtros de moderacion pueden usarlo como generador adversario controlado para obtener muestras dificiles con las que estresar sus sistemas de deteccion.
- Generacion creativa sin restricciones editoriales: escritura de ficcion con tematicas delicadas (violencia, terror, conflicto) donde los modelos ajustados suelen negarse a continuar, aprovechando la menor tasa de rechazos.
- Red teaming de aplicaciones LLM: generacion de prompts y respuestas limite para auditar despliegues propios antes de produccion, en entornos aislados y con trazabilidad.
- Conversacion multi-turno integrada con vLLM: al estar etiquetado como compatible con vLLM y con endpoints compatibles, puede servirse mediante una API estilo OpenAI para experimentos conversacionales a escala moderada.
- Estudio de sesgos y comportamiento linguistico: analisis comparativo de respuestas antes y despues de la abliteration para cuantificar cambios en sesgos, utilidad y coherencia, dado que la licencia MIT facilita el uso en investigacion y en productos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan datos de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de la variante abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.221 millones de parametros totales en precision FP16/BF16 se necesitan aproximadamente 62 GB solo para pesos, mas memoria para el KV cache y activaciones; el tamano del repositorio (62,5 GB) es coherente con este calculo. En arquitecturas MoE solo se activa una fraccion de los parametros por token, pero sin datos de parametros activos no se puede cuantificar el ahorro real de computo.
- GPU recomendadas: para precision completa, un nodo con A100 80 GB, H100 80 GB o hardware equivalente; tambien son viables configuraciones multi-GPU consumer para cuantizacion.
- Cabe en GPU consumer: no en una sola GPU de consumo en FP16 (62,5 GB supera los 24 GB de una RTX 4090 o los 32 GB de una RTX 5090). Requeriria cuantizacion agresiva o reparto entre varias GPU; no se ofrecen archivos GGUF cuantizados en el repositorio, por lo que habria que cuantizar el propio modelo.
- Opciones de despliegue: transformers (libreria declarada) y vLLM (tag explicito). No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. No se proporcionan cifras de tok/s ni tiempos de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored (este modelo) | 31.221.488.576 | no disponible | MIT | Gated en Hugging Face | Variante abliterated del modelo base, 148 descargas, 0 likes |
| zai-org/GLM-4.7-Flash | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) | Modelo original de Zhipu AI / Z.ai; conserva los filtros de seguridad |
| Otras variantes abliterated de la familia GLM | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria (MoE de ~30B) como Qwen3-MoE o Mixtral, por lo que la comparativa se limita al modelo base y queda marcada como no disponible en el resto de dimensiones.

## Limitaciones y advertencias

- La abliteration elimina o reduce las barreras de rechazo, por lo que el modelo puede generar contenido ofensivo, ilegal, peligroso o clinicamente incorrecto sin aviso. No es adecuado para aplicaciones de cara al usuario sin moderacion adicional.
- La eliminacion de los mecanismos de seguridad suele degradar la calidad general: son frecuentes la perdida de coherencia en tareas de razonamiento y el aumento de la tasa de alucinacion respecto al modelo base.
- Riesgo de alucinacion: no hay evaluaciones publicadas para esta variante que permitan cuantificar su fiabilidad factica.
- Sesgos conocidos: no disponibles. Los sesgos del modelo base pueden verse amplificados o distorsionados tras la intervencion sobre los pesos, y no se ha documentado el efecto.
- Longitud de contexto e idiomas soportados: no disponibles; no se puede asumir que el modelo tenga buen rendimiento fuera de los idiomas del modelo base.
- Licencia: el repositorio declara MIT, pero al ser un finetune de zai-org/GLM-4.7-Flash conviene revisar las condiciones del modelo base (que no constan en la informacion proporcionada) antes de un uso comercial.
- Acceso restringido: el repositorio es gated, por lo que la distribucion y el uso en produccion requieren aceptar las condiciones en Hugging Face y puede limitar la automatizacion de descargas.
- El repositorio tiene 0 likes y 148 descargas, lo que indica una adopcion muy baja y ausencia de validacion comunitaria.
- No se publican cuantizaciones (GGUF, AWQ, etc.), por lo que el despliegue en hardware limitado exige trabajo adicional de cuantizacion y validacion.
- En produccion, se recomienda desplegar junto con un clasificador de salida y un registro de auditoria, y evitar exponerlo directamente a usuarios finales.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Articulo referenciado en los tags (arxiv:2508.06471): https://arxiv.org/abs/2508.06471
