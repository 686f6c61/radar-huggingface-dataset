# gatilin/Kinesis-JEPA-M0-OnlineLinear

## Resumen

Kinesis-JEPA M0 Online Linear es un modelo de mundo (world model) para robótica y IA encarnada desarrollado por el autor gatilin (Xu Lin) dentro del proyecto Kinesis. Se trata de un modelo de ablación controlada que actúa como referencia inferior (*lower-bound baseline*) del conjunto de cuatro modelos JEPA del proyecto, entrenado sobre el mismo conjunto de datos dual-view de MuJoCo LIBERO (4.706 fotogramas, 3.061 ventanas de entrenamiento y 554 de validación).

El modelo emplea una proyección visual fija semi-ortogonal mediante descomposición QR (`W_enc`) y una transición lineal aditiva de dinámica en un solo paso (`z_{t+1} = z_t + W_a a_t`), sin retropropagación multi-paso en el tiempo (BPTT) ni alineación tangencial ZT-CTA. Con 362.114 parámetros entrenables (593.826 elementos totales en tensores), su propósito no es competir en rendimiento sino aislar el efecto de cada componente arquitectónico en la suite de ablaciones.

Su relevancia radica en que establece una cota inferior reproducible y ultrarrápida (1,29 ms / 775 Hz en Apple M3 Max MPS) frente a la que medir las mejoras de los modelos superiores de la familia (M1, M2 y el flagship v2/v3), permitiendo a investigadores cuantificar cuánto aporta cada innovación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con proyección visual QR fija y transición lineal aditiva de 1 paso |
| Parametros totales | 593.826 elementos en tensores (362.114 entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de mundo por fotograma, no de texto) |
| Tipos de cuantizacion | No disponible (checkpoint en F32) |
| Idiomas soportados | No disponible (modelo visuomotor, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`m0_online_linear.pt`) y safetensors (`model.safetensors`, F32) |

## Arquitectura y entrenamiento

La arquitectura `KinesisOnlineLinearBaseline` (clase `m0_online_linear`) consta de dos componentes: un codificador visual fijo basado en una proyección semi-ortogonal obtenida mediante QR (`W_enc`), que no se entrena, y un predictor de dinámica lineal de un solo paso que modela la transición latente como `z_{t+1} = z_t + W_a a_t`, donde `a_t` es la acción. La dimensión latente es 256. No hay BPTT multi-paso ni alineación tangencial ZT-CTA, que sí aparecen en los modelos M1 y M2 de la suite.

El entrenamiento se realizó sobre el dataset dual-view de MuJoCo LIBERO con 4.706 fotogramas, 3.061 ventanas de entrenamiento y 554 de validación, 56 clips de verbos direccionales y 12 pares de antónimos no vistos, sin coordenadas 3D privilegiadas de objetos. El objetivo es servir como referencia controlada dentro de la ablación de cuatro modelos del proyecto Kinesis, todos entrenados con los mismos datos.

## Capacidades

- Predicción de dinámica latente visuomotora a un paso (`t+1`) y rollout autoregresivo hasta `t+16`.
- Detección de sorpresa visual (*visual surprise*) mediante ROC-AUC, con buen rendimiento en eventos de teletransporte (0,9965) y débil en deslizamiento (0,5069).
- Predicción de chunks de acción con MAE de validación de 0,1243 (todos los pasos) y 0,1270 (paso 1).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento (*thinking mode*), visión general, audio ni generación de texto.
- Inferencia ultrarrápida: 1,29 ms por paso (775,2 Hz) en Apple M3 Max con backend MPS.

## Casos de uso

- Referencia de ablación en investigación: sirve como cota inferior reproducible para medir cuánto aportan el BPTT multi-paso (M1) y la alineación tangencial ZT-CTA (M2) frente a una dinámica lineal trivial. Es adecuado porque su simplicidad aísla el efecto de cada componente.
- Prototipado rápido de modelos de mundo en robótica: permite validar pipelines de datos, métricas de rollout (coseno, deriva rel-L2) y evaluación offline antes de entrenar modelos mayores, gracias a su bajo coste computacional (362k parámetros entrenables).
- Detección de anomalías por sorpresa visual en teletransporte: su ROC-AUC de 0,9965 en eventos de teletransporte lo hace útil como detector específico de saltos de estado en entornos simulados MuJoCo, aunque falla en deslizamiento (0,5069).
- Benchmark de latencia en hardware de consumo: con 1,29 ms por paso en MPS, sirve para calibrar el coste mínimo de inferencia de un world model en Apple Silicon antes de escalar a modelos de 5-12M de parámetros.
- Línea base para comparativas de rank efectivo latente: su rank efectivo (24,60 en ID, 161,07 en OOD, sin dimensiones muertas) permite estudiar el colapso de representación frente a los modelos superiores de la familia.
- Docencia y divulgación sobre JEPA: por su simplicidad (proyección QR fija + transición lineal), es un ejemplo didáctico de arquitectura JEPA mínima para explicar el paradigma de predicción en espacio latente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rollout coseno (t+1 / t+4 / t+8 / t+16) | 0,9503 / 0,8451 / 0,7211 / 0,5625 |
| Rollout rel-L2 drift (t+1 / t+4 / t+8 / t+16) | 0,3078 / 0,6116 / 0,9767 / 1,5841 |
| Rank efectivo (ID / OOD) | 24,60 / 161,07 (dead_dims=0) |
| Val Action Chunk MAE (todos / paso 1) | 0,1243 / 0,1270 |
| Visual Surprise ROC-AUC (global / teletransporte / deslizamiento) | 0,7517 / 0,9965 / 0,5069 |
| Precisión de inversión de verbos antónimos no vistos | 0,0 % (antisym=0,0 %, mutual_cos=0,9579) |
| Tasa de éxito LIBERO puramente visual en bucle cerrado | 0,0 % (0/8) |
| Latencia / frecuencia de inferencia en Apple M3 Max MPS | 1,29 ms (775,2 Hz) |

Comparado con el flagship `Kinesis-JEPA-v2` (cos(t+16)=0,9758, Surprise AUC=0,9976, 37,5 % LIBERO SR), este M0 confirma que la dinámica lineal de un paso es insuficiente para control visuomotor en bucle cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en F32 (593.826 elementos × 4 bytes ≈ 2,4 MB de pesos), más overhead de activaciones mínimo.
- GPU recomendadas: cualquier GPU moderna; el checkpoint se ha validado en Apple M3 Max con MPS. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo, incluida una RTX 3060 o inferior, y en CPU.
- Opciones de despliegue: PyTorch nativo (carga del `.pt` con el repositorio Kinesis en `PYTHONPATH`); exportación a safetensors disponible. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 1,29 ms por paso (775,2 Hz) en Apple M3 Max MPS.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Dim. latente | cos(t+16) | Surprise AUC | LIBERO SR | Licencia |
|---|---|---|---|---|---|---|---|
| Kinesis-JEPA-M0-OnlineLinear | Ablación M0 (baseline) | 0,36M | 256 | 0,5625 | 0,7517 | 0,0 % | Apache 2.0 |
| Kinesis-JEPA-M1-RollJEPA | Ablación M1 | 2,84M | 256 | No disponible | 0,9756 | No disponible | Apache 2.0 |
| Kinesis-JEPA-M2-OpenSolved-ZTCTA | Ablación M2 | 4,53M | 256 | No disponible | No disponible | No disponible | Apache 2.0 |
| Kinesis-JEPA-v2 | Flagship producción | 5,93M | 256 | 0,9758 | 0,9976 | 37,5 % | Apache 2.0 |

Los cuatro modelos comparten dataset, métricas y licencia, lo que permite una comparación controlada directa. No se dispone de comparativas con modelos JEPA externos (p. ej. I-JEPA, V-JEPA) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de ablación diseñado explícitamente como cota inferior; su rendimiento en control visuomotor es nulo (0/8 en LIBERO puramente visual).
- Precisión de inversión de antónimos verbales del 0,0 %, lo que lo inutiliza para tareas de razonamiento direccional o comprensión de verbos opuestos.
- Detección de sorpresa visual débil en eventos de deslizamiento (ROC-AUC 0,5069, cercano al azar).
- Deriva rel-L2 elevada en rollouts largos (1,5841 a t+16), indicando acumulación de error por la dinámica lineal de un paso.
- Sin capacidades lingüísticas, de tool calling ni de agentes; no es apto para tareas de texto o conversación.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el modelo no está pensado para producción por su condición de baseline.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos de lenguaje, pero la ausencia de datos sobre dominios fuera de MuJoCo LIBERO limita su generalización.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-M0-OnlineLinear
- Repositorio GitHub del proyecto Kinesis: https://github.com/isLinXu/Kinesis
- Página del proyecto Kinesis: https://islinxu.github.io/Kinesis/
- Modelo flagship relacionado: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Modelo v3 relacionado: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Modelo v3.1 relacionado: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Ablación M1: https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
- Ablación M2: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
