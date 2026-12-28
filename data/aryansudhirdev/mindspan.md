# AryanSudhirDev/Mindspan

## Resumen

Mindspan-9B-LoReFT-Gemma2-VCAP es un adaptador de tipo LoReFT (Low-Rank Representation Fine-Tuning, rango 16) combinado con un modulo de fusion multimodal con compuerta (gated multimodal fusion) entrenado sobre el modelo base Gemma-2-9B-it en cuantizacion 4-bit de la organizacion mlx-community. Lo desarrolla AryanSudhirDev y resuelve un problema de regresion tabular: predecir la evolucion longitudinal de puntuaciones cognitivas (MMSE y un conjunto de pruebas de dominio multiple) a partir de datos clinicos estructurados. El adaptador tiene 948.225 parametros entrenables (~3,6 MB) sobre los 9.241.401.344 parametros logicos del modelo base, que no se distribuye con el repositorio.

Es relevante por dos motivos. Primero, demuestra que un adaptador de menos de un millon de parametros sobre un modelo de lenguaje congelado de 9B puede igualar o superar a metodos tabulares clasicos (Ridge, LightGBM) en prediccion longitudinal dentro del dominio VCAP, el conjunto de datos cognitivo de acceso abierto. Segundo, el repositorio combina dos releases con licencias distintas: el adaptador Gemma-2 bajo los Google Gemma Terms of Use y una regla lineal previa (Mindspan-MMSE-v3) bajo GPL-2.0-or-later, lo que exige revisar la atribucion legal antes de reutilizar los pesos.

El entrenamiento se ha hecho exclusivamente con VCAP (CC0 1.0), sin datos de la cohorte PAQUID. El modelo es de investigacion: no esta validado clinicamente ni debe usarse para diagnostico, tratamiento ni cribado de Alzheimer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoReFT (rango 16) + Gated Multimodal Fusion sobre transformer Gemma-2-9B-it congelado en 4 bits (MLX) |
| Parametros totales | 9.241.401.344 logicos (base); 948.225 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base servido en 4-bit (mlx-community/gemma-2-9b-it-4bit); adaptador en safetensors de precision nativa |
| Idiomas soportados | en |
| Licencia | mixed-gemma-and-gpl-2.0-or-later: adaptador 9B bajo Google Gemma Terms of Use; releases V3 raiz bajo GPL-2.0-or-later |
| Formato de pesos | safetensors (model.safetensors + scalers.npz, con verificacion de checksums SHA-256) |
| Pipeline | tabular-regression |
| Tipo de release | adaptador (base no incluida en el repo) |
| Tamano del repositorio | 0,0 GB (repo sin pesos base; adaptador ~3,6 MB) |
| Framework de inferencia | MLX / mlx-lm (Apple Silicon) |

## Arquitectura y entrenamiento

El componente principal es un adaptador LoReFT de rango 16 que interviene las representaciones ocultas del transformer de Gemma-2-9B-it, congelado y cuantizado a 4 bits mediante MLX. A esta intervencion en las representaciones se suma un modulo de gated multimodal fusion que incorpora las variables tabulares clinicas: la salida del modulo se concatena o combina con la representacion del texto antes de generar la prediccion. El adaptador solo entrena 948.225 parametros, tres ordenes de magnitud por debajo del modelo base.

El entrenamiento se realizo exclusivamente con 3.660 episodios de VCAP (licencia CC0 1.0), sin datos de PAQUID, y se refito el modelo final sobre todos los episodios disponibles con `best_ival_loss=0.6179` en la epoca 15. La evaluacion reportada en la model card es una validacion cruzada de 5 pliegues agrupada por sujeto, con parada temprana interna disjunta por sujeto al 15% y ensamblado de 5 semillas por pliegue. El modelo publicado no tiene evaluacion independiente fuera de esa validacion. No se menciona RLHF, DPO ni entrenamiento por preferencias.

El repositorio conserva tambien la release anterior Mindspan-MMSE-v3 (regla lineal LAD con 13 parametros totales y 2 no nulos, en `v3_final_S7.json` y `v3_final_AMAX.json`), sin modificaciones. Las descargas historicas del repositorio (~6.263) corresponden a esa release V3, no al adaptador 9B, segun aclara el propio autor.

## Capacidades

- Regresion tabular longitudinal sobre datos cognitivos: prediccion de `forecast_mmse`, `predicted_change_q50`, intervalos descriptivos `q10`-`q90` y probabilidad `prob_decline_le_2`.
- Prediccion multi-dominio de cambio cognitivo en cinco variables: `ss_DigSym`, `ss_LogMem`, `ss_Recall`, `ss_Voc` y `trails_B`.
- Tres modos de convencion de puntuacion conmutables por linea de comandos (`--convention S7` y `--convention AMAX`).
- Inferencia local en Apple Silicon mediante MLX y mlx-lm, con carga del modelo base desde Hugging Face bajo los Google Gemma Terms of Use.
- Verificacion criptografica de pesos (SHA-256 de `model.safetensors` y `scalers.npz`) integrada en el loader.
- Pruebas offline de verificacion (`test_release.py`) que no requieren descargar los 5,22 GB del modelo base.
- No se declaran capacidades de generacion de texto abierto, codigo, matematicas generales, vision, audio ni tool calling mas alla del proposito de regresion tabular.

## Casos de uso

- Investigacion epidemiologica sobre cohortes abiertas: investigador que dispone de datos del estudio VCAP puede predecir cambios a 5-10 anios en MMSE y baterias cognitivas sin levantar su propia infraestructura de entrenamiento, reutilizando el adaptador y los scalers publicados.
- Analisis de sensibilidad de convenciones de puntuacion: el switch entre `S7` y `AMAX` permite comparar como varia la prediccion de deterioro segun la convencion de calculo del MMSE, algo util para estandares de replicacion.
- Validacion de metodos tabulares alternativos: el adaptador sirve de referencia frente a Ridge, LightGBM o TabICL v2 para benchmarks de regresion tabular con datos longitudinales, como muestra la comparativa multi-dominio de la ficha.
- Prototipado en escritorio con Apple Silicon: el flujo de MLX se ejecuta en Mac sin CUDA ni infraestructura cloud, lo que permite ciclos de iteracion rapidos en local con modelos de 9B en 4 bits.
- Ensamblados (stacking) con modelos tabulares clasicos: el adaptador puede combinarse con TabICL v2 o GBDT como una vista mas del ensamblado, tal como se explora en la release local Mindspan-v2-Ensemble.
- Auditoria de reproducibilidad: el repositorio incluye JSON de resultados agregados, checksums y un script de test offline; se puede auditar la reproducibilidad de una reclamacion concreta (por ejemplo, AUROC de declive) sin descargar el modelo base.
- Evaluacion docente de LoReFT: como ejemplo didactico de adaptacion de parametros eficiente con menos de un millon de parametros sobre un LLM congelado para una tarea de regresion.

## Benchmarks y rendimiento

Resultados de validacion cruzada 5-fold agrupada por sujeto sobre VCAP (65+), n=695. La columna 9B-LoReFT-VCAP reporta MAE / RMSE / `r_level` / AUROC:

| Objetivo VCAP 65+ | Persistencia (MAE / RMSE / AUROC) | Regla V3 (MAE / RMSE / AUROC) | 9B-LoReFT-VCAP (MAE / RMSE / r_level / AUROC) |
|---|---|---|---|
| S7 | 1,593 / 2,366 / 0,500 | 1,158 / 1,700 / 0,707 | 1,214 / 1,724 / 0,099 / 0,725 |
| AMAX | 1,212 / 1,845 / 0,500 | 0,853 / 1,300 / 0,624 | 0,872 / 1,278 / 0,074 / 0,686 |

Resultados multi-dominio sobre VCAP (edades 18-97), MAE:

| Variable | n | Persistencia | Ridge | LightGBM-L1 | TabICL v2 | 9B-LoReFT-VCAP | Vs persistencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ss_DigSym` | 3.637 | 1,597 | 1,448 | 1,447 | 1,384 | 1,448 | -9,3% |
| `ss_LogMem` | 3.635 | 2,154 | 1,868 | 1,873 | 1,828 | 1,868 | -13,3% |
| `ss_Recall` | 3.622 | 2,135 | 1,816 | 1,842 | 1,746 | 1,818 | -14,8% |
| `ss_Voc` | 3.646 | 1,531 | 1,374 | 1,378 | 1,320 | 1,366 | -10,8% |
| `trails_B` | 3.331 | 2,727 | 2,385 | 2,372 | 2,292 | 2,377 | -12,8% |

Conclusion declarada por el autor: el adaptador supera a la persistencia en todos los objetivos, mejora a V3 en AUROC de declive (S7 y AMAX), en `r_level` de S7 y en RMSE de AMAX; en error bruto la referencia TabICL v2 sigue siendo la mas fuerte y la regla V3 `29` / `max(b,29)` mantiene ventaja de MAE en la zona proxima al techo de VCAP 65+.

No se han publicado resultados en benchmarks generales de LLM (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el adaptador ocupa ~3,6 MB; el modelo base Gemma-2-9B-it en 4 bits necesita aproximadamente 5,22 GB de descarga segun la model card. El uso efectivo de memoria depende del runtime MLX.
- Escenario de despliegue: el repositorio esta orientado a Apple Silicon mediante MLX y mlx-lm. No se documentan instrucciones para CUDA, vLLM, TGI ni llama.cpp.
- GPU: no disponible en la informacion proporcionada. Para Apple Silicon, cabe en un Mac con al menos 5,22 GB de memoria unificada disponibles para los pesos; el modelo no se distribuye para GPU consumer concreta en la documentacion.
- Herramientas de despliegue: MLX y mlx-lm. No hay soporte declarado para Ollama, llama.cpp, vLLM ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Alternativa sin GPU: la evaluacion del baseline V3 (regla lineal de 13 parametros, 2 no nulos) puede ejecutarse en CPU sin modelo base.

## Comparativa con modelos similares

| Modelo | Tipo / Base | Parametros | Datos de entrenamiento | Licencia | Estado |
|---|---|---|---|---|---|
| Mindspan-9B-LoReFT-Gemma2-VCAP | LoReFT + Gated Multimodal Fusion sobre Gemma-2-9B-it-4bit | 9,24B logicos / 948.225 entrenables | VCAP (CC0 1.0) | Google Gemma Terms of Use | Publicado en este repo |
| Mindspan-v3-Linear-S7 / AMAX | Regla lineal LAD | 13 totales / 2 no nulos | VCAP (CC0 1.0) | GPL-2.0-or-later | Publicado en raiz |
| Mindspan-v2-4B-LoReFT-Qwen3 | LoReFT fusion multimodal sobre Qwen3-4B | 4,02B logicos | VCAP + PAQUID | no disponible | Solo local |
| Mindspan-v2-9B-DoRA-LoReFT-Gemma2 | DoRA + LoReFT sobre Gemma-2-9B-it-4bit | 9,24B logicos / 2,71M entrenables | VCAP + PAQUID | no disponible | Solo local |
| TabICL v2 (referencia tabular en benchmark) | Tabular in-context learning | no aplicable (modelo tabular) | no disponible | no disponible | Referencia externa en la comparativa |

En la comparativa multi-dominio, TabICL v2 obtiene el MAE mas bajo en las cinco variables, por delante del adaptador 9B, de LightGBM-L1, de Ridge y de la persistencia.

## Limitaciones y advertencias

- El modelo es de investigacion y no esta validado clinicamente. La model card prohibe explicitamente su uso para diagnostico, tratamiento y cribado de Alzheimer.
- La validacion reportada es 5-fold agrupada por sujeto; el `model.safetensors` publicado se refito sobre los 3.660 episodios completos y no tiene evaluacion imparcial independiente, por lo que las metricas de CV pueden ser optimistas.
- Las correlaciones de nivel reportadas (`r_level` 0,099 en S7 y 0,074 en AMAX) son muy bajas: el modelo discrimina declive (AUROC) mejor que ordena niveles absolutos.
- El modelo solo soporta ingles segun la etiqueta de idioma del repositorio; no hay datos sobre su comportamiento en otros idiomas.
- El adaptador no incluye los pesos base de Gemma-2; requiere descargar `mlx-community/gemma-2-9b-it-4bit` bajo los Google Gemma Terms of Use, que imponen restricciones de uso adicionales a la licencia GPL-2.0-or-later de las releases V3.
- La licencia es mixta (`mixed-gemma-and-gpl-2.0-or-later`); antes de uso comercial hay que verificar por separado Gemma Terms y GPL, cosa que la ficha no puede resolver.
- El contador de descargas (~6.263) mezcla las releases V3 y 9B, segun aclara el propio autor: no sirve como indicador de adopcion del adaptador.
- No hay datos publicados de sesgo, alucinacion, latencia, throughput ni requisitos de GPU fuera de Apple Silicon.
- El repositorio ocupa 0,0 GB (adaptador de ~3,6 MB): no es un modelo autosuficiente y requiere descarga adicional de ~5,22 GB para inferir.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/AryanSudhirDev/Mindspan
- Modelo base: https://huggingface.co/mlx-community/gemma-2-9b-it-4bit
- Aviso de terminos Gemma: https://huggingface.co/AryanSudhirDev/Mindspan-9B-LoReFT-Gemma2-VCAP/blob/main/mindspan_9b_vcap/GEMMA_TERMS_NOTICE.md
- Repo alternativo (URL mencionada en la model card): https://huggingface.co/AryanSudhirDev/Mindspan-9B-LoReFT-Gemma2-VCAP
- No se han proporcionado papers, blogs ni demos adicionales en la informacion disponible.
