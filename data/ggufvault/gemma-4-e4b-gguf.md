# ggufvault/gemma-4-E4B-GGUF

## Resumen
`gemma-4-E4B-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `google/gemma-4-E4B`, publicada por el usuario ggufvault. Se trata de un modelo de tipo image-text-to-text (etiquetado tambien como any-to-any) de aproximadamente 8.000 millones de parametros, basado en la arquitectura `Gemma4ForConditionalGeneration`, que acepta entradas de texto e imagen y genera texto. La cuantizacion se ha realizado con llama.cpp en variantes estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El interes practico de esta publicacion es que reduce un modelo de 8B multimodal a ficheros de entre 6,18 GB (Q4_K_M) y 8,00 GB (Q8_0), lo que permite ejecutarlo en GPUs de consumo con 8-10 GB de VRAM o incluso en CPU con RAM suficiente. La calibracion se ha hecho con un corpus hibrido orientado a chat multi-turno, tool calling, matematicas con cadena de razonamiento y codigo, lo que busca preservar esas capacidades tras la cuantizacion.

El modelo se distribuye bajo licencia Apache 2.0 segun los metadatos del repositorio. No se dispone de informacion publicada sobre longitud de contexto, idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, transformer; detalles internos no disponibles) |
| Parametros totales | 8,00B segun model card (7.518.069.290 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el Modelfile de ejemplo usa num_ctx 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con soporte mmproj para vision |

Tamano de los ficheros por cuantizacion:

| Cuantizacion | Tamano del fichero | RAM/VRAM minima indicada |
|---|---|---|
| Q8_0 | 8,00 GB | ~9,8 GB |
| Q6_K | 7,05 GB | ~8,7 GB |
| Q5_K_M | 6,60 GB | ~8,1 GB |
| Q4_K_M | 6,18 GB | ~7,6 GB |

## Arquitectura y entrenamiento
La arquitectura declarada es `Gemma4ForConditionalGeneration`, una clase de transformers para modelos multimodales que procesan imagen y texto. La model card no detalla la composicion interna (numero de capas, tipo de atencion, mecanismo de fusion visual) ni el proceso de entrenamiento del modelo base `google/gemma-4-E4B`: no se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se especifica si el modelo emplea mezcla de expertos; los parametros activos figuran como no disponibles.

Lo que si documenta la model card es el proceso de cuantizacion. Se han generado cuantizaciones estaticas K-Quants con llama.cpp y un componente `mmproj` para la parte visual. La calibracion usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid, combinacion de chat, tool calling, codigo y cadena de razonamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion son `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibracion. Los valores por defecto de generacion del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`, y el formato de prompt es el formato de turnos de Gemma 4 con tokens de parada `<turn|>` y `<eos>`.

## Capacidades
- Generacion de texto conversacional en formato de turnos de Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`).
- Procesamiento de imagenes y texto (pipeline image-text-to-text; etiqueta any-to-any), con soporte de proyeccion multimodal mediante `mmproj` en llama.cpp.
- Tool calling y function calling nativo, segun la documentacion de ejecucion (se recomienda `--jinja` en llama-server para activarlo).
- Razonamiento matematico con cadena de pensamiento, segun el corpus de calibracion que incluye gsm8k.
- Generacion de codigo, con calibracion sobre instrucciones de Python.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito o thinking: no disponible.

## Casos de uso
- Asistente local multimodal en escritorio: con Q4_K_M (6,18 GB) y el `mmproj` correspondiente, el modelo puede responder preguntas sobre capturas de pantalla o fotografias dentro de una aplicacion local en Ollama o LM Studio, sin enviar datos a la nube.
- Atencion al cliente con contexto de imagenes: un chatbot que recibe fotos de productos defectuosos y texto del usuario; el modelo procesa ambos y responde en formato de turnos. La ventana de contexto exacta no esta publicada, por lo que habria que validar el limite real en produccion.
- Agente con tool calling en pipelines internos: desplegado con `llama-server --jinja`, el modelo expone una API compatible con OpenAI y puede llamar funciones para consultar bases de datos o ejecutar acciones, integrándose en flujos multi-paso.
- Generacion de codigo asistida en IDE local: con Q6_K o Q8_0 se preserva mejor la calidad de codigo; el modelo puede integrarse en complementos que consumen una API local compatible con OpenAI.
- Clasificacion y extraccion de informacion de documentos escaneados: al aceptar imagen y texto, puede extraer campos estructurados de facturas o formularios en un pipeline por lotes ejecutado en CPU o GPU de consumo.
- Prototipado de investigacion en IA multimodal: al ser Apache 2.0 y ejecutable en hardware modesto, sirve para experimentar con prompts multimodales y comparar cuantizaciones (Q4_K_M frente a Q8_0) midiendo degradacion.
- Ejecucion aislada en entornos sin GPU: con Q4_K_M y unos 7,6 GB de RAM, puede correr en CPU mediante llama.cpp u Ollama para tareas de chat y analisis de imagenes de baja frecuencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una guia de ajuste a hardware y recomendaciones cualitativas por cuantizacion (por ejemplo, Q8_0 descrito como practicamente indistinguible de BF16 y Q4_K_M como la opcion mas popular por equilibrio velocidad/calidad), sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas.

## Requisitos de hardware
- VRAM/RAM minima estimada segun la model card: ~9,8 GB para Q8_0; ~8,7 GB para Q6_K; ~8,1 GB para Q5_K_M; ~7,6 GB para Q4_K_M. Estas cifras incluyen margen sobre el tamano del fichero de pesos.
- GPU de consumo: Q4_K_M (6,18 GB) cabe en GPUs de 8 GB de VRAM como la RTX 3060 Ti o RTX 4060, y con holgura en 12 GB (RTX 3060 12 GB, RTX 4070). Q8_0 requiere al menos 10 GB de VRAM, por lo que encaja en RTX 3080 10 GB o superiores.
- GPU de datacenter: A100, H100, L40S y similares ejecutan cualquier cuantizacion del repositorio sin problemas; no se publican cifras de throughput ni latencia.
- Ejecucion en CPU: viable con Q4_K_M si se dispone de ~8 GB de RAM libres; el rendimiento en tokens por segundo no esta publicado.
- Opciones de despliegue documentadas: llama.cpp (`llama-mtmd-cli` con `--mmproj-auto` y `-ngl 99`), llama-server con `--jinja` para tool calling, Ollama mediante Modelfile, LM Studio, Jan, Open WebUI (conexion OpenAI-compatible a `http://127.0.0.1:8080/v1`) y llama-swap.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento del modelo base ni de los cuantizados en la informacion proporcionada, por lo que no es posible una comparativa numerica fiable. A continuacion se compara solo lo verificable en metadatos y model card:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-GGUF (este) | 8,00B | no disponible | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | apache-2.0 | Hugging Face, 2.131 descargas |
| google/gemma-4-E4B (base) | 8,00B (no confirmado en la informacion) | no disponible | pesos originales de transformers | no disponible en la informacion | Hugging Face (referenciado como modelo base) |
| ggufvault/gemma-4-E4B-i1-GGUF | 8,00B | no disponible | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) | no disponible en la informacion | Hugging Face (repositorio separado del mismo autor) |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria (multimodales de ~8B en GGUF) con los que contrastar cifras.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible; al tratarse de un modelo entrenado con datos web y de chat, es esperable que herede sesgos del corpus base, pero no hay datos verificables aqui.
- Riesgo de alucinacion: no cuantificado; en tareas de extraccion de informacion de imagenes o documentos conviene validar las salidas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan publicados; el ejemplo de configuracion usa 8192 tokens de contexto, que no debe interpretarse como el maximo del modelo.
- Degradacion por cuantizacion: Q4_K_M y Q5_K_M pueden perder calidad en tareas de razonamiento o codigo frente a Q8_0; la model card no aporta mediciones de esa perdida.
- Licencia: el repositorio declara apache-2.0, pero la licencia del modelo base `google/gemma-4-E4B` no se detalla en la informacion proporcionada; conviene verificar los terminos del modelo base antes de un uso comercial.
- Vision: la parte visual requiere el fichero `mmproj` correspondiente; no se enumeran en la informacion los ficheros mmproj concretos ni su tamano.
- Produccion: no hay benchmarks publicados que respalden afirmaciones de calidad; cualquier despliegue deberia ir precedido de evaluacion propia.
- El repositorio tiene 0 likes y 2.131 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de cuantizaciones iQuant del mismo autor: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero recomendado Q4_K_M: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/blob/main/gemma-4-E4B-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/blob/main/gemma-4-E4B-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/blob/main/gemma-4-E4B-Q5_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
