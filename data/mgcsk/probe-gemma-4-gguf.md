# mgcsk/probe-gemma-4-gguf

## Resumen

`mgcsk/probe-gemma-4-gguf` es una coleccion de cuantizaciones GGUF en formato Q5_K_XL de los modelos base (no ajustados a instrucciones) Gemma 4 E4B y E2B de Google, creadas por el usuario mgcsk para la aplicacion Probe, un teclado predictivo para macOS que sugiere la siguiente palabra mientras se escribe mediante llama.cpp. El repositorio incluye tres archivos: dos variantes del modelo E4B (una calibrada con datos multilingues y otra solo en ingles y eslovaco) y una del E2B multilingue.

El modelo resuelve un caso de uso muy concreto: la prediccion de siguiente token de baja latencia en un entorno de escritorio, donde interesa preservar las probabilidades del modelo base en lugar de un comportamiento conversacional. La cuantizacion se realiza con matrices de importancia (imatrix) generadas con `llama-imatrix` sobre texto publico, y con tipos por tensor tomados de las cuantizaciones UD-Q5_K_XL de Unsloth, lo que produce archivos de 6,6 GB (E4B) y 4,3 GB (E2B).

La relevancia actual reside en que demuestra un flujo reproducible de cuantizacion de modelos Gemma 4 con evaluacion cuantitativa de fidelidad frente a bf16 (divergencia KL) y de calidad de prediccion de palabra, algo poco habitual en repositorios de cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 de Google; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_XL (Q5_K_M con tipos por tensor UD-Q5_K_XL); tabla de tokens por capa en q8_0 en el archivo E2B |
| Idiomas soportados | no disponibles en metadatos; la calibracion cubre ingles, eslovaco y 38 idiomas adicionales |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de Gemma 4 E4B/E2B en los datos proporcionados (ni tipo de transformer, ni atencion, ni datos de preentrenamiento o ajuste). Lo que si se documenta es el proceso de cuantizacion aplicado por el autor:

1. Conversion de los pesos base de Google (Apache-2.0) a GGUF bf16 mediante `convert_hf_to_gguf.py` de llama.cpp.
2. Generacion de matriz de importancia con `llama-imatrix -c 512` sobre un corpus de calibracion de texto publico: turnos de usuario de los dialogos Taskmaster de Google (CC BY 4.0) y frases de Tatoeba (CC BY 2.0 FR) para ingles; paginas de discusion de la Wikipedia eslovaca (CC BY-SA 4.0) y Tatoeba para eslovaco; y aproximadamente 1.500 tokens de Gemma por idioma (unos 5.400 en E2B) de frases Tatoeba para 38 idiomas adicionales (los otros 22 idiomas de la UE, noruego, ucraniano, ruso, serbio, turco, arabe, hebreo, persa, hindi, bengali, chino, japones, coreano, vietnamita, indonesio y tailandes).
3. Cuantizacion a Q5_K_M con `llama-quantize` usando tipos por tensor de Unsloth (`--tensor-type-file`) para obtener UD-Q5_K_XL. El archivo E2B mantiene la tabla de tokens por capa en q8_0, igual que el de Unsloth, lo que explica su tamano de 4,3 GB.

Solo las estadisticas de activacion de la imatrix entran en los archivos; no se almacena texto de calibracion.

## Capacidades

- Prediccion de siguiente token (next-token prediction) con las probabilidades del modelo base, orientada a autocompletado de palabras.
- Generacion de texto libre en modo base (sin ajuste a instrucciones ni formato conversacional).
- Multilingue: la variante multilingue de E4B se calibro con 40 idiomas en total; la variante "ensk" solo con ingles y eslovaco.
- Compatible con el ecosistema llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Teclado predictivo en macOS (Probe): el caso de uso principal. El modelo sugiere la siguiente palabra mientras el usuario escribe; Probe ofrece E4B multilingue por defecto en Macs con 16 GB o mas de memoria y E2B por debajo. La cuantizacion Q5_K_XL reduce el peso a 6,6 GB o 4,3 GB para que quepa en memoria unificada de equipos de consumo.
- Autocompletado en editores de texto o IDEs: al conservar las probabilidades del modelo base, puede alimentar un ranking de candidatos de siguiente palabra o frase corta en campos de entrada, con latencia baja en llama.cpp.
- Sistemas de escritura asistida para usuarios con dificultades motoras: la prediccion de palabra reduce el numero de pulsaciones necesarias; la variante E2B (4,3 GB) es adecuada para portatiles con menos memoria.
- Generacion de texto en modo base para tareas de continuacion: al no estar ajustado a instrucciones, es util para completar textos, plantillas o secuencias donde se quiere el comportamiento estadistico del modelo preentrenado y no una respuesta conversacional.
- Evaluacion y comparacion de tecnicas de cuantizacion: el repositorio documenta divergencia KL frente a bf16 y tasas de acierto de prediccion de palabra, lo que lo convierte en referencia para medir el impacto de imatrix y de los tipos por tensor en modelos Gemma 4.
- Despliegue local multilingue en escritorio: la variante multilingue de E4B cubre 40 idiomas en la calibracion, adecuada para aplicaciones de escritura en entornos con usuarios de varios idiomas europeos.
- Integracion en pipelines llama.cpp existentes: los archivos son GGUF estandar y pueden cargarse con llama.cpp o servidores compatibles sin conversiones adicionales.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias. La primera mide cercania a bf16 mediante divergencia KL sobre los 40 tokens mas probables, con 400 frases Tatoeba retenidas por idioma (menor es mejor):

| Archivo | Ingles | Eslovaco | Media de otros 18 idiomas |
|---|---|---|---|
| E4B multilingue | 0,0197 | 0,0544 | 0,0413 ±0,0014 |
| E4B ingles y eslovaco | 0,0185 | 0,0552 | 0,0417 ±0,0014 |
| E4B con imatrix de Unsloth (referencia) | 0,0226 | 0,0644 | 0,0490 ±0,0017 |
| E2B multilingue | 0,0040 | 0,0153 | 0,0094 ±0,0004 |
| E2B, otro Q5_K_M publico (referencia) | 0,0050 | 0,0163 | 0,0120 ±0,0004 |

La segunda mide prediccion de palabra (la primera palabra de la barra es la palabra escrita a continuacion), con 60 mensajes en ingles, 60 en eslovaco y un registro privado de escritura del que solo se conservan totales:

| Archivo | Ingles | Eslovaco | Registro de escritura |
|---|---|---|---|
| E4B multilingue | 50,0 % | 23,9 % | 27,3 % (3335 puntos) |
| E4B ingles y eslovaco | 51,1 % | 24,4 % | 27,8 % (3335 puntos) |
| E2B multilingue | 50,6 % | 21,7 % | 24,1 % (1500 puntos) |

Segun el autor, en el registro de escritura la variante E4B ingles-eslovaco supera a la multilingue en 0,5 ±0,4 puntos; en mensajes en ingles y eslovaco empatan. E2B empata con el otro archivo publico E2B en las tres pruebas y esta mas cerca de bf16 en 18 de los 20 idiomas de prueba.

## Requisitos de hardware

- VRAM/memoria para inferencia: aproximadamente 6,6 GB para los archivos E4B y 4,3 GB para el E2B, mas la memoria de contexto y overhead de llama.cpp.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, los E4B caben en GPUs de consumo con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti 8 GB, RTX 4070) y en Apple Silicon con memoria unificada de 16 GB o mas; el E2B cabe en equipos con 8 GB de memoria unificada.
- Cabe en GPU de consumo: si, tanto E4B como E2B, en funcion de la cuantizacion Q5_K_XL indicada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, `llama-imatrix` y `llama-quantize` usados en la receta), servidores compatibles con endpoints (tag `endpoints_compatible`); no se confirma soporte especifico de vLLM, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mgcsk/probe-gemma-4-gguf (E4B Q5_K_XL) | 4,65 mil millones (metadatos Hub) | no disponible | KL 0,0197 en ingles; 50,0 % acierto de palabra en ingles | Apache-2.0 | GGUF en Hugging Face |
| mgcsk/probe-gemma-4-gguf (E2B Q5_K_XL) | no disponible (archivo de 4,3 GB) | no disponible | KL 0,0040 en ingles; 50,6 % acierto de palabra en ingles | Apache-2.0 | GGUF en Hugging Face |
| Cuantizacion UD-Q5_K_XL de Unsloth para Gemma 4 E4B/E2B (referencia) | mismos modelos base | no disponible | KL 0,0226 (E4B) y 0,0050 (E2B) en ingles segun las pruebas del autor | Apache-2.0 (pesos base) | GGUF en Hugging Face |
| Otro Q5_K_M publico de Gemma 4 E2B (referencia) | no disponible | no disponible | KL 0,0050 en ingles; empata en prediccion de palabra | no disponible | GGUF publico |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Son modelos base, no ajustados a instrucciones: no siguen instrucciones ni mantienen formato conversacional; su uso previsto es la prediccion de siguiente token.
- La calidad de prediccion en eslovaco es notablemente inferior a la de ingles (23,9-24,4 % frente a 50,0-51,1 % en las pruebas del autor).
- La variante "ensk" esta calibrada solo con ingles y eslovaco; su comportamiento en otros idiomas puede degradarse respecto a la variante multilingue.
- La evaluacion se limita a divergencia KL y acierto de prediccion de palabra; no hay datos de benchmarks generales ni de tareas de razonamiento o codigo.
- El repositorio no tiene descargas ni likes en el momento de la consulta y fue creado y actualizado el mismo dia (22 de diciembre de 2026), por lo que su mantenimiento y soporte comunitario no estan contrastados.
- La licencia Apache-2.0 se hereda de los pesos base de Google; conviene verificar los terminos de uso de Gemma 4 en el repositorio oficial de Google antes de un despliegue comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo base de lenguaje, son aplicables los riesgos habituales de generacion estadistica de texto.
- El registro de escritura usado en las pruebas es privado y solo se publican totales, por lo que esa parte de la evaluacion no es reproducible de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mgcsk/probe-gemma-4-gguf
- Modelo base E4B: https://huggingface.co/google/gemma-4-E4B
- Modelo base E2B: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
