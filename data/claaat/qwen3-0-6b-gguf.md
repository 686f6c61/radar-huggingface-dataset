# claaat/Qwen3-0.6B-GGUF

## Resumen
`claaat/Qwen3-0.6B-GGUF` es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-0.6B, publicada por el usuario `claaat` para su uso en `llama.cpp`, Ollama y LM Studio. El modelo de partida es un transformer de aproximadamente 596 millones de parametros de Qwen (Alibaba), orientado a generacion de texto conversacional y razonamiento de bajo coste.

La relevancia de esta ficha no esta en el modelo base, sino en el metodo de cuantizacion: el autor utiliza una importance matrix (imatrix) ajustada manualmente para asignar mas bits a los pesos sensibles, y compara cada fichero frente al modelo original mediante divergencia KL sobre un conjunto de prueba de 20.440 tokens (Wikipedia, preguntas multilingues, instrucciones y tareas de Python).

Segun la model card, el fichero Q4_K_M de `claaat` presenta una distancia de 0,0449 frente a 0,0743 del mix estandar de `llama.cpp`, y de 0,0720 en la version de Unsloth. Se trata de una release no oficial, sin responsable de la publicacion distinto del autor de la cuantizacion, y sin descargas ni likes registrados en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponibles (model card menciona preguntas en varios idiomas en el test, sin listado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros incluidos en el repositorio (tamano aproximado y metricas del autor):

| Fichero | Tamano | Distancia al original (KL) | Misma siguiente palabra |
|---|---|---|---|
| Qwen3-0.6B-Q3_K_M.gguf | 0,35 GB | 0,0855 | 85,2% |
| Qwen3-0.6B-Q4_K_M.gguf | 0,40 GB | 0,0449 | 89,0% |
| Qwen3-0.6B-Q5_K_M.gguf | 0,44 GB | 0,0228 | 92,4% |
| Qwen3-0.6B-Q6_K.gguf | 0,50 GB | 0,0137 | 93,9% |
| Qwen3-0.6B-Q8_0.gguf | 0,64 GB | 0,0025 | 97,3% |

## Arquitectura y entrenamiento
La ficha publicada corresponde exclusivamente a la cuantizacion: el modelo base `Qwen/Qwen3-0.6B` es un transformer de aproximadamente 596 millones de parametros con licencia Apache-2.0. No se especifica en la informacion disponible su dimension de capas, cabezas de atencion, longitud de contexto, composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion se genero con `llama.cpp` (build b13865) empleando una importance matrix para todos los tamanos inferiores a Q8_0. El autor ajusta manualmente la asignacion de bits a los tensores mas sensibles, comparandola con los mixes estandar que `llama.cpp` produce para el mismo tamano y la misma imatrix.

Comparativa de distancias frente a mix estandar y frente a la version de Unsloth:

| Tamano | claaat | Mix estandar de llama.cpp | Unsloth/Qwen3-0.6B-GGUF |
|---|---|---|---|
| Q3_K_M | 0,0855 | 0,2280 | 0,2336 |
| Q4_K_M | 0,0449 | 0,0743 | 0,0720 |
| Q5_K_M | 0,0228 | 0,0278 | 0,0279 |
| Q6_K | 0,0137 | 0,0158 | 0,0160 |

## Capacidades
- Generacion de texto conversacional en formato chat.
- Razonamiento por pasos (la model card del base Qwen3-0.6B menciona modo thinking con etiquetas think; no se detalla en esta ficha).
- Escritura de codigo y tareas de Python, segun la composicion del conjunto de evaluacion del autor.
- Multiples idiomas en el conjunto de prueba (preguntas en varios idiomas), aunque no hay listado oficial de lenguas soportadas en esta ficha.
- Compatibilidad con `llama.cpp`, Ollama y LM Studio.
- No hay soporte declarado de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso
- Prototipado local de chat conversacional en portatil o equipo sin GPU dedicada: un fichero Q4_K_M de 0,40 GB puede cargarse en RAM y ejecutarse con `llama.cpp` para pruebas de prompts.
- Integracion en aplicaciones de escritorio tipo LM Studio: la cuantizacion GGUF se carga directamente para asistentes off-line sin dependencia de API.
- Evaluacion de agentes en entornos aislados: el modelo se usa como generador de texto plano mientras el pipeline externo ejecuta acciones; el modelo no declara tool calling nativo en esta ficha.
- Generacion de codigo asistida en IDE para tareas cortas (autocompletado, snippets Python): util por su tamano minimo y su coste nulo de infraestructura, aceptando los limites de calidad de un modelo de 0,6 B.
- Educacion y experimentacion didactica: permite ejecutar y comparar cuantizaciones en una maquina modesta para estudiar el impacto de precision en la calidad de la salida.
- Filtrado y clasificacion de textos en base a prompts: por su baja huella de memoria puede desplegarse en contenedores junto a otros servicios para tareas de etiquetado simples.
- Benchmarking de calidad de cuantizaciones: sirve como referencia para comparar la divergencia KL de las propias cuantizaciones frente al modelo original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas internas de fidelidad frente al modelo original:

| Fichero | Distancia (KL) | Misma siguiente palabra |
|---|---|---|
| Q3_K_M | 0,0855 | 85,2% |
| Q4_K_M | 0,0449 | 89,0% |
| Q5_K_M | 0,0228 | 92,4% |
| Q6_K | 0,0137 | 93,9% |
| Q8_0 | 0,0025 | 97,3% |

Estas cifras se han medido sobre 20.440 tokens (Wikipedia, preguntas multilingues, instrucciones y Python) y no miden calidad de respuesta ni velocidad.

## Requisitos de hardware
- VRAM estimada para inferencia: entre aproximadamente 0,5 GB (Q3_K_M) y 0,9 GB (Q8_0), incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU consumer o iGPU con al menos 1 GB de memoria disponible; tambien valido en CPU.
- Cabe sin problemas en RTX 3060, RTX 4060, RTX 4090, Apple Silicon M1/M2/M3 y similares; no requiere A100 ni H100.
- Despliegue: `llama.cpp` (build b13865 o superior), Ollama (`ollama run hf.co/claaat/Qwen3-0.6B-GGUF:Q4_K_M`), LM Studio, y `llama-cli -hf claaat/Qwen3-0.6B-GGUF:Q4_K_M`.
- Latencia y throughput: no disponibles; el autor declara no haber medido velocidad.
- El test de fidelidad no cubre textos largos; no se garantiza el comportamiento en ventanas extensas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/Qwen3-0.6B-GGUF | 596 M | no disponible | imatrix ajustada manualmente (LLAMA), Q3_K_M–Q8_0 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 596 M | no disponible en esta ficha | Pesos originales (safetensors) | Apache-2.0 | Hugging Face |
| unsloth/Qwen3-0.6B-GGUF | 596 M | no disponible | Cuantizaciones GGUF estandar y UD-Q4_K_XL | Apache-2.0 | Hugging Face |

Frente a la version de Unsloth, el Q4_K_M de `claaat` reporta 0,0449 de distancia frente a 0,0720 (mejor por un factor de ~1,6). El Q3_K_M de Unsloth reporta 0,2336 frente a 0,0855 en el fichero de `claaat`.

## Limitaciones y advertencias
- La distancia frente al original mide fidelidad numerica, no calidad de las respuestas.
- No se han medido velocidad ni comportamiento en contextos largos.
- No es una publicacion oficial de Qwen: cualquier incidencia debe tratarse con el autor de la cuantizacion.
- Modelo base de 0,6 B: probables alucinaciones y errores en razonamiento complejo; no recomendado para tareas donde la correccion factual sea critica.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no se ha publicado el listado oficial; el autor solo indica que el test incluye preguntas en varios idiomas.
- Licencia Apache-2.0 con permisos comerciales, con la advertencia de que el credito del modelo corresponde a Qwen/Qwen3-0.6B.
- El autor reconoce que el modelo puede haber visto parte de los textos de prueba durante su entrenamiento, lo que puede inflar las metricas de fidelidad.
- No se cubre vision ni audio: el repositorio solo contiene ficheros de texto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/claaat/Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Cuantizaciones alternativas: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Herramienta de cuantizacion: https://github.com/ggerganov/llama.cpp
