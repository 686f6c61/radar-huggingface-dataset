# dexpoint/bimanual-experiment-checkpoints-20261126

## Resumen

`dexpoint/bimanual-experiment-checkpoints-20261126` es un repositorio de checkpoints de investigación publicado por el usuario dexpoint en Hugging Face, centrado en aprendizaje por imitación para robótica bimanual. No es un modelo de lenguaje: es un conjunto de artefactos de entrenamiento (políticas de manipulación) con resultados experimentales sobre dos tareas robóticas, pick/place corregido (gelatina en caja y Spam) y apertura de cajón (drawer), además de controles de ablación y barridos de fusión.

El repositorio documenta la comparación entre métodos de generación y refinamiento de datos de demostración —retargeting con replay directo, refinamiento offline propio y SPIDER— y el entrenamiento posterior de políticas de imitación, incluyendo variantes con ResNet, DINO y un codificador congelado o descongelado denominado Utonia-Tiny. Los resultados se reportan como éxito completo y por subpaso sobre 50 mundos de evaluación y una única semilla, con selección del mejor rollout entre épocas 40, 80, 120, 160 y 200.

Su relevancia es documental y experimental: permite reproducir tablas de resultados del artículo asociado y auditar el efecto de cada componente (ramas de goal y contacto, fusión por pooling, refinamiento físico) sobre el rendimiento de la política. El tamaño del repositorio es de 2833,6 GB, lo que indica que contiene numerosos checkpoints completos con estados de optimizador y buffers de entrenamiento, no un único modelo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (políticas de aprendizaje por imitación en PyTorch; se mencionan variantes de difusión de políticas, ResNet y DINO) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documenta cuantización) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de PyTorch (librería `pytorch`); no se detallan de forma explícita |
| Tamano del repositorio | 2833,6 GB |
| Pipeline declarado | robotics |
| Etiquetas | pytorch, robotics, imitation-learning |

## Arquitectura y entrenamiento

La documentación disponible describe un marco experimental para políticas de manipulación bimanual entrenadas por imitación, con evaluación en 50 mundos y una única semilla. Las variantes arquitectónicas investigadas incluyen políticas de difusión con codificador visual ResNet, un backbone DINO únicamente visual y un codificador llamado Utonia-Tiny, usado en modo congelado y descongelado y con pooling por media o máximo. También se evalúan variantes fusionadas ("fusion sweep") con pesos de objetivo, contacto y término auxiliar (`plain_max`, `equal`, `goal67`, `contact50`, `contact67`, `global50`, `goal50`, `contact100`, `aux0`, `aux003`, `aux03`, `sum_equal`, `sum_contact50`, `plain_mean`).

El entrenamiento de políticas se organizó en subpasos: levantamiento de gelatina, colocación de gelatina, levantamiento de Spam y colocación de Spam. Se realizaron ablaciones de eliminación exacta de etapa y ablaciones de eliminación de rama (goal, contacto y ambas sin etapa). En el lado de los datos, se comparan tres vías: retargeting con replay directo, refinamiento offline propio y SPIDER con replay. No se especifican el número de tokens (no aplica), la composición de los datasets ni el uso de RLHF o DPO, que no se menciona en la información proporcionada.

## Capacidades

- Manipulación robótica bimanual en dos tareas documentadas: pick/place corregido y drawer.
- Aprendizaje por imitación a partir de demostraciones retargetizadas y refinadas offline.
- Selección de política por mejor rollout entre épocas 40, 80, 120, 160 y 200.
- Descomposición del rendimiento en cuatro subpasos (levantar/colocar gelatina y levantar/colocar Spam).
- Evaluación visual y comparación de backbones: ResNet, DINO y Utonia-Tiny con distintos tipos de pooling.
- Barrido de pesos de fusión entre términos de objetivo, contacto y auxiliar.
- Controles de ablación estructural: eliminación de ramas y de etapas del pipeline.
- Un modelo descrito como "vision-only policy" en el alcance de los experimentos.
- Datos de aceptación de demos: retargeting, refinamiento offline y SPIDER.
- No se documentan capacidades de lenguaje, tool calling, agentes, visión-háptica combinada ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de resultados del artículo: el repositorio incluye checkpoints y tablas que permiten reentrenar y reevaluar cada configuración (por ejemplo, `Ours — both off` con 76,0 % de éxito en Queue A) para verificar la reproducibilidad de las tablas de pick/place.
- Análisis del efecto del refinamiento de datos: comparar directamente el 2,00 % de aceptación del replay directo frente al 71,00 % del refinamiento offline en pick/place, y el 4,00 % frente al 76,50 % en drawer, para decidir qué tubería de datos usar en nuevos robots.
- Evaluación de ablaciones para investigación: usar los checkpoints de eliminación de ramas (goal, contacto, ambas sin etapa) para medir cuánto aporta cada señal al éxito final (86,0 % con ambas ramas eliminadas frente a 76,0 % con `both off`).
- Selección de backbone visual: comparar políticas con ResNet, DINO y Utonia-Tiny congelado (80,0 % con pooling por media en pick/place) para elegir el codificador en un nuevo montaje robótico.
- Auditoría de protocolos de evaluación: revisar los resultados por subpaso (por ejemplo, 98,0 / 96,0 / 94,0 / 80,0 en la mejor configuración con Tiny congelado) para identificar en qué etapa falla la política.
- Punto de partida para transferencia en robótica: recuperar checkpoints entrenados y usarlos como inicialización o línea base en nuevas tareas de manipulación bimanual, aunque el tamaño del repositorio y la ausencia de licencia condicionan su uso.
- Referencia metodológica para laboratorios: usar el esquema de selección por mejor época y número de mundos como plantilla de evaluación comparativa de políticas.

## Benchmarks y rendimiento

Los resultados se reportan en success % (éxito completo) y en subpasos % (gelatina lift / gelatina place / Spam lift / Spam place) sobre 50 mundos y una única semilla, seleccionando el mejor rollout entre las épocas 40, 80, 120, 160 y 200. No son intervalos de confianza, según el propio autor.

**Pick/place corregido (datos de demostración):**

| Metodo | Procesadas / fuentes | Aceptadas / procesadas | Aceptacion | Estado |
|---|---:|---:|---:|---|
| Retargeting + replay directo | 100/100 | 2/100 | 2,00 % | Completo |
| Refinamiento offline propio + replay | 100/100 | 71/100 | 71,00 % | Completo |
| SPIDER + replay | 29/100 | 0/29 | 0,00 % | Detenido permanentemente; 71 sin probar/canceladas |

**Pick/place corregido (entrenamiento de políticas, seleccion):**

| Metodo | Refinado | Grupo | Mejor epoca | Exito % | Subpasos % |
|---|---|---:|---:|---:|---|
| VideoManip | No | Basic benchmark | 80 | 2,0 | 18,0 / 4,0 / 2,0 / 2,0 |
| DexCap | No | Basic benchmark | 120 | 2,0 | 34,0 / 2,0 / 2,0 / 2,0 |
| Ours (full guidance) | No | Basic benchmark | 160 | 2,0 | 12,0 / 6,0 / 2,0 / 2,0 |
| Ours (full guidance) | Si | Basic benchmark | 160 | 62,0 | 80,0 / 66,0 / 64,0 / 62,0 |
| Vision DP (ResNet) | No | Basic benchmark | 160 | 6,0 | 42,0 / 8,0 / 6,0 / 6,0 |
| Vision DP (ResNet) | Si | Basic benchmark | 120 | 58,0 | 98,0 / 84,0 / 74,0 / 58,0 |
| Ours — original labels, accepted IDs | No | Queue A | 200 | 0,0 | 6,0 / 2,0 / 0,0 / 0,0 |
| DexCap + refinement (PC only) | Si | Queue A | 200 | 44,0 | 80,0 / 46,0 / 44,0 / 44,0 |
| Ours — both off | Si | Queue A | 200 | 76,0 | 92,0 / 84,0 / 80,0 / 76,0 |
| Ours — contact off | Si | Queue A | 200 | 78,0 | 94,0 / 88,0 / 84,0 / 80,0 |
| Ours — goal off | Si | Queue A | 200 | 76,0 | 94,0 / 88,0 / 86,0 / 76,0 |
| Ours — B1 unfiltered refinement | Si | B1 | 200 | 58,0 | 92,0 / 84,0 / 62,0 / 58,0 |
| plain_max | Si | Fusion sweep | 200 | 54,0 | 90,0 / 70,0 / 60,0 / 54,0 |
| equal | Si | Fusion sweep | 200 | 78,0 | 96,0 / 96,0 / 90,0 / 78,0 |
| goal67 | Si | Fusion sweep | 200 | 76,0 | 92,0 / 84,0 / 78,0 / 76,0 |
| contact50 | Si | Fusion sweep | 200 | 76,0 | 100,0 / 92,0 / 78,0 / 76,0 |
| contact67 | Si | Fusion sweep | 160 | 68,0 | 90,0 / 76,0 / 68,0 / 68,0 |
| global50 | Si | Fusion sweep | 200 | 82,0 | 94,0 / 90,0 / 90,0 / 82,0 |
| goal50 | Si | Fusion sweep | 160 | 82,0 | 96,0 / 94,0 / 84,0 / 82,0 |
| contact100 | Si | Fusion sweep | 200 | 62,0 | 82,0 / 68,0 / 68,0 / 64,0 |
| aux0 | Si | Fusion sweep | 200 | 68,0 | 90,0 / 86,0 / 74,0 / 68,0 |
| aux003 | Si | Fusion sweep | 200 | 80,0 | 92,0 / 88,0 / 88,0 / 84,0 |
| aux03 | Si | Fusion sweep | 200 | 80,0 | 90,0 / 86,0 / 84,0 / 80,0 |
| sum_equal | Si | Fusion sweep | 200 | 76,0 | 96,0 / 88,0 / 78,0 / 76,0 |
| sum_contact50 | Si | Fusion sweep | 200 | 78,0 | 98,0 / 96,0 / 88,0 / 84,0 |
| plain_mean | Si | Fusion sweep | 160 | 76,0 | 96,0 / 88,0 / 84,0 / 76,0 |
| Goal + Contact off; stage removed | Si | Exact stage removal | 200 | 78,0 | 92,0 / 88,0 / 80,0 / 78,0 |
| Goal branch removed; no stage | Si | Removed-branch ablation | 200 | 64,0 | 80,0 / 74,0 / 66,0 / 64,0 |
| Contact branch removed; no stage | Si | Removed-branch ablation | 200 | 66,0 | 88,0 / 82,0 / 74,0 / 68,0 |
| Goal + Contact branches removed; no stage | Si | Removed-branch ablation | 200 | 86,0 | 98,0 / 94,0 / 88,0 / 88,0 |
| VideoManip + accepted physical refinement | Si | VideoManip refined | 40 | 6,0 | 40,0 / 18,0 / 8,0 / 8,0 |
| Ours — final aux03, original data | No | Paper matched architecture | 200 | 0,0 | 12,0 / 4,0 / 4,0 / 0,0 |
| ResNet + pretrained Utonia-Tiny unfrozen — mean pooling | Si | Pretrained Tiny pooling | Pendiente | Pendiente | Pendiente |
| ResNet + pretrained Utonia-Tiny unfrozen — max pooling | Si | Pretrained Tiny pooling | Pendiente | Pendiente | Pendiente |
| DINO Vision DP — original labels, accepted IDs | No | DINO vision-only | 160 | 2,0 | 28,0 / 12,0 / 8,0 / 2,0 |
| Vision DP (DINO) | No | DINO vision-only | 200 | 2,0 | 40,0 / 12,0 / 10,0 / 2,0 |
| Vision DP (DINO) | Si | DINO vision-only | 160 | 48,0 | 78,0 / 64,0 / 56,0 / 48,0 |
| ResNet + frozen Utonia-Tiny — mean pooling (cached) | Si | Frozen Tiny pooling | 200 | 80,0 | 98,0 / 96,0 / 94,0 / 80,0 |
| ResNet + frozen Utonia-Tiny — max pooling (cached) | Si | Frozen Tiny pooling | 200 | 68,0 | 92,0 / 84,0 / 74,0 / 68,0 |

**Drawer (datos de demostracion):**

| Metodo | Procesadas / fuentes | Aceptadas / procesadas | Aceptacion | Estado |
|---|---:|---:|---:|---|
| Retargeting + replay directo | 400/400 | 16/400 | 4,00 % | Completo |
| Refinamiento offline propio + replay | 400/400 | 306/400 | 76,50 % | Completo |
| SPIDER + replay | 70/400 | 0/70 | 0,00 % | Parcial (informacion truncada) |

No se proporcionan resultados de drawer para políticas en la informacion disponible; la informacion de la model card se corta en la tabla de demostraciones de drawer.

## Requisitos de hardware

- Tamaño del repositorio: 2833,6 GB en checkpoints de PyTorch, lo que exige almacenamiento de varios terabytes para una descarga completa.
- VRAM de inferencia: no disponible. Al tratarse de políticas de difusión con codificadores visuales tipo ResNet, DINO y Utonia-Tiny, el requisito de inferencia dependerá de la variante elegida, pero no se publica ninguna cifra.
- GPU recomendadas: no disponible en la documentación; no se indica qué hardware se usó en entrenamiento ni en evaluación.
- Encaje en GPU de consumo: no disponible. No hay medidas de memoria por checkpoint.
- Opciones de despliegue: los checkpoints son de PyTorch (`library_name: pytorch`), por lo que el despliegue natural es cargar los pesos en un entorno PyTorch. No se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información de la model card permite comparar métodos dentro del propio estudio, no con modelos externos de otras organizaciones. No se dispone de datos de modelos comparables ajenos al repositorio.

| Metodo | Grupo | Mejor epoca | Exito % (pick/place) | Refinado |
|---|---|---:|---:|---|
| VideoManip | Basic benchmark | 80 | 2,0 | No |
| DexCap | Basic benchmark | 120 | 2,0 | No |
| Vision DP (ResNet) | Basic benchmark | 120 | 58,0 | Si |
| Vision DP (DINO) | DINO vision-only | 160 | 48,0 | Si |
| ResNet + frozen Utonia-Tiny (mean pooling) | Frozen Tiny pooling | 200 | 80,0 | Si |
| Ours — Goal + Contact branches removed | Removed-branch ablation | 200 | 86,0 | Si |

## Limitaciones y advertencias

- Los resultados proceden de una única semilla y 50 mundos, y el autor los describe explícitamente como comparaciones exploratorias, no como intervalos de confianza.
- La licencia no está disponible: no se puede asumir permiso de uso comercial ni redistribución de los checkpoints.
- El repositorio es un conjunto de checkpoints de experimento, no un modelo listo para uso general; su estructura interna no está documentada en detalle.
- Algunas filas están pendientes (ResNet + Utonia-Tiny descongelado) y la tabla de drawer se corta en la información proporcionada.
- La selección del mejor rollout entre épocas introduce un posible sesgo de selección favorable en las cifras reportadas.
- No se documentan sesgos demográficos ni sociales, porque no es un modelo de lenguaje; el riesgo relevante es de sobreajuste a los 50 mundos de evaluación y a la única semilla.
- Varias líneas experimentales están detenidas o congeladas (SPIDER, condicionamiento de botella archivado, EgoEngine diferido), lo que limita la cobertura de los resultados.
- El tamaño de 2833,6 GB implica costes de almacenamiento y de transferencia significativos antes de poder reproducir nada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dexpoint/bimanual-experiment-checkpoints-20261126
- Documento de estado de experimentos citado en la model card: `OVERLEAF_EXPERIMENTS_STATUS_20261128.md` (ruta relativa dentro del repositorio; no se proporciona URL absoluta)
- No se han proporcionado en la información disponible otros enlaces a papers, blogs, repositorios de código ni demos.
