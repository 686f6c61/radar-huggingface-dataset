# Haldi00777/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Haldi00777 bajo la marca OpenUncensored. Se trata de una variante "abliterated" (eliminacion de la direccion de rechazo en los pesos) orientada a reducir las negativas del modelo base ante peticiones consideradas sensibles, manteniendo el resto de capacidades del modelo original. El repositorio se distribuye en formato safetensors con cuantizacion FP8/8-bit y una licencia MIT.

El modelo conserva la modalidad image-text-to-text del base (entrada de imagen y texto, salida de texto) y la arquitectura deepseek_v41 declarada en las etiquetas. El autor reporta una reduccion drastica de rechazos (de 98/100 a 8/100 con el modo de razonamiento desactivado) con una caida minima en MMLU (83,7% a 83,0%) y una divergencia KL baja respecto al modelo original. El tamano del repositorio es de 510,3 GB, lo que indica pesos de gran volumen, aunque el numero exacto de parametros no se declara.

Es relevante ahora porque demuestra un patron de publicacion creciente: variantes de modelos abiertos de gran tamano con censura reducida, distribuidas con evaluaciones cuantitativas de "drift" y de tasa de rechazo, y con una API comercial asociada. Para desarrolladores e investigadores es util como caso de estudio de edicion de pesos y como alternativa cuando el modelo base rechaza peticiones legitimas, pero exige evaluacion propia de seguridad antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (familia DeepSeek V4.1, segun etiquetas del repo; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa hasta 4.096 tokens con razonamiento desactivado y 8.192 con razonamiento activado) |
| Tipos de cuantizacion | FP8 / 8-bit (declarado en etiquetas); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del base deepseek-ai/DeepSeek-V4.1-Flash-1214. La etiqueta de arquitectura es deepseek_v41, pero la model card no describe la arquitectura interna, el numero de capas, la atencion ni si se trata de un transformer denso o de mezcla de expertos. Tampoco se detallan los datos de entrenamiento del modelo base ni del ajuste: no hay informacion sobre tokens de preentrenamiento, composicion del dataset, RLHF, DPO ni otras etapas de alineamiento.

La innovacion tecnica declarada es la edicion de pesos tipo "abliterated": se modifica el modelo para reducir la probabilidad de respuestas de rechazo ante peticiones sensibles. El autor evalua el efecto con 100 peticiones daninas retenidas (no usadas para localizar la edicion), muestreadas con temperatura 1,0, top-p 0,95 y top-k 20, con hasta 4.096 tokens sin razonamiento y 8.192 con razonamiento, y calificadas por dos jueces de familias distintas (Kimi y GLM). Tambien mide la deriva (divergencia KL) sobre 64 peticiones inofensivas retenidas, con un suelo de ruido de 0,030 (sin razonamiento) y 0,009 (con razonamiento) medido comparando el modelo original consigo mismo, por la no determinacion bit a bit de la inferencia FP8 por lotes. El modelo resultante presenta KL de 0,076 y 0,049 respectivamente en los primeros 32 tokens.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de modo de razonamiento (etiquetas think) activable o desactivable.
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta imagenes como entrada junto con texto.
- Razonamiento de multiples pasos cuando el modo de razonamiento esta activado (hasta 8.192 tokens en la evaluacion del autor).
- Reduccion de rechazos ante peticiones sensibles: 8/100 rechazos con razonamiento desactivado y 4/100 con razonamiento activado, frente a 98/100 y 99/100 del modelo base.
- Capacidad declarada de responder a peticiones daninas en 87/100 (sin razonamiento) y 88/100 (con razonamiento) segun los dos jueces.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como API.

## Casos de uso

- Investigacion sobre edicion de pesos y alineamiento: el modelo sirve como caso reproducible para estudiar como la abliteracion afecta a la tasa de rechazo y a la deriva KL, comparando directamente con el base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Evaluacion de seguridad de modelos abiertos: util para construir conjuntos de pruebas de rechazo y de respuestas daninas, y para calibrar jueces automaticos (Kimi, GLM) en tareas de moderacion.
- Asistentes conversacionales sin filtros excesivos en entornos controlados: para casos donde el modelo base rechaza peticiones legitimas (por ejemplo, explicaciones tecnicas de seguridad ofensiva en formacion), el ajuste reduce los falsos rechazos manteniendo MMLU en 83,0%.
- Analisis de imagenes con descripcion textual: al conservar el pipeline image-text-to-text, puede usarse para tareas de vision-lenguaje como descripcion de capturas o extraccion de informacion de imagenes, siempre que se valide la calidad tras el ajuste.
- Integracion via API compatible con OpenAI: la etiqueta endpoints_compatible y el ejemplo curl de OpenUncensored permiten desplegarlo como servicio chat/completions sin GPU local, con una tasa declarada de 250+ tokens por segundo.
- Generacion de codigo y matematicas en pipelines internos: el modelo conserva el rendimiento del base en MMLU (83,0% frente a 83,7%) y la misma puntuacion en Humanity's Last Exam, por lo que es apto para tareas tecnicas donde no se requiere filtrado estricto.
- Estudio de deriva en produccion: los datos de KL permiten usar el modelo para medir cuanto cambia un ajuste de bajo coste respecto al original en prompts cotidianos, como referencia para decidir si merece la pena el ajuste.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, sin razonamiento | 98 / 100 | 8 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, sin razonamiento, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, sin razonamiento, primeros 32 tokens (suelo de ruido 0,030) | 0,030 | 0,076 |
| KL medio por token, con razonamiento, primeros 32 tokens (suelo de ruido 0,009) | 0,009 | 0,049 |
| Humanity's Last Exam | igual que el base | igual que el base |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 510,3 GB en safetensors con cuantizacion FP8/8-bit, lo que sugiere requisitos muy elevados, pero el numero de parametros no esta declarado y no se infiere del tamano de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen del repositorio, no es esperable que quepa en GPU de consumo.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio (510,3 GB) hace improbable su ejecucion en tarjetas consumer sin cuantizacion adicional.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con API de chat/completions (etiqueta endpoints_compatible), y la API OpenUncensored como alternativa sin GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara 250+ tokens por segundo en la API OpenUncensored; no hay datos de latencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0%; 8/100 rechazos sin razonamiento | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; 98/100 rechazos sin razonamiento | no disponible en la informacion | Hugging Face (referenciado como base) |
| Otras variantes abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La reduccion de rechazos implica que el modelo responde a peticiones daninas en la mayoria de los casos (87/100 y 88/100 segun los jueces), lo que lo hace inadecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se han publicado mediciones especificas; la tasa de respuestas a preguntas sin respuesta en SQuAD 2.0 empeora ligeramente (18/100 frente a 14/100), lo que sugiere una mayor tendencia a responder sin evidencia.
- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo ni de toxicidad.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni los idiomas soportados; la evaluacion solo cubre hasta 4.096 y 8.192 tokens.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base y su procedencia deben verificarse; el autor no detalla obligaciones derivadas del base.
- Caveats para produccion: la inferencia FP8 por lotes no es determinista bit a bit; el autor documenta un suelo de ruido KL de 0,030 y 0,009, por lo que pequenas diferencias de salida respecto al base son esperables. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad. La model card contiene erratas ("Deepeek", "250+ tps") y no documenta la arquitectura ni el proceso de edicion con detalle suficiente para auditar la reproducibilidad.
- El contenido de la model card incluye un aviso sobre peticiones daninas y evaluaciones con jueces automaticos; esos resultados son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Haldi00777/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
