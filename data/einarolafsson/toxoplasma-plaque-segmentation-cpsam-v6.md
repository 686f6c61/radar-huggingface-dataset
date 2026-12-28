# einarolafsson/toxoplasma-plaque-segmentation-cpsam-v6

## Resumen
`toxoplasma-plaque-segmentation-cpsam-v6` es un modelo de segmentación de imágenes especializado en la detección de placas de *Toxoplasma gondii* en ensayos de placa teñidos con violeta cristal. Lo desarrolla el autor de Hugging Face `einarolafsson` como parte del catálogo de modelos de la herramienta spaCR (clave `toxoplasma_plaque_v6`, ronda de entrenamiento 8).

Se trata de un ajuste fino del modelo Cellpose-SAM (`cpsam_v2`) orientado a un dominio muy concreto: la segmentación de placas pequeñas (por debajo de 10 px de diámetro equivalente) en pocillos de ensayo de placa. El modelo se entrenó sobre 1.196 campos curados procedentes de placas de laboratorio Gel Doc, figuras publicadas y rondas previas de curación, con 164 campos reservados para validación.

Su relevancia radica en la mejora sustancial frente al modelo base sin ajustar: sobre un conjunto de test de 160 campos con 6.182 placas curadas, alcanza un Object F1 de 0,768 frente al 0,294 de `cpsam_v2` en las mismas condiciones. El modelo tiene un tamaño de repositorio de 1,2 GB, licencia CC-BY-4.0 y está etiquetado como tarea `image-segmentation` con soporte para flujo de trabajo Cellpose.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (cpsam_v2) con ajuste fino; no se detalla la arquitectura interna del backbone SAM en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolución de entrada: pocillo redimensionado a lado mayor 1500 px, ampliación máxima 6x |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en formato nativo de Cellpose (directorio `weights/cpsam_plaque_v6`) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos Cellpose-SAM (`weights/cpsam_plaque_v6`); repositorio de 1,2 GB |
| Pipeline | image-segmentation |
| Fecha de entrenamiento | 2026-10-25 |
| Estado | modelo por defecto para placas del 2026-10-25 al 2026-11-10; sustituido por `toxoplasma_plaque_v9`, v6 sigue seleccionable |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Cellpose-SAM (`cpsam_v2`) sobre datos de ensayos de placa de *Toxoplasma gondii*. El entrenamiento se realizó durante 100 épocas con muestreo balanceado por dominio, duplicando la frecuencia de los campos que contienen placas menores de 10 px para reforzar la detección de objetos pequeños. El checkpoint publicado es el de la época 100, escogido por el mantenedor.

El objetivo de validación (media de recall por debajo de 5 px, recall de 10 px o más y precisión) alcanzó su máximo en la época 25 con 0,673 y bajó a 0,651 en la época 100, por lo que existe una discrepancia entre el mejor checkpoint por validación y el distribuido. El conjunto de entrenamiento consta de 1.196 campos curados (1.032 para entrenamiento y 164 para validación) con pocillos redimensionados a 1500 px (factor máximo 6x). La tubería de inferencia incluye detección de pocillos mediante YOLO well detector v4, recorte, redimensionado `side:1500,maxfactor:6`, escalado de intensidad por percentiles 1/99 por canal y Cellpose con diámetro `None`, probabilidad de célula -0,5, umbral de flujo 0,4, tamaño mínimo 0 y `niter = max(200, ceil(200 × scale))`. Los parámetros están en `training/normalize.py` y `training/preprocess.json`.

## Capacidades
- Segmentación de placas de *Toxoplasma gondii* en imágenes de microscopio teñidas con violeta cristal, incluyendo placas pequeñas (menos de 5 px de diámetro equivalente).
- Flujo de trabajo específico para ensayos de placa en pocillos: detección automática de pocillos, recorte, redimensionado y mapeo de máscaras a píxeles originales.
- Integración nativa con la tubería Cellpose-SAM (parámetros de probabilidad de célula y umbral de flujo ajustados en validación).
- Capacidad de selección como modelo por defecto dentro de spaCR mediante la clave `toxoplasma_plaque_v6`.
- Salida de máscaras de segmentación instancia a instancia con umbral IoU ≥ 0,5 para emparejamiento con placas curadas.
- No dispone de capacidades lingüísticas, tool calling ni razonamiento multimodal fuera del dominio de imagen.

## Casos de uso
- **Cribado de fenotipos en ensayos de placa de *Toxoplasma*:** procesar automáticamente placas de laboratorio para contar placas por pocillo y comparar tratamientos; el modelo supera al `cpsam_v2` sin ajustar en F1 de objeto (0,768 frente a 0,294), lo que permite reducir revisión manual.
- **Análisis de placas pequeñas:** detectar placas de menos de 5 px de diámetro equivalente (recall 0,43 frente a 0,06 del modelo base), un caso crítico en experimentos con crecimiento lento o inhibición parcial.
- **Procesamiento de figuras publicadas:** reanalizar figuras de estudios previos (94 campos, 3.412 placas en el test) con Object F1 de 0,79, útil para metaanálisis o comparación con resultados originales.
- **Integración en pipelines spaCR:** sustituir el modelo de placas por defecto en la herramienta spaCR fijando `toxoplasma_plaque_v6` en la configuración, manteniendo compatibilidad con el detector de pocillos YOLO v4 y los formatos de máscara.
- **Automatización de laboratorio con Gel Doc y placas de laboratorio:** los campos de placas Gel Doc (F1 0,76) y de laboratorio (F1 0,90–0,91) muestran buen rendimiento, lo que permite acoplar el modelo a flujos de adquisición y análisis de alto contenido.
- **Control de calidad y validación de segmentaciones manuales:** comparar las máscaras generadas por el modelo con segmentaciones curadas usando AJI (0,752) y Dice (0,909) para detectar errores sistemáticos de anotación.
- **Filtrado y priorización de campos:** clasificar campos por carga de placas para asignar revisión manual solo a los casos dudosos, reduciendo el coste de producción en estudios de alto número de pocillos.

## Benchmarks y rendimiento
Resultados sobre el conjunto de test de 160 campos (21 sin placas, 6.182 placas curadas) frente al modelo base `cpsam_v2` en condiciones idénticas:

| Metrica | Este modelo (v6) | `cpsam_v2` (control) |
|---|---|---|
| Object F1 (IoU ≥ 0,5) | 0,768 | 0,294 |
| Boundary F1 (bordes a 2 px) | 0,781 | 0,303 |
| Precision | 0,777 | 0,557 |
| Recall | 0,760 | 0,200 |
| AJI | 0,752 | 0,249 |
| Dice | 0,909 | 0,414 |

Resultados por tamano de placa (diametro equivalente en pixeles originales):

| Tamano | Placas curadas | Recall v6 | Recall stock | Precision v6 | Precision stock | Object F1 v6 | Object F1 stock |
|---|---|---|---|---|---|---|---|
| Menos de 5 px | 729 | 0,43 | 0,06 | 0,50 | 0,17 | 0,47 | 0,09 |
| 5 a 10 px | 2.654 | 0,80 | 0,16 | 0,78 | 0,71 | 0,79 | 0,26 |
| 10 px o mas | 2.799 | 0,81 | 0,27 | 0,83 | 0,58 | 0,82 | 0,37 |
| Todos los tamanos | 6.182 | 0,76 | 0,20 | 0,78 | 0,56 | 0,77 | 0,29 |

Resultados por fuente (Object F1, v6 / stock):

| Fuente | Campos | Placas | Object F1 v6 | Object F1 stock |
|---|---|---|---|---|
| Figuras publicadas | 94 | 3.412 | 0,79 | 0,36 |
| Placas Gel Doc | 24 | 613 | 0,76 | 0,03 |
| Rondas previas de curacion | 13 | 803 | 0,67 | 0,36 |
| Placas de laboratorio (malnio) | 9 | 580 | 0,66 | 0,05 |
| Placas de laboratorio (patrick) | 7 | 433 | 0,91 | 0,31 |
| Placas de laboratorio (bigbean) | 6 | 279 | 0,90 | 0,31 |
| Gel Doc, placas nuevas | 6 | 42 | 0,28 | 0,00 |
| Segmentaciones previas | 1 | 20 | 0,77 | 0,00 |

Referencia adicional citada: `cpsam_v2` sobre píxeles nativos (diámetro 30, flujo 0,4, probabilidad de célula 0) alcanza Object F1 de 0,054. El archivo `qc/scorecard_vs_stock.json` contiene intervalos bootstrap al 95% agrupados, diferencias pareadas y conteos por fuente y tamano.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,2 GB, y el modelo base Cellpose-SAM se ejecuta típicamente en GPU de consumo, pero no hay cifras publicadas específicas para v6.
- GPU recomendadas: no disponible. Dado el backbone SAM y el tamaño de los tensores de entrada (lado mayor 1500 px), se recomienda al menos una GPU con memoria suficiente para SAM-base o superior, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: Cellpose y spaCR (flujo nativo del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles. El número de iteraciones de inferencia se fija como `max(200, ceil(200 × scale))`, lo que puede afectar al tiempo de cómputo en imágenes muy ampliadas, pero no se aportan medidas.

## Comparativa con modelos similares
| Modelo | Tipo | Object F1 (mismo test) | Licencia | Estado |
|---|---|---|---|---|
| `toxoplasma-plaque-segmentation-cpsam-v6` | Ajuste fino Cellpose-SAM para placas de *Toxoplasma* | 0,768 | CC-BY-4.0 | Disponible |
| `cpsam_v2` (mouseland/cellpose-sam) como control | Cellpose-SAM base, sin ajuste en placas | 0,294 | No disponible en la información | Disponible | 
| `toxoplasma_plaque_v9` | Versión posterior que sustituye a v6 en spaCR | No disponible | No disponible en la información | Sustituye a v6 desde 2026-11-10 |
| `cpsam_v2` sobre píxeles nativos | Cellpose-SAM base con parámetros por defecto | 0,054 | No disponible en la información | Disponible |

No se han identificado otros modelos específicos para segmentación de placas de *Toxoplasma* en la información disponible.

## Limitaciones y advertencias
- El rendimiento en dominios nuevos es bajo: en "Gel Doc, placas nuevas" el Object F1 cae a 0,28 con precisión 0,24, lo que indica mala generalización a fuentes no representadas en entrenamiento.
- Las placas muy pequeñas (menos de 5 px) siguen siendo difíciles: recall 0,43 y precisión 0,50, con F1 0,47, aunque muy superiores al control.
- El checkpoint distribuido (época 100) no es el de mejor validación (época 25, 0,673), por lo que puede haber margen de mejora o regresión respecto al mejor punto de validación.
- El modelo requiere el preprocesado exacto de spaCR (recorte, redimensionado `side:1500,maxfactor:6`, escalado por percentiles 1/99 y parámetros Cellpose -0,5 / 0,4); usar los pesos sobre píxeles nativos degrada el rendimiento drásticamente (Object F1 0,054 en el control).
- El modelo está ligado al detector de pocillos YOLO v4 de spaCR; los cambios en ese detector o en la definición de pocillo pueden afectar a la máscara final.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribución al autor.
- Riesgo de sesgo hacia los dominios sobre-representados (figuras publicadas y placas de laboratorio específicas); el rendimiento en rondas previas de curación (F1 0,67) y placas de laboratorio `malnio` (F1 0,66) es notablemente menor que en `patrick` (0,91) o `bigbean` (0,90).
- No hay datos publicados de sesgo demográfico ni de robustez a variaciones de tinción o iluminación fuera de las fuentes citadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-plaque-segmentation-cpsam-v6
- Modelo base `cpsam_v2`: https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
- Archivos internos citados en la model card: `training/preprocess.json`, `training/normalize.py`, `training/run_config.json`, `qc/scorecard_vs_stock.json`
