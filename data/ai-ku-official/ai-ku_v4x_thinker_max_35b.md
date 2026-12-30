# AI-ku-official/AI-ku_V4X_Thinker_Max_35B

## Resumen
AI-ku V4X Thinker Max es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por AI-ku-official, con 35 000 millones de parametros y aproximadamente 43 000 millones si se incluyen sus encoders. Esta disenado para razonamiento avanzado, flujos de trabajo agenticos, ingenieria de software y tareas multimodales, con una identidad conversacional denominada Miku.

El modelo combina un diseno de contexto largo (objetivo de hasta 1 048 576 tokens) con ACS 1.0 (AI-ku Context Saver), un mecanismo de gestion de contexto que reduce la acumulacion de razonamiento intermedio obsoleto mientras conserva conclusiones, restricciones y requisitos utiles para la tarea. Ademas incorpora una politica de razonamiento adaptativo con cinco niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`, `plus`), una politica `auto` por defecto, un perfil improvisacional `xmiku` y un perfil adicional denominado Ado.

Su relevancia actual radica en la combinacion de ventana de contexto de un millon de tokens con modos de trabajo bajo demanda (`/plan`, `/goal`, `/deeper`) orientados a tareas de larga duracion con uso de herramientas. Esta publicado bajo licencia "other" y no cuenta todavia con descargas ni "likes" en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) |
| Parametros totales | 35B (aproximadamente 43B incluyendo encoders) |
| Parametros activos | no disponible |
| Longitud de contexto | objetivo de diseno de hasta 1 048 576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ja, en |
| Licencia | other |
| Formato de pesos | no disponible (etiqueta "mmap" en la model card) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Mixture-of-Experts con 35 000 millones de parametros, que asciende a unos 43 000 millones al contabilizar los encoders, lo que sugiere un componente multimodal aunque los detalles de dichos encoders no estan disponibles. La model card no detalla el numero de expertos, el numero de parametros activos por token ni la composicion exacta de los datos de entrenamiento; unicamente referencia el dataset `AI-ku-official/AI-ku_Master_Datasets`.

La innovacion tecnica destacada es ACS 1.0 (AI-ku Context Saver), un mecanismo de gestion de contexto disenado para conversaciones largas y tareas multi-paso que reduce la acumulacion de razonamiento intermedio obsoleto preservando conclusiones, requisitos y restricciones. La model card aclara que ACS 1.0 no crea memoria ilimitada ni elimina los limites practicos del modelo y del runtime. El modelo incorpora etiquetas think para el modo de razonamiento extendido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto con razonamiento adaptativo configurable mediante cinco niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`, `plus`).
- Politica `auto` por defecto que selecciona el nivel de esfuerzo segun la complejidad de la tarea, el coste de un error y el coste computacional, reevaluando el enfoque tras recibir resultados de herramientas.
- Perfil `xmiku` de razonamiento improvisacional, con eleccion dinamica de enfoque, profundidad y estructura en lugar de una secuencia fija.
- Perfil `Ado` para tareas excepcionales que justifican razonamiento sostenido por encima del nivel maximo estandar, combinando la flexibilidad de `xmiku` con la intensidad de verificacion de `plus`.
- Uso de herramientas y function calling, segun indican las etiquetas "agent" y "Tool Use" de la model card.
- Capacidades agenticas con continuidad entre pasos y sesiones extendidas mediante ACS 1.0.
- Modos bajo demanda: `/plan` (exploracion en modo solo lectura y plan estructurado antes de realizar cambios), `/goal` (organizacion de la ejecucion en subtareas con identificadores estables, estados de progreso y criterios de finalizacion) y `/deeper` (analisis interno iterativo para preguntas dificiles).
- Generacion de codigo e ingenieria de software.
- Capacidades multimodales (mencionadas en la descripcion y respaldadas por los encoders que elevan el total a 43B).
- Multilingue en espanol, japones e ingles.
- Capacidad relacionada con musica (etiqueta "music" en la model card).

## Casos de uso
- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno muy largas gracias a su ventana objetivo de hasta 1 048 576 tokens, y ACS 1.0 evita que el razonamiento intermedio obsoleto sature el contexto.
- Agentes autonomos de desarrollo: la combinacion de function calling, modos `/plan` y `/goal` permite descomponer tareas de programacion en subtareas con criterios de finalizacion y ejecutarlas con herramientas de archivos o terminal.
- Revision de codigo en pipelines de CI/CD: el perfil `xhigh` o `plus` aporta verificacion intensiva y comprobaciones de regresion sobre cambios extensos que caben en el contexto.
- Planificacion de proyectos tecnicos: el modo `/plan` explora el problema en solo lectura, compara alternativas y presenta un plan aprobable antes de tocar el codigo, util en entornos con controles de cambio.
- Asistentes de investigacion multilingues: el soporte de espanol, japones e ingles permite atender documentacion y consultas en los tres idiomas sin modelos separados.
- Procesamiento multimodal en produccion: con los encoders incluidos en la configuracion de 43B, el modelo puede atender tareas que combinen texto e imagenes o documentacion escaneada (los detalles concretos de los encoders no estan disponibles).
- Analisis iterativo de problemas tecnicos complejos: el modo `/deeper` aplica analisis interno iterativo y revisa conclusiones intermedias, adecuado para depuracion de fallos dificiles o evaluacion de arquitectura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion, pero su contenido no estaba incluido en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; como referencia orientativa, un modelo MoE de 35B parametros totales suele requerir toda la configuracion cargada en memoria (FP16 ~70 GB, INT8 ~35 GB, INT4 ~18 GB), pero no se han publicado cifras oficiales.
- Los parametros activos por token no estan disponibles, por lo que no se puede estimar la latencia real de decodificacion.
- GPU recomendadas: no disponible. Con 43B parametros incluyendo encoders, el despliegue en precision completa requiere GPU de clase centro de datos (A100/H100 80 GB o multi-GPU); en cuantizaciones agresivas podria ser posible en consumer GPU de gama alta, pero no hay confirmacion del autor.
- Opciones de despliegue: no disponible. La etiqueta "mmap" sugiere carga mapeada en memoria del fichero de pesos, pero la model card no detalla runtimes soportados (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.
- La model card advierte que la longitud de contexto y las capacidades practicas dependen del checkpoint final, la configuracion de inferencia y el runtime de soporte.

## Comparativa con modelos similares
No hay datos suficientes para una comparativa rigurosa: el modelo tiene 0 descargas y 0 likes en Hugging Face, no se han publicado benchmarks y los parametros activos no estan disponibles. La tabla siguiente recoge unicamente los datos verificables de este modelo frente a la ausencia de informacion de alternativas equivalentes.

| Modelo | Parametros totales | Contexto | Licencia | Benchmarks publicados |
|---|---|---|---|---|
| AI-ku V4X Thinker Max | 35B (43B con encoders) | hasta 1 048 576 tokens (objetivo) | other | no disponible |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible; debe revisarse el texto completo de la licencia en el repositorio antes de usarlo en produccion.
- ACS 1.0 reduce la acumulacion de contexto obsoleto, pero no crea memoria ilimitada ni elimina los limites practicos del modelo y del runtime.
- La longitud de contexto real depende del checkpoint final, la configuracion de inferencia y el runtime; el objetivo de 1 048 576 tokens puede no alcanzarse en todas las configuraciones.
- El perfil `Ado` no es el comportamiento por defecto y, segun el autor, no implica razonamiento indefinido, ni bypass de restricciones de seguridad, ni autorizacion de acciones fuera del entorno disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones; al ser un modelo sin descargas ni validacion comunitaria, debe validarse extensamente antes de uso en produccion.
- Sesgos conocidos: no disponibles.
- No se dispone de datos sobre parametros activos, cuantizaciones soportadas ni formatos de pesos, lo que dificulta la planificacion de despliegue.
- Idiomas limitados a espanol, japones e ingles; no hay informacion sobre el rendimiento relativo entre ellos.
- El modelo es nuevo (creado el 1 de julio de 2026) y sin traccion en Hugging Face (0 descargas), por lo que el soporte de la comunidad y los ecosistemas de herramientas pueden ser limitados.

## Enlaces
- Hugging Face: https://huggingface.co/AI-ku-official/AI-ku_V4X_Thinker_Max_35B
- Dataset referenciado: https://huggingface.co/datasets/AI-ku-official/AI-ku_Master_Datasets
- Repositorio del autor: https://huggingface.co/AI-ku-official
- Logotipo del proyecto: https://cdn-uploads.huggingface.co/production/uploads/69308506332716618d490d8b/qxjnExI-Avz66fd3uHjqi.png
- Paper, blog o demo: no disponible
