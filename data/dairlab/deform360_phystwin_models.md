# DAIRLab/deform360_phystwin_models

## Resumen

`DAIRLab/deform360_phystwin_models` no es un modelo de lenguaje: es un repositorio de artefactos de investigación que contiene los ajustes completos de modelos físico-mecánicos de tipo masa-muelle (spring-mass) producidos por el proyecto PhysTwin sobre episodios del conjunto de datos Deform360. Lo desarrolla el laboratorio DAIRLab y cada carpeta corresponde a un objeto o episodio concreto con su ejecución de ajuste, sus checkpoints nativos, registros de optimización y evidencias de lanzamiento. El repositorio ocupa 78,3 GB y se publica con licencia MIT sobre los paquetes de ajuste generados por el proyecto.

El problema que aborda es la reconstrucción y el ajuste de la dinámica de objetos deformables a partir de datos de captura, un área relevante para visión por computador, robótica manipulativa y simulación física. Los ajustes combinan dos etapas: una optimización evolutiva CMA y una optimización Adam con objetivos de seguimiento (tracking) y fotométricos (photometric), con presupuestos de 100 generaciones y 1100 evaluaciones en CMA, y entre 48.000 y 84.000 actualizaciones en Adam según la ejecución.

Es relevante ahora porque expone de forma reproducible y auditable el proceso completo de ajuste (checkpoints, estados de optimizador, pérdidas por actualización, revisiones de código y selección de padres), algo poco habitual en publicaciones de dinámica de deformables. No obstante, conviene subrayar que no es un modelo desplegable para inferencia de texto ni de visión general: es material de reproducción y análisis de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo físico masa-muelle (spring-mass) ajustado por optimización; no es una red neuronal transformer |
| Parametros totales | no disponible (depende de la malla masa-muelle de cada objeto/episodio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (no procede; checkpoints de simulación/optimización) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT (sobre los paquetes de ajuste del proyecto; ver advertencias sobre datos derivados) |
| Formato de pesos | checkpoints nativos y ficheros de estado propios del proyecto; contenedores tar sin comprimir de hasta 1 GiB, con `containers/index.json` y `checkpoints.tsv` |

## Arquitectura y entrenamiento

Cada ejecución ajusta un modelo masa-muelle (partículas con muelles que modelan la deformación del objeto) contra episodios de Deform360. El proceso se organiza en dos etapas encadenadas: primero una búsqueda global con CMA-ES (100 generaciones, 1100 evaluaciones) y después un refinamiento con Adam (entre 48.000 y 84.000 actualizaciones según la ejecución, 500 pasadas). Algunas ejecuciones añaden una etapa fotométrica posterior que parte de un ajuste de seguimiento previo y refina la apariencia usando arrays gaussianos canónicos derivados de una reconstrucción splatfacto upstream.

El repositorio no documenta un entrenamiento neuronal ni un corpus de tokens; documenta el ajuste numérico de parámetros físicos. Cada paquete de ejecución incluye `native/` (todos los checkpoints y estados byte a byte, con registros de generaciones CMA, candidatos, estrategia, instantáneas Adam y pérdidas por actualización), `evidence/` (registros de lanzamiento, selección de padres y cualificación), `run.json` (etapas, objetivos reales, parámetros optimizados y fijados, presupuestos configurados frente a completados, revisiones de código y estado sucio), `checkpoints.tsv` (una fila por fichero con etapa, paso, padre, etiquetas, estado, tamaño y sha256) y `dependencies.json` (padres, entradas de dataset a fijar y miembros de archivo upstream).

## Capacidades

- Ajuste de dinámica de objetos deformables mediante modelos masa-muelle sobre episodios de Deform360.
- Optimización en dos etapas (CMA-ES global seguida de Adam local) con objetivos de seguimiento y fotométricos.
- Reanudación y trazabilidad: cada checkpoint registra su padre, etiquetas BEST/FINAL, estado y hash, lo que permite auditar la cadena de ajuste.
- Selección de padres entre ejecuciones (por ejemplo, un ajuste fotométrico parte del mejor checkpoint de un ajuste de seguimiento).
- Registro de pérdidas por actualización y de estado del optimizador para análisis posterior.
- Empaquetado reproducible con restauración del árbol nativo mediante `scripts/phystwin_publish.py fetch` (incluido acceso por rango de bytes HTTP a un checkpoint individual).
- No ofrece generación de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Reproducción de experimentos de dinámica de deformables: descargar un paquete de ejecución y restaurar su árbol nativo con el script incluido para comparar pérdidas y checkpoints frente a los resultados publicados.
- Análisis de convergencia de optimizadores: examinar los registros de CMA (generaciones, candidatos, estrategia) y las pérdidas por actualización de Adam para estudiar el comportamiento de la optimización en objetos concretos.
- Investigación en simulación física para robótica: usar los ajustes de objetos como cuerda o perezoso como referencia para calibrar simuladores masa-muelle en tareas de manipulación deformable.
- Reconstrucción fotométrica: aprovechar los checkpoints fotométricos y los arrays gaussianos canónicos para estudiar la integración entre splatfacto y modelos físicos de deformación.
- Auditoría de pipelines de investigación: verificar revisiones de código, estados sucios y presupuestos completados frente a configurados en `run.json` para evaluar la reproducibilidad de un resultado.
- Docencia y formación: emplear los paquetes completos como ejemplo de buenas prácticas de empaquetado de experimentos (checkpoints.tsv con sha256, contenedores con índice y dependencias fijadas).
- Desarrollo de herramientas de gestión de artefactos: probar flujos de descarga por rango de bytes y restauración de layouts nativos a partir de los contenedores tar del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge presupuestos de ejecución completados (por ejemplo, CMA con 100/100 generaciones y 1100/1100 evaluaciones; Adam con 48.000/48.000 u 84.000/84.000 actualizaciones) y etiquetas BEST/FINAL bajo las condiciones de puntuación declaradas, sin métricas comparativas de calidad.

## Requisitos de hardware

- El repositorio completo ocupa 78,3 GB; el espacio en disco es el requisito principal, no la VRAM.
- No se especifican requisitos de GPU para inferencia, porque el repositorio contiene artefactos de ajuste y no un modelo desplegable.
- Los ajustes se realizaron con optimización numérica (CMA y Adam); no se documenta el hardware empleado en las ejecuciones.
- Para restaurar un único checkpoint puede usarse descarga por rango de bytes HTTP, lo que evita bajar los 78,3 GB completos.
- Opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI no aplican; el único mecanismo documentado es `scripts/phystwin_publish.py fetch`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAIRLab/deform360_phystwin_models | Ajustes masa-muelle sobre Deform360 | no disponible | no aplica | MIT (paquetes del proyecto) | Hugging Face, 78,3 GB |
| Modelos de dinámica de deformables comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas equivalentes en la información proporcionada; la comparativa con otros conjuntos de ajustes de dinámica de deformables queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo desplegable; no debe evaluarse con métricas de LLM (MMLU, HumanEval, GSM8K) ni usarse para inferencia de texto.
- La model card declara explícitamente que ningún modelo fue cargado, renderizado, reanudado ni reevaluado para la tarjeta; el uso en destino limpio es un paso de validación separado (plan PR4).
- BEST y FINAL son las etiquetas que registraron los ajustes bajo sus condiciones de puntuación; el empaquetado no selecciona un modelo preferido.
- La recuperación de ejecuciones interrumpidas está cualificada por la identidad de ejecución y las entradas registradas; extender el horizonte de una ejecución completada y la reproducción total no están soportados ni declarados.
- Las ejecuciones históricas con rigidez aplicada en el uso (clamp-at-use) no se reinterpretan como ejecuciones con actualización proyectada.
- Licencia: MIT se aplica a los paquetes de ajuste producidos por el proyecto. Los activos procesados de Deform360 derivan de `brownu/deform360` (MIT declarada) y de `brownu/deform360_processed`, que no declara licencia en la revisión fijada; la cobertura MIT de los derivados es una interpretación del propietario (decisión D12), no una declaración upstream.
- Los datos upstream no se redistribuyen ni se relicencian; se mantiene su atribución.
- Los arrays gaussianos canónicos embebidos en los checkpoints fotométricos derivan de una reconstrucción splatfacto upstream; la apariencia inicial se referencia como miembro de archivo fijado, no se copia.
- Riesgo de sesgo y alucinación: no aplica en el sentido de un LLM, pero los ajustes pueden no generalizar fuera de los episodios y objetos de Deform360 incluidos.
- Tamaño del repositorio elevado (78,3 GB) y contenedores tar sin comprimir de hasta 1 GiB, lo que exige planificar el almacenamiento y usar la descarga por rangos cuando solo se necesite un checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DAIRLab/deform360_phystwin_models
- Dataset Deform360 (raw): https://huggingface.co/datasets/brownu/deform360
- Dataset Deform360 procesado: https://huggingface.co/datasets/brownu/deform360_processed
- Script de publicación y restauración: `scripts/phystwin_publish.py` (incluido en el repositorio)
- Paper, blog o demo del proyecto PhysTwin: no disponible en la información proporcionada
