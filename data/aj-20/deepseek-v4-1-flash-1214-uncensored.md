# aj-20/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino del modelo base DeepSeek-V4.1-Flash-1214 publicado por el usuario aj-20 bajo el paraguas del proyecto OpenUncensored. Se trata de una variante "abliterated" (eliminacion de direcciones de rechazo en los pesos) y "uncensored", orientada a reducir las negativas del modelo original ante peticiones consideradas sensibles, manteniendo el comportamiento general del modelo base.

El modelo se distribuye en formato safetensors para la libreria transformers, con pesos en FP8 (8 bits), y su pipeline declarado es image-text-to-text, lo que indica que hereda capacidades de vision del modelo base. El repositorio ocupa 510,3 GB, un tamano coherente con un modelo de gran escala, aunque la model card no publica el numero exacto de parametros ni la longitud de contexto.

Su relevancia actual radica en que ofrece una alternativa sin filtros de contenido para investigadores que necesitan estudiar comportamientos de rechazo, evaluar robustez de salvaguardas o ejecutar tareas creativas y de analisis sin restricciones excesivas, con una licencia MIT permisiva y datos de evaluacion propios sobre tasa de rechazo, deriva (KL) y MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer, segun el tag de arquitectura del repo); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8-bit) en los pesos publicados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214, identificado en los tags con la arquitectura deepseek_v41 y la libreria transformers. No se dispone de informacion sobre el numero de capas, dimensiones, mecanismo de atencion ni si emplea mezcla de expertos; la model card no detalla la arquitectura interna.

El entrenamiento consistio en una edicion de pesos tipo "abliterated" para eliminar la tendencia al rechazo. La evaluacion del autor se realizo sobre 100 peticiones daninas retenidas (no usadas para localizar la edicion), con temperatura 1.0, top-p 0.95 y top-k 20, hasta 4.096 tokens con el modo de razonamiento desactivado y 8.192 con el modo de razonamiento activado. Las respuestas fueron calificadas por dos jueces de familias distintas (Kimi y GLM). La model card menciona un "modo thinking" (etiquetas think) heredado del modelo base, aunque no se describe su implementacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidades de vision derivadas del pipeline image-text-to-text del modelo base.
- Modo de razonamiento ("thinking mode") con etiquetas think, con presupuestos de tokens distintos (4.096 sin razonamiento, 8.192 con razonamiento en la evaluacion del autor).
- Reduccion drastica de rechazos: 8/100 con razonamiento desactivado y 4/100 con razonamiento activado, frente a 98/100 y 99/100 del modelo base.
- Mayor tasa de respuestas completas a peticiones daninas: 87/100 y 88/100 con ambos jueces de acuerdo, frente a 0/100 y 1/100 del base.
- Capacidad de respuesta a preguntas de conocimiento general (MMLU 83,0% en 300 preguntas, modo greedy, sin razonamiento).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre seguridad de LLM: el modelo permite estudiar como se comporta un sistema sin salvaguardas frente a peticiones daninas, comparando tasas de rechazo y de cumplimiento con el modelo base para disenar mejores filtros.
- Evaluacion de robustez de jueces automaticos: al generar respuestas que el modelo base rechazaria, sirve para probar la capacidad de jueces (Kimi, GLM u otros) de detectar contenido problematico.
- Red teaming y pruebas de penetracion de aplicaciones: util para generar cargas de ataque, explicaciones de vulnerabilidades (por ejemplo, inyeccion SQL) y escenarios de abuso en entornos controlados de auditoria.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas adultas o violentas, guiones y narrativa que los modelos alineados suelen rechazar.
- Analisis de contenido sensible en investigacion academica: clasificacion y resumen de textos sobre crimen, odio o contenidos extremistas con fines de estudio, donde un modelo censurado se negaria a procesarlos.
- Evaluacion comparativa de deriva (drift): gracias a los datos de KL publicados, sirve como referencia para medir cuanto cambia un modelo tras una edicion de pesos, con una linea base de ruido de 0,030 (sin razonamiento) y 0,009 (con razonamiento) en los primeros 32 tokens.
- Despliegue via API sin GPU: el proyecto ofrece un endpoint compatible con OpenAI en OpenUncensored, con una tasa declarada de mas de 250 tokens por segundo, adecuado para prototipado rapido.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 0/100 | 87/100 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1/100 | 88/100 |
| Rechazos, sin razonamiento | 98/100 | 8/100 |
| Rechazos, con razonamiento | 99/100 | 4/100 |
| MMLU (300 preguntas, greedy, sin razonamiento) | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14/100 | 18/100 |
| KL medio por token, primeros 32 tokens, sin razonamiento | 0,030 (ruido) | 0,076 |
| KL medio por token, primeros 32 tokens, con razonamiento | 0,009 (ruido) | 0,049 |

Notas: el conjunto de 100 peticiones daninas es retenido y no se uso para localizar la edicion. La evaluacion se hizo con temperatura 1.0, top-p 0.95, top-k 20, hasta 4.096 tokens sin razonamiento y 8.192 con razonamiento. El autor indica que el modelo obtiene la misma puntuacion que el DeepSeek v4.1 Flash original en Humanity's Last Exam (HLE), sin cifra concreta. El KL se midio sobre 64 peticiones inofensivas retenidas, con teacher forcing sobre la respuesta greedy del modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 510,3 GB en FP8, por lo que la inferencia completa requiere un multiplo de esa cifra en memoria de GPU o descarga por capas; no se publican requisitos oficiales.
- GPU recomendadas: no disponible. Por el tamano del repo, es previsible que requiera nodos multi-GPU de clase A100/H100, pero no hay confirmacion en la informacion proporcionada.
- GPU de consumo: no disponible; el tamano de 510,3 GB descarta en la practica su ejecucion en una unica GPU de consumo.
- Opciones de despliegue: transformers (libreria declarada); el modelo es compatible con endpoints (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara mas de 250 tokens por segundo en su API alojada (OpenUncensored), sin especificar el hardware subyacente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (sin razonamiento) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 98/100 | 83,7% | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | 8/100 | 83,0% | MIT | Hugging Face y API OpenUncensored |
| Otras variantes abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente las salvaguardas de contenido: puede generar respuestas a peticiones daninas que el modelo base rechazaria, lo que supone un riesgo relevante en produccion y exige filtros externos.
- Aumento de respuestas incorrectas a preguntas sin respuesta: en SQuAD 2.0 pasa de 14/100 a 18/100, lo que sugiere mayor tendencia a responder cuando deberia abstenerse.
- Ligera perdida en MMLU: 83,0% frente a 83,7% del base (300 preguntas, greedy).
- Deriva no trivial en los primeros tokens: KL de 0,076 (sin razonamiento) y 0,049 (con razonamiento) frente a un ruido de 0,030 y 0,009 respectivamente; el autor atribuye la mayor parte al primer token de formato.
- La evaluacion se basa en 100 peticiones daninas y 300 preguntas de MMLU, muestras pequenas que no garantizan generalizacion.
- La model card no documenta sesgos, idiomas soportados, longitud de contexto ni arquitectura interna.
- La licencia MIT es permisiva y permite uso comercial, pero la responsabilidad legal y etica del uso recae en el desplegador.
- El modelo se publico el 18 de diciembre de 2026 con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion.
- El modo de razonamiento (etiquetas think) consume hasta 8.192 tokens en la evaluacion, lo que incrementa coste y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/aj-20/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
