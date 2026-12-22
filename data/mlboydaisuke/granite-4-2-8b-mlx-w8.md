# mlboydaisuke/granite-4.2-8b-MLX-w8

## Resumen

`mlboydaisuke/granite-4.2-8b-MLX-w8` es una cuantizacion en 8 bits del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por el usuario mlboydaisuke en formato MLX (safetensors) para ejecutarse con `mlx-lm` en equipos Apple Silicon. No es un modelo nuevo: es una conversion del checkpoint base de IBM, pensada para el banco de pruebas `edge-llm-bench`, que compara runtimes solo cuando el cuerpo del modelo, el embedding de tokens y la cabeza de salida comparten el mismo ancho de cuantizacion.

La relevancia de esta variante es de caracter practico: ofrece una version cuantizada a 8 bits con `group_size=32` en todas las capas lineales, el embedding y la cabeza de salida, lo que la hace directamente comparable con el archivo `granite-4.2-8b-Q8_0.gguf` de la coleccion oficial `ibm-granite/granite-4.2-8b-GGUF`. El autor indica que la cuantizacion se realizo con `mlx-lm 0.32.2` mediante cuantizacion afin, y que el modelo respondio correctamente a cuatro preguntas cortas en una comprobacion funcional basica sobre CPU x86_64 Linux.

Conviene subrayar que el repositorio no documenta la arquitectura, el contexto, los idiomas ni los datos de entrenamiento del modelo original; toda la informacion tecnica disponible se limita a la cuantizacion y al procedimiento de creacion. El repositorio ocupa 9,9 GB y tiene un uso muy bajo (2 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: `ibm-granite/granite-4.2-8b`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (cuantizacion afin, `group_size=32`) en capas lineales, embedding y cabeza de salida; tensores pequenos como normas (81) en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx (`mlx-lm==0.32.2`) |
| Tamano del repositorio | 9,9 GB |
| Modelo base | `ibm-granite/granite-4.2-8b` (revision `a7042144125ce5ae64f89610e8289647fc000b9a`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card de esta variante no describe la arquitectura del modelo base: no se indica si es un transformer denso, un MoE ni detalles de atencion, ni tampoco el numero de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF o DPO. Lo unico documentado es el proceso de cuantizacion.

La conversion se realizo con `mlx-lm 0.32.2` mediante cuantizacion afin, aplicando un predicado que cuantiza a 8 bits con `group_size=32` todos los modulos que exponen `to_quantized` (es decir, las capas lineales del cuerpo, el embedding de tokens y la cabeza de salida). Los tensores pequenos, como las 81 normas, se mantienen en bfloat16. El autor senala que este esquema reproduce los anchos de cuantizacion del archivo `granite-4.2-8b-Q8_0.gguf` de la coleccion oficial GGUF, lo que permite comparar runtimes (MLX frente a llama.cpp) sobre el mismo modelo sin sesgo por diferencias de precision.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, etiqueta `conversational`).
- Razonamiento y codigo: no documentado en la informacion disponible.
- Matematicas: no documentado en la informacion disponible.
- Vision: no documentado; el pipeline declarado es solo de texto.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentado; el campo de idiomas figura como no disponible.
- Modo de razonamiento o etiquetas think: no documentado en la informacion disponible.
- Ejecucion en Apple Silicon mediante MLX y en CPU x86_64 Linux con `mlx-lm 0.32.2` (comprobacion funcional basica del autor).

## Casos de uso

- Comparativa de runtimes en Apple Silicon: el proposito declarado del repositorio es servir de entrada en `edge-llm-bench`, de modo que se puede medir el rendimiento de MLX frente a llama.cpp con el mismo modelo y anchos de cuantizacion equivalentes (8 bits, `group_size=32` frente a Q8_0).
- Prototipado local de generacion de texto en Mac: con `mlx-lm` se puede lanzar `mlx_lm.generate --model mlboydaisuke/granite-4.2-8b-MLX-w8 --prompt "Hello" --max-tokens 256` para pruebas rapidas de generacion sin depender de servicios en la nube.
- Evaluacion de calidad tras cuantizacion: al mantener embedding y cabeza de salida tambien a 8 bits, resulta util para estudiar el impacto de la cuantizacion en la perplejidad o en tareas cortas frente al checkpoint original en bfloat16.
- Integracion en pipelines de inferencia local con MLX: el formato safetensors MLX permite cargar el modelo directamente desde Python con la API de `mlx-lm` para tareas de generacion por lotes en equipos Apple Silicon.
- Validacion de compatibilidad de herramientas: sirve para comprobar que una version concreta de `mlx-lm` (el autor cita 0.32.2) carga y ejecuta correctamente un modelo de la familia Granite cuantizado.
- Docencia y experimentacion: al ser una variante pequena en disco (9,9 GB) y con licencia Apache 2.0, es adecuada para entornos academicos donde se quiera reproducir el proceso de cuantizacion afin con el codigo proporcionado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de rendimiento es cualitativa: con `mlx-lm 0.32.2` sobre CPU x86_64 Linux, el modelo respondio correctamente a cuatro preguntas cortas en una comprobacion funcional basica.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 9,9 GB en disco; se requiere al menos esa cantidad de memoria unificada o RAM para cargar los pesos, mas el espacio adicional para el contexto y las estructuras de inferencia. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no disponibles. El formato MLX esta orientado a Apple Silicon (memoria unificada de los chips M); el autor menciona tambien ejecucion en CPU x86_64 Linux.
- GPU de consumo: no se documenta compatibilidad con GPUs NVIDIA o AMD; MLX no las soporta de forma nativa.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 citada por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante concreta; para llama.cpp existe el archivo equivalente `granite-4.2-8b-Q8_0.gguf` en la coleccion oficial GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `mlboydaisuke/granite-4.2-8b-MLX-w8` | No disponible | No disponible | 8 bits, group_size 32 | Apache 2.0 | safetensors (MLX) | Hugging Face, 2 descargas |
| `ibm-granite/granite-4.2-8b` | No disponible | No disponible | bfloat16 (original) | Apache 2.0 | safetensors | Hugging Face (oficial) |
| `ibm-granite/granite-4.2-8b-GGUF` (`Q8_0`) | No disponible | No disponible | 8 bits (Q8_0) | Apache 2.0 | GGUF | Hugging Face (oficial) |

La diferencia principal entre las tres variantes es el runtime objetivo y el formato: MLX para Apple Silicon, safetensors sin cuantizar para el checkpoint original y GGUF para llama.cpp y derivados. Los anchos de cuantizacion de esta variante MLX coinciden con los del archivo Q8_0, segun el autor.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento del modelo base; cualquier decision de produccion deberia basarse en la documentacion oficial de `ibm-granite/granite-4.2-8b`.
- El autor advierte de que el repositorio fuente no tenia archivo de licencia en la revision citada; la afirmacion de licencia Apache 2.0 proviene del README del modelo base.
- Esta variante difiere del modelo original en la cuantizacion descrita; el autor lo indica explicitamente y no garantiza equivalencia numerica exacta con el checkpoint en bfloat16.
- El formato MLX limita el despliegue a entornos Apple Silicon y a la libreria `mlx-lm`; no es directamente utilizable en ecosistemas CUDA.
- La comprobacion funcional publicada es muy limitada (cuatro preguntas cortas); no hay evidencia de calidad en tareas largas, codigo, matematicas o multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- El uso de la version de `mlx-lm` (0.32.2) esta fijado en la model card; versiones distintas pueden no cargar el modelo correctamente.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-8b-MLX-w8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Coleccion GGUF oficial: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Herramienta de benchmark citada: https://github.com/john-rocky/edge-llm-bench
