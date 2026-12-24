# gatilin/Kinesis-JEPA-v3

## Resumen

Kinesis-JEPA v3 es un modelo del mundo (*world model*) accion-condicionado para robótica y IA encarnada, desarrollado por el usuario de Hugging Face `gatilin` dentro del proyecto Kinesis. Su función es codificar observaciones visuales y propioceptivas de un robot junto con la acción ejecutada, y predecir la evolución del estado latente a lo largo de varios pasos, de modo que un planificador o un actor puedan evaluar contrafactuales («qué ocurriría si aplico esta secuencia de acciones») antes de mover hardware real o simulado.

La versión 3 escala el modelo original de Kinesis (5,93 M de parámetros, dimensión latente 256) hasta 11.755.936 parámetros y una dimensión latente de 384. Se ha entrenado con 78.893 fotogramas procedentes de 7 dominios heterogéneos: cuatro conjuntos de robots reales (DROID, Austin BUDS, UTokyo xArm y Taco Play, todos con Franka Panda salvo el xArm) y tres suites de simulación (LIBERO 40, Meta-World MT50 y LIBERO MPC). Esa mezcla es la que da sentido a la etiqueta *cross-embodiment*: un único backbone latente compartido entre brazos, tareas, tasas de control y entornos real/simulados.

El repo pesa 0,2 GB incluye tres checkpoints (contrastivo, candidato base y control no contrastivo) más una exportación en `safetensors`. La licencia Apache 2.0 y el tamaño contenido lo hacen directamente desplegable en GPU de consumo, lo que resulta relevante para laboratorios de robótica con presupuesto limitado que necesitan un modelo del mundo propio para planificación a corto horizonte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red latente de world model tipo JEPA con codificador espacial de fusión entre vistas (`CrossViewSpatialEncoder`), predictor de dinámica recurrente con BPTT de 4x4, cabezas tangentes `ZT-CTA` y actor `IntentChunkActorV3` |
| Parametros totales | 11.755.936 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; ventana de predicción de hasta 16 pasos y entrenamiento con rollouts BPTT de 4x4 segmentos |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en F32) |
| Idiomas soportados | no disponible (modelo visuomotor; acepta embeddings de texto de 768-D como condicionamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | `v3_contrast.pt` (PyTorch), `model.safetensors` (exportación F32 de 11.755.936 elementos), `variants/v3_candidate.pt`, `variants/v3_control.pt` |

## Arquitectura y entrenamiento

El modelo recibe embeddings duales de DINOv2 de 896 dimensiones, que se separan en dos corrientes de 448 dimensiones (vista exocéntrica y vista de muñeca) fusionadas mediante una puerta aprendible de fusión espacial entre vistas. A ello se añaden 16 dimensiones de propiocepción estandarizada por dominio y un embedding de dominio con `num_domains=8`. La salida es un estado latente de 384 dimensiones. El predictor de dinámica es un rollout recurrente con BPTT de 4x4 condicionado por dominio y por `log(dt)`, lo que unifica frecuencias de control de 5, 10, 15 y 20 Hz en un mismo modelo de dinámica latente, más un residuo de un paso. Un codificador objetivo con EMA y una regularización de Gram isotrópica por muestra dentro de dominio (`spread_loss`) evitan el colapso de representación sin confundir los desplazamientos entre dominios.

La innovación principal de esta versión es la pérdida contrastiva de desplazamiento de acción (`displacement_nce`): contrasta los desplazamientos latentes predichos frente a secuencias de acción incorrectas del mismo estado inicial dentro del mismo dominio. Según los datos de validación sobre los 7 dominios (N = 4.984 ventanas), esto duplica el rango efectivo (Effective Rank) en robots reales (9,44 a 18,90), multiplica por 2,15 el de simulación (4,65 a 10,02), eleva el coseno de desplazamiento contrafactual a 16 pasos un 4,6x (0,0334 a 0,1535) y mejora la tasa de acierto de discriminación de acciones del 70,2 % al 74,3 %, con un 89,4 % en LIBERO y un 85,6 % en el UTokyo xArm real. El coste del checkpoint contrastivo es una caída en el coseno de predicción pura: 0,8249 en real y 0,9281 en sim, frente a 0,9821 y 0,9887 del control no contrastivo. No se detalla en la información disponible el número total de tokens o pasos de entrenamiento ni la presencia de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Codificación de observaciones visuomotoras: genera un estado latente de 384-D a partir de embeddings DINOv2 de doble vista (896-D) y propiocepción de 16-D.
- Predicción de dinámica accion-condicionada a 16 pasos en estado latente, con control de frecuencia mediante `log(dt)` (5, 10, 15 y 20 Hz).
- Discriminación contrafactual de acciones: distingue qué secuencia de acciones produjo un desplazamiento latente dado.
- Transferencia entre dominios y entre cuerpos (*cross-embodiment*): un único modelo cubre Franka Panda, xArm y Sawyer, en real y en simulación.
- Predicción de fragmentos de acción (*action chunking*) de 16 pasos x 7 dimensiones mediante `predict_action_chunk`, condicionada por un embedding de texto de 768-D.
- Cabeza tangente `ZT-CTA` de 384-D con `fiber_rank=24` y actor `IntentChunkActorV3` libre de confusión causal.
- Codificación de dominio explícita (`num_domains=8`), lo que permite seleccionar el régimen de dinámica en inferencia.
- No dispone de generación de texto ni de capacidades conversacionales: es un modelo exclusivamente visuomotor.

## Casos de uso

- Planificación de trayectorias en robot real: dado el estado latente actual y una candidata de acciones, el modelo predice el desplazamiento latente 16 pasos hacia delante y permite descartar trayectorias antes de ejecutarlas sobre hardware, reduciendo el desgaste y el riesgo físico.
- Aprendizaje por refuerzo con modelo: usar el predictor de dinámica como entorno imaginado para entrenar políticas sin gastar horas de robot físico, aprovechando la ventana de 16 pasos y el condicionamiento por `log(dt)` para simular distintas frecuencias de control.
- Control visuomotor de muñeca y exocéntrico en manipulación: la fusión entre las dos vistas DINOv2 de 448-D permite operar tareas de agarre en las que la vista global y la vista de muñeca aportan información complementaria (validado con el 85,6 % de discriminación en Taco Play sobre Franka Panda).
- Adaptación sim2real: entrenar en LIBERO 40 o Meta-World MT50 y transferir a DROID o Austin BUDS reutilizando el backbone latente de 384-D y cambiando únicamente el embedding de dominio.
- Enrutamiento y detección de acciones anómalas: la pérdida contrastiva permite puntuar si una secuencia de acciones es coherente con el estado observado, útil para detectar fallos de teleoperación en conjuntos de datos de robótica.
- Generación de datos sintéticos de acción para aumento de dataset: dado un estado inicial, el modelo discrimina y puntúa secuencias candidatas, lo que sirve para filtrar datos antes de entrenar políticas.
- Investigación en world models: el repo ofrece tres checkpoints comparables (contrastivo, candidato y control no contrastivo) con métricas publicadas, lo que permite reproducir el efecto de la pérdida contrastiva sobre el rango efectivo y la discriminación de acciones.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la validación interna de 7 dominios con N = 4.984 ventanas, publicada en la model card. No hay comparación con modelos externos.

| Checkpoint | Objetivo de entrenamiento | Real cos(t+16) | Sim cos(t+16) | EffRank real/sim | Action MAE val real/sim | Win rate discriminación 16 pasos | Coseno de desplazamiento registrado a 16 pasos |
|---|---|---|---|---|---|---|---|
| `variants/v3_candidate.pt` | Pretraining en 2 fases (balanced + adapt) | 0,9630 | 0,9824 | 12,51 / 5,63 | 0,2176 / 0,3884 | 62,5 % | 0,0361 |
| `variants/v3_control.pt` | Control no contrastivo emparejado | 0,9821 | 0,9887 | 9,44 / 4,65 | 0,2060 / 0,3720 | 70,2 % | 0,0334 |
| `v3_contrast.pt` (por defecto) | InfoNCE de desplazamiento de acción + spread regularizer | 0,8249 | 0,9281 | 18,90 / 10,02 | 0,2020 / 0,3670 | 74,3 % | 0,1535 |

Desglose de la tasa de discriminación del checkpoint contrastivo: 89,4 % en LIBERO y 85,6 % en el UTokyo xArm real. Throughput medido para el checkpoint control: 3,79 ms por inferencia, 263,9 Hz sobre MPS.

No se han publicado resultados de benchmarks estándar de robótica (tasa de éxito en tareas LIBERO, Meta-World o DROID) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 11,76 M de parámetros en F32, los pesos ocupan unos 47 MB; el cuello de botella son los embeddings DINOv2 de entrada (896-D por observación), externos a este repo. Un presupuesto de 1-2 GB de VRAM cubre modelo, estado de optimización en inferencia y buffers por lotes pequeños.
- GPU recomendadas: cualquiera con soporte PyTorch, incluida Apple Silicon mediante MPS (el autor reporta 263,9 Hz en el checkpoint control sobre MPS). No requiere A100 ni H100; una RTX 4090 o incluso una RTX 3060 son sobradas.
- Cabe en GPU de consumo: sí, en toda la gama consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo (carga directa de `v3_contrast.pt` o de `model.safetensors`), con integración en el repositorio `github.com/isLinXu/Kinesis`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 3,79 ms y 263,9 Hz medidos en MPS para `v3_control.pt`. No hay datos de latencia para `v3_contrast.pt` ni para CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión latente | Dominios de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinesis-JEPA-v3 (este) | 11,76 M | 384 | 7 (4 reales + 3 sim) | Apache 2.0 | Hugging Face, PyTorch |
| Kinesis-JEPA-v2 | 5,93 M | 256 | no disponible en detalle | Apache 2.0 | Hugging Face |
| Kinesis-JEPA-v3.1 | 12,52 M (encoder v3 congelado + 0,76 M de cabezas de control) | 384 | 7 (heredados de v3) | Apache 2.0 | Hugging Face |
| Kinesis-JEPA-v3.2 | no disponible en la descripción aportada | 384 | no disponible | Apache 2.0 | Hugging Face |

Frente a v2 (marcado como «flagship production» en la propia documentación del autor), v3 amplía parámetros y dimensión latente y añade dominios reales; a cambio, v2 reporta métricas más altas de predicción pura (`cos(t+16)=0,9758`) y de rango efectivo (`EffRank=24,95`), aunque v2 se evalúa sobre una sola familia de datos. v3.1 es un derivado de control que congela el encoder contrastivo de v3 y añade cabezas para control en tiempo real (error de 3,28 mm en predicción de efector final a 4 ticks, 98,9 % de precisión en agarre inverso). No se dispone de comparación con modelos del mundo externos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint por defecto (`v3_contrast.pt`) sacrifica precisión de predicción pura a cambio de discriminación contrafactual: `cos(t+16)` cae a 0,8249 en real frente a 0,9821 del control. Si el caso de uso exige predicción de estado, conviene evaluar `v3_control.pt`.
- Es un modelo latente: no genera RGB, texto ni acciones directamente interpretables sin las cabezas correspondientes; la predicción se produce en el espacio de 384-D y requiere un decodificador o una política externa.
- El acceso a la arquitectura exige clonar el repositorio `github.com/isLinXu/Kinesis` y añadirlo a `PYTHONPATH`; no hay integración nativa documentada con librerías estándar de despliegue.
- El condicionamiento por dominio es obligatorio (`domain_id` de 0 a 6/7): usar un identificador incorrecto invalida la predicción. Un dominio no visto en entrenamiento no tiene garantía de comportamiento.
- La evaluación se limita a métricas latentes internas (coseno, rango efectivo, MAE de acción) sobre 4.984 ventanas; no se han publicado tasas de éxito en tareas físicas reales.
- El repo tiene 31 descargas y 0 me gusta, y se creó el 21 de diciembre de 2026: madurez y soporte limitados.
- La exportación `model.safetensors` es F32 y corresponde a `v3_contrast.pt`; no hay versiones cuantizadas, por lo que el despliegue en dispositivos muy restringidos requiere cuantización propia.
- Licencia Apache 2.0: uso comercial permitido con atribución y conservación de avisos; no incluye garantía ni responsabilidad del autor.
- Dependencia de DINOv2: los embeddings de entrada (896-D) provienen de un modelo externo cuya licencia y coste de cómputo han de gestionarse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Proyecto Kinesis (repositorio): https://github.com/isLinXu/Kinesis
- Página del proyecto: https://islinxu.github.io/Kinesis/
- Kinesis-JEPA-v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Kinesis-JEPA-v3.1: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Kinesis-JEPA-v3.2: https://huggingface.co/gatilin/Kinesis-JEPA-v3.2
