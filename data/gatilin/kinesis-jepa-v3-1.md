# gatilin/Kinesis-JEPA-v3.1

## Resumen

Kinesis-JEPA v3.1 es un modelo de mundo (world model) para robótica y IA encarnada desarrollado por el usuario gatilin. Combina un backbone congelado de codificación visual-propioceptiva contrastiva (`KinesisJEPAv3`, 11,76 M de parámetros, latente de 384 dimensiones) con unas cabezas de control ligeras (`ControlHeads`, 0,76 M de parámetros), sumando un total de 12,52 M de parámetros. El modelo resuelve el problema de la predicción física de corto horizonte y la política visuomotora en bucle cerrado a 20 Hz, con 4 ticks de anticipación sobre dominios de simulación (LIBERO, MuJoCo) y datos de robots reales.

Su relevancia radica en que separa explícitamente la transición latente del modelo de mundo (el delta `dz` de 4 ticks calculado por el JEPA) de las cabezas de predicción, de modo que el forward model depende de forma demostrable del rollout latente: anular `dz` duplica el error de predicción de la posición del efector final (de 3,28 mm a 7,59 mm). Se distribuye con licencia Apache 2.0 en pesos safetensors en F32 (12.515.040 elementos, repositorio de 0,1 GB) y pipeline de robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone JEPA contrastivo (`KinesisJEPAv3`, congelado) + cabezas `ControlHeads` (context fusion, forward model, goal, actor, inverse) |
| Parámetros totales | 12.515.040 (backbone 11.755.936 + control heads 759.104) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible; el modelo opera sobre ventanas de 4 ticks a 20 Hz (rollout latente de 4 ticks) |
| Tipos de cuantización | Pesos publicados en F32; no se ofrecen variantes cuantizadas (GGUF/INT8/INT4) |
| Idiomas soportados | No disponibles como modelo de lenguaje; acepta embeddings de texto precalculados de 768 dimensiones, no texto bruto |
| Licencia | Apache 2.0 |
| Formato de pesos | `v31.pt` (checkpoint completo PyTorch con `config`, `domain_stats`, `state_dict`, `heads`, `report`) y `model.safetensors` (prefijos `backbone.*` y `heads.*`); además `config.json` |

## Arquitectura y entrenamiento

El backbone `KinesisJEPAv3` (variante `contrast`, 11,76 M de parámetros) codifica una vista dual de DINOv2 (features de 896 dimensiones) junto con la propiocepción (9 dimensiones) en un estado latente `z_t` de 384 dimensiones y calcula el delta de rollout latente condicionado por acción `dz` a 4 ticks. Las `ControlHeads` (0,76 M de parámetros) fusionan `[z_t, proprio normalizado, texto normalizado, fase sinusoidal]` (1170 dimensiones a 256 dimensiones) y se reparten en cinco módulos: un forward model que predice el desplazamiento físico `(dx, dy, dz)` y la apertura de pinza a partir de `[h, acciones de 4 ticks, delta dz]`; un goal predictor del subobjetivo físico a 4 ticks; un actor que emite un chunk de política de 7 DoF (6 DoF de movimiento más comando binario de pinza); una cabeza de dinámica inversa que recupera el chunk de acción a partir de `[h, delta latente observado]`.

El backbone se entrenó con objetivos contrastivos sobre 78.893 fotogramas procedentes de 4 dominios de robot real y 3 dominios de simulación, según la model card de la familia v3. En v3.1 el backbone permanece congelado y solo se entrena el bloque de cabezas sobre ventanas de validación a 20 Hz del dominio LIBERO 4 (N = 1.265). No se informa de uso de RLHF ni de DPO; el entrenamiento supervisado cubre predicción de estado físico, predicción de objetivo y dinámica inversa. La innovación técnica diferencial es el desacoplamiento explícito del `dz` del JEPA respecto a las cabezas, con ablaciones contrafactuales publicadas que verifican que el modelo no aprende atajos.

## Capacidades

- Codificación visual-propioceptiva en estado latente de 384 dimensiones a partir de features DINOv2 de 896 dimensiones y 9 entradas propioceptivas.
- Rollout latente condicionado por acción (`dz` a 4 ticks, equivalente a 200 ms a 20 Hz).
- Predicción física del endpoint del efector final (3 grados de libertad), apertura de pinza y comando de pinza en 4 ticks.
- Predicción directa de subobjetivos físicos (goal forecasting) a 4 ticks.
- Política visuomotora de 7 DoF en chunks de 4 ticks, con comando binario de pinza.
- Dinámica inversa: recuperación de la acción de 4 ticks a partir del delta latente observado.
- Condicionamiento por embedding de texto de 768 dimensiones (no generación de texto).
- Soporte de planificación con MPC mediante simulación de candidatos de acciones.
- Tool calling, agentes multi-paso y capacidades de lenguaje natural: no disponibles (no es un modelo de lenguaje).
- Multilingüismo: no disponible; el modelo no procesa texto bruto.

## Casos de uso

- Control visuomotor en bucle cerrado a 20 Hz sobre robots manipulados: el actor emite chunks de acción de 4 ticks y el forward model permite predecir el estado resultante antes de ejecutar, lo que esquiva el coste de simulación en tiempo real.
- Planificación con MPC en manipulación de precisión: a partir de la cabeza `forward_model` (3,28 mm de error EEF a 4 ticks) se evalúan candidatos de traslación y se elige el de menor coste, como se reporta en la evaluación MuJoCo-LIBERO (9 candidatos, 117 pasos frente a 133 sin MPC en `libero_spatial:0`).
- Etiquetado automático de dinámica inversa: la cabeza `inverse` (98,9% de acierto de comando de pinza, MAE de movimiento 0,0722) permite inferir acciones a partir de observaciones de trayectorias, útil para anotar datos de demostración de robots reales.
- Predicción de subobjetivos para descomposición de tareas: el goal predictor (10,35 mm de error EEF a 4 ticks) genera metas intermedias que pueden alimentar un planificador jerárquico.
- Detección de anomalías de ejecución en industria: comparar la posición predicha por el forward model con la observada a 4 ticks sirve como señal de desviación en tiempo real.
- Aprendizaje por refuerzo guiado por modelo: el rollout latente `dz` actúa como sustituto barato de la simulación para imaginar trayectorias en el entrenamiento de agentes.
- Investigación en IA encarnada y sim-a-real: al ser un backbone contrastivo entrenado en 4 dominios reales y 3 simulados, sirve como extractor de representación para transferir políticas entre morfologías.

## Benchmarks y rendimiento

Validación sobre N = 1.265 ventanas a 20 Hz del dominio LIBERO 4, según la model card:

| Cabeza / sonda | Error posición EEF ↓ | MAE de apertura ↓ | Acierto comando pinza ↑ | MAE de movimiento ↓ |
|---|---|---|---|---|
| Forward model (acciones registradas + `dz` JEPA) | 3,28 mm | 1,48 mm | 95,9% | — |
| Baseline de reposo estático | 39,68 mm | 3,39 mm | 97,2% | — |
| Predictor de objetivo a 4 ticks | 10,35 mm | 2,16 mm | 93,6% | — |
| Política de retroalimentación a 4 ticks (actor) | — | — | 97,6% | 0,0851 |
| Dinámica inversa | — | — | 98,9% | 0,0722 |

Ablaciones contrafactuales:

| Condición | Todas las ventanas (N=1.265) EEF / apertura ↓ | Ventanas de cambio de comando de pinza (N=55) EEF / apertura ↓ |
|---|---|---|
| Acciones registradas + rollout `dz` JEPA | 3,28 mm / 1,48 mm | 2,96 mm / 1,92 mm |
| Delta latente anulado (`dz = 0`) | 7,59 mm / 2,92 mm | 6,05 mm / 2,96 mm |
| Reposo estático (`a = 0`) | 39,68 mm / 3,39 mm | 17,64 mm / 4,26 mm |
| Acciones contrafactuales desplazadas | 52,21 mm / 12,62 mm | 34,92 mm / 12,78 mm |

Evaluación en bucle cerrado MuJoCo-LIBERO (16 episodios en 8 tareas): la política sola completa 2/16 (12,5%), en `libero_spatial:0` y `libero_spatial:1`; el MPC de traslación con 9 candidatos completa 1/16 (6,2%).

## Requisitos de hardware

- VRAM estimada para inferencia en F32: en torno a 50 MB para 12,52 M de parámetros, más los buffers de activación de DINOv2 (no incluidos en el repositorio) y las features de 896 dimensiones por vista.
- GPU recomendadas: no se especifican en la model card; el tamaño del modelo permite inferencia en CPU, y para el extractor DINOv2 de 896 dimensiones se recomienda cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060/4060 o superiores).
- Cabe en GPU de consumo: sí, con amplio margen, incluso en CPU para la parte backbone + cabezas una vez calculadas las features visuales.
- Opciones de despliegue: PyTorch nativo mediante el repositorio `https://github.com/isLinXu/Kinesis` (`jepa_lab.models_v3`, `jepa_lab.v31`), con `torch.load` del checkpoint `v31.pt` en CPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el régimen operativo objetivo es de 20 Hz (50 ms por tick, 200 ms por ventana de 4 ticks).

## Comparativa con modelos similares

| Modelo | Parámetros | Latente | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinesis-JEPA v3.1 | 12,52 M | 384 | Backbone congelado + 5 cabezas de control a 4 ticks | Apache 2.0 | Hugging Face (`gatilin/Kinesis-JEPA-v3.1`) |
| Kinesis-JEPA v3 | 11,76 M | 384 | Backbone contrastivo cross-embodiment | Apache 2.0 | Hugging Face (`gatilin/Kinesis-JEPA-v3`) |
| Kinesis-JEPA v2 | 5,93 M | 256 | Flagship M3 robusto; 37,5% SR puro visual en LIBERO | Apache 2.0 | Hugging Face (`gatilin/Kinesis-JEPA-v2`) |
| Kinesis-JEPA v3.2 | no disponible | 384 | Evolución posterior de v3.1 | Apache 2.0 | Hugging Face (`gatilin/Kinesis-JEPA-v3.2`); datos no verificados en esta ficha |

## Limitaciones y advertencias

- El rendimiento en bucle cerrado MuJoCo-LIBERO es muy bajo: 2/16 episodios completados con la política sola (12,5%) y 1/16 con MPC (6,2%); la precisión en predicción de 4 ticks (3,28 mm) no se traduce todavía en éxito de tarea.
- Los benchmarks se limitan al dominio LIBERO 4 y a ventanas de validación a 20 Hz; no se reportan resultados en dominios de robot real distintos de los usados en el backbone v3.
- Dependencia de un extractor DINOv2 externo (features de 896 dimensiones) y de embeddings de texto de 768 dimensiones que el propio usuario debe proporcionar; el repositorio no incluye esos extractores.
- El backbone está congelado: no se puede ajustar de forma conjunta con las cabezas sin romper la compatibilidad de los parámetros publicados.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones; el condicionamiento textual se realiza mediante embeddings precalculados.
- Riesgo de alucinación: elongado al marco de predicción; el rollout latente puede divergir fuera de la distribución de entrenamiento, como muestra el empeoramiento con acciones contrafactuales desplazadas (52,21 mm de error EEF frente a 3,28 mm con acciones reales).
- Sesgos conocidos: no se documentan sesgos de datos concretos, pero el conjunto de 78.893 fotogramas procede de 4 dominios reales y 3 simulados, lo que restringe la generalización a morfologías no representadas.
- Licencia Apache 2.0: permite uso comercial con atribución y redistribución de avisos, sin restricciones específicas de uso de campo.
- Repositorio recién creado (21 de diciembre de 2026, 36 descargas, 0 likes): ecosistema joven, sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Modelo base v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Modelo v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Modelo v3.2: https://huggingface.co/gatilin/Kinesis-JEPA-v3.2
- Repositorio de código (referenciado en la model card): https://github.com/isLinXu/Kinesis
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
