# AryanSudhirDev/Cognitive-Decline-Trajectory-V3

## Resumen

Cognitive-Decline-Trajectory-V3 es un repositorio de Hugging Face publicado por AryanSudhirDev que agrupa dos propuestas para la prediccion longitudinal del deterioro cognitivo a partir de datos tabulares de escalas como el MMSE. El componente principal y mas reciente es Mindspan-9B-LoReFT-Gemma2-VCAP, un adaptador LoReFT de rango 16 combinado con una fusion multimodal con compuertas (Gated Multimodal Fusion), entrenado sobre el modelo base congelado mlx-community/gemma-2-9b-it-4bit (9.241.401.344 parametros logicos). El adaptador tiene 948.225 parametros entrenables (aproximadamente 3,6 MB) y no incluye los pesos base.

En la raiz del repositorio se conserva sin cambios la version anterior Mindspan-MMSE-v3, una regla lineal LAD (v3_final_S7.json y v3_final_AMAX.json) con 13 parametros totales y solo 2 no nulos. El pipeline declarado es tabular-regression y el entrenamiento del adaptador se ha realizado exclusivamente con el conjunto VCAP (licencia CC0 1.0), sin datos PAQUID.

El interes actual del modelo reside en su enfoque hibrido: congelar un LLM de 9B y aprender unicamente un adaptador de baja dimension para predecir cambios en puntuaciones cognitivas, con intervalos cuantilicos (q10-q90) y probabilidad de declive igual o superior a 2 puntos. Es un proyecto de investigacion, no validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoReFT (rango 16) + Gated Multimodal Fusion sobre transformer Gemma 2 congelado |
| Parametros totales | 9.241.401.344 logicos (modelo base, no incluido); adaptador entrenable de 948.225 parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base en 4 bits (mlx-community/gemma-2-9b-it-4bit); no se detallan otras cuantizaciones del adaptador |
| Idiomas soportados | ingles (en) |
| Licencia | Mixta: Google Gemma Terms of Use para el adaptador 9B; GPL-2.0-or-later para la regla lineal V3; datos VCAP bajo CC0 1.0 |
| Formato de pesos | safetensors (model.safetensors) y scalers.npz |

## Arquitectura y entrenamiento

El modelo principal es un adaptador LoReFT (Low-Rank Representation Fine-Tuning) de rango 16 acoplado a una fusion multimodal con compuertas que inyecta caracteristicas tabulares longitudinales en las representaciones internas del LLM Gemma 2 9B congelado. Solo se entrenan 948.225 parametros, lo que permite el ajuste con recursos limitados mientras la red base permanece intacta.

El entrenamiento del adaptador se realizo exclusivamente sobre el conjunto VCAP (licencia CC0 1.0), sin usar datos PAQUID (paquid_used: false). El conjunto comprende 3.660 episodios para el refit final del checkpoint publicado, con un best_ival_loss de 0,6179 en la epoca 15. La evaluacion se llevo a cabo mediante validacion cruzada de 5 pliegues agrupada por sujeto, con una particion interna disjunta del 15 % de sujetos para early stopping y bagging de 5 semillas por pliegue. Los 6.263 descargas historicas del repositorio corresponden integramente a la release V3 anterior, no al adaptador 9B. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Prediccion de cambio longitudinal en la puntuacion MMSE (forecast_mmse y predicted_change_q50).
- Estimacion de intervalos descriptivos q10-q90 sobre el cambio pronosticado.
- Clasificacion probabilistica de declive significativo (prob_decline_le_2, umbral de 2 puntos).
- Prediccion de cinco dominios cognitivos: ss_DigSym, ss_LogMem, ss_Recall, ss_Voc y trails_B.
- Soporte de dos convenciones de puntuacion: S7 y AMAX.
- Verificacion de integridad mediante SHA-256 de model.safetensors y scalers.npz en el cargador autonomo.
- Inferencia local en Apple Silicon mediante MLX (mlx, mlx-lm y numpy).
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes, vision ni audio; el pipeline es tabular-regression.

## Casos de uso

- Investigacion epidemiologica longitudinal: estimar trayectorias de cambio en MMSE sobre cohortes con datos VCAP, usando el adaptador 9B junto con la regla lineal V3 como linea base.
- Modelado de dominios cognitivos especificos: predecir cambios en ss_DigSym, ss_LogMem, ss_Recall, ss_Voc y trails_B para estudios que necesitan desagregacion por dominio.
- Analisis de riesgo de declive rapido: usar prob_decline_le_2 para identificar episodios con riesgo elevado de caida de 2 o mas puntos, en contexto de investigacion observacional.
- Benchmarking metodologico: comparar un enfoque LoReFT + fusion multimodal con modelos tabulares clasicos (Ridge, LightGBM-L1, TabICL v2) sobre los mismos episodios VCAP.
- Reproducibilidad academica: ejecutar test_release.py y predict.py para validar resultados publicados sin descargar el modelo base completo (verificacion offline), o con la descarga de 5,22 GB sobre Apple Silicon.
- Experimentacion con adaptadores de baja dimension sobre LLMs congelados: usar la arquitectura LoReFT rango 16 como plantilla para tareas de regresion tabular con LLMs.
- Estudio comparativo de convenciones de puntuacion: gestionar S7 y AMAX en el mismo framework para analizar su impacto en MAE, RMSE y AUROC.

## Benchmarks y rendimiento

| Objetivo VCAP 65+ (n=695) | Persistencia MAE / RMSE / AUROC | Regla V3 MAE / RMSE / AUROC | 9B-LoReFT-VCAP MAE / RMSE / r_level / AUROC |
|---|---:|---:|---:|
| S7 | 1,593 / 2,366 / 0,500 | 1,158 / 1,700 / 0,707 | 1,214 / 1,724 / 0,099 / 0,725 |
| AMAX | 1,212 / 1,845 / 0,500 | 0,853 / 1,300 / 0,624 | 0,872 / 1,278 / 0,074 / 0,686 |

| Dominio VCAP (18-97 anos) | n | Persistencia MAE | Ridge MAE | LightGBM-L1 MAE | TabICL v2 MAE | 9B-LoReFT-VCAP MAE | vs Persistencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| ss_DigSym | 3.637 | 1,597 | 1,448 | 1,447 | 1,384 | 1,448 | -9,3 % |
| ss_LogMem | 3.635 | 2,154 | 1,868 | 1,873 | 1,828 | 1,868 | -13,3 % |
| ss_Recall | 3.622 | 2,135 | 1,816 | 1,842 | 1,746 | 1,818 | -14,8 % |
| ss_Voc | 3.646 | 1,531 | 1,374 | 1,378 | 1,320 | 1,366 | -10,8 % |
| trails_B | 3.331 | 2,727 | 2,385 | 2,372 | 2,292 | 2,377 | -12,8 % |

Los resultados de validacion cruzada corresponden al procedimiento de 5 pliegues con early stopping interno disjunto por sujeto y bagging de 5 semillas. El checkpoint publicado se reentreno sobre los 3.660 episodios completos de VCAP y no cuenta con evaluacion independiente sin sesgo. El adaptador supera a la persistencia en todos los objetivos y a la regla V3 en AUROC de declive (S7 y AMAX), r_level en S7 y RMSE en AMAX; en error bruto, TabICL v2 sigue siendo mas fuerte y la regla V3 mantiene ventaja en MAE sobre VCAP 65+.

## Requisitos de hardware

- Modelo base de 9.241.401.344 parametros en 4 bits: la descarga del checkpoint mlx-community/gemma-2-9b-it-4bit ocupa aproximadamente 5,22 GB; se requiere memoria unificada suficiente para cargar el base, orientado a Apple Silicon con MLX.
- Adaptador: aproximadamente 3,6 MB (model.safetensors y scalers.npz).
- Entorno de ejecucion documentado: Apple Silicon con MLX (pip install mlx mlx-lm numpy); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Verificacion offline: test_release.py se ejecuta sin descargar el base de 5,22 GB.
- GPU recomendadas, VRAM estimada, latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mindspan-9B-LoReFT-Gemma2-VCAP | 9,24B logicos / 948.225 entrenables | no disponible | LoReFT + fusion multimodal (Gemma 2) | Gemma Terms / VCAP CC0 | Publicado en este repositorio |
| Mindspan-v3-Linear-S7 | 13 totales / 2 no nulos | no aplica | Regla lineal LAD | GPL-2.0-or-later | Publicado en la raiz |
| Mindspan-v3-Linear-AMAX | 13 totales / 2 no nulos | no aplica | Regla lineal LAD | GPL-2.0-or-later | Publicado en la raiz |
| Mindspan-v2-4B-LoReFT-Qwen3 | 4,02B logicos / LoReFT head | no disponible | Fusion multimodal LoReFT (Qwen3-4B) | no disponible | Solo local |
| Mindspan-v2-9B-DoRA-LoReFT-Gemma2 | 9,24B logicos / 2,71M entrenables | no disponible | DoRA + LoReFT (Gemma 2) | no disponible | Solo local |
| Mindspan-v2-Ensemble-9B-4B-TabICL | no disponible | no disponible | Ensemble de 5 componentes | no disponible | Solo local |

Modelos tabulares de referencia evaluados por el autor en VCAP: Ridge, LightGBM-L1 y TabICL v2. TabICL v2 lidera en MAE bruto en los cinco dominios.

## Limitaciones y advertencias

- Solo para investigacion: no validado clinicamente; explicitamente no destinado a diagnostico, tratamiento ni cribado de Alzheimer.
- Rendimiento modesto en correlacion de nivel: r_level de 0,099 (S7) y 0,074 (AMAX); la AUROC de declive (0,725 y 0,686) no es alta.
- El checkpoint publicado se reentreno sobre los 3.660 episodios completos de VCAP y no tiene evaluacion independiente sin sesgo; las metricas CV corresponden al procedimiento previo de 5 pliegues.
- La licencia es mixta: el adaptador 9B se rige por Google Gemma Terms of Use, la regla lineal V3 por GPL-2.0-or-later y los datos VCAP por CC0 1.0; deben revisarse antes de uso comercial.
- El repositorio no incluye los pesos base; es obligatorio descargar mlx-community/gemma-2-9b-it-4bit bajo los terminos de Google.
- Idioma unicamente ingles; sin datos de soporte multilingue.
- Contexto maximo no documentado.
- Las 6.263 descargas historicas corresponden a la release V3 anterior, no al adaptador 9B; el contador compartido del repositorio puede inducir a confusion.
- El README aparece truncado en la seccion Mindspan-Next, por lo que faltan detalles completos de esa evaluacion.
- No hay informacion de sesgos especificos documentada por el autor; al tratarse de datos de salud, los sesgos de cohorte (VCAP) deben considerarse en cualquier uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AryanSudhirDev/Cognitive-Decline-Trajectory-V3
- Modelo base: https://huggingface.co/mlx-community/gemma-2-9b-it-4bit
- Aviso de terminos de Gemma: https://huggingface.co/AryanSudhirDev/Mindspan-9B-LoReFT-Gemma2-VCAP/blob/main/mindspan_9b_vcap/GEMMA_TERMS_NOTICE.md
- README del adaptador: https://huggingface.co/AryanSudhirDev/Mindspan-9B-LoReFT-Gemma2-VCAP/blob/main/mindspan_9b_vcap/README.md
- Aviso general: https://huggingface.co/AryanSudhirDev/Mindspan-9B-LoReFT-Gemma2-VCAP/blob/main/mindspan_9b_vcap/NOTICE.md
- Resultados agregados: https://huggingface.co/AryanSudhirDev/Mindspan-9B-LoReFT-Gemma2-VCAP/blob/main/mindspan_9b_vcap/aggregate_results.json
