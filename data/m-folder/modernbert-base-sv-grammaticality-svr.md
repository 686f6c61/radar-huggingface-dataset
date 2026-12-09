# m-folder/modernbert-base-sv-grammaticality-svr

## Resumen

El modelo `m-folder/modernbert-base-sv-grammaticality-svr` es un pipeline hibrido de inferencia que combina un codificador Transformer congelado (`AI-Sweden-Models/ModernBERT-base`) con una cabeza de regresion basada en scikit-learn (`StandardScaler` + `SVR` con kernel RBF). Su proposito es asignar una puntuacion continua de correccion gramatical en sueco en el rango `[0, 1]` a una frase dada. Lo desarrolla el usuario de Hugging Face `m-folder` (repositorio de codigo asociado en GitHub bajo `mohana-kamineni/swedish-grammaticality-scoring`) y se publica como artefacto de investigacion, no como modelo generativo.

El componente Transformer no se reentrena: se usa como extractor de caracteristicas con pooling de media ponderado por mascara de atencion sobre `last_hidden_state`, con `max_length=128` y ejecucion en CPU. La cabeza SVR se entrena con pesos de muestra balanceados por fuente (aproximadamente 50/50 entre ejemplos oficiales y sinteticos) para mitigar el sesgo introducido por la ampliacion de datos. El resultado es un clasificador de gramaticalidad ligero y rapido, con throughput medido de unos 525-550 muestras por minuto en CPU.

Es relevante porque documenta de forma transparente un experimento negativo reproducible: la ampliacion con datos sinteticos sin ponderar degrada el rendimiento, y la reponderacion por fuente solo recupera el nivel del baseline sin mejorarlo de forma estadisticamente significativa. El repositorio no contiene los pesos del codificador, solo el artefacto `svr.joblib` (repo de 0.0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: ModernBERT-base congelado (Transformer encoder) + StandardScaler + SVR (kernel RBF) |
| Parametros totales | 149.655.232 (solo el codificador; la cabeza SVR no se expresa en parametros de red neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (`max_length=128`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (`sv`) |
| Licencia | Apache 2.0 (codificador base con aviso de uso exclusivamente investigador por parte de sus autores) |
| Formato de pesos | `joblib` (cabeza SVR); el codificador se referencia, no se duplica (`safetensors` en el repo base) |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, `AI-Sweden-Models/ModernBERT-base` (revision fijada `0bf738233da3c1bd32bc88cdbeb2c2c01dbac0eb`) procesa la frase de entrada y produce un vector de representacion mediante pooling de media ponderado por la mascara de atencion sobre `last_hidden_state`. El codificador permanece congelado y se ejecuta en CPU. Segundo, una cabeza de regresion compuesta por `StandardScaler()` seguida de `SVR(C=1.0, kernel='rbf', epsilon=0.1)` transforma ese vector en una puntuacion continua, recortada al intervalo `[0, 1]`.

El entrenamiento de la cabeza SVR usa pesos de muestra balanceados por fuente: `3.096104` para los 385 ejemplos oficiales y `0.596298` para los 1.999 ejemplos sinteticos de Talbanken, normalizados a media `1.0` y con un 50 % de peso por fuente. El `StandardScaler` no se pondera. Los datos sinteticos provienen de `m-folder/swedish-talbanken-synthetic-grammaticality` (derivado de `UD_Swedish-Talbanken`, CC BY-SA 4.0) y no han sido validados por hablantes nativos. La seleccion de configuracion se hizo sobre un split de validacion oficial de 93 ejemplos con agrupacion, antes de la evaluacion en test. No se emplearon RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Puntuacion de correccion gramatical en sueco: devuelve un valor continuo en `[0, 1]` para una frase de entrada.
- Deteccion de errores morfosintacticos, con limitaciones documentadas en errores sutiles de un solo token (concordancia de plural, errores de finito/infinitivo).
- Inferencia en CPU sin GPU, con throughput medido de aproximadamente 525-550 muestras por minuto.
- Integracion via CLI (`predict.py`) y via API programatica (transformers + joblib).
- Verificacion de integridad del artefacto mediante SHA256 (`a42d9f3d9793ac7110bbe4030efaead0553b07e83ddfe1e4c7a872bed31caf30`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Filtrado de corpus suecos: puntuar frases de un corpus para descartar las que caigan por debajo de un umbral de gramaticalidad antes de usarlas en entrenamiento o analisis.
- Control de calidad en pipelines de traduccion automatica: evaluar la fluidez gramatical de las hipotesis generadas en sueco y ordenar o filtrar candidatas.
- Correccion de textos asistida: usar la puntuacion como senal para priorizar frases que requieren revision humana en herramientas de edicion.
- Deteccion de errores en produccion de contenido: monitorizar textos generados por otros modelos en sueco y marcar posibles errores de concordancia.
- Investigacion linguistica: medir el grado de gramaticalidad de construcciones sinteticas en estudios controlados, aprovechando la reproducibilidad documentada.
- Evaluacion comparativa de modelos de lenguaje en sueco: usar la puntuacion como metrica auxiliar para comparar salidas de distintos sistemas.
- Docencia de sueco como segunda lengua: generar puntuaciones orientativas sobre ejercicios de alumnos, siempre con supervision humana dada la limitacion en errores sutiles.

## Benchmarks y rendimiento

Resultados en el split de test oficial (seleccion previa sobre validacion de 93 ejemplos):

| Modelo | Datos de entrenamiento | Spearman test [IC 95 %] | ROC-AUC test | MAE test [IC 95 %] | RMSE test |
|---|---|---:|---:|---:|---:|
| E1 | 385 oficiales (peso 1.0) | 0.3891 [0.2255, 0.5289] | 0.6758 | 0.2611 [0.2368, 0.2853] | 0.2922 |
| E2 | 385 oficiales + 1.999 sinteticos (peso 1.0) | 0.3480 [0.1745, 0.5048] | 0.6544 | 0.2690 [0.2476, 0.2921] | 0.2957 |
| E2-W (este artefacto) | 385 oficiales + 1.999 sinteticos (peso 50/50) | 0.3854 [0.2175, 0.5353] | 0.6728 | 0.2629 [0.2407, 0.2860] | 0.2921 |

Hallazgos clave: la ampliacion sin ponderar (E2) degrada el rendimiento frente a E1 (diferencia de Spearman observada `-0.0411`, IC bootstrap pareado del 95 % `[-0.1856, +0.0995]`; diferencia de MAE `+0.0079`, IC `[-0.0094, +0.0251]`). La reponderacion por fuente (E2-W) recupera el nivel de E1 sin mejora estadisticamente significativa (diferencia de Spearman `-0.0037`, IC `[-0.1282, +0.1201]`; diferencia de MAE `+0.0018`, IC `[-0.0141, +0.0168]`).

Rendimiento de inferencia: 525 muestras/min (13.7 s incluyendo carga del modelo, `n=120`, Intel Core Ultra 7 255H CPU, 16 hilos, `batch_size=8`, cache local de HF); mediana de tres ejecuciones CLI de 13.101 s (549.6 muestras/min).

## Requisitos de hardware

- VRAM: no aplica en la configuracion documentada; la inferencia se ejecuta en CPU.
- GPU recomendadas: no disponible; el autor no documenta despliegue en GPU.
- Cabe en GPU consumer: el codificador de 149.655.232 parametros podria caber en GPUs consumer, pero no se ha validado en la informacion disponible.
- Opciones de despliegue: CLI `predict.py` del repositorio GitHub asociado; carga programatica con `transformers` + `joblib` + `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 525-550 muestras/min en CPU (Intel Core Ultra 7 255H, 16 hilos, `batch_size=8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `m-folder/modernbert-base-sv-grammaticality-svr` (este) | 149.655.232 (codificador) + SVR | 128 tokens | Puntuacion de gramaticalidad en sueco | Apache 2.0 | Hugging Face (artefacto `joblib`) |
| `AI-Sweden-Models/ModernBERT-base` | 149.655.232 | no disponible | Codificador base multiuso | Apache 2.0 (aviso de uso investigador) | Hugging Face |
| `nicher92/swedish_correctness_classifier` (starter oficial) | no disponible | no disponible | Clasificacion de correccion en sueco | no disponible | GitHub |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El pooling de media congelado comprime las predicciones hacia el centro de la escala y sobrepuntua con frecuencia errores morfosintacticos sutiles de un solo token (concordancia de plural, errores de finito/infinitivo).
- El codificador base se distribuye con aviso de sus autores de que es un artefacto de investigacion destinado a fines de investigacion; el uso comercial debe evaluarse con cautela.
- Los datos sinteticos derivan de `UD_Swedish-Talbanken` (CC BY-SA 4.0) y no han sido validados por hablantes nativos.
- El conjunto oficial de entrenamiento (385 ejemplos) y el de validacion (93 ejemplos) son muy pequenos, lo que limita la robustez estadistica de las conclusiones.
- Riesgo de seguridad: `svr.joblib` usa deserializacion de `pickle`/`joblib`, que puede ejecutar codigo arbitrario si se carga desde fuentes no confiables. Solo debe cargarse desde este repositorio y verificarse el SHA256 `a42d9f3d9793ac7110bbe4030efaead0553b07e83ddfe1e4c7a872bed31caf30`.
- El modelo solo cubre sueco y frases de hasta 128 tokens; no soporta generacion, tool calling ni otras capacidades.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la puntuacion puede ser erronea en frases fuera de distribucion o con errores no representados en el corpus de entrenamiento.
- No se documentan sesgos demograficos o dialectales especificos; la ausencia de validacion nativa de los datos sinteticos es un caveat relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-folder/modernbert-base-sv-grammaticality-svr
- Repositorio de codigo: https://github.com/mohana-kamineni/swedish-grammaticality-scoring
- Codificador base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
- Dataset sintetico: https://huggingface.co/datasets/m-folder/swedish-talbanken-synthetic-grammaticality
- Dataset starter oficial: https://github.com/nicher92/swedish_correctness_classifier
