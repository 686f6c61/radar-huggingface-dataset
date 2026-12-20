# mradermacher/Qwen4-35B-A3B-Chiseled-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Chiseled-i1-GGUF` es una cuantizacion GGUF con imatrix ("i1") del modelo `WarCollarIndustries/Qwen4-35B-A3B-Chiseled`, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4. El identificador indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (patron A3B), lo que permite inferencia local con coste computacional de un modelo mucho mas pequeno.

El modelo base se presenta como un ajuste post-entrenamiento orientado a razonamiento eficiente en tokens ("efficient-thinking"), uso agentico, tareas de terminal y generacion de codigo, con variantes abliterated/uncensored segun las etiquetas del repositorio. Esta ficha se centra en el repositorio GGUF, que es una redistribucion cuantizada y no un modelo entrenado de forma independiente.

La relevancia practica del repositorio es que ofrece pesos GGUF en multiples niveles de cuantizacion para ejecutar el modelo en `llama.cpp`, Ollama u otros motores compatibles con GGUF, sin necesidad de GPU de gran memoria. El repo tiene un tamano de 0,4 GB y registra 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y practicamente sin validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun las etiquetas `moe` y `qwen4_moe`; detalles de capas y atencion no disponibles |
| Parametros totales | 35B segun el nombre del modelo; los metadatos del Hub indican 99.693.460 parametros en pesos completos, dato inconsistente con el nombre y no aclarado por el autor |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B del nombre; confirmacion oficial no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M; segun la lista de etiquetas del README |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base usa safetensors en bf16/fp8 |
| Tamano del repositorio | 0,4 GB |
| Modelo base | WarCollarIndustries/Qwen4-35B-A3B-Chiseled |
| Cuantizador | mradermacher (cuantizaciones ponderadas con imatrix, version 2) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un Mixture-of-Experts de la familia Qwen4, con 35B de parametros totales y aproximadamente 3B activos por token. No se publican en la informacion proporcionada detalles sobre numero de capas, dimensiones de atencion, mecanismo de enrutamiento, atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, las etiquetas del repositorio mencionan ajuste post-entrenamiento ("post-training"), razonamiento eficiente en tokens ("efficient-thinking", "token-efficient"), capacidades agenticas y evaluacion en terminal-bench. Tambien aparecen las etiquetas `abliterated` y `uncensored`, lo que sugiere que el modelo base ha sido modificado para reducir rechazos, aunque no se documenta el metodo exacto. No hay datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. El repositorio GGUF en si no anade entrenamiento: solo cuantiza los pesos del modelo base con ficheros imatrix.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento eficiente en tokens; la model card menciona etiquetas think, aunque no se detalla su formato exacto.
- Generacion de codigo, con enfasis en tareas de terminal y flujos agenticos segun las etiquetas del repositorio.
- Capacidades de agente y razonamiento multi-paso, inferidas de las etiquetas `agentic` y `terminal-bench`.
- Generacion de SVG, segun la etiqueta `svg`.
- Variante abliterated/uncensored, con menor tendencia a rechazar peticiones.
- Capacidad multimodal: el README indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico de cuantizaciones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en un entorno de desarrollo sin conexion, aprovechando que con 3B de parametros activos y cuantizaciones Q4_K_M o superiores es viable en una GPU de consumo.
- Automatizacion de tareas de terminal: las etiquetas `terminal-bench` y `agentic` sugieren su uso como agente que interpreta comandos y encadena pasos en una shell, aunque requiere validacion propia porque no hay benchmarks publicados en la informacion disponible.
- Chat conversacional multilingue ingles-chino: adecuado para atencion al cliente o soporte tecnico en entornos bilingues, con la limitacion de que solo se declaran esos dos idiomas.
- Generacion de graficos SVG: la etiqueta `svg` indica que puede producir codigo SVG a partir de descripciones, util para prototipado de iconos o diagramas.
- Despliegue en equipos sin GPU dedicada: las cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo en CPU con `llama.cpp`, util para pruebas y prototipos.
- Evaluacion de modelos abliterated: investigadores que estudian el efecto de la eliminacion de rechazos pueden usar esta cuantizacion para comparar comportamiento frente al modelo base.
- Procesamiento de imagenes en local: si se dispone del fichero mmproj del repositorio estatico, el modelo puede usarse para tareas de vision en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas mencionan `terminal-bench`, pero no se incluyen puntuaciones ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamano nominal de 35B, una cuantizacion Q4_K_M ocuparia del orden de 20 GB de pesos, IQ2/IQ3 entre aproximadamente 10 y 15 GB, y Q6_K alrededor de 28-30 GB; estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar ejecucion comoda en A100 40/80 GB, H100 y RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores, pero no hay confirmacion del autor.
- GPU de consumo: probablemente viable en RTX 4090 con Q4_K_M o menor, y en GPUs de 16-24 GB con cuantizaciones IQ3/IQ4; no confirmado.
- Opciones de despliegue: `llama.cpp` y derivados compatibles con GGUF (Ollama, LM Studio, entre otros); el modelo base esta etiquetado con `vllm` y `transformers`, pero el repositorio GGUF esta pensado para motores GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Chiseled-i1-GGUF (este) | 35B totales, ~3B activos | No disponible | No disponible | GGUF (imatrix) | Cuantizacion de mradermacher; modelo base abliterated/uncensored |
| Qwen4-35B-A3B-Chiseled (base) | 35B totales, ~3B activos | No disponible | No disponible | safetensors (bf16/fp8) | Modelo original de WarCollarIndustries |
| Qwen4-35B-A3B-Chiseled-GGUF (estatico) | 35B totales, ~3B activos | No disponible | No disponible | GGUF | Cuantizaciones estaticas del mismo autor; incluye mmproj de vision |

No se dispone de datos suficientes para comparar rendimiento con otras familias MoE de tamano similar (por ejemplo, modelos de ~30-40B con 3B activos), ya que no hay benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido. Conviene consultar el repositorio del modelo base antes de usarlo en produccion.
- El modelo base esta marcado como abliterated/uncensored, lo que implica menor filtrado de contenido sensible y mayor riesgo en despliegues publicos sin capas de moderacion adicionales.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- Los metadatos del Hub indican 99.693.460 parametros, incoherente con el nombre de 35B; puede tratarse de un error de metadatos o de un modelo con pesos parcialmente subidos. Debe verificarse antes de asumir el tamano real.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; su calidad y estabilidad no estan contrastadas.
- La cuantizacion con imatrix reduce precision; las variantes IQ1/IQ2 pueden degradar notablemente el razonamiento y la coherencia.
- El README remite a un repositorio estatico para los ficheros mmproj de vision; sin ellos, las capacidades multimodales no estan disponibles en esta cuantizacion.
- El repositorio ocupa 0,4 GB, lo que sugiere que no contiene todas las cuantizaciones listadas en las etiquetas; conviene comprobar los ficheros realmente presentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Chiseled-i1-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Chiseled-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Qwen4-35B-A3B-Chiseled-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
