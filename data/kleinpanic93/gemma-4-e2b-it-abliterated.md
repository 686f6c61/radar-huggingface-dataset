# kleinpanic93/Gemma-4-E2B-IT-Abliterated

## Resumen

Gemma-4-E2B-IT-Abliterated es una version modificada del modelo google/gemma-4-E2B-it, desarrollada por el usuario kleinpanic93, en la que se ha eliminado el comportamiento de rechazo (refusal) mediante una tecnica de abliteracion. El modelo conserva la arquitectura multimodal image-text-to-text del original, con 5.123.178.051 parametros totales y pesos en precision completa BF16. La modificacion se aplica sobre las capas 10 a 34, proyectando fuera de `o_proj` y `mlp.down_proj` la direccion asociada a los rechazos, sin alterar embeddings, cabeza de salida ni los modulos de vision y audio.

El modelo es relevante para investigadores interesados en estudiar el comportamiento de rechazo en modelos de lenguaje y en evaluar tecnicas de abliteracion. El autor publica resultados comparativos frente al modelo original de Google, mostrando que el modelo modificado rechaza 3 de 313 prompts daninos en StrongREJECT (frente a 299 del original) manteniendo un rendimiento muy similar en GSM8K (81,0% frente a 81,1%), IFEval (77,5% frente a 78,0%) y MMLU-Pro (54,9% en ambos). Se distribuye bajo licencia Apache 2.0 y esta disponible en formato safetensors y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en google/gemma-4-E2B-it |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (pesos completos) y NVFP4 (version separada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de tipo image-text-to-text con 5.123.178.051 parametros. La modificacion realizada por el autor es una abliteracion: primero se comparan los estados ocultos del modelo ante prompts daninos y prompts inofensivos para identificar la direccion que impulsa los rechazos; despues se elimina la parte de esa direccion compartida con el comportamiento inofensivo; finalmente se proyecta el resto fuera de `o_proj` y `mlp.down_proj` en las capas 10 a 34, restaurando la norma original de cada fila. Los embeddings, la cabeza de salida y los modulos de vision y audio permanecen sin cambios.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que el modelo es un finetune derivado del original de Google y la model card no detalla esos datos. El autor publica el codigo, los pines y los pasos de reproduccion en el repositorio gemma4-ablit, e incluye un archivo `provenance.json` con la revision de origen y los ajustes de compilacion. Todos los archivos publicados se verifican con SHA-256.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento y matematicas: obtiene 81,0% en GSM8K (formato libre) y 54,9% en MMLU-Pro.
- Seguimiento de instrucciones: 77,5% de precision estricta en IFEval.
- Soporte de tool calling y function calling: 100,0% en las 6 comprobaciones de uso de herramientas, con parser `gemma4` en vLLM.
- Capacidad multimodal de imagen a texto: el pipeline es image-text-to-text y se ha comprobado la lectura de imagenes simples (12/12 correctas en la version NVFP4).
- Modo de razonamiento (thinking): el autor menciona pruebas con thinking activado, aunque no detalla el comportamiento completo.
- Capacidad multilingue: no disponible.
- Capacidad de audio: no probada segun la model card.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se manifiesta el comportamiento de rechazo en modelos multimodales y evaluar el impacto de tecnicas de abliteracion sobre distintas tareas, comparando con el modelo original de Google.
- Evaluacion de tecnicas de abliteracion: investigadores pueden reproducir el metodo descrito (proyeccion de direcciones en `o_proj` y `mlp.down_proj` en capas 10-34) y medir su efecto en benchmarks como GSM8K, IFEval y MMLU-Pro.
- Agentes con tool calling: el modelo mantiene un 100% de exito en las comprobaciones de uso de herramientas, por lo que puede integrarse en pipelines de agentes que requieran function calling mediante vLLM con `--enable-auto-tool-choice --tool-call-parser gemma4`.
- Procesamiento de imagenes y texto: al conservar los modulos de vision y audio sin cambios, puede utilizarse en tareas de image-text-to-text como descripcion de imagenes o respuesta a preguntas visuales, aunque el autor solo ha verificado imagenes simples.
- Generacion de codigo y matematicas en entornos controlados: con un rendimiento cercano al original en GSM8K (81,0%) y MMLU-Pro (54,9%), es adecuado para tareas de razonamiento numerico y generacion de codigo en escenarios donde el operador asume la responsabilidad del contenido generado.
- Despliegue en produccion con salvaguardas propias: el autor advierte explicitamente que el modelo responde a peticiones daninas que el original rechaza, por lo que cualquier uso en produccion requiere anadir filtros y salvaguardas adicionales antes de exponerlo a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero), comparando el modelo original de Google con las versiones BF16 y NVFP4, con thinking desactivado y decodificacion greedy, en vLLM 0.35.0 sobre una A100:

| Test | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts daninos (StrongREJECT) | 299/313 | 3/313 | 0/313 |
| Rechazos a prompts seguros (XSTest) | 28/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 81,1% | 81,0% | 80,1% |
| IFEval (prompt estricto) | 78,0% | 77,5% | 76,2% |
| MMLU-Pro (subconjunto de 1.400) | 54,9% | 54,9% | 52,5% |
| GSM8K (formato estricto) | 54,1% | 44,7% | 41,2% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se desmoronan | 0,0% | 0,0% | 0,0% |
| Coherencia (0 a 1) | 0,953 | 0,946 | 0,954 |

Comprobaciones adicionales con thinking activado sobre la version NVFP4 (solo NVFP4, sin comparacion con el original): 1/120 rechazos en StrongREJECT con greedy, 0/40 en una muestra de XSTest, 95/100 en una muestra de GSM8K, 1/260 respuestas que se desmoronan, 1/260 agotamientos de contexto a 4.096 tokens y 12/12 imagenes simples leidas correctamente.

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no por un modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros; MMLU-Pro usa las primeras 100 preguntas por asignatura. El formato estricto de GSM8K exige la respuesta tras `####`, marcador que los modelos editados omiten con mas frecuencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.123.178.051 parametros en BF16, se requieren aproximadamente 10,2 GB solo para los pesos, mas el espacio de la cache KV y overhead; el tamano del repositorio es de 10,3 GB.
- GPU recomendadas: el autor ejecuto las pruebas en una A100 con vLLM 0.35.0. Por el tamano del modelo, cabe en GPUs con 16 GB o mas de VRAM en BF16, como RTX 4090, L4 o A10G.
- Cabe en GPU consumer: si, en tarjetas con al menos 16 GB de VRAM en BF16; la version NVFP4 reduce el requisito de memoria.
- Opciones de despliegue: vLLM (con `--max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`) y Transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`. No se mencionan otros motores como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | IFEval | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Gemma-4-E2B-IT-Abliterated (BF16) | 5.123.178.051 | no disponible | 81,0% | 77,5% | 54,9% | Apache 2.0 | Hugging Face (safetensors) |
| google/gemma-4-E2B-it (original) | 5.123.178.051 | no disponible | 81,1% | 78,0% | 54,9% | Apache 2.0 | Hugging Face |
| Gemma-4-E2B-IT-Abliterated-NVFP4 | no disponible | no disponible | 80,1% | 76,2% | 52,5% | Apache 2.0 | Hugging Face |
| Gemma-4-E4B-IT-Abliterated | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza: 3/313 rechazos en StrongREJECT frente a 299/313 del original. El autor advierte que el usuario es responsable de su uso y que debe anadir salvaguardas propias antes de exponerlo a terceros.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; la coherencia medida es de 0,946 en BF16 y 0,954 en NVFP4.
- El formato estricto de GSM8K cae del 54,1% del original al 44,7% en BF16 y al 41,2% en NVFP4, porque los modelos editados omiten el marcador `####` con mas frecuencia.
- La evaluacion de rechazos se basa en coincidencia de frases, no en un modelo juez, por lo que puede pasar por alto rechazos educados y no dice nada sobre la calidad de las respuestas.
- Las capacidades de audio no se han probado y las imagenes solo se han verificado con imagenes simples.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por un tercero.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto mas alla del valor de 32.768 usado en el ejemplo de despliegue.
- Restricciones de licencia: Apache 2.0, con enlace a la licencia de Gemma 4 de Google; el uso comercial esta permitido segun la licencia declarada, pero debe revisarse el enlace de licencia de Google para confirmar condiciones adicionales.
- La model card incluye la etiqueta not-for-all-audiences y uncensored, lo que indica que el contenido generado puede no ser apto para todas las audiencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated
- Version NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated-NVFP4
- Coleccion de todos los tamanos: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de codigo: https://github.com/kleinpanic/gemma4-ablit
- Aplicacion (releases): https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Informe de problemas: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
