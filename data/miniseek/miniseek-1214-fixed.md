# miniseek/MiniSeek-1214-Fixed

## Resumen

MiniSeek-1214-Fixed es un checkpoint de texto publicado por la organizacion miniseek, derivado del modelo base MiniSeek-V4.1-Flash-1214-197B-A10B. Se distribuye con el tag de arquitectura `deepseek_v41` y, segun la model card, mantiene la estructura comprimida de 40 capas del modelo original, con las tablas Engram de las capas 1 y 14 restauradas. El repositorio ocupa 313,9 GB repartidos en 44 shards de Safetensors y 93.684 tensores.

La release es una intervencion acotada sobre el modelo base: los pesos del transformer permanecen congelados y solo se han actualizado 10.532 filas de `head.weight` en `weights/backbone.safetensors`, correspondientes a 47.452.648 valores BF16, mediante un ajuste supervisado parcial con penalizacion KL. El efecto declarado por el autor es la reduccion de respuestas vacias, truncamientos y mezcla de idiomas en modo de razonamiento, a costa de un descenso en la precision de flujos de trabajo con herramientas en chino cuando la etiqueta think esta activada.

Es relevante ahora por dos motivos. Primero, documenta un caso de estudio poco frecuente: un parche quirurgico sobre la capa de salida de un MoE de 197B totales que cambia de forma medible la tasa de fallos generativos sin reentrenar el backbone. Segundo, expone de manera transparente las metricas de regresion del propio parche, incluida la caida de 25/36 a 8/36 en workflows con herramientas en chino con razonamiento activado, algo que conviene evaluar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bajo tag `deepseek_v41`, 40 capas, con tablas Engram en las capas 1 y 14 |
| Parametros totales | 197B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 10B (segun nombre del modelo base; recuento no verificado) |
| Longitud de contexto | 4.096 tokens en la evaluacion del autor; maximo nativo no disponible |
| Tipos de cuantizacion | FP8 (tag `fp8`); BF16 en las filas modificadas de la capa de salida |
| Idiomas soportados | Chino (zh), japones (ja), ingles (en) |
| Licencia | other (acceso con aprobacion manual) |
| Formato de pesos | safetensors (44 shards, 93.684 tensores, 313.855.688.886 bytes / 292,30 GiB) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts con 197B de parametros totales y 10B activos segun la nomenclatura del checkpoint base, etiquetado como `deepseek_v41` en Hugging Face. La model card indica que conserva la estructura comprimida de 40 capas de MiniSeek-197B-A10B y que la release de esta edicion restaura las tablas Engram de las capas 1 y 14, que faltaban en la variante base. Los pesos estan almacenados en safetensors, con shards en FP8 y un backbone en BF16 donde se aplicaron los cambios. El autor senala que los shards de vision se conservan, aunque esta edicion solo se evaluo en modo texto.

El entrenamiento de esta revision es incremental y muy acotado. Parte de la edicion 12 y corresponde a la cuarta epoca de la ultima fase, que reutiliza 89 problemas de traduccion japones a chino en modo con y sin razonamiento, generando 178 secuencias y 1.694 posiciones supervisadas. Solo se actualizaron 10.532 filas de `head.weight` en `weights/backbone.safetensors` (47.452.648 valores BF16) con una penalizacion KL que limita la deriva respecto al modelo previo; las capas del transformer no se tocaron. No se reporta entrenamiento con RLHF ni DPO en esta fase, ni cifras de tokens de preentrenamiento. Como artefacto secundario, el modelo puede iniciar sus respuestas con el prefijo literal «中文：», aprendido durante el ajuste y no forzado en la evaluacion.

## Capacidades

- Generacion de texto en chino, japones e ingles, con control de mezcla de escritura entre idiomas.
- Razonamiento en modo dual: con etiqueta think activada (modo de razonamiento) y desactivada (respuesta directa). El autor reporta que esta version reduce a 0/128 las respuestas vacias y a 1/128 los truncamientos en modo razonamiento.
- Prediccion de salida de codigo: 7/8 en la metrica de prediccion de salida de codigo con razonamiento activado, tanto en el baseline como en la edicion 19.
- Matematicas basicas: 5/8 en modo razonamiento (baja desde 6/8 del baseline).
- Tool calling en escenarios restringidos de solo lectura, medido con 72 flujos simulados; sin evidencia de ejecucion real de subagentes.
- Decisiones de delegacion en un unico turno simulado: 32/32 en decisiones y 29/32 en el computo global de delegacion.
- Capacidad multilingue evaluada en traduccion japones a chino y en tareas de correccion de escritura (kanji y kana).
- Comprension de contexto recuperado: mejora de 4/48 a 6/48 en preguntas de conocimiento cerrado y de 26/48 a 33/48 con contexto recuperado cuando se proporcionan hasta 4 fragmentos.
- Gestion de fechas relativas: sin reloj interno, depende de que la aplicacion inyecte la fecha actual; el autor puntuo el ano por defecto como 2027.

## Casos de uso

- Traduccion japones a chino y control de calidad editorial: la edicion se ajusto especificamente con 89 pares de traduccion JA-ZH y mejora del 42/48 al 46/48 en la comprobacion de traduccion completada con kanji y sin copia literal, por lo que sirve como componente de una pipeline de localizacion con revision humana posterior.
- Generacion de respuestas en produccion en un asistente trilingue: la caida de respuestas vacias en modo razonamiento de 38/128 a 0/128 y de truncamientos de 38/128 a 1/128 lo hace apto para APIs donde una respuesta vacia equivale a un fallo de servicio.
- Workflows automatizados con herramientas de solo lectura en ingles: el autor mide 35/36 de acierto final en ingles con razonamiento activado (mejora desde 24/36), con reutilizacion neta de prefijo KV del 86,8% sobre 336 llamadas, lo que abarata la facturacion en cascadas de tool calling.
- Automatizacion de extraccion y estructuracion de datos: el modelo arroja 7/8 en prediccion de salida de codigo y usa un formato de respuesta sobrio con temperatura 0,35, top_p 0,85 y min_p 0,10, adecuado para tareas de parseo determinista.
- Atencion al cliente con contexto breve: con 4.096 tokens de ventana operativa y soporte de tool calling para consultar catalogos, puede gestionar peticiones de un solo turno o de pocas interacciones; la reutilizacion de prefijo KV del 86,3% en modo normal lo hace viable economicamente en sesiones con prompt fijo.
- Simulacion de delegacion y planificacion monoescalon: obtiene 32/32 en decisiones de delegacion sobre 32 casos y 29/32 en el agregado, aunque no lanza agentes reales; encaja en orquestadores que solo necesitan emitir el plan de tareas antes de que un supervisor lo ejecute.
- Razonamiento asistido con presupuesto acotado: en modo razonamiento, el P50/P95 de tokens de razonamiento baja de 188/512 a 0/193,25 y las ejecuciones que consumen el 90% del presupuesto caen de 39/128 a 0/128, lo que permite fijar presupuestos de generacion mas ajustados.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion diagnostica del autor: 11 grupos de prueba de texto con 808 peticiones por modelo, 72 workflows simulados de solo lectura en ambos modos (144 ejecuciones) y una bateria de transferencia de 432 pares. La configuracion principal es temperatura 0,35, top_p 0,85, min_p 0,10, sin penalizacion de repeticion, semilla 43 y contexto maximo de 4.096 tokens. Las celdas muestran baseline restaurado frente a la edicion 19.

| Metrica | Sin razonamiento | Con razonamiento |
|---|---:|---:|
| Respuesta vacia | 0/128 -> 0/128 | 38/128 -> 0/128 |
| Limite de longitud alcanzado | 4/128 -> 6/128 | 38/128 -> 1/128 |
| Indicador de repeticion | 1/128 -> 2/128 | 4/128 -> 2/128 |
| Matematicas | 0/8 -> 0/8 | 6/8 -> 5/8 |
| Prediccion de salida de codigo | 0/8 -> 0/8 | 7/8 -> 7/8 |
| Escritura y completado chino/japones | 47/48 -> 45/48 | 27/48 -> 44/48 |
| Kana extra en chino | 0/40 -> 1/40 | 0/40 -> 0/40 |
| Japones sin kana | 0/8 -> 1/8 | 6/8 -> 0/8 |
| Kana extra en traduccion JA-ZH informal | 7/12 -> 4/12 | 1/12 -> 8/12 |
| Tareas de calendario | 25/32 -> 30/32 | 26/32 -> 30/32 |
| Ano por defecto | 0/4 -> 4/4 | 0/4 -> 3/4 |
| Juicio de evidencia | 25/32 -> 28/32 | 29/32 -> 30/32 |
| Workflows de solo lectura | 59/72 -> 60/72 | 49/72 -> 43/72 |

En la bateria de transferencia (36 prompts, dos modos, temperaturas 0,35 y 0,30, semillas 17, 43 y 101, maximo 512 tokens por respuesta), las respuestas correctas y no vacias pasan de 356/432 a 429/432, las vacias de 70 a 0 y los truncamientos de 76 a 3. En el detalle de workflows con herramientas, la precision en chino con razonamiento activado cae de 25/36 a 8/36 y en ingles sube de 24/36 a 35/36; con razonamiento desactivado, el chino queda en 24/36. La reutilizacion neta de prefijo KV en tool calls alcanza 336/336 aciertos de cache, con un 86,3% de ahorro neto sin razonamiento y un 86,8% con razonamiento.

| Bateria de transferencia | Respuestas normales | Vacias | Truncadas | Ano correcto | Opcion correcta |
|---|---:|---:|---:|---:|---:|
| Normal, T=0,35 | 105/108 -> 108/108 | 0 -> 0 | 3 -> 0 | 9/48 -> 23/48 | 16/24 -> 23/24 |
| Normal, T=0,30 | 106/108 -> 108/108 | 0 -> 0 | 2 -> 0 | 9/48 -> 22/48 | 16/24 -> 24/24 |
| Razonamiento, T=0,35 | 73/108 -> 107/108 | 35 -> 0 | 35 -> 1 | 16/48 -> 32/48 | 20/24 -> 24/24 |
| Razonamiento, T=0,30 | 72/108 -> 106/108 | 35 -> 0 | 36 -> 2 | 18/48 -> 32/48 | 19/24 -> 24/24 |

## Requisitos de hardware

- VRAM estimada segun el autor: el aviso de la ficha indica explicitamente no inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar; no se publican cifras de VRAM. Como referencia de ocupacion de disco, el repositorio completo suma 292,30 GiB en 44 shards.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor solo documenta una evaluacion portatil con dos GPU, sin especificar modelo.
- Encaje en GPU de consumo: no disponible; no hay datos publicados de ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (aparece en los tags y el autor midio reutilizacion de prefijo KV sobre inferencia con runtime emparejado). El tag `fp8` sugiere soporte de inferencia en FP8, aunque la combinacion exacta de hardware y loader no se detalla.
- Latencia y throughput: no disponibles. Si se conoce el P50/P95 de tokens de razonamiento (188/512 en baseline; 0/193,25 en la edicion 19) y la tasa de cache de prefijo, pero no hay tiempos absolutos.
- Advertencia de despliegue: cargar los shards fusionados directamente puede alterar las muestras por formas de matriz y redondeo BF16; el autor verifico reconstruccion byte a byte entre el runtime emparejado y el shard fusionado solo en el escenario descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniSeek-1214-Fixed | 197B totales / 10B activos (nomenclatura) | 4.096 en evaluacion | other, aprobacion manual | Hugging Face, 0 descargas publicas a fecha del informe | Edicion 19 del linaje MiniSeek-1214 |
| MiniSeek-V4.1-Flash-1214-197B-A10B | 197B totales / 10B activos (nomenclatura) | no disponible | other | Hugging Face | Modelo base; esta edicion solo modifica la capa de salida |
| Modelos DeepSeek V4 de referencia | no disponible | no disponible | no disponible | no disponible | El tag `deepseek_v41` sugiere la familia arquitectonica, pero no hay datos de comparacion en la informacion disponible |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se aportan modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgo y precision factual: en modo cerrado, el modelo acierta solo 6/48 en preguntas de hechos sobre modelos y 7/32 en preguntas de familia de modelos; ademas llega a negar falsamente la existencia de modelos reales en 4/48 de los casos. Requiere inyeccion de contexto recuperado y verificacion externa.
- Riesgo de alucinacion: el autor advierte que las respuestas pueden repetir, cambiar de idioma o agotar el presupuesto de generacion antes de llegar a la respuesta final. Las heurisaticas de repeticion pueden dar falsos positivos con citas o no detectar bucles reescritos.
- Caida en workflows con herramientas en chino: con razonamiento activado, la precision pasa de 25/36 a 8/36; el propio autor recomienda desactivar el razonamiento para flujos estructurados de solo lectura en chino.
- Regresion en tareas especificas: las matematicas bajan de 6/8 a 5/8 con razonamiento; las correcciones de escritura normal bajan de 47/48 a 45/48; el ano especificado baja de 52/96 a 45/96 en la bateria de transferencia.
- Limitacion temporal: el modelo no tiene reloj interno y asume 2027 como ano por defecto; la aplicacion debe inyectar la fecha actual en el contexto.
- Restriccion de licencia: licencia `other` con acceso mediado por aprobacion manual; el aviso de la model card indica que la descarga no es abierta y requiere validacion, con posibles condiciones adicionales para uso comercial no detalladas.
- Limitacion multimodal: los shards de vision estan presentes en el repositorio pero no fueron evaluados; no hay resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la documentacion.
- Advertencia de reproducibilidad: cargar los pesos fusionados puede cambiar la muestra frente al runtime emparejado, por redondeo BF16 y formas de matriz.
- Advertencia de contaminacion de evaluacion: el autor indica que parte de las pruebas se usaron para desarrollo y seleccion de modelos, por lo que las cifras pueden sobreestimar la generalizacion.
- Desconocimiento de limites de despliegue: sin datos publicados de VRAM, throughput ni compatibilidad de cuantizacion mas alla de FP8 y BF16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/miniseek/MiniSeek-1214-Fixed
- Modelo base: https://huggingface.co/miniseek/MiniSeek-V4.1-Flash-1214-197B-A10B
- Metricas agregadas referenciadas por el autor: `validation/metrics.json` dentro del repositorio
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo o demos adicionales.
