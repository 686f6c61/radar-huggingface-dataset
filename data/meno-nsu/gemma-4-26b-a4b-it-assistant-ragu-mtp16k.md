# Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k

## Resumen

`Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k` es un asistente de decodificacion especulativa (speculative decoding assistant) derivado del asistente oficial de Google para Gemma 4 26B A4B IT, adaptado al dominio de recuperacion aumentada en universidades rusas (RAGU). Lo publica el usuario Meno-NSU en Hugging Face bajo licencia Apache 2.0 y con el tag de idioma ruso. No es un modelo generativo autonomo: requiere el modelo objetivo `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) para producir texto, y su funcion es proponer tokens candidatos que el modelo objetivo valida en el bucle de decodificacion especulativa.

El checkpoint contiene el asistente completo en BF16, derivado del asistente de Google con 22 matrices entrenadas y 16.384 filas actualizadas de la tabla de embedding y salida compartida. El entrenamiento se realizo con continuaciones de Gemma sobre prompts de recuperacion de universidades rusas, ampliando el conjunto respecto a variantes anteriores y usando pesos de posicion uniformes. El repositorio ocupa 0,9 GB y el Hub declara 419.711.236 parametros de pesos completos.

Su relevancia es practica: en una evaluacion emparejada con decodificacion greedy, BF16, una H100 y vLLM 0.32.0 sobre 144 prompts de un benchmark RAGU, el asistente adaptado con 5 tokens especulativos alcanzo 240,67 tokens/s frente a 218,16 tokens/s del asistente original, con las 144 secuencias de tokens identicas. Es decir, mejora el throughput sin alterar la salida en ese escenario concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente de decodificacion especulativa (MTP, multi-token prediction) sobre Gemma 4 26B A4B IT; detalles internos de capas no disponibles |
| Parametros totales | 419.711.236 (pesos completos declarados en el Hub) |
| Parametros activos | No disponible (el asistente no es un MoE; el modelo objetivo Gemma 4 26B A4B si lo es, pero sus cifras no se detallan en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16) |
| Idiomas soportados | Ruso (`ru`); el modelo objetivo subyacente no declara lista de idiomas en esta ficha |
| Licencia | Apache 2.0 (con atribucion a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | google/gemma-4-26B-A4B-it-assistant |
| Modelo objetivo requerido | google/gemma-4-26B-A4B-it (revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |
| Vocabulario en config.json | 262.144 tokens; proyeccion restringida de 16.384 filas mediante loader RAGU especifico |
| Longitud de cadena especulativa recomendada | 5 tokens (en benchmark emparejado) |

## Arquitectura y entrenamiento

El modelo es un asistente de decodificacion especulativa basado en prediccion multi-token (MTP). En lugar de generar texto de forma autonoma, propone una cadena de tokens candidatos que el modelo objetivo Gemma 4 26B A4B IT verifica en paralelo; cuando la propuesta coincide con la distribucion del objetivo, se aceptan varios tokens por paso, reduciendo el numero de pasos de decodificacion. Los pesos del modelo objetivo se mantuvieron congelados durante todo el proceso.

El checkpoint parte del asistente oficial de Google (`google/gemma-4-26B-A4B-it-assistant`, revision `6e5aaaf4c42b98394530b8fda2e95cadd65c151c`) y aplica un ajuste de dominio: 22 matrices entrenadas y 16.384 filas actualizadas de la tabla de embedding y salida compartida. El entrenamiento empleo continuaciones de Gemma sobre prompts de recuperacion de universidades rusas, con pesos de posicion uniformes en la variante seleccionada. El autor indica que el recibo de entrenamiento registra sumas de verificacion (checksums) auditadas del modelo base y de la salida.

Una particularidad tecnica importante es la proyeccion restringida del borrador: aunque `config.json` mantiene un vocabulario de 262.144 tokens, la proyeccion efectiva del draft usa 16.384 filas. Reproducir esa restriccion exige el loader de proyeccion RAGU de un solo rango y la lista exacta de IDs de token en `vocab.json`; la configuracion especulativa generica no aplica la restriccion por si sola. El autor recomienda verificar en un smoke test que la proyeccion tiene 16.384 filas y el conteo de draft coincide.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa MTP contra Gemma 4 26B A4B IT.
- Aceleracion de inferencia en dominios de recuperacion (RAG) en ruso, especificamente prompts de universidades rusas.
- Preservacion de la salida del modelo objetivo en el escenario evaluado: 144 de 144 secuencias de tokens identicas con decodificacion greedy.
- Integracion con vLLM mediante configuracion `method: mtp` y parametro `num_speculative_tokens`.
- No realiza generacion autonoma: no es un modelo de chat ni de instrucciones por si mismo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Aceleracion de un pipeline RAG universitario en ruso: desplegar el asistente junto al modelo objetivo Gemma 4 26B A4B IT en vLLM con `method: mtp` y 5 tokens especulativos para aumentar el throughput de generacion sobre prompts de recuperacion, manteniendo la calidad de salida verificada en el benchmark emparejado.
- Servicio de preguntas y respuestas sobre documentacion academica rusa: usar el asistente para reducir la latencia por token en consultas con contexto recuperado, donde el dominio de entrenamiento coincide con los prompts de universidades rusas.
- Evaluacion comparativa de asistentes especulativos: emplear el checkpoint como referencia en experimentos controlados de longitud de cadena especulativa (5 tokens como punto de partida) frente al asistente original de Google bajo las mismas condiciones de hardware y runtime.
- Integracion en un entorno de staging con vLLM: el autor recomienda sincronizar la configuracion especulativa con la linea de comandos en un directorio de staging separado y validar el loader RAGU antes de conmutar trafico de produccion.
- Investigacion sobre adaptacion de dominio de asistentes MTP: el checkpoint documenta un ajuste con 22 matrices y 16.384 filas de embedding, util como caso de estudio de fine-tuning de asistentes especulativos con vocabulario restringido.
- Despliegue en infraestructura de una sola GPU H100: el benchmark de referencia se ejecuto en una H100 con vLLM 0.32.0, lo que da una configuracion conocida para reproducir resultados antes de escalar.

## Benchmarks y rendimiento

Evaluacion emparejada del autor: decodificacion greedy, BF16, una H100, vLLM 0.32.0, 144 prompts finales de un benchmark RAGU, reinicio de prefijo antes de cada llamada, generacion hasta EOS con limite de 1.024 tokens, concurrencia 1.

| Metrica | Asistente adaptado (5 tokens) | Asistente original (5 tokens) |
|---|---|---|
| Throughput de salida | 240,67 tokens/s | 218,16 tokens/s |
| Secuencias de tokens identicas | 144/144 | 144/144 |
| Proyeccion | 16.384 filas | 16.384 filas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que la generacion concurrente puede cambiar las salidas y requiere comprobaciones de calidad separadas, y que los resultados cubren solo procesamiento de prompt y generacion.

## Requisitos de hardware

- El asistente se publica en BF16 con 419.711.236 parametros y un repositorio de 0,9 GB; la VRAM del asistente es pequena en comparacion con la del modelo objetivo.
- El requisito dominante es el modelo objetivo Gemma 4 26B A4B IT, cuyos pesos deben residir en memoria junto al asistente; la VRAM total depende del modelo objetivo y de la cuantizacion elegida, dato no disponible en la informacion.
- GPU de referencia en el benchmark: una H100 con vLLM 0.32.0.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 u otras) ni con llama.cpp, Ollama o TGI.
- Opcion de despliegue documentada: vLLM con configuracion JSON `{"method":"mtp","model":"/path/to/local/assistant","num_speculative_tokens":5,"use_local_argmax_reduction":true}`.
- Throughput medido: 240,67 tokens/s de salida a concurrencia 1 en H100 con el asistente adaptado y 5 tokens especulativos.
- Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (5 tokens, H100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k | 419.711.236 | No disponible | 240,67 tokens/s | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it-assistant | No disponible | No disponible | 218,16 tokens/s | Licencia Gemma 4 | Hugging Face |
| google/gemma-4-26B-A4B-it | No disponible | No disponible | No disponible (es el modelo objetivo) | Licencia Gemma 4 | Hugging Face |

La comparativa se limita al asistente original de Google y al modelo objetivo, que son los unicos modelos referenciados en la informacion proporcionada. No se dispone de datos de otros asistentes especulativos comparables.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Gemma 4 26B A4B IT en la revision indicada no puede generar texto.
- La proyeccion restringida de 16.384 filas no se aplica con la configuracion especulativa generica; requiere el loader RAGU de un solo rango y la lista exacta de IDs de token en `vocab.json`. Un despliegue sin ese loader produce resultados incorrectos.
- El ajuste de dominio se realizo solo sobre prompts de recuperacion de universidades rusas; el comportamiento fuera de ese dominio no esta evaluado.
- El benchmark se ejecuto a concurrencia 1; el autor advierte que la generacion concurrente puede alterar las salidas y exige comprobaciones de calidad separadas.
- El benchmark reutilizo entradas de experimentos anteriores, lo que puede introducir sesgo de seleccion.
- Los resultados cubren solo procesamiento de prompt y generacion; hay que verificar el runtime de despliegue de forma independiente antes de conmutar trafico.
- La licencia Apache 2.0 convive con la atribucion a la licencia de Gemma 4 de Google; conviene revisar ambas condiciones para uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un asistente especulativo, la calidad final depende del modelo objetivo.
- El checkpoint se publica en BF16 sin cuantizaciones documentadas; no hay datos de comportamiento tras cuantizar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Meno-NSU/gemma-4-26B-A4B-it-assistant-ragu-mtp16k
- Modelo base (asistente): https://huggingface.co/google/gemma-4-26B-A4B-it-assistant/tree/6e5aaaf4c42b98394530b8fda2e95cadd65c151c
- Modelo objetivo: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
