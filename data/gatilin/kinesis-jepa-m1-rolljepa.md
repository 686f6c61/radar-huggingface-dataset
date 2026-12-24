# gatilin/Kinesis-JEPA-M1-RollJEPA

## Resumen

Kinesis-JEPA M1-RollJEPA es un modelo de mundo latente (world model) de 2,84 millones de parametros desarrollado por gatilin (Xu Lin) dentro del proyecto Kinesis. Implementa la arquitectura `RollJEPAModel`, un predictor latente de multiples pasos con BPTT factorizado temporalmente (`h = 4 × 4 = 16` pasos), anclaje de accion L1 en ambos extremos y un tronco visual compartido entrenable, sin encoder objetivo EMA, sin stop-grad y sin VICReg.

El modelo se publica como referencia de ablacion controlada (M1) dentro de una suite de cuatro modelos JEPA entrenados sobre el mismo conjunto de datos MuJoCo LIBERO de doble vista (4.706 fotogramas, 3.061 ventanas de entrenamiento y 554 de validacion, 56 clips de verbos direccionales y 12 pares de antonimos no vistos, sin coordenadas 3D privilegiadas de objetos). Su interes radica en documentar el comportamiento de una variante puramente end-to-end frente a alternativas con EMA y regularizacion, con metricas publicadas de sorpresa visual, deriva de rollout y rango efectivo.

Es relevante ahora porque la comunidad de IA encarnada busca world models ligeros que quepan en hardware de consumo: este checkpoint infiere a 3,00 ms (333,3 Hz) en una Apple M3 Max via MPS, lo que lo hace apto para experimentacion rapida en robotica visuomotora y planificacion a corto plazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RollJEPAModel (`m1_roll_jepa`), transformer/JEPA con BPTT factorizado temporalmente `h = 4 × 4 = 16` pasos |
| Parametros totales | 2.843.554 elementos de tensor (2.843.522 entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de rollout de 16 pasos temporales) |
| Tipos de cuantizacion | no disponible (exportacion en F32) |
| Idiomas soportados | no disponible (modelo visuomotor, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`m1_roll_jepa.pt`) y safetensors (`model.safetensors`, F32) |

## Arquitectura y entrenamiento

`RollJEPAModel` es un predictor latente de mundo basado en JEPA con factorizacion temporal del BPTT en cuatro bloques de cuatro pasos (`h = 4 × 4 = 16`). Emplea un tronco visual compartido y entrenable junto con modulos de prediccion latente, y ancla la accion en ambos extremos de la trayectoria mediante una perdida L1. A diferencia de otras variantes de la familia, esta ablacion prescinde deliberadamente de encoder objetivo con EMA, de stop-grad y de la regularizacion VICReg, lo que permite medir el efecto aislado de esas componentes sobre la estabilidad del rollout y el colapso de representacion.

El entrenamiento se realizo sobre un dataset MuJoCo LIBERO de doble vista con 4.706 fotogramas, 3.061 ventanas de train y 554 de validacion, 56 clips de verbos direccionales y 12 pares de antonimos no vistos, sin coordenadas 3D privilegiadas de objetos. No se especifica en la informacion disponible el numero total de tokens ni el esquema de RLHF/DPO (no aplica en un modelo visuomotor de este tipo).

## Capacidades

- Prediccion latente de multiples pasos horizontales hasta `t+16` con factorizacion temporal del gradiente.
- Deteccion de sorpresa visual: ROC-AUC de 0,9756 global, 0,9604 en teleport y 0,9907 en slip.
- Prediccion de acciones visuomotoras con MAE de 0,0966 (todas) y 0,0986 (paso 1) en validacion.
- Control cerrado puramente visual en LIBERO con tasa de exito del 12,5 % (1/8).
- Rango efectivo de latentes de 4,48 en distribucion y 7,67 fuera de distribucion, con 0 dimensiones muertas.
- Inferencia rapida: 3,00 ms (333,3 Hz) en Apple M3 Max con MPS.
- No soporta generacion de texto, tool calling, agentes linguisticos ni capacidades multilingues (es un world model visuomotor).

## Casos de uso

- Investigacion en world models latentes: como referencia de ablacion M1 para cuantificar el impacto de eliminar EMA, stop-grad y VICReg en la estabilidad del rollout y el rango efectivo de representacion.
- Deteccion de anomalias en robotica visuomotora: el modelo detecta teleport y slip con AUC de 0,9604 y 0,9907, por lo que puede montarse como monitor de sorpresa en tiempo real sobre flujos de camara de un manipulador.
- Planificacion a corto plazo en simulacion LIBERO: con 16 pasos de rollout latente, sirve para evaluar trayectorias candidatas antes de ejecutarlas en el entorno simulado.
- Experimentacion en hardware de consumo: sus 2,84M de parametros y 333 Hz en M3 Max permiten prototipar world models en portatiles sin GPU dedicada.
- Benchmark de referencia para nuevos metodos JEPA: las metricas publicadas (coseno de rollout, deriva Rel-L2, rango efectivo) ofrecen una linea base reproducible para comparar variantes.
- Educacion y divulgacion tecnica: el codigo fuente y la configuracion publica permiten estudiar una implementacion real de JEPA visuomotor con anclaje de accion y BPTT factorizado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coseno de rollout (t+1 / t+4 / t+8 / t+16) | 0,9909 / 0,9358 / 0,9476 / 0,9561 |
| Deriva Rel-L2 (t+1 / t+4 / t+8 / t+16) | 0,1229 / 0,2852 / 0,2810 / 0,2698 |
| Rango efectivo (ID / OOD) | 4,48 / 7,67 (dead_dims = 0) |
| MAE de acciones en validacion (todas / paso 1) | 0,0966 / 0,0986 |
| ROC-AUC de sorpresa visual (global / teleport / slip) | 0,9756 / 0,9604 / 0,9907 |
| Precision de inversion de verbos antonimos no vistos | 0,0 % (antisym = 0,0 %, mutual_cos = 0,9926) |
| Tasa de exito LIBERO en control cerrado puramente visual | 12,5 % (1/8) |
| Latencia de inferencia en M3 Max (MPS) | 3,00 ms (333,3 Hz) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 100 MB en F32 (2,84M de parametros implican aproximadamente 11 MB de pesos), holgada en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer, iGPU o incluso CPU; se cita una Apple M3 Max con MPS como referencia (3,00 ms, 333,3 Hz).
- Cabe en cualquier GPU consumer y en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo con `huggingface_hub` y el paquete `jepa_lab` del repositorio Kinesis; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 3,00 ms por inferencia (333,3 Hz) en M3 Max; no disponibles en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension latente | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kinesis-JEPA M1-RollJEPA | 2,84M | 256 | Rollout de 16 pasos | Surprise AUC 0,9756; EffRank 4,48; LIBERO SR 12,5 % | Apache-2.0 | Hugging Face |
| Kinesis-JEPA v2 | 5,93M | 256 | no disponible | cos(t+16) 0,9758; EffRank 24,95; Surprise AUC 0,9976; LIBERO SR 37,5 % | no disponible | Hugging Face |
| Kinesis-JEPA M2-OpenSolved-ZTCTA | 4,53M | 256 | no disponible | Ablacion M2 con ZT-CTA + actor de 4 slots | no disponible | Hugging Face |
| Kinesis-JEPA M0-OnlineLinear | 0,36M | 256 | no disponible | Encoder QR fijo + transicion lineal de 1 paso (775 Hz) | no disponible | Hugging Face |

Dentro de la propia familia, M1 destaca por una sensibilidad a sorpresa alta pero un rango efectivo bajo (4,48 frente a 24,95 de v2) y un rendimiento de control cerrado limitado (12,5 % frente a 37,5 %). No se dispone de comparacion con world models externos en la informacion proporcionada.

## Limitaciones y advertencias

- Rango efectivo bajo (4,48): indica compresion latente notable y puede limitar la expresividad para tareas complejas.
- Precision nula de inversion de antonimos no vistos (0,0 %), pese a mutual_cos de 0,9926: el modelo no generaliza cambios de direccion verbal.
- Tasa de exito LIBERO del 12,5 % (1/8): insuficiente para despliegues de control cerrado en produccion.
- Es un checkpoint de ablacion, no el modelo insignia de la familia; para tareas reales se recomienda la variante v2 o posteriores segun el caso de uso.
- Sesgos: entrenado sobre el dataset MuJoCo LIBERO de doble vista; el rendimiento fuera de esa distribucion (escenas nuevas, objetos no vistos) no esta documentado.
- Riesgo de alucinacion en el sentido de predicciones latentes erroneas ante entradas fuera de distribucion; la deteccion de sorpresa es el mecanismo previsto para mitigarlo.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo no se entrega con garantias ni documentacion de despliegue en produccion.
- No soporta texto ni multimodalidad linguistica, por lo que no es apto como modelo de lenguaje ni asistente conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
- Repositorio GitHub (Kinesis): https://github.com/isLinXu/Kinesis
- Pagina del proyecto: https://islinxu.github.io/Kinesis/
- Kinesis-JEPA-v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Kinesis-JEPA-v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Kinesis-JEPA-v3.1: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Kinesis-JEPA-v3.2: https://huggingface.co/gatilin/Kinesis-JEPA-v3.2
- Kinesis-JEPA-v3.3: https://huggingface.co/gatilin/Kinesis-JEPA-v3.3
- Kinesis-JEPA-M2-OpenSolved-ZTCTA: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
- Kinesis-JEPA-M0-OnlineLinear: https://huggingface.co/gatilin/Kinesis-JEPA-M0-OnlineLinear
