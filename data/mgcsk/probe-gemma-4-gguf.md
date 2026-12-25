# mgcsk/probe-gemma-4-gguf

## Resumen

Probe Gemma 4 GGUF es una coleccion de cuantizaciones GGUF en formato Q5_K_XL generadas a partir de los pesos base (no instruidos) de Gemma 4 E4B y E2B de Google. El repositorio, publicado por el usuario mgcsk, esta pensado para alimentar Probe, una aplicacion de teclado para macOS que predice la siguiente palabra mientras se escribe mediante llama.cpp. Los archivos tambien sirven para cualquier caso de uso de prediccion del siguiente token con llama.cpp donde importen las probabilidades del modelo base.

El paquete incluye tres archivos: dos variantes de E4B (una multilingue calibrada con ingles, eslovaco y 38 idiomas adicionales, y otra restringida a ingles y eslovaco) y una variante de E2B multilingue. Cada archivo se ha calibrado con una matriz de importancia (imatrix) construida con `llama-imatrix -c 512` sobre texto publico (dialogos Taskmaster, frases de Tatoeba y articulos de Wikipedia en eslovaco), y se ha cuantizado con tipos por tensor tomados de los archivos UD-Q5_K_XL de Unsloth.

La relevancia practica del repositorio esta en su documentacion de calibracion y en las comparativas publicadas: mide la divergencia KL frente a bf16 y la precision de prediccion de palabra en ingles, eslovaco y un registro privado de tecleo, lo que permite evaluar el compromiso entre tamano de archivo y fidelidad de distribucion con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Gemma 4 (familia E; pesos base, no instruidos) |
| Parametros totales | 4.647.450.147 (metadatos de pesos completos del Hub; los archivos GGUF individuales rondan 4,3-6,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (cuantizado con `llama-imatrix -c 512`) |
| Tipos de cuantizacion | Q5_K_M con tipos por tensor de Unsloth (UD-Q5_K_XL); tabla de tokens por capa en q8_0 en el archivo E2B |
| Idiomas soportados | no disponibles de forma oficial; calibracion con ingles, eslovaco y 38 idiomas adicionales (22 idiomas de la UE, noruego, ucraniano, ruso, serbio, turco, arabe, hebreo, persa, hindi, bengali, chino, japones, coreano, vietnamita, indonesio y tailandes) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de archivos:

| Archivo | Modelo base | Calibracion (imatrix) | Bytes | SHA-256 |
|---|---|---|---|---|
| `gemma-4-E4B-probe-Q5_K_XL.gguf` | google/gemma-4-E4B | Ingles y eslovaco 70%, otros 38 idiomas 30% | 6.641.956.800 | `93a25b6536d75340361b0a52899be4c5d9983fe9f31ec6a482885704a288a9b8` |
| `gemma-4-E4B-UD-Q5_K_XL-ensk.gguf` | google/gemma-4-E4B | Solo ingles y eslovaco | 6.641.956.800 | `01ae95ffd73ed71acd2a51959faa19ab16a0dbca02256e446eee1976ed3ce246` |
| `gemma-4-E2B-probe-Q5_K_XL.gguf` | google/gemma-4-E2B | Ingles y eslovaco 40%, otros 38 idiomas 60% | 4.289.298.240 | `edb3105fe3a737067406d781e7ed1c978946a4f270001715a926d2513296931d` |

## Arquitectura y entrenamiento

Los archivos derivan de los pesos base de Gemma 4 en las variantes E4B y E2B, convertidos a GGUF en bf16 mediante `convert_hf_to_gguf.py` de llama.cpp y posteriormente cuantizados. No hay entrenamiento adicional ni ajuste fino: el autor solo aplica calibracion con `llama-imatrix` (ventana de contexto 512) y cuantizacion con `llama-quantize` a Q5_K_M, aplicando tipos por tensor tomados de los archivos UD-Q5_K_XL publicados por Unsloth (`--tensor-type-file`). En el caso de E2B se conserva la tabla de tokens por capa en q8_0, igual que en los archivos de Unsloth, lo que explica su tamano de 4,3 GB.

El texto de calibracion es exclusivamente publico e incluye: en ingles, turnos de usuario de los dialogos Taskmaster de Google (CC BY 4.0) y frases de Tatoeba (CC BY 2.0 FR); en eslovaco, paginas de discusion de la Wikipedia en eslovaco (CC BY-SA 4.0) y frases de Tatoeba; y para los 38 idiomas restantes, aproximadamente 1.500 tokens de Gemma por idioma en E4B (unos 5.400 en E2B) procedentes de Tatoeba. Los porcentajes se calculan en tokens, no en caracteres. Segun el autor, solo las estadisticas de activacion de la imatrix entran en los archivos; no se almacena texto de calibracion.

## Capacidades

- Prediccion del siguiente token y de la siguiente palabra con las probabilidades del modelo base, orientada a interfaces de autocompletado y teclados predictivos.
- Generacion de texto autoregresiva estandar en llama.cpp (`text-prediction`, `text-generation`).
- Base multilingue de facto en las variantes calibradas con 40 idiomas, con especial atencion a ingles y eslovaco.
- Uso como modelo base (no instruido): conserva las distribuciones originales del modelo de Google, adecuado para tareas de puntuacion y ranking de candidatos.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento (etiquetas think), al tratarse de pesos base sin ajuste instructivo.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Teclado predictivo en macOS: es el caso de uso de diseno. Probe selecciona E4B multilingue en equipos con 16 GB o mas de memoria y E2B por debajo, y usa las probabilidades del modelo base para ordenar las sugerencias de la barra de prediccion.
- Autocompletado en editores de texto y IDEs: el modelo puntua completaciones parciales token a token mediante llama.cpp, lo que permite integrarlo en un bucle de inferencia local de baja latencia sin depender de la nube.
- Correccion y ranking de candidatos en buscadores internos: al disponer de la distribucion de probabilidad, se puede reordenar una lista de sugerencias o consultas alternativas comparando la verosimilitud de cada una.
- Generacion asistida en idiomas minoritarios europeos: la calibracion cubre los 22 idiomas de la UE y otros 16, lo que resulta util para prototipos de escritura predictiva en lenguas con menos recursos que el ingles.
- Evaluacion de cuantizaciones: las metricas de divergencia KL frente a bf16 publicadas en el repositorio sirven como referencia para estudiar el impacto de Q5_K_XL en tareas de prediccion de siguiente token.
- Despliegue en equipos con memoria limitada: la variante E2B de 4,3 GB permite ejecutar prediccion de siguiente palabra en portatiles con 8-16 GB de RAM unificada.
- Experimentos de investigacion sobre imatrix y calibracion multilingue: el repositorio documenta la receta completa (conversion, imatrix, tipos por tensor) y los conjuntos de calibracion, lo que facilita reproducir o variar el proceso.

## Benchmarks y rendimiento

El autor publica comparativas emparejadas con margenes del 95%. La primera mide cercania a bf16 mediante divergencia KL sobre los 40 tokens mas probables, con 100 frases retenidas de Tatoeba por idioma en 20 idiomas (9.288 puntos; menor es mejor):

| Archivo | Ingles | Eslovaco | Media de otros 18 idiomas |
|---|---|---|---|
| E4B multilingue | 0,0197 | 0,0544 | 0,0413 ±0,0014 |
| E4B ingles y eslovaco | 0,0185 | 0,0552 | 0,0417 ±0,0014 |
| E4B con imatrix de Unsloth (referencia) | 0,0226 | 0,0644 | 0,0490 ±0,0017 |
| E2B multilingue | 0,0040 | 0,0153 | 0,0094 ±0,0004 |
| E2B, otro Q5_K_M publico (referencia) | 0,0050 | 0,0163 | 0,0120 ±0,0004 |

La segunda mide acierto de prediccion de palabra (la primera palabra de la barra es la palabra tecleada a continuacion), con 60 mensajes en ingles y 60 en eslovaco y un registro privado de tecleo del que solo se publican totales:

| Archivo | Ingles | Eslovaco | Registro de tecleo |
|---|---|---|---|
| E4B multilingue | 50,0% | 23,9% | 27,3% (3335 puntos) |
| E4B ingles y eslovaco | 51,1% | 24,4% | 27,8% (3335 puntos) |
| E2B multilingue | 50,6% | 21,7% | 24,1% (1500 puntos) |

Notas del autor: los dos archivos E4B empatan en la media de los 18 idiomas restantes, pero difieren segun el idioma (el multilingue es mas cercano en polaco, italiano y sueco, y mas lejano en ucraniano y japones). En el registro de tecleo, el E4B de ingles y eslovaco aventaja al multilingue en 0,5 ±0,4 puntos; en mensajes de ingles y eslovaco empatan. El E2B multilingue empata con el otro Q5_K_M publico de E2B en las tres metricas y es mas cercano a bf16 en 18 de los 20 idiomas de prueba.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,3 GB para el archivo E2B y 6,6 GB para cualquiera de los dos E4B, mas la sobrecarga de contexto y del runtime de llama.cpp.
- GPU recomendadas: no hay recomendaciones publicadas por el autor; por tamano, cualquier GPU con 8 GB o mas de VRAM puede cargar E4B Q5_K_XL, y con 6 GB o mas se puede cargar E2B.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas consumer de gama media-alta (por ejemplo, RTX 3060 de 12 GB, RTX 4070 o RTX 4090) y en Macs con memoria unificada; el propio autor indica que Probe usa E4B en Macs con 16 GB o mas y E2B por debajo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), llama-server y runtimes compatibles con GGUF; el repositorio esta marcado como `endpoints_compatible`. No se documentan pasos especificos para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se publican mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa a bf16 (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Probe Gemma 4 E4B multilingue (Q5_K_XL) | 4,6 B (metadatos de pesos completos) | no disponible | 0,0413 de media en 18 idiomas | Apache-2.0 | GGUF en Hugging Face |
| Probe Gemma 4 E4B ingles y eslovaco (Q5_K_XL) | 4,6 B | no disponible | 0,0417 de media en 18 idiomas | Apache-2.0 | GGUF en Hugging Face |
| Probe Gemma 4 E2B multilingue (Q5_K_XL) | no disponible | no disponible | 0,0094 de media en 18 idiomas | Apache-2.0 | GGUF en Hugging Face |
| E4B UD-Q5_K_XL de Unsloth (imatrix de referencia) | no disponible | no disponible | 0,0490 de media en 18 idiomas | Apache-2.0 | GGUF en Hugging Face |
| Otro Q5_K_M publico de E2B (referencia) | no disponible | no disponible | 0,0120 de media en 18 idiomas | no disponible | GGUF en Hugging Face |

En las comparativas publicadas, la cuantizacion con imatrix propia de este repositorio obtiene menor divergencia KL que la referencia de Unsloth en E4B y que el otro Q5_K_M publico en E2B, con la salvedad de que la mejora se mide sobre frases de Tatoeba y no sobre benchmarks de razonamiento o generacion abierta.

## Limitaciones y advertencias

- Son pesos base sin ajuste instructivo: no siguen instrucciones ni formatos conversacionales de forma fiable; no deben usarse como asistentes sin un adaptador o un modelo instructivo.
- El rendimiento en prediccion de palabra es bajo en eslovaco (21,7-24,4%) frente al ingles (50,0-51,1%), y el registro de tecleo se situa en el 24,1-27,8%.
- Las metricas de calidad se limitan a divergencia KL y acierto de siguiente palabra; no hay evaluaciones de MMLU, codigo, matematicas ni seguridad.
- La calibracion multilingue se basa en unos 1.500 tokens por idioma en E4B y 5.400 en E2B, una cantidad reducida que puede dejar sesgos hacia ingles y eslovaco en el resto de lenguas.
- No hay informacion sobre sesgos del modelo base Gemma 4 en este repositorio; se heredan los del modelo original de Google.
- Riesgo de alucinacion inherente a los modelos de lenguaje base, relevante si se usan para generar texto libre en lugar de puntuar candidatos.
- Licencia Apache-2.0 segun el autor y los pesos de Google, lo que permite uso comercial, pero debe verificarse el cumplimiento de los terminos de Gemma 4 en la distribucion original.
- Los archivos estan marcados como compatibles con endpoints, pero no se documentan pruebas en vLLM, TGI ni Ollama.
- No se documenta la longitud de contexto soportada por los pesos cuantizados; la ventana usada durante la calibracion fue de 512 tokens.
- El repositorio tiene 0 likes y 1.024 descargas en el momento de la consulta, y fue creado el 22 de diciembre de 2026; es un artefacto reciente con validacion limitada por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mgcsk/probe-gemma-4-gguf
- Modelo base E4B: https://huggingface.co/google/gemma-4-E4B
- Modelo base E2B: https://huggingface.co/google/gemma-4-E2B
- Herramienta de conversion y cuantizacion llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivos UD-Q5_K_XL de Unsloth (referencia para los tipos por tensor): no disponible
- Dialogos Taskmaster de Google (conjunto de calibracion, CC BY 4.0): no disponible
- Frases de Tatoeba (conjunto de calibracion, CC BY 2.0 FR): no disponible
- Wikipedia en eslovaco, paginas de discusion (conjunto de calibracion, CC BY-SA 4.0): no disponible
- Aplicacion Probe: no disponible
