# allisoneto/bacteria-forecast-v1.5

## Resumen

`allisoneto/bacteria-forecast-v1.5` es un repositorio de modelos de predicción de crecimiento de colonias bacterianas, no un modelo de lenguaje. Lo publica el usuario `allisoneto` en Hugging Face y forma parte del proyecto `ajpiano12/virtual-embryo`, construido en el commit `0c696ac` (merge del PR 136). La tarea consiste en, dada una secuencia de tres fotogramas de una colonia en crecimiento (posiciones y contornos celulares), predecir la posición de las células una o dos rondas de división más adelante. El split de evaluación se denomina `main-v1.5`.

El resultado principal del autor es contraintuitivo: ningún método aprendido supera de forma clara a la línea base "copiar y crecer" en especies no vistas (held-out), mientras que todos los métodos aprendidos sí la superan en películas no vistas de las especies de entrenamiento (test). El repositorio incluye los pesos, las decisiones congeladas, las puntuaciones por ventana y el resumen (`summary.json`).

El modelo se distribuye con licencia `other` / `none-stated`, tamaño de repositorio de 0,2 GB, cero descargas y cero likes en el momento de la consulta. No es un modelo de propósito general: es un artefacto de investigación científica con un pipeline muy específico (`population-forecast`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de métodos: difusión count-first, flow ranking, autoencoder de conjuntos, difusión de conjuntos de puntos, branching flows, cross-attention flow, ports de ECF-TI y SDE-TI) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: 3 fotogramas de colonia; horizonte: 1 o 2 rondas de división) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de datos científicos, no lingüístico) |
| Licencia | `other` con `license_name: none-stated` |
| Formato de pesos | No disponible (repositorio de 0,2 GB; pesos bajo `frozen/` según la model card) |

## Arquitectura y entrenamiento

El repositorio agrupa varios métodos de predicción de colonias, no una única red. Entre ellos figuran difusión count-first, flow ranking, autoencoder de conjuntos, difusión de conjuntos de puntos, branching flows y cross-attention flow, además de ports de los modelos ECF-TI y SDE-TI de Anand como filas experimentales. Cada método se seleccionó dos veces sobre las mismas ejecuciones: la pista A usó energía de validación por célula observada y la pista B usó energía de kernel de validación, que evalúa conjuntamente recuento y colocación. Los anchos explorados fueron 64, 32 y 16, con longitudes de entrenamiento crecientes y checkpoints a longitudes duplicadas.

Los datos de entrenamiento son ventanas del split `main-v1.5`, opcionalmente aumentadas con copias rotadas, reflejadas y re-temporalizadas. La validación usa películas no vistas de las especies de entrenamiento y sirvió para fijar todas las decisiones (datos, ancho y longitud). Test y held-out se puntuaron una sola vez, después de congelar las elecciones en `frozen/` y commitearlas a git. El held-out comprende tres especies nunca vistas en entrenamiento: Vibrio, cianobacterias y *P. aeruginosa* de superficie. La ponderación por dataset es proporcional a la raíz cuadrada del número de ventanas, recortada entre la mitad y el doble de una cuota igual; los datasets con menos de 5 ventanas reciben peso 0, por lo que test descansa sobre 5 de sus 9 datasets.

## Capacidades

- Predicción de posiciones y contornos celulares una o dos rondas de división hacia adelante a partir de tres fotogramas de entrada.
- Modelado de crecimiento de colonias bacterianas con geometría de puntos y contornos (point clouds).
- Evaluación probabilística mediante energy score por célula observada y energía de kernel.
- Soporte de varias especies: entrenamiento en las especies del split `main-v1.5` y evaluación en tres especies held-out.
- Ports experimentales de modelos de la literatura (ECF-TI y SDE-TI).
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de texto, visión o audio en el sentido habitual de un LLM.

## Casos de uso

- Investigación en biología computacional: estudiar la dinámica de crecimiento de colonias y comparar modelos generativos frente a líneas base físicas en condiciones controladas.
- Análisis de imágenes de microscopía time-lapse: dado un seguimiento celular de tres fotogramas, anticipar la configuración espacial en la siguiente ronda de división para planificar experimentos.
- Benchmarking de métodos generativos sobre datos biológicos: el repositorio ofrece puntuaciones por ventana y un protocolo de selección congelado que sirve como referencia reproducible para nuevos métodos.
- Docencia y divulgación: ilustrar cómo se comparan modelos aprendidos con líneas base triviales y físicas usando intervalos de bootstrap pareados.
- Validación de pipelines de forecasting: el formato `population-forecast` y los ficheros `scores/per_window.csv.gz` permiten integrar la evaluación en herramientas propias.
- Estudio de generalización entre especies: analizar por qué los métodos aprendidos rinden mejor en test que en held-out y qué especies dominan las diferencias (por ejemplo, *P. aeruginosa* aporta la mayor parte de la ganancia de la física ajustada).
- Reproducibilidad de resultados: reconstruir las tablas del artículo a partir de `summary.json` y los pesos congelados.

## Benchmarks y rendimiento

Resultados del horizonte corto (1 ronda de división), energy score por célula observada (menor es mejor), media de 3 semillas. Las diferencias son pareadas contra "copy and grow" con intervalos de bootstrap agrupado al 95 %.

| Fila | Pista | Datos, ancho, updates | Held-out | Held-out menos copy and grow | Test | Test menos copy and grow |
|---|---|---|---|---|---|---|
| copy and grow | referencia | ninguno | 0,739 | — | 1,745 | — |
| copy last frame | referencia | ninguno | 0,806 | +0,07 [-0,01, +0,30] | 1,852 | +0,11 [-0,06, +0,23] |
| fitted colony physics | referencia | ninguno | 0,647 | -0,09 [-0,32, -0,01] | 1,317 | -0,43 [-0,74, -0,25] |
| fitted colony physics, outlines visible | referencia | ninguno | 0,572 | -0,17 [-0,57, +0,04] | 0,934 | -0,81 [-1,40, -0,46] |
| copy and grow with physics growth spread | referencia | ninguno | 0,727 | -0,01 [-0,11, +0,03] | 1,558 | -0,19 [-0,32, -0,12] |
| ECF-TI receta de Anand | fila lateral | receta fija | 0,742 | +0,00 [-0,50, +0,20] | 0,976 | -0,77 [-1,55, -0,31] |
| count-first diffusion | A | v1.5, 64, 4.000 | 1,444 | +0,70 [+0,12, +1,51] | 1,378 | -0,37 [-0,86, -0,10] |
| count-first diffusion | B | aumentado, 64, 4.000 | 1,689 | +0,95 [+0,21, +1,70] | 1,325 | -0,42 [-0,93, -0,14] |
| ranked flow | A = B | aumentado, 64, 2.000 | 1,450 | +0,71 [+0,01, +1,40] | 1,259 | -0,49 [-0,94, -0,22] |
| set autoencoder | A | v1.5, 64, 125 | 1,445 | +0,71 [+0,12, +1,41] | 1,353 | -0,39 [-0,92, -0,07] |
| set autoencoder | B | v1.5, 32, 250 | 1,497 | +0,76 [+0,14, +1,47] | 1,373 | -0,37 [-0,88, -0,06] |
| point set diffusion | A | aumentado, 32, 8.000 | 1,907 | +1,17 [-0,14, +1,64] | 1,139 | -0,61 [-1,26, -0,25] |
| point set diffusion | B | aumentado, 32, 16.000 | 2,233 | +1,49 [-0,14, +2,06] | 1,159 | -0,59 [-1,23, -0,21] |
| branching flows | A | aumentado, 64, 32.000 | 4,503 | +3,76 [-0,19, +5,59] | 1,009 | -0,74 [-1,44, -0,31] |
| branching flows | B | aumentado, 32, 32.000 | 3,764 | +3,02 [-0,20, +4,32] | 1,054 | -0,69 [-1,36, -0,28] |
| cross-attention flow | A | aumentado, 64, 4.000 | 1,803 | +1,06 [-0,12, +1,85] | 1,219 | -0,53 [-1,15, -0,14] |
| cross-attention flow | B | aumentado, 32, 8.000 | 1,763 | +1,02 [-0,11, +1,74] | 1,294 | -0,45 [-0,94, -0,12] |
| ECF-TI (port experimental) | A = B | v1.5, 16, 250 | 0,704 | -0,03 [-0,62, +0,25] | 0,960 | -0,79 [-1,42, -0,45] |
| SDE-TI (port experimental) | A = B | v1.5, 16, 500 | 0,758 | +0,02 [-0,58, +0,33] | 0,989 | -0,76 [-1,40, -0,38] |

El horizonte largo y las puntuaciones secundarias están en `summary.json` y `scores/per_window.csv.gz`. Los intervalos no incluyen el ruido entre semillas y no hay corrección por comparaciones múltiples.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio pesa 0,2 GB, lo que sugiere pesos ligeros, pero no se publican requisitos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la librería declarada es `population-forecast`, sin integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bacteria-forecast-v1.5 | Conjunto de métodos de forecasting de colonias | No disponible | 3 fotogramas de entrada | `other` / `none-stated` | Hugging Face |
| ECF-TI (Anand) | Modelo de forecasting celular | No disponible | No disponible | No disponible | Port experimental incluido en el repo |
| SDE-TI (Anand) | Modelo de forecasting celular | No disponible | No disponible | No disponible | Port experimental incluido en el repo |
| Fitted colony physics | Línea base física | No aplica | No aplica | No disponible | Incluida como referencia en el repo |

No se dispone de comparativas con otros modelos de forecasting de colonias bacterianas fuera de las filas incluidas en la propia model card.

## Limitaciones y advertencias

- Ningún método aprendido supera de forma clara a "copy and grow" en held-out (especies no vistas); los intervalos de confianza son anchos y frágiles porque solo hay 3 datasets held-out.
- El held-out no está equilibrado: *P. aeruginosa* aporta 20 de las 195 ventanas pero el 20 % del peso; Vibrio y cianobacterias contribuyen poco.
- Los datasets con menos de 5 ventanas reciben peso 0, de modo que test se apoya en 5 de sus 9 datasets.
- Los intervalos no incluyen el ruido entre semillas y no hay corrección por comparaciones múltiples, lo que aumenta el riesgo de falsos positivos.
- La licencia es `other` con `none-stated`: no hay permiso explícito para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque el modelo no es lingüístico; los riesgos son de validez científica y de generalización entre especies.
- El repositorio no documenta formatos de pesos, requisitos de hardware ni pipelines de inferencia estándar, lo que dificulta su reutilización directa.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/allisoneto/bacteria-forecast-v1.5
- Repositorio del proyecto: https://github.com/ajpiano12/virtual-embryo
- Commit de construcción: `0c696ac` (merge del PR 136)
