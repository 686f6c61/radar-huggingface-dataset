# DHDRL/poincare-hyper

## Resumen

`DHDRL/poincare-hyper` es un paquete de módulos en PyTorch para aprendizaje de representaciones sobre geometrías no euclídeas: espacio euclídeo, bola de Poincaré y kappa-stereographic (hiperbólico), esférico y geometrías producto. Lo publica el usuario DHDRL bajo licencia Apache 2.0 y no es un modelo de lenguaje generativo, sino una librería de investigación con cabezales de clasificación y predicción (gated y residual-gated euclídeo-hiperbólico-esférico), curvatura aprendible y utilidades de evaluación emparejada.

Su relevancia está en el sesgo inductivo geométrico aplicado a jerarquías biológicas y datos científicos: los experimentos publicados en la model card comparan brazos con el mismo número de parámetros (unos 51.600) en geometría euclídea frente a bola de Poincaré, y reportan ventajas de Poincaré en generalización a nodos jerárquicos no vistos en cuatro de seis benchmarks (familias de reacción ORD, scaffolds NMR de ShiftML3, modos de desintegración de JetClass-II y clados no vistos de AFDB). El repositorio ocupa 0,7 GB e incluye código, tests unitarios y resultados agregados de benchmarks v1 (sin datasets ni checkpoints).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Módulos de red neuronal en PyTorch con geometrías de representación múltiples (euclídea, bola de Poincaré, kappa-stereographic, esférica y producto); no es un transformer ni un LLM |
| Parámetros totales | No disponible como cifra única; los brazos emparejados del estudio Ring F5.3-G4.1 tienen 51.623-51.628 parámetros |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: no es un modelo autoregresivo de secuencias de texto) |
| Tipos de cuantización | No disponible; los entrenamientos y benchmarks se ejecutan en `float64` |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; no se publican checkpoints, solo módulos de código PyTorch (`src/`, `scripts/`, `tests/`) |

## Arquitectura y entrenamiento

El paquete agrupa grupos de módulos denominados Ring D, Ring E, Ring F, Ring F5, Ring F5.3, Ring F5.3-R, Ring F5.3-G, Ring F5.3-G2, Ring F5.3-G3, Ring F5.3-G3.1, Ring F5.3-G4 y Ring F5.3-G4.1, además de los trainers de Ring B, Ring B1 y Ring C que los módulos posteriores importan. Incluye cabezales gated y residual-gated euclídeo-hiperbólico-esféricos, curvatura aprendible por capa o módulo, y utilidades de evaluación emparejada. El código se reparte en `src/` (modelo, geometría, entrenamiento y evaluación), `scripts/` (runners de línea de comandos y preparación de datasets) y `tests/`.

El entrenamiento documentado se organiza en dos bloques. El estudio Ring F5.3-G4.1 compara 4 brazos con parámetros emparejados, 30 semillas emparejadas y 4.800 pasos en `float64`, evaluados en 31 biosamples vistos y 6 de validación no vistos (Pearson ≈ 0,79 en todos los brazos). El benchmark suite v1 compara seis benchmarks pre-registrados en `float64` a anchura 36 con brazos euclídeo (E36), bola de Poincaré (P36), esférico (S36), curvatura mixta (MC36) y un baseline de propagación en grafo (GNN36); cada ejecución de Stage 2 usó 20 semillas emparejadas (201-220) y 2.000 pasos, con controles de destrucción de jerarquía (rewiring que preserva grado, aplanado, eliminación de aristas padre-hijo y control con mezcla temporal en SuryaBench). La prueba primaria es un Wilcoxon bilateral emparejado de P36 frente a E36 sobre nodos jerárquicos reservados, que nunca se abrieron durante el desarrollo.

## Capacidades

- Aprendizaje de representaciones jerárquicas en bola de Poincaré, kappa-stereographic, esférico, euclídeo y geometrías producto.
- Cabezales de predicción gated y residual-gated que combinan geometrías euclídea, hiperbólica y esférica.
- Curvatura aprendible (por módulo o capa) para ajustar la geometría a la jerarquía de los datos.
- Predicción espacio-temporal (benchmark de viento solar SuryaBench) y regresión con métricas Pearson/RMSE.
- Tareas de clasificación y recuperación evaluadas con mAP sobre jerarquías con nodos reservados.
- Aprendizaje continuo y módulos de reinforcement learning (etiquetas de la model card; sin detalle adicional disponible).
- Aprendizaje informado por física (physics-informed machine learning) y modelado de PDE según las etiquetas declaradas.
- Evaluación emparejada reproducible: tests de Wilcoxon, intervalos bootstrap a nivel de biosample y corrección de Holm.
- Suite de tests unitarios con `pytest`, en su mayoría sobre datos sintéticos generados.

## Casos de uso

- Predicción espacio-temporal de viento solar: el módulo SuryaBench permite entrenar y evaluar brazos de geometría con controles de mezcla temporal; útil como banco de pruebas para series físicas con estructura jerárquica.
- Clasificación de familias de reacción química: el benchmark ORD mostró una ventaja de Poincaré de +0,1233 mAP sobre E36 en jerarquías no vistas (20/20 semillas), lo que lo hace adecuado para anotar familias de reacciones poco representadas.
- Asignación de scaffolds en RMN: el benchmark ShiftML3 obtuvo +0,1654 mAP con P36 frente a E36 sobre scaffolds reservados, aplicable a cribado de estructuras con esqueletos novedosos.
- Etiquetado de modos de desintegración en física de partículas: JetClass-II reportó +0,0902 mAP con P36, útil para pipelines de clasificación de jets con clases jerárquicas raras.
- Anotación taxonómica y paleobiológica: la etiqueta `paleobiology` y el benchmark AFDB (clados no vistos, +0,00153 de Pearson por orden) apuntan a tareas de asignación de clados donde la jerarquía es el eje principal del problema.
- Análisis de redes de orgánulos (BioGRID + HPA): el benchmark correspondiente no mostró ventaja significativa (p = 0,956), por lo que sirve como caso de control negativo para decidir cuándo la geometría hiperbólica no aporta.
- Estudio metodológico de sesgo inductivo geométrico: el paquete permite reproducir comparaciones emparejadas con 20-30 semillas, tests de Wilcoxon y bootstrap, útil para investigar generalización fuera de distribución en datos biológicos.

## Benchmarks y rendimiento

Resultados del benchmark suite v1 (validación, 20 semillas emparejadas, diferencia media P36 − E36 salvo la fila de SuryaBench):

| Benchmark | Métrica primaria | Diferencia media | Victorias P36 | Wilcoxon p | Confirmado |
|---|---|---:|---:|---:|---|
| SuryaBench viento solar | RMSE E36 − RMSE P36 (km/s; P36 RMSE 62,49 frente a 60,93) | -1,556 | 5/20 | 0,0037 | No (mejor E36) |
| BioGRID + HPA red de orgánulos | mAP, jerarquía no vista | +0,000196 | 10/20 | 0,956 | No |
| ORD familias de reacción | mAP, jerarquía no vista | +0,1233 | 20/20 | 1,9e-6 | Sí |
| ShiftML3 scaffolds NMR | mAP, jerarquía no vista | +0,1654 | 20/20 | 1,9e-6 | Sí |
| CERN JetClass-II modos de desintegración | mAP, jerarquía no vista | +0,0902 | 20/20 | 1,9e-6 | Sí |
| AFDB clado no visto | Pearson por orden, clado no visto / familia vista | +0,00153 | 20/20 | 1,9e-6 | Sí (efecto pequeño) |

Estudio Ring F5.3-G4.1 (4.800 pasos, `float64`, 30 semillas emparejadas):

| Brazo | Parámetros | Pearson biosamples vistos (31) | Pearson validación no vista (6) |
|---|---:|---:|---:|
| `G4_1_A_E36` | 51.623 | 0,794205 | 0,791494 |
| `G4_1_B_P36` | 51.624 | 0,793940 | 0,792662 |
| `G4_1_C_NB_RES_EHS` | 51.628 | 0,793884 | 0,791866 |
| `G4_1_D_NB_RES_E36` | 51.628 | 0,793903 | 0,791815 |

Comparaciones emparejadas sobre los 6 biosamples no vistos: primaria `C − D` con media +0,000050, mediana +0,000052, 18/30 semillas, Wilcoxon bilateral p = 0,440 e intervalo bootstrap del 95 % [-0,000118, +0,000224] (`NOT_CONFIRMED`); secundaria `B − A` con media +0,001168, mediana +0,001242, 21/30 semillas, p = 0,0076 y p ajustada de Holm 0,038, intervalo bootstrap [+0,000437, +0,001877]. En los 31 biosamples vistos no hay diferencias significativas (`B − A` = -0,000264, p = 0,490).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra cerrada; los módulos documentados rondan los 51.600 parámetros en `float64` (del orden de cientos de kilobytes de pesos), por lo que la memoria depende del tamaño del dataset y del lote, no del modelo.
- GPU recomendadas: no disponible; con esa escala de parámetros cualquier GPU NVIDIA consumer reciente (RTX 3060 o superior) es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen; el cuello de botella es la carga de datos jerárquicos, no los pesos.
- Opciones de despliegue: no hay checkpoints ni servidores de inferencia preparados; el uso previsto es ejecutar los runners de `scripts/` en Python 3.10 o superior con `torch`, `numpy` y `scipy`, y validar con `python -m pytest -q tests`.
- Latencia y throughput estimados: no disponibles. El entrenamiento de referencia son 4.800 pasos en `float64` por brazo con 30 semillas emparejadas, y 2.000 pasos por semilla en el benchmark v1.

## Comparativa con modelos similares

| Aspecto | DHDRL/poincare-hyper | geoopt | hypll | torch_geometric (GNN base) |
|---|---|---|---|---|
| Tipo | Paquete de módulos y benchmarks jerárquicos | Librería de optimización en variedades (Poincaré, esférico, etc.) | Librería de capas hiperbólicas en PyTorch | Framework de redes en grafo |
| Parámetros | 51.623-51.628 (brazos de referencia) | No aplica (librería) | No aplica (librería) | No aplica (framework) |
| Contexto | No aplica (no es secuencial de texto) | No aplica | No aplica | No aplica |
| Rendimiento | Resultados publicados en 6 benchmarks (mAP, Pearson, RMSE) con tests emparejados | No disponible | No disponible | No disponible |
| Licencia | Apache 2.0 | MIT | MIT | MIT |
| Disponibilidad | Hugging Face (código y resultados agregados, sin pesos) | PyPI/GitHub | PyPI/GitHub | PyPI/GitHub |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene tokenizador, ni ventana de contexto de texto, ni capacidades multilingües; la etiqueta de idiomas figura como no disponible porque no aplica.
- No se publican datasets, checkpoints ni salidas de entrenamiento, salvo las métricas y estadísticas agregadas de `benchmarks_v1/*/results/`; cualquier uso en producción exige entrenar desde cero.
- Varios tests unitarios requieren ficheros de manifiesto, resultados previos o datasets preparados que no están en el paquete y fallarán en una ejecución limpia.
- Los 6 biosamples no vistos del estudio Ring F5.3-G4.1 son una partición de desarrollo/validación, no un conjunto de test final intacto, y los tests por semilla miden variabilidad de entrenamiento sobre un conjunto fijo de biosamples, no replicación biológica independiente.
- El diseño v1 es de embeddings estáticos: los nodos jerárquicos reservados no reciben señal directa de entrenamiento, por lo que los benchmarks miden parcialmente transferencia de embeddings; está planificado un estudio inductivo v2 no incluido en esta versión.
- En SuryaBench la geometría euclídea superó a Poincaré (RMSE 60,93 frente a 62,49; p = 0,0037), y en BioGRID + HPA la diferencia fue nula (p = 0,956): no hay garantía de que la geometría hiperbólica ayude en cualquier dominio.
- La ventaja de la geometría de Poincaré sobre la euclídea en validación no vista (+0,001168 de Pearson) es pequeña en magnitud; el mecanismo EHS residual norm-bounded no se confirmó (p = 0,440).
- La model card está truncada en la sección del benchmark v1, por lo que parte de las conclusiones detalladas no está disponible en la información suministrada.
- Riesgo de uso indebido: los resultados corresponden a benchmarks controlados; extrapolar a descubrimiento biológico real requiere particiones de test no manipuladas y predicciones biológicas novedosas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DHDRL/poincare-hyper
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog, demo o repositorio adicional: no disponibles en la información proporcionada.
