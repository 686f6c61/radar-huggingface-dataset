# IUseAMouse/TimeJEPA-EBM-tiny

## Resumen

TimeJEPA-EBM-tiny es un modelo de series temporales desarrollado por IUseAMouse, un autor individual que lo entrenó con tres RTX 3090 fuera de cualquier laboratorio o empresa. Se trata de una Joint Embedding Predictive Architecture (JEPA) preentrenada sobre 15.850 millones de observaciones de series temporales públicas y que, en lugar de generar predicciones, se lee como un modelo basado en energía: dada una ventana de contexto y un futuro candidato, devuelve una energía escalar baja cuando el futuro es plausible para ese contexto.

Con 1.135.717 parámetros (aproximadamente 1,1 M), es la variante "tiny" de una receta que también existe a 3,4 M como TimeJEPA-EBM-mini. Su relevancia radica en que el checkpoint liberado es el de preentrenamiento sin ajuste posterior, y aun así funciona como juez zero-shot: ordena el futuro real por encima de alternativas generadas por bootstrap, convierte un predictor puntual en probabilístico sin entrenamiento adicional y su encoder congelado sirve como extractor de características para clasificación, detección de anomalías y predicción de eventos en sistemas físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Joint Embedding Predictive Architecture (JEPA) con encoder por parches y predictor de embeddings; leída como energy-based model |
| Parametros totales | 1.135.717 (1,1 M); el encoder solo supone 0,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas por parches; los experimentos usan 128 valores por canal en CAFE) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El encoder embebe una ventana de la serie parche a parche; el predictor, a partir de los embeddings del contexto, produce los embeddings de los parches que siguen. El preentrenamiento acerca los embeddings predichos a los del futuro real, lo que convierte al modelo congelado en una función de energía sobre pares (contexto, futuro): E(x, y) = 1 - cos(pred(enc(x)), enc(y)). El candidato se codifica por separado usando las estadísticas de normalización del contexto, convención de entrenamiento de estos checkpoints. Nada se entrena específicamente para la tarea de juzgar: el checkpoint liberado es el de preentrenamiento tal cual se guardó (`epoch01_valloss0.6420`), tras una época del corpus y el comienzo de una segunda.

El entrenamiento se realizó sobre 15.850 millones de observaciones de series temporales públicas, con tres RTX 3090, por un único autor. No se detalla en la información disponible la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO. La innovación destacable es el uso del objetivo JEPA como energía de verificación zero-shot, lo que permite reordenar candidatos de un predictor puntual y detectar la dirección temporal (flecha del tiempo) sin entrenamiento supervisado adicional.

## Capacidades

- Puntuación de plausibilidad: dada una ventana de contexto y un futuro candidato, devuelve una energía escalar; no genera texto ni predicciones por sí mismo.
- Ranking zero-shot de futuros: ordena el futuro real por encima de 32 block bootstraps del pasado de la serie, el naive estacional y la verdad (rango normalizado 0,219 frente a 0,500 de azar).
- Conversión de predictor puntual a probabilístico sin entrenamiento: reordena y pondera un pool de candidatos generados por un proposer para leer cuantiles.
- Dirección temporal: separa un futuro de su reversión temporal con AUC 0,808 y detecta respuestas invertidas a acciones con AUC 0,935 (linaje anterior, corpus mixto).
- Encoder congelado como extractor de características: clasificación (19 datasets), identificación de anomalías (12) y predicción de eventos (15) vía CAFE, con 128 valores por canal y un forward pass.
- Verificación de proposers: con un proposer sesgado, el juez desplaza masa hacia el centro alternativo del pool.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo numérico de series temporales.

## Casos de uso

- Verificación de pronósticos en producción: integrar el modelo como juez que puntúa los candidatos generados por un forecaster existente (por ejemplo TTM-R3) y descarta futuros implausibles antes de emitir la predicción final, reduciendo el error en benchmarks de pronóstico.
- Pronóstico probabilístico sin reentrenar: envolver un predictor puntual con un pool de candidatos por bootstrap estacional, puntuarlos con TimeJEPA-EBM-tiny y leer cuantiles ponderados; útil cuando se necesitan intervalos de confianza y no hay presupuesto de entrenamiento.
- Detección de anomalías en sistemas físicos: usar el encoder congelado con una pequeña cabeza de clasificación sobre lecturas de turbinas eólicas, brazos robóticos, naves espaciales o ríos para identificar comportamientos anómalos.
- Monitorización de infraestructura crítica: aplicar el encoder a series de sensores (electricidad horaria, meteorología) para clasificar estados operativos y predecir eventos, aprovechando su rendimiento en CAFE (0,7101 de media).
- Selección de modelos y control de calidad de datos: puntuar futuros candidatos generados por distintos forecasters y elegir el más plausible para un contexto dado, sin necesidad de ground truth.
- Investigación en modelos de energía para series temporales: servir como checkpoint de referencia pequeño (1,1 M) para estudiar JEPA, energía de verificación y dirección temporal en entornos con recursos limitados.
- Validación de simulaciones: en entornos simulados con dinámica conocida (termostato), usar la energía para comprobar que las trayectorias respetan la causalidad temporal y la respuesta a acciones.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Rango normalizado del futuro real entre 34 candidatos (azar 0,500) | 0,219 (checkpoint liberado) |
| Mismo rango tras finetuning como forecaster | 0,349 |
| Top 20 % de candidatos (6 configuraciones GIFT-Eval, 100 instancias) | 63 % de las veces |
| Correlación de la energía con el MAE del candidato | 0,35 |
| Mejor dominio (electricidad horaria) / peor (solar 10 min) | 0,036 / 0,477 |
| TTM-R3 + juez en Nixtla long-horizon (WQL vs naive estacional; ettm1/ettm2/etth1/etth2/weather/exchange) | 0,77 / 0,72 / 0,71 / 0,78 / 0,64 / 0,78 (frente a 0,88 / 0,81 / 0,85 / 0,95 / 0,63 / 0,88 solo con TTM-R3) |
| TTM-R3 + juez en GIFT-Eval (97 configuraciones, CRPS del pronóstico puntual colapsado) | 0,6732 (frente a 0,7258 solo con TTM-R3) |
| Coste en GIFT-Eval: aumento del error de la mediana (MASE) | +3,8 %; cobertura del intervalo del 80 %: 0,62 frente a 0,80 nominal |
| AUC separación futuro vs reversión temporal | 0,808 |
| AUC respuesta invertida a acción | 0,935 |
| CAFE (media de C/A/FE), encoder congelado | 0,7101 (C 0,8119; A 0,6338; FE 0,6845) |

Comparativa CAFE frente a otros modelos (misma evaluación, commit `a3bfe49`): Saturn-20M 0,7433; Saturn-10M 0,7408; Saturn-1M 0,7337; Chronos-2 (119,5 M) 0,7328; ci-proto (167 M) 0,7307; Mantis (8,1 M) 0,7286; TimeJEPA-EBM-mini (3,4 M) 0,7217; Tafsut-Synth (102,9 M) 0,7142; TimeJEPA-EBM-tiny (1,1 M) 0,7101; NuTime (1,2 M) 0,7097; TiRex-2 (82,5 M) 0,7067; Timestral-209M 0,7014; Timestral-5M 0,6947; TimesFM-3 (330,7 M) 0,6862.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,1 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo entrenó con tres RTX 3090, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en CPU.
- Opciones de despliegue: la librería `timejepa` indicada en la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo). El uso vía CAFE está disponible en https://github.com/Forgis-Labs/CAFE.
- Latencia y throughput estimados: no disponibles; por el tamaño (1,1 M) y el uso de un forward pass con 128 valores por canal en CAFE, la inferencia es de milisegundos en GPU consumer, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | CAFE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeJEPA-EBM-tiny | 1,1 M | JEPA + energy-based, juez zero-shot | 0,7101 | apache-2.0 | Hugging Face |
| TimeJEPA-EBM-mini | 3,4 M | Misma receta, mayor tamaño | 0,7217 | no disponible en la información | Hugging Face |
| NuTime | 1,2 M | Modelo de series temporales de tamaño similar | 0,7097 | no disponible | no disponible |
| Saturn-1M | 0,97 M | Modelo de series temporales pequeño | 0,7337 | no disponible | no disponible |
| Chronos-2 | 119,5 M | Modelo fundacional de series temporales | 0,7328 | no disponible | no disponible |
| TimesFM-3 | 330,7 M | Modelo fundacional de series temporales | 0,6862 | no disponible | no disponible |

La comparativa se limita a la métrica CAFE publicada en la model card; no hay datos de benchmarks comunes de pronóstico para todos los modelos. TimeJEPA-EBM-tiny destaca por ofrecer capacidad de juicio zero-shot con 1,1 M de parámetros, algo que los modelos comparables no documentan.

## Limitaciones y advertencias

- El modelo no genera predicciones: solo puntúa pares (contexto, futuro); requiere un proposer externo para pronosticar.
- El checkpoint liberado es el de preentrenamiento (una época y el inicio de una segunda); no está ajustado para la tarea de juzgar ni para pronosticar.
- El ajuste fino como forecaster degrada la capacidad de juez (rango 0,349 frente a 0,219): juez y forecaster son checkpoints distintos.
- Rendimiento desigual por dominio: fuerte en electricidad horaria (rango 0,036) y débil en solar de 10 minutos (0,477).
- En GIFT-Eval, la ganancia en CRPS se paga con un aumento del 3,8 % en MASE y una cobertura del intervalo del 80 % de solo 0,62 frente a 0,80 nominal; los números son comparaciones pareadas, no de leaderboard.
- Los resultados de dirección temporal (AUC 0,808 y 0,935) provienen de un linaje anterior con corpus mixto, no del checkpoint liberado.
- No se documentan sesgos, idiomas ni cuantizaciones; al ser un modelo numérico, no aplican sesgos lingüísticos, pero sí posibles sesgos de dominio según la composición del corpus de 15.850 millones de observaciones, no detallada.
- Licencia apache-2.0: permite uso comercial con atribución y aviso de cambios; sin restricciones adicionales conocidas.
- Entrenado por un único autor en tres RTX 3090: no hay garantías de soporte, mantenimiento ni validación externa más allá de los experimentos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/IUseAMouse/TimeJEPA-EBM-tiny
- TimeJEPA-EBM-mini: https://huggingface.co/IUseAMouse/TimeJEPA-EBM-mini
- CAFE (repositorio): https://github.com/Forgis-Labs/CAFE
