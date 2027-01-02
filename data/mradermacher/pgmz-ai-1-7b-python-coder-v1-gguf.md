# mradermacher/Pgmz-AI-1.7b-Python-coder.v1-GGUF

## Resumen
Pgmz-AI-1.7b-Python-coder.v1-GGUF es la version cuantizada en formato GGUF del modelo Pgmz-AI-1.7b-Python-coder.v1, un modelo de lenguaje de 1.720.574.976 parametros orientado a la generacion de codigo Python. La cuantizacion la ha realizado mradermacher a partir de los pesos originales publicados por Pgmz-AI, generando un conjunto de ficheros GGUF con distintas precisiones (desde Q2_K hasta f16) aptos para ejecucion local con llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python). El repo ocupa 16,0 GB en total, aunque cada fichero individual va desde 0,9 GB en Q2_K hasta 3,5 GB en f16, lo que facilita el despliegue en equipos de escritorio con GPU de consumo.

La utilidad principal de esta publicacion es practica: permite ejecutar un modelo de codigo de ~1,7 mil millones de parametros en hardware cotidiano sin depender de servicios en la nube. El modelo base declara licencia Apache 2.0 y soporte para conversaciones multi-turno (tag "conversational" en el Hub), lo que lo hace adecuado para asistentes de programacion locales, completado de codigo y automatizacion ligera de tareas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos convertidos a GGUF desde transformers; no se detalla el tipo de transformer en la informacion disponible) |
| Parametros totales | 1.720.574.976 (~1,7 B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_S, Q5_K_M, Q4_K_S, Q4_K_M, Q3_K_S, Q3_K_M, Q3_K_L, Q2_K, IQ4_XS |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base original en transformers/safetensors, segun library_name: transformers) |

## Arquitectura y entrenamiento
La model card de esta publicacion no incluye informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base Pgmz-AI/Pgmz-AI-1.7b-Python-coder.v1. Los metadatos del Hub confirman 1.720.574.976 parametros (coherente con un modelo de la familia 1,7B) y la etiqueta library_name: transformers, lo que implica que el modelo original se distribuye en formato de Hugging Face transformeable. No consta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta publicacion es la cuantizacion GGUF realizada por mradermacher mediante un pipeline de conversion hf y cuantizacion por tensor (segun los comentarios internos del README: convert_type: hf, output_tensor_quantised: 1, quantize_version: 2). No se han generado cuantizaciones ponderadas/imatrix en el momento de la publicacion; el autor indica que podrian solicitarse mediante una discusion comunitaria si no aparecen en una semana.

## Capacidades
- Generacion de codigo Python, segun indica el propio nombre del modelo.
- Conversacion multi-turno (el repo esta marcado con la etiqueta conversational).
- Generacion de texto general en ingles.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.
- No se documenta vision, audio ni capacidades multimodales.
- Capacidad multilingue no disponible: el Hub solo declara en (ingles).

## Casos de uso
- Asistente local de programacion en Python: desplegado con Ollama o llama.cpp en un portatil con GPU de consumo, el modelo puede responder peticiones de completado, explicacion de funciones y generacion de snippets sin salida a Internet, gracias a que Q4_K_M ocupa solo 1,2 GB.
- Completado de codigo dentro de editores e IDEs: integrable como backend local de extensiones tipo Continue o llm-ls usando el fichero Q4_K_S (1,2 GB), con bajos requisitos de VRAM y apto para ejecucion en CPU.
- Automatizacion de tareas repetitivas de scripting: generacion de scripts de limpieza, conversion de formatos y parsing de ficheros Python, con despliegue en contenedores sin GPU si el presupuesto de memoria es reducido (Q2_K 0,9 GB, Q3_K_S 1,0 GB).
- Documentacion y explicacion de codigo: el modelo de 1,7B es adecuado para resumir funciones y generar docstrings de un repositorio en tareas por lotes, siempre que se exactitud de codigo resulte aceptable para el caso de uso.
- Prototipado rapido en entornos de investigacion: al ser un GGUF ligero y con licencia Apache 2.0, puede usarse en experimentos academicos sobre evaluacion de modelos de codigo pequenos o sobre tecnicas de cuantizacion.
- Ensenanza y formacion: permite a estudiantes ejecutar un modelo de codigo en su propio equipo para practicar prompting, generacion y depuracion de codigo Python sin consumo de APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (incluye pesos y overhead aproximado): Q2_K ~1,0 GB; Q3_K_S ~1,2 GB; Q4_K_M ~1,5 GB; Q5_K_M ~1,8 GB; Q6_K ~1,9 GB; Q8_0 ~2,3 GB; f16 ~4,0 GB. Estimaciones a partir de los tamanos de fichero publicados por mradermacher.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o mas permite cargar la version f16; para cuantizaciones Q4/Q5 basta con 2 GB de VRAM. Modelos como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) son sobrados; A100/H100 no son necesarios para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA desde la serie GTX 1060 6 GB (con f16), y en Q4_K_M incluso en GPUs integradas o Apple Silicon con 8 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui y cualquier otro motor compatible con GGUF. El Hub declara endpoints_compatible, lo que permite servirla en infraestructura con la API compatible de Hugging Face/OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos oficiales de benchmarks ni de comparaciones en la informacion proporcionada para modelos de 1,7B orientados a codigo. Como referencia de categoria, se citan modelos comparables por tamano y proposito (datos de los repositorios publicos correspondientes):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Pgmz-AI-1.7b-Python-coder.v1 (GGUF de mradermacher) | ~1,7 B | no disponible | Apache 2.0 | GGUF | Enfocado a Python; solo ingles declarado |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 K | Apache 2.0 | safetensors, GGUF | Modelo de codigo con benchmarks publicados |
| DeepSeek-Coder-1.3B | 1,3 B | 16 K | DeepSeek License | safetensors, GGUF | Modelo de codigo con benchmarks publicados |
| StarCoder2-3B | 3 B | 16 K | BigCode OpenRAIL-M | safetensors | Mayor tamano, licencia con restricciones de uso |

La comparacion de rendimiento concreto con estos modelos no esta disponible porque no hay benchmarks publicados para Pgmz-AI-1.7b-Python-coder.v1.

## Limitaciones y advertencias
- No hay benchmarks publicados; el rendimiento real en tareas de codigo (HumanEval, MBPP, etc.) es desconocido.
- Solo inglés declarado: el modelo puede degradarse sensiblemente en prompts y codigo con comentarios o documentacion en espanol.
- Longitud de contexto desconocida; no se recomienda usarlo en tareas que requieran ventanas largas sin verificar antes el limite practico.
- Riesgo de alucinacion en APIs y librerias: cualquier modelo de codigo de 1,7B tiende a inventar nombres de funciones o metodos; conviene validar el codigo generado con tests antes de integrarlo en produccion.
- No hay informacion sobre sesgos ni sobre composicion del corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y la ausencia de garantia deben tenerse en cuenta en produccion.
- La cuantizacion Q2_K y Q3_K_M tienen calidad degradada segun el propio autor; para codigo se recomienda Q4_K_M o superior.
- No se han generado cuants ponderadas/imatrix; la calidad de las cuantizaciones bajas puede ser inferior a la de otros modelos con imatrix disponible.
- El numero de descargas y likes del repositorio es 0, lo que sugiere muy poca validacion comunitaria hasta la fecha.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Pgmz-AI-1.7b-Python-coder.v1-GGUF
- Modelo base: https://huggingface.co/Pgmz-AI/Pgmz-AI-1.7b-Python-coder.v1
- Listado de cuantizaciones y descargas (pagina auxiliar de mradermacher): https://hf.tst.eu/model#Pgmz-AI-1.7b-Python-coder.v1-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones GGUF (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
