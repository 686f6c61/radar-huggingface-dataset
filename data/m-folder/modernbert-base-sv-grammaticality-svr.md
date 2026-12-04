# m-folder/modernbert-base-sv-grammaticality-svr

## Resumen

`m-folder/modernbert-base-sv-grammaticality-svr` es un artefacto de inferencia que empaqueta una cabeza de regresion SVR sobre un extractor de caracteristicas congelado basado en `AI-Sweden-Models/ModernBERT-base`. El objetivo es puntuar de forma continua la correccion gramatical de texto en sueco, devolviendo un valor en el intervalo `[0, 1]`. Lo desarrolla el usuario `m-folder` y se distribuye con licencia Apache 2.0.

No se trata de un modelo de lenguaje generativo, sino de un pipeline hibrido Transformers + scikit-learn: el encoder ModernBERT (149.655.232 parametros, revision fijada `0bf738233da3c1bd32bc88cdbeb2c2c01dbac0eb`) produce embeddings mediante mean pooling ponderado por mascara de atencion sobre `last_hidden_state`, con `max_length=128`, y un `StandardScaler` + `SVR` con kernel RBF realiza la regresion final. El artefacto publicado contiene unicamente el fichero `svr.joblib`; los pesos del encoder se referencian, no se duplican.

Su relevancia es acotada y experimental: es una variante seleccionada en validacion (E2-W) de un estudio comparativo sobre aumento de datos sinteticos y reponderacion por fuente. Los resultados muestran que la mejora respecto a la variante solo con datos oficiales (E1) no es estadisticamente significativa, por lo que debe interpretarse como una pieza de investigacion reproducible mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: encoder transformer (ModernBERT-base, congelado) + regresor SVR (kernel RBF) sobre features con mean pooling ponderado por atencion |
| Parametros totales | 149.655.232 (solo el encoder; la cabeza SVR se almacena como artefacto `joblib`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 128 tokens (`max_length=128`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `svr.joblib` (pickle/joblib) para la cabeza; encoder referenciado desde `AI-Sweden-Models/ModernBERT-base` (safetensors en el repo base) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas. La primera es el encoder `ModernBERT-base` de AI Sweden, usado en modo congelado y en CPU, que genera representaciones a partir de un maximo de 128 tokens; el pooling es una media ponderada por la mascara de atencion aplicada sobre `last_hidden_state`. La segunda etapa es un `StandardScaler` seguido de un `SVR(C=1.0, kernel='rbf', epsilon=0.1)` que produce la puntuacion continua, recortada al rango `[0, 1]`.

El entrenamiento de la cabeza usa reponderacion por fuente (`svr__sample_weight`): peso `3.096104` sobre `385` ejemplos oficiales y `0.596298` sobre `1.999` ejemplos sinteticos de Talbanken, normalizados a media `1.0` con un `50%` de peso por fuente. El `StandardScaler` no se pondera. La seleccion de configuracion se hizo sobre un split de validacion oficial de `93` ejemplos con separacion por grupos, congelando configuraciones antes de evaluar en test. La variante elegida (E2-W) obtuvo el mayor Spearman de validacion (`0.3221`) frente a E1 (`0.3087`) y E2 (`0.2665`). No se documenta uso de RLHF ni DPO, al no ser un modelo generativo.

## Capacidades

- Puntuacion continua de correccion gramatical en sueco, con salida en `[0, 1]`.
- Deteccion de errores morfosintacticos, con limitaciones reconocidas en errores sutiles de un solo token (concordancia de plural, formas finitas frente a infinitivo).
- Inferencia en CPU con throughput medido de aproximadamente `525` muestras por minuto (`n=120`, Intel Core Ultra 7 255H, 16 hilos, `batch_size=8`, cache local de HF).
- Ejecucion por CLI mediante `predict.py --input test.jsonl --output scores.jsonl` en el repositorio companion.
- Carga programatica via `transformers` + `joblib` + `huggingface_hub`.
- Verificacion de integridad mediante SHA256 del artefacto (`a42d9f3d9793ac7110bbe4030efaead0553b07e83ddfe1e4c7a872bed31caf30`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es un modelo discriminativo de regresion.

## Casos de uso

- Filtrado de corpus suecos: puntuar automaticamente frases de un corpus antes de usarlas en entrenamiento o en analisis linguistico, descartando aquellas con puntuacion baja. Adecuado por su bajo coste en CPU y su throughput medido.
- Control de calidad en pipelines de traduccion automatica: puntuar las hipotesis generadas en sueco para detectar salidas agramaticales antes de su publicacion o revision humana.
- Priorizacion en revision editorial: ordenar oraciones candidatas por puntuacion para que los revisores humanos se centren primero en las de menor valor.
- Investigacion linguistica cuantitativa: obtener una medida continua y reproducible de aceptabilidad gramatical para estudios sobre fenomenos morfosintacticos del sueco.
- Evaluacion de sistemas de correccion gramatical (GEC): usar la puntuacion como metrica auxiliar o señal de regresion en la comparacion de correctores.
- Docencia de sueco como segunda lengua: generar señales automaticas de correccion en ejercicios, siempre con supervision humana dado el caracter de artefacto de investigacion.
- Baseline reproducible: servir como referencia experimental en trabajos sobre aumento de datos sinteticos y reponderacion por fuente.

## Benchmarks y rendimiento

Resultados en test segun la model card, con seleccion de configuracion realizada sobre validacion:

| Modelo | Datos de entrenamiento | Spearman test [IC 95%] | ROC-AUC test | MAE test [IC 95%] | RMSE test |
|---|---|---:|---:|---:|---:|
| E1 | `385` oficiales (peso `1.0`) | `0.3891` [`0.2255`, `0.5289`] | `0.6758` | `0.2611` [`0.2368`, `0.2853`] | `0.2922` |
| E2 | `385` oficiales + `1.999` sinteticos (peso `1.0`) | `0.3480` [`0.1745`, `0.5048`] | `0.6544` | `0.2690` [`0.2476`, `0.2921`] | `0.2957` |
| E2-W (este artefacto) | `385` oficiales + `1.999` sinteticos (peso 50/50) | `0.3854` [`0.2175`, `0.5353`] | `0.6728` | `0.2629` [`0.2407`, `0.2860`] | `0.2921` |

Hallazgo principal: el aumento de datos sin reponderar (E2) degrada el rendimiento respecto a E1; la reponderacion por fuente (E2-W) lo restaura a paridad, sin mejora estadisticamente significativa (diferencia de Spearman E2-W − E1 de `-0.0024`, IC 95% `[-0.1282, +0.1201]`). Throughput: `525` muestras/min en la evaluacion oficial (`13.7s` con carga de modelo incluida) y mediana de `13.101s` (`549.6` muestras/min) en tres ejecuciones del CLI.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta, ya que la inferencia documentada se ejecuta en CPU; el encoder tiene 149.655.232 parametros y en precision FP32 ocuparia aproximadamente 600 MB de memoria, sin contar overhead de runtime.
- GPU recomendadas: no especificadas por el autor; el pipeline esta documentado para CPU. Cualquier GPU consumer con suficiente memoria (por ejemplo, RTX 3060 o superior) podria alojar el encoder, aunque no se han publicado cifras.
- Cabe en GPU consumer: si, en principio, dado el tamano del encoder, aunque no hay mediciones publicadas en GPU.
- Opciones de despliegue: CLI `predict.py` del repositorio companion, carga programatica con `transformers` + `joblib` + `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: `525` muestras/min (`13.7s` para `n=120`, `batch_size=8`, Intel Core Ultra 7 255H, 16 hilos, cache local); mediana CLI de `13.101s` (`549.6` muestras/min).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Spearman test | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| E2-W (este artefacto) | ModernBERT + SVR | 149.655.232 (encoder) | 128 | `0.3854` | Apache 2.0 | Hugging Face + GitHub |
| E1 (variante del mismo estudio) | ModernBERT + SVR | 149.655.232 (encoder) | 128 | `0.3891` | Apache 2.0 | Referenciada en el estudio |
| E2 (variante del mismo estudio) | ModernBERT + SVR | 149.655.232 (encoder) | 128 | `0.3480` | Apache 2.0 | Referenciada en el estudio |
| `nicher92/swedish_correctness_classifier` | Clasificador de correccion en sueco | No disponible | No disponible | No disponible | No disponible | GitHub (dataset de partida) |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El mean pooling congelado comprime las predicciones hacia el centro de la escala y sobrepuntua con frecuencia errores morfosintacticos sutiles de un solo token (concordancia de plural, formas finitas frente a infinitivo).
- Los ejemplos sinteticos de entrenamiento no han sido validados por hablantes nativos.
- El artefacto `svr.joblib` usa deserializacion de Python (`pickle`/`joblib`), que puede ejecutar codigo arbitrario si se carga desde fuentes no confiables; debe cargarse solo desde este repositorio y verificarse el SHA256 `a42d9f3d9793ac7110bbe4030efaead0553b07e83ddfe1e4c7a872bed31caf30`.
- El encoder base se distribuye bajo Apache 2.0 con aviso de sus autores de que es un artefacto de investigacion destinado a fines de investigacion.
- Los datos sinteticos derivan de `UD_Swedish-Talbanken` (`CC BY-SA 4.0`); el dataset oficial de partida no se redistribuye por no haberse establecido permiso formal.
- El modelo solo cubre sueco y una ventana de 128 tokens; no es adecuado para documentos largos sin fragmentacion previa.
- La mejora frente a la variante E1 no es estadisticamente significativa; no debe presentarse como una mejora de rendimiento.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de puntuaciones erroneas por las limitaciones del pooling descritas.
- No se han publicado resultados de benchmarks en la informacion disponible mas alla de los del propio estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-folder/modernbert-base-sv-grammaticality-svr
- Repositorio de codigo: https://github.com/mohana-kamineni/swedish-grammaticality-scoring
- Encoder base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
- Dataset sintetico: https://huggingface.co/datasets/m-folder/swedish-talbanken-synthetic-grammaticality
- Dataset oficial de partida: https://github.com/nicher92/swedish_correctness_classifier
