# gatilin/Kinesis-JEPA-v3

## Resumen

Kinesis-JEPA v3 es un modelo de mundo (world model) accion-condicionado para robotica y IA encarnada, desarrollado por el usuario gatilin sobre el proyecto Kinesis. Se trata de un modelo de 11,76 millones de parametros con representaciones latentes de 384 dimensiones, disenado para unificar dominios heterogeneos de simulacion y robots reales en un unico espacio latente compartido (cross-embodiment).

Frente a su predecesor de dominio unico (5,93M de parametros, 256-D), v3 escala a 78.893 frames procedentes de 7 dominios: cuatro conjuntos de robots reales (DROID, Austin BUDS, UTokyo xArm y Taco Play, con brazos Franka Panda y xArm) y tres suites de simulacion (LIBERO 40, Meta-World MT50 y LIBERO MPC). El modelo predice dinamica latente y chunks de acciones de 16 pasos a partir de embeddings visuales DINOv2, propiocepcion estandarizada y embeddings de dominio.

Su relevancia actual radica en el enfoque JEPA (Joint Embedding Predictive Architecture) aplicado a robotica: en lugar de reconstruir pixeles, aprende a predecir representaciones latentes futuras, lo que reduce el coste computacional y facilita la transferencia sim2real. La inclusion de un checkpoint con regularizacion contrastiva (InfoNCE sobre desplazamientos de accion) que duplica el rango efectivo de las representaciones lo convierte en una base interesante para investigacion en control visuomotor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con encoder espacial cross-view, predictor de dinamica latente con BPTT multi-rate y cabeza tangencial ZT-CTA |
| Parametros totales | 11.755.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de rollout de 16 pasos de accion; BPTT 4x4) |
| Tipos de cuantizacion | no disponible (pesos exportados en F32) |
| Idiomas soportados | no disponible (modelo visuomotor, no linguistico; acepta embeddings de texto de 768-D) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y safetensors (F32) |

## Arquitectura y entrenamiento

El modelo combina un encoder espacial cross-view (`CrossViewSpatialEncoder`) que divide embeddings duales de DINOv2 de 896-D en dos flujos, Exo (448-D) y Wrist (448-D), fusionados mediante una compuerta aprendible; a esto se suma propiocepcion estandarizada por dominio (16-D) y embeddings de dominio (`num_domains=8`). Sobre esa representacion opera un predictor de dinamica latente con rollout BPTT 4x4 que unifica frecuencias de control de 5, 10, 15 y 20 Hz mediante la codificacion de dominio y `log(dt)`, mas un residuo de un paso. Completan la arquitectura una cabeza tangencial ZT-CTA de 384-D (`fiber_rank=24`) y un actor `IntentChunkActorV3` que genera chunks de accion de 16 pasos.

El entrenamiento se realizo sobre 78.893 frames de 7 dominios (4 reales y 3 de simulacion) en dos etapas (balanced y adapt), con un encoder objetivo EMA y regularizacion isotropica sample-Gram (`spread_loss`) para evitar el colapso de representaciones dentro de cada dominio. La innovacion principal del checkpoint por defecto (`v3_contrast.pt`) es la adicion de InfoNCE sobre desplazamientos de accion (`displacement_nce`), que contrasta desplazamientos latentes predichos frente a secuencias de accion incorrectas del mismo estado inicial. Segun la model card, esto duplica el rango efectivo en robot real (9,44 a 18,90), multiplica por 2,15 el de simulacion (4,65 a 10,02) y eleva por 4,6 el coseno de desplazamiento contrafactual a 16 pasos (0,0334 a 0,1535).

## Capacidades

- Prediccion de dinamica latente accion-condicionada en un espacio compartido entre dominios reales y de simulacion.
- Generacion de chunks de accion de 16 pasos (`predict_action_chunk`) a partir de vision, propiocepcion y embeddings de texto.
- Codificacion de estado latente (`encode`) de 384 dimensiones para planificacion o control aguas abajo.
- Fusión de vistas Exo y Wrist mediante compuerta cross-view aprendible.
- Soporte multi-rate: unifica frecuencias de control de 5, 10, 15 y 20 Hz en un mismo modelo.
- Discriminacion contrafactual de acciones a 16 pasos (win rate del 74,3% en validacion de 7 dominios).
- Transferencia cross-embodiment entre Franka Panda, xArm y Sawyer.
- No dispone de capacidades linguisticas, de vision generativa ni de tool calling: es un modelo de representacion y prediccion para robotica.

## Casos de uso

- Planificacion visuomotora en simulacion: usar `encode` y `predict_action_chunk` dentro de un bucle MPC para seleccionar acciones en LIBERO o Meta-World, aprovechando que el modelo unifica dominios de simulacion con un mismo espacio latente de 384-D.
- Control de brazo robotico real con transferencia sim2real: desplegar el checkpoint `v3_contrast.pt` sobre datos de DROID o Austin BUDS (Franka Panda) para predecir chunks de accion de 16 pasos y reducir la brecha entre simulacion y realidad.
- Evaluacion de politicas contrafactuales: emplear la discriminacion de desplazamientos de accion (win rate 74,3%) para comparar secuencias de accion candidatas antes de ejecutarlas en el robot.
- Investigacion en representaciones JEPA para robotica: servir como backbone congelado (como hace Kinesis-JEPA-v3.1 con sus `ControlHeads`) para entrenar cabezas de control de bajo coste (0,76M de parametros en v3.1).
- Deteccion de anomalias y sorpresa en trayectorias: la familia Kinesis reporta metricas de Surprise AUC; el modelo puede usarse para puntuar la improbabilidad de transiciones observadas en robots reales.
- Prototipado rapido en hardware modesto: con 11,76M de parametros y 263,9 Hz de inferencia en MPS (checkpoint `v3_control.pt`), es viable iterar en un portatil Apple Silicon antes de escalar a GPU de datacenter.
- Benchmarking cross-embodiment: usar los 7 dominios y las metricas de validacion (cos(t+16), EffRank, MAE de accion) como protocolo reproducible para comparar nuevos world models.

## Benchmarks y rendimiento

Datos de validacion de 7 dominios publicados en la model card (`N = 4.984` ventanas):

| Checkpoint | Objetivo de entrenamiento | Real Avg cos(t+16) | Sim Avg cos(t+16) | EffRank Real / Sim | Val Action MAE Real / Sim | Win rate discriminacion 16 pasos | Coseno desplazamiento 16 pasos |
|---|---|---|---|---|---|---|---|
| `variants/v3_candidate.pt` | Pretraining 2 etapas (balanced + adapt) | 0,9630 | 0,9824 | 12,51 / 5,63 | 0,2176 / 0,3884 | 62,5% | 0,0361 |
| `variants/v3_control.pt` | Control no contrastivo emparejado | 0,9821 | 0,9887 | 9,44 / 4,65 | 0,2060 / 0,3720 | 70,2% | 0,0334 |
| `v3_contrast.pt` (por defecto) | InfoNCE de desplazamiento + spread reg | 0,8249 | 0,9281 | 18,90 / 10,02 | 0,2020 / 0,3670 | 74,3% | 0,1535 |

Resultados adicionales citados: 89,4% de win rate en LIBERO y 85,6% en UTokyo xArm real. El checkpoint `v3_control.pt` reporta 3,79 ms por inferencia (263,9 Hz) en MPS. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 (11,76M de parametros, unos 47 MB de pesos mas activaciones); el repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU y en Apple Silicon via MPS (263,9 Hz reportados con `v3_control.pt`).
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, portatiles con GPU integrada) y en Apple Silicon.
- Opciones de despliegue: PyTorch nativo (unico soportado oficialmente segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,79 ms por paso (263,9 Hz) en MPS con `v3_control.pt`; no disponible para otros checkpoints o GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Dim. latente | Dominios | Licencia | Notas |
|---|---|---|---|---|---|
| Kinesis-JEPA v3 (`v3_contrast`) | 11,76M | 384 | 7 (4 reales + 3 sim) | Apache 2.0 | Checkpoint contrastivo, EffRank real 18,90 |
| Kinesis-JEPA v2 | 5,93M | 256 | 1 (simulador) | Apache 2.0 | Flagship de produccion M3, cos(t+16)=0,9758, Surprise AUC 0,9976 |
| Kinesis-JEPA v3.1 | 12,52M | 384 | 7 | Apache 2.0 | Encoder v3 congelado + 0,76M `ControlHeads`, error EEF 3,28 mm a 4 ticks |
| Kinesis-JEPA-M1-RollJEPA | no disponible | no disponible | no disponible | Apache 2.0 | Variante controlada de la familia |

No se dispone de comparativa con world models externos (por ejemplo, variantes de Dreamer o TD-MPC) en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint por defecto (`v3_contrast.pt`) sacrifica precision de prediccion a 16 pasos frente al control: cos(t+16) real de 0,8249 frente a 0,9821 de `v3_control.pt`. Si la prioridad es precision de rollout y no discriminacion contrafactual, conviene evaluar el checkpoint de control.
- El modelo no es linguistico ni generativo: no debe esperarse generacion de texto, vision ni razonamiento simbolico. Los embeddings de texto de 768-D son entradas auxiliares, no una capacidad de comprension del lenguaje.
- Requiere el codigo externo del repositorio Kinesis (`jepa_lab.models_v3`) para cargar la arquitectura; no es autocontenido con `transformers`.
- Entrenado sobre 78.893 frames de 7 dominios concretos; el rendimiento fuera de esas plataformas (brazos distintos, tareas no representadas) no esta validado.
- Riesgo de sobreajuste a los dominios de entrenamiento y de degradacion en condiciones visuales no vistas; la model card no documenta analisis de sesgos ni de robustez fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion independiente por la comunidad.
- Los datos de validacion provienen del propio autor; no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Repositorio Kinesis: https://github.com/isLinXu/Kinesis
- Pagina del proyecto Kinesis: https://islinxu.github.io/Kinesis/
- Kinesis-JEPA-v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Kinesis-JEPA-v3.1: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
