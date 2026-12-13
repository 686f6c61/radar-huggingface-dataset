# knoveleng/ICAD

## Resumen

ICAD (In-Context Anomaly Detector) es un modelo de deteccion de anomalias en series temporales desarrollado por knoveleng (Quy-Anh Dang y Chris Ngo), presentado en el articulo "Normal Is Relative: Time-Series Anomaly Detection as In-Context Comparison" (arXiv pendiente de publicacion). A diferencia de los enfoques clasicos que requieren ajustar un detector por serie o por sistema, ICAD plantea la deteccion como una comparacion en contexto: un transformer lee una ventana de consulta junto con una ventana de referencia de datos normales de la misma serie y devuelve, para cada punto de la consulta, la probabilidad de que sea anomalo.

El modelo tiene 2,7 millones de parametros (2.687.048 exactamente), una arquitectura transformer tipo patch con patch de 8, anchura 192, 6 capas y 6 cabezas. Se entrena una sola vez, exclusivamente con series sinteticas generadas a partir de un prior que modela tanto las anomalias como la forma en que los benchmarks las etiquetan. En inferencia no se ajusta nada al sistema objetivo: las ventanas de referencia se extraen del prefijo libre de anomalias de la propia serie.

El repositorio contiene los cuatro modelos cuya media constituye la entrada principal del articulo (ICAD), entrenados con distintas semillas y priors. Es relevante porque demuestra que un detector de muy bajo coste (0,33-0,37 horas de GPU en una RTX 4090 por ejecucion) y entrenado solo con datos sinteticos puede superar a metodos especializados en varios benchmarks de referencia, sin necesidad de reentrenamiento por dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo patch (patch 8, anchura 192, 6 capas, 6 cabezas) |
| Parametros totales | 2.687.048 por modelo (4 modelos en el repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`ckpt.pt`) con configuracion resuelta |

## Arquitectura y entrenamiento

ICAD es un transformer encoder de tipo patch aplicado a series temporales univariadas por canal. Cada ventana se divide en parches de 8 puntos y se proyecta a una anchura de 192, procesada por 6 capas con 6 cabezas de atencion. El modelo recibe conjuntamente una ventana de consulta y una ventana de referencia de datos normales de la misma serie, y emite una probabilidad por punto de la consulta. La salida se calibra por canal y se combina entre canales en el pipeline de inferencia.

El entrenamiento es completamente sintetico: las muestras se generan al vuelo a partir de un prior que modela anomalias y sus etiquetas. El prior principal (`p9c`) incluye margenes de etiqueta de 1 a 128 puntos y outliers puntuales frecuentes; el prior `p12a` anade actividad intermitente. Cada ejecucion consta de 64.000 pasos con batch 256, lo que supone 0,33-0,37 horas de GPU en una RTX 4090. Los cuatro modelos del repositorio son `p9c` (semilla 0, que es tambien ICAD-1), `p9c_s1` (semilla 1), `p9c_s2` (semilla 2) y `p12a` (semilla 0). No se usa RLHF ni datos reales en ninguna fase.

La innovacion principal es el planteamiento de comparacion en contexto: el detector no aprende la distribucion normal de un sistema concreto, sino a comparar una consulta con una referencia normal. Ademas, el articulo introduce dos reglas de inferencia "join-aware" (ICAD-J) que corrigen falsos positivos en ventanas que cruzan la union entre el prefijo y los datos posteriores.

## Capacidades

- Deteccion de anomalias en series temporales univariadas por canal, con salida de probabilidad por punto.
- Aprendizaje en contexto (in-context learning): la referencia normal se aporta en la propia entrada, sin ajuste de parametros.
- Funcionamiento zero-shot sobre series no vistas durante el desarrollo.
- Entrenamiento exclusivamente con datos sinteticos, sin dependencia de datos reales etiquetados.
- Soporte de multiples resoluciones en el pipeline de inferencia.
- Calibracion por canal y combinacion de canales para series multivariadas.
- Modo join-aware (ICAD-J) mediante dos reglas post-hoc de inferencia.
- No dispone de tool calling, capacidades de agente, vision, audio ni generacion de texto.

## Casos de uso

- Monitorizacion de infraestructura IT: ICAD puede detectar picos y desviaciones en metricas de servidores (CPU, latencia, trafico) usando como referencia el prefijo historico limpio de cada serie, sin entrenar un modelo por servicio.
- Deteccion de fraude en transacciones: al comparar cada ventana de transacciones recientes con una referencia de comportamiento normal del mismo usuario, el modelo senala puntos anomalos con una probabilidad calibrada.
- Mantenimiento predictivo industrial: sobre sensores de maquinaria (vibracion, temperatura, presion), el detector compara la ventana actual con el periodo de funcionamiento normal registrado al inicio de la serie.
- Monitorizacion de sistemas ciberfisicos y redes: los datasets TEP, HAI y MetroPT del repositorio corresponden a procesos quimicos, seguridad industrial y compresores de metro, escenarios donde el prefijo limpio suele estar disponible.
- Analisis de series financieras: deteccion de regimenes anomalos en precios o volumenes comparando contra una ventana de referencia estable, con la ventaja de no requerir reentrenamiento por activo.
- Investigacion en deteccion de anomalias: el modelo sirve como baseline reproducible y de bajo coste (menos de 0,4 horas de GPU por ejecucion) para comparar metodos en TSB-AD, mTSBench o TAB.
- Despliegue en entornos con recursos limitados: con 2,7 millones de parametros, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU para inferencia por lotes.

## Benchmarks y rendimiento

Resultados publicados en la model card: VUS-PR medio por serie, con una unica configuracion congelada antes de la evaluacion.

| Modelo | TSB-AD-U (350) | TSB-AD-M (180) | mTSBench (344) | TAB-U (184) | TAB-M (47) |
|---|---|---|---|---|---|
| ICAD-1 | 0.694 | 0.582 | 0.490 | 0.707 | 0.377 |
| ICAD (media de 4) | 0.718 | 0.598 | 0.508 | 0.718 | 0.361 |
| ICAD-J (post-hoc) | 0.722 | 0.602 | 0.522 | 0.719 | 0.506 |
| Mejor otro metodo de la tabla principal | 0.678 (CHARM) | 0.539 (CHARM) | 0.423 (AxonAD) | 0.571 (Syntropic) | 0.526 (AxonAD) |

En PATH (track PA), dataset no usado durante el desarrollo, las reglas join-aware elevan el VUS-PR medio de 0,463 (ICAD) a 0,632 (ICAD-J). Los intervalos de confianza, tests pareados y el resto de baselines estan en el articulo, pendiente de publicacion en arXiv.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por modelo (2,7 millones de parametros en precision completa ocupan aproximadamente 11 MB de pesos; el resto corresponde a activaciones y buffers del pipeline).
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una RTX 4090.
- Cabe en cualquier GPU consumer, incluidas GTX 1060 o superiores, y en CPU para inferencia por lotes.
- Opciones de despliegue: el codigo oficial (github.com/knoveleng/icad) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles de forma explicita; el coste de entrenamiento documentado es de 0,33-0,37 horas de GPU en una RTX 4090 por ejecucion de 64.000 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | VUS-PR TSB-AD-U | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICAD | 2,7 M (x4) | In-context, solo sintetico | 0.718 | MIT | Hugging Face + GitHub |
| CHARM | no disponible | no disponible | 0.678 | no disponible | baseline del articulo |
| AxonAD | no disponible | no disponible | no disponible (0.423 en mTSBench) | no disponible | baseline del articulo |
| Syntropic | no disponible | no disponible | 0.571 | no disponible | baseline del articulo |

Los detalles de parametros y licencias de los baselines no se incluyen en la informacion disponible; consultar el articulo para la comparacion completa.

## Limitaciones y advertencias

- Asume que el prefijo libre de anomalias y los datos posteriores forman una grabacion continua; si el prefijo es una grabacion separada y el test es corto (TAB-M, PATH), las ventanas que cruzan la union generan falsos positivos. Las reglas de ICAD-J mitigan este problema.
- El modelo puntua un canal cada vez; la estructura entre canales solo entra a traves de la combinacion de puntuaciones por canal.
- Entrenado exclusivamente con datos sinteticos: el prior puede no cubrir todos los patrones de anomalia del mundo real.
- No es un modelo linguistico: no procesa texto ni soporta tool calling, agentes ni vision.
- Riesgo de calibracion deficiente en series con regimenes no estacionarios o cambios de distribucion no representados en el prior.
- Licencia MIT, que permite uso comercial, pero el articulo esta pendiente de publicacion (arXiv: TODO), por lo que la validacion independiente es limitada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de adopcion practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knoveleng/ICAD
- Modelo destilado ICAD-D: https://huggingface.co/knoveleng/ICAD-D
- Codigo oficial: https://github.com/knoveleng/icad
- Dataset PATH: https://huggingface.co/datasets/knoveleng/path-tsad
- Dataset CARE-to-Compare: https://huggingface.co/datasets/knoveleng/care-to-compare-tsad
- Dataset MetroPT: https://huggingface.co/datasets/knoveleng/metropt-tsad
- Dataset HAI: https://huggingface.co/datasets/knoveleng/hai-tsad
- Dataset TEP: https://huggingface.co/datasets/knoveleng/tep-tsad
