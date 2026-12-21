# gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA

## Resumen

Kinesis-JEPA M2 OpenSolved-ZTCTA es un modelo de mundo (world model) para robótica y visión-motora desarrollado por el autor gatilin en el marco del proyecto Kinesis. Con 4,53 millones de parámetros, implementa una ablación controlada denominada Zero-Template Centered Tangent Alignment (ZT-CTA), que aísla la contribución de la alineación entre lenguaje y desplazamiento en el espacio latente mediante una cabeza de alineación tangencial centrada con rango de fibra 16. El modelo combina esta cabeza con un actor de intención de cuatro ranuras y un predictor residual causal de un paso.

El checkpoint forma parte de una suite de ablaciones JEPA de cuatro modelos entrenados sobre el mismo conjunto de datos dual-view MuJoCo LIBERO (4.706 fotogramas, 3.061 ventanas de entrenamiento, 554 de validación, 56 clips de verbos direccionales y 12 pares de antónimos no vistos, sin coordenadas 3D privilegiadas). Su relevancia radica en que permite medir de forma aislada el efecto de la alineación tangencial frente a otras variantes como Roll-JEPA, y en que publica métricas detalladas de rollout, sorpresa visual y control en bucle cerrado.

No es un modelo de lenguaje: es un componente de investigación para representación latente visuomotora, predicción de dinámica y control robótico, con un pipeline declarado de robótica y pesos en formato PyTorch y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con cabeza CenteredTangentAlignHead (`fiber_rank=16`), actor FourSlotIntentActor y predictor residual causal de 1 paso |
| Parametros totales | 4.528.035 elementos tensoriales (4.526.210 entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de mundo latente, no de lenguaje; dimensión latente 256) |
| Tipos de cuantizacion | No disponible (exportación en F32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`m2_open_solved_ztcta.pt`) y safetensors (`model.safetensors`, F32) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia JEPA: aprende representaciones latentes y predice su evolución en lugar de reconstruir píxeles. La variante M2 sustituye el rollout factorizado temporalmente de Roll-JEPA (BPTT con factor `4 × 4`) por un predictor residual causal de un paso, y añade una cabeza de alineación tangencial centrada (`CenteredTangentAlignHead`) con rango de fibra 16 que alinea lenguaje y desplazamiento en el espacio latente sin plantillas. El actor de intención de cuatro ranuras recibe `[z_t, m_t, z_t * m_t, A(a_{t-1})]`, combinando el estado latente, una máscara o intención, su producto y la acción anterior transformada.

El entrenamiento se realizó sobre un conjunto dual-view de MuJoCo LIBERO con 4.706 fotogramas, 3.061 ventanas de entrenamiento y 554 de validación, con 56 clips de verbos direccionales y 12 pares de antónimos no vistos, sin coordenadas 3D privilegiadas. No se menciona RLHF, DPO ni datos de lenguaje natural; el objetivo es la predicción de dinámica visuomotora y la alineación de instrucciones verbales con desplazamientos. La ablación prescinde explícitamente de EMA/VICReg y del rollout factorizado, para aislar el efecto de ZT-CTA.

## Capacidades

- Predicción de dinámica latente a múltiples horizontes (t+1, t+4, t+8, t+16) con coseno de rollout de 0,9920 a 0,8837.
- Representación visuomotora a partir de observaciones dual-view de MuJoCo LIBERO.
- Detección de sorpresa visual (ROC-AUC global 0,9601; teleport 0,9988; slip 0,9213).
- Predicción de chunks de acción (MAE de validación 0,1050 global, 0,0880 en paso 1).
- Alineación lenguaje-desplazamiento mediante ZT-CTA, con precisión de inversión de antónimos no vistos del 16,7 % y tasa de antisimetría del 25,0 %.
- Control en bucle cerrado puramente visual en LIBERO: 0,0 % de tasa de éxito (0/8), lo que indica que no es un modelo de control desplegable por sí solo.
- No dispone de generación de texto, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en representaciones JEPA para robótica: sirve como punto de referencia de ablación para medir cuánto aporta la alineación tangencial centrada frente a Roll-JEPA o a un encoder lineal fijo, comparando métricas de rollout y rango efectivo.
- Detección de anomalías en simulación visuomotora: el ROC-AUC de 0,9988 en eventos de teleport y 0,9213 en deslizamiento permite usarlo como módulo de sorpresa visual en entornos MuJoCo para señalar transiciones físicamente inconsistentes.
- Predicción de chunks de acción en pipelines de imitación: con un MAE de 0,1050 en validación, puede integrarse como cabeza de predicción de acciones en un bucle de planificación de corto horizonte sobre LIBERO.
- Estudio de alineación lenguaje-acción: los 12 pares de antónimos no vistos permiten evaluar la capacidad de invertir instrucciones verbales direccionales, útil para analizar sesgos de composición en modelos de mundo.
- Benchmark de eficiencia en hardware de consumo: con 7,61 ms (131,4 Hz) en Apple M3 Max por MPS, sirve para validar latencias de inferencia de modelos de mundo pequeños en portátiles.
- Base para destilación o inicialización de modelos mayores: al ser un checkpoint de 4,53 M de parámetros con pesos en F32 y safetensors, puede reutilizarse como inicialización en experimentos de la familia Kinesis v3 o v3.1.
- Reproducción de experimentos: el repositorio incluye `config.json`, `stats`, `meta`, `train_info` y `eval_offline`, lo que facilita replicar las métricas publicadas en un entorno de investigación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rollout cosine (t+1 / t+4 / t+8 / t+16) | 0,9920 / 0,9726 / 0,9396 / 0,8837 |
| Rollout Rel-L2 drift (t+1 / t+4 / t+8 / t+16) | 0,0988 / 0,2021 / 0,3142 / 0,4561 |
| Effective rank (ID / OOD) | 7,01 / 7,29 (dead_dims=0) |
| Val action chunk MAE (global / paso 1) | 0,1050 / 0,0880 |
| Visual surprise ROC-AUC (global / teleport / slip) | 0,9601 / 0,9988 / 0,9213 |
| Unseen antonym verb reversal accuracy | 16,7 % (antisym 25,0 %, mutual_cos 0,4292) |
| Pure-visual closed-loop LIBERO SR | 0,0 % (0/8) |
| Latencia / frecuencia en Apple M3 Max (MPS) | 7,61 ms (131,4 Hz) |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 (4,53 M de parámetros equivalen a unos 18 MB de pesos); el consumo real dependerá de las activaciones y del tamaño de las observaciones de entrada.
- GPU recomendadas: no se especifican; el autor reporta 7,61 ms (131,4 Hz) en Apple M3 Max vía MPS.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no hay datos publicados de latencia en RTX 4090, A100 o H100.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load` y `OpenSolvedZTCTAModel` del repositorio Kinesis), exportación safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 7,61 ms por paso y 131,4 Hz en Apple M3 Max con MPS; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Dim. latente | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kinesis-JEPA M2 OpenSolved-ZTCTA | 4,53 M | 256 | No disponible | cos(t+16)=0,8837; Surprise AUC=0,9601; LIBERO SR 0,0 % | Apache 2.0 | Hugging Face |
| Kinesis-JEPA M1 RollJEPA | 2,84 M | 256 | No disponible | Surprise AUC=0,9756; EffRank=4,48 | Apache 2.0 | Hugging Face |
| Kinesis-JEPA M0 OnlineLinear | 0,36 M | 256 | No disponible | 775 Hz; transición lineal de 1 paso | Apache 2.0 | Hugging Face |
| Kinesis-JEPA v2 (M3 Robust) | 5,93 M | 256 | No disponible | cos(t+16)=0,9758; EffRank=24,95; LIBERO SR 37,5 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Tasa de éxito nula en control en bucle cerrado puramente visual en LIBERO (0,0 %, 0/8): no es un modelo de control desplegable sin componentes adicionales.
- Precisión baja en inversión de antónimos no vistos (16,7 %) y tasa de antisimetría del 25,0 %, lo que indica una alineación lenguaje-desplazamiento todavía limitada.
- Rango efectivo bajo (7,01 en distribución y 7,29 fuera de distribución) frente a los 24,95 del modelo v2, lo que sugiere una representación latente menos rica.
- Entrenado exclusivamente en MuJoCo LIBERO con 4.706 fotogramas; no hay evidencia de generalización a robots reales ni a otros dominios.
- Sin datos de sesgo, alucinación o comportamiento multilingüe porque no es un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no está pensado para producción sin validación adicional.
- No se documentan tipos de cuantización ni soporte de frameworks de inferencia estándar de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
- Repositorio Kinesis: https://github.com/isLinXu/Kinesis
- Página del proyecto: https://islinxu.github.io/Kinesis/
- Kinesis-JEPA-v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Kinesis-JEPA-v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Kinesis-JEPA-v3.1: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Kinesis-JEPA-M1-RollJEPA: https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
- Kinesis-JEPA-M0-OnlineLinear: https://huggingface.co/gatilin/Kinesis-JEPA-M0-OnlineLinear
