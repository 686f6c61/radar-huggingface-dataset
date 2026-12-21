# gatilin/Kinesis-JEPA-v3.1

## Resumen

Kinesis-JEPA v3.1 es un modelo de mundo (world model) para robótica y IA encarnada desarrollado por el usuario gatilin. Combina un backbone congelado de representación contrastiva entre encarnaciones (Kinesis-JEPA v3, 11,76 M de parámetros, latente de 384 dimensiones) con unas cabezas de control ligeras (ControlHeads, 0,76 M de parámetros) especializadas en predicción física a 4 ticks (20 Hz), dinámica inversa, previsión de objetivos y control visuomotor. El total asciende a 12.515.040 parámetros.

El modelo resuelve el problema de predecir la evolución del estado físico de un robot (posición del efector final, apertura de pinza) y generar comandos motores de 7 grados de libertad a partir de observaciones visuales duales (embeddings DINOv2 de 896 dimensiones), propiocepción y contexto textual. Su relevancia radica en que demuestra empíricamente que el rollout latente de JEPA aporta información real: al anularlo, el error de predicción de posición más que se duplica (de 3,28 mm a 7,59 mm).

Está pensado para investigación en planificación basada en modelos (MPC), aprendizaje por refuerzo con modelo y control de robots manipuladores, con evaluación en el dominio LIBERO de MuJoCo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer/JEPA contrastivo (backbone congelado) + cabezas MLP de control (context, forward_model, goal, actor, inverse) |
| Parametros totales | 12.515.040 (backbone 11.755.936 + ControlHeads 759.104) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de estado, no de texto; ventana de rollout de 4 ticks a 20 Hz) |
| Tipos de cuantizacion | No disponible (pesos en F32) |
| Idiomas soportados | No disponible (usa embeddings de texto normalizados de 768 dimensiones como entrada, sin generación de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`v31.pt`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques. El backbone `KinesisJEPAv3` (variante contrastiva, 11.755.936 elementos) codifica vistas duales DINOv2 (896-D) junto con propiocepción en un estado latente `z_t` de 384 dimensiones y calcula el delta de rollout latente condicionado por acción a 4 ticks (`dz`). Sobre él se montan las `ControlHeads` (759.104 elementos): una capa `context` que proyecta `[z_t, propiocepción, texto normalizado, fase sinusoidal]` de 1.170-D a 256-D; un `forward_model` que predice el desplazamiento físico a 4 ticks `(dx, dy, dz)` y la apertura de pinza; un `goal` que predice el subobjetivo físico; un `actor` que emite un chunk de política de 7 DoF (6 DoF de movimiento + comando binario de pinza); y un `inverse` que recupera el chunk de acciones a partir del delta latente observado.

El backbone v3 se entrenó sobre 78.893 fotogramas procedentes de 4 dominios de robot real y 3 dominios de simulación, con un objetivo contrastivo entre encarnaciones. En v3.1 el backbone permanece congelado y solo se entrenan las cabezas de control. La validación se realizó sobre 1.265 ventanas a 20 Hz en el dominio 4 de LIBERO. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se empleó RLHF o DPO (no aplica a un modelo de control).

## Capacidades

- Predicción física a 4 ticks (20 Hz) del desplazamiento del efector final `(dx, dy, dz)` y de la apertura de pinza.
- Rollout latente condicionado por acción (`dz`) mediante el backbone JEPA congelado.
- Generación de política visuomotora de 7 DoF (6 DoF de movimiento + comando binario de pinza) en chunks de 4 ticks.
- Predicción de subobjetivos físicos a 4 ticks.
- Dinámica inversa: recuperación del chunk de acciones a partir del delta latente observado.
- Condicionamiento por texto mediante embeddings normalizados de 768 dimensiones.
- Soporte multi-dominio (4 dominios de robot real + 3 de simulación en el backbone v3).
- Integración con planificación por control predictivo de modelo (MPC) en MuJoCo/LIBERO.
- No dispone de generación de texto, visión generativa, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Planificación por MPC en manipulación robótica: el `forward_model` permite evaluar candidatos de acción a 4 ticks y seleccionar el que minimiza el error hacia el subobjetivo predicho por la cabeza `goal`; en la evaluación MuJoCo con 9 candidatos de traslación se completó `libero_spatial:0` en 117 pasos frente a 133 sin MPC.
- Control visuomotor de robots manipuladores: la cabeza `actor` emite chunks de 7 DoF a 20 Hz directamente desde observaciones DINOv2 y propiocepción, adecuada para políticas de imitación en tiempo real.
- Aprendizaje por imitación con dinámica inversa: la cabeza `inverse` (98,9 % de precisión en comando de pinza, MAE de movimiento 0,0722) permite etiquetar acciones a partir de trayectorias observadas en dominios donde no se registraron comandos.
- Detección de anomalías y "sorpresa" en ejecución: comparando la predicción del `forward_model` con el estado observado se puede monitorizar el comportamiento del robot y detectar desviaciones.
- Transferencia entre encarnaciones: el backbone contrastivo entrenado en 7 dominios (real + sim) permite reutilizar representaciones en robots con morfologías distintas sin reentrenar el encoder.
- Investigación en world models para RL basado en modelo: el rollout latente `dz` sirve como simulador interno para planificar y para estudiar la utilidad del espacio latente (los experimentos contrafactuales con `dz = 0` cuantifican su aporte).
- Evaluación comparativa de políticas en LIBERO/MuJoCo: el checkpoint incluye `config.json` con el informe de validación y los resultados de evaluación MuJoCo, útil como referencia reproducible.

## Benchmarks y rendimiento

Validación sobre N = 1.265 ventanas a 20 Hz en LIBERO dominio 4:

| Cabeza / sonda | Error posicion EEF (↓) | MAE apertura (↓) | Precision comando pinza (↑) | MAE movimiento (↓) |
|---|---|---|---|---|
| Forward model (acciones registradas + `dz` JEPA) | 3,28 mm | 1,48 mm | 95,9 % | — |
| Baseline estatico (sin movimiento) | 39,68 mm | 3,39 mm | 97,2 % | — |
| Predictor de objetivo a 4 ticks | 10,35 mm | 2,16 mm | 93,6 % | — |
| Politica de feedback a 4 ticks (`actor`) | — | — | 97,6 % | 0,0851 |
| Dinamica inversa (`inverse`) | — | — | 98,9 % | 0,0722 |

Ablaciones contrafactuales:

| Condicion | Todas las ventanas (N=1.265) EEF / apertura | Ventanas con cambio de comando de pinza (N=55) EEF / apertura |
|---|---|---|
| Acciones registradas + rollout JEPA `dz` | 3,28 mm / 1,48 mm | 2,96 mm / 1,92 mm |
| Delta latente nulo (`dz = 0`) | 7,59 mm / 2,92 mm | 6,05 mm / 2,96 mm |
| Estatico (`a = 0`) | 39,68 mm / 3,39 mm | 17,64 mm / 4,26 mm |
| Acciones contrafactuales desplazadas | 52,21 mm / 12,62 mm | 34,92 mm / 12,78 mm |

Evaluación en bucle cerrado en MuJoCo LIBERO (16 episodios en 8 tareas): la política sola completa 2/16 (12,5 %) (`libero_spatial:0` y `libero_spatial:1`); el MPC de traslación con 9 candidatos completa 1/16 (6,2 %) (`libero_spatial:0` en 117 pasos frente a 133 sin MPC).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 (12,5 M de parámetros ≈ 50 MB de pesos más activaciones); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no requiere A100 ni H100. Funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en iGPU/CPU.
- Opciones de despliegue: PyTorch nativo (script de quickstart con `huggingface_hub`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de control robótico).
- Latencia y throughput: no disponibles en la información proporcionada; el modelo opera a 20 Hz en la evaluación, lo que sugiere inferencia en tiempo real en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Latente | Contexto / ventana | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| Kinesis-JEPA v3.1 | 12,52 M | 384 | 4 ticks a 20 Hz | 3,28 mm EEF, 98,9 % inverse grip | Apache 2.0 |
| Kinesis-JEPA v3 | 11,76 M | 384 | No disponible | Backbone contrastivo en 7 dominios | Apache 2.0 |
| Kinesis-JEPA v2 | 5,93 M | 256 | No disponible | `cos(t+16)=0,9758`, Surprise AUC 0,9976, 37,5 % SR LIBERO | Apache 2.0 |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en bucle cerrado es bajo: la política sola completa 2/16 episodios y el MPC 1/16 en la evaluación MuJoCo LIBERO; no está listo para despliegue en producción sin ajuste adicional.
- El backbone está congelado en v3.1; solo las cabezas de control se entrenan, lo que limita la adaptación a dominios nuevos sin reentrenar el encoder.
- La ventana de predicción es corta (4 ticks a 20 Hz, es decir, 0,2 s); no está diseñado para planificación de horizonte largo.
- No es un modelo de lenguaje: no genera texto ni soporta tool calling; el texto solo se usa como embedding de condicionamiento.
- Riesgo de deriva en bucle cerrado por acumulación de errores de predicción; los errores de 3,28 mm a 4 ticks pueden amplificarse en horizontes mayores.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento en 7 dominios concretos puede limitar la generalización a morfologías o entornos no representados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni garantías de idoneidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.
- Requiere clonar el repositorio `isLinXu/Kinesis` y añadirlo a `PYTHONPATH` para usar los módulos `jepa_lab.models_v3` y `jepa_lab.v31`; no es un paquete instalable estándar.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Kinesis-JEPA v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Kinesis-JEPA v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Repositorio de código: https://github.com/isLinXu/Kinesis
