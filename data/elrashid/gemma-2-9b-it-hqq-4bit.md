# elrashid/gemma-2-9b-it-HQQ-4bit

## Resumen

`elrashid/gemma-2-9b-it-HQQ-4bit` es una cuantizacion de 4 bits del modelo `google/gemma-2-9b-it` de Google DeepMind, realizada con la herramienta HQQ (Half-Quadratic Quantization) en su version 0.2.8.post1. No se trata de un modelo entrenado desde cero ni de un fine-tune, sino de una copia serializada de los pesos originales de Gemma 2 9B Instruct tras aplicarles una cuantizacion de 4 bits con tamano de grupo 64, con aritmetica en bfloat16. El autor es el usuario de Hugging Face `elrashid`, que publica el artefacto bajo la licencia Gemma heredada del modelo fuente.

El modelo base, Gemma 2 9B Instruct, es un transformer decoder-only de 9.000 millones de parametros con una ventana de contexto de 8.192 tokens, entrenado por Google con datos multilingues y ajustado por instrucciones y preferencias humanas. Esta version cuantizada busca reducir la huella de memoria del modelo para facilitar su despliegue en GPUs de menor capacidad sin renunciar, en teoria, a buena parte de la calidad del original.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el pipeline no esta declarado y la model card es minima, limitandose a describir el proceso de cuantizacion. No hay informacion publicada sobre evaluaciones de calidad tras la cuantizacion, idiomas efectivos ni rendimiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 2 9B) |
| Parametros totales | 9.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base) |
| Tipos de cuantizacion | 4 bits con HQQ, group size 64, aritmetica bfloat16 |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | pesos cuantizados guardados por HQQ (no safetensors estandar ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente, Gemma 2 9B, es un transformer decoder-only con atencion por ventanas alternada, normalizacion RMSNorm, activacion GeGLU y embeddings atados. Google lo entreno sobre datos multilingues y lo sometio a un pipeline de ajuste por instrucciones y optimizacion de preferencias. Esta version concreta no anade entrenamiento: es una transformacion puramente numerica de los pesos.

La cuantizacion se realizo con HQQ 0.2.8.post1, una tecnica de cuantizacion post-entrenamiento que aproxima los pesos con una solucion de minimos cuadrados half-quadratic, sin necesidad de datos de calibracion. Se uso tamano de grupo 64 y la aritmetica se mantiene en bfloat16. Segun la model card, el metodo cuantiza el modelo fuente en memoria en cada carga y los archivos publicados son una copia guardada de esos pesos cuantizados, reproducibles con la misma herramienta y ajustes. No se documenta ningun proceso de evaluacion de la perdida de calidad introducida.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo Instruct original.
- Razonamiento, matematicas y generacion de codigo, en la medida en que las conserva el modelo base tras cuantizar.
- Soporte de instrucciones y formato de chat de Gemma 2.
- Capacidades multilingues del modelo base, aunque la model card no detalla idiomas concretos.
- No se documenta soporte explicito de tool calling, function calling, agentes ni modos de razonamiento extendido en esta cuantizacion.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Despliegue en GPUs de gama media: la cuantizacion a 4 bits reduce el peso del modelo a aproximadamente 6,6 GB en disco, lo que permite cargarlo en tarjetas con 8-12 GB de VRAM, algo inviable con los pesos en bfloat16.
- Prototipado e investigacion local: util para experimentar con Gemma 2 9B Instruct en entornos con recursos limitados antes de decidir un despliegue a mayor escala.
- Generacion de texto y resumen en aplicaciones internas: el modelo puede redactar y resumir documentos de hasta 8.192 tokens de contexto, suficiente para articulos y conversaciones moderadas.
- Asistencia de codigo en entornos de desarrollo: puede generar y explicar fragmentos de codigo en pipelines de prueba, aunque sin garantias medidas de calidad tras la cuantizacion.
- Chatbots de soporte en prototipos: permite validar flujos conversacionales con contexto largo sin coste de infraestructura elevado.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como artefacto de referencia para medir la degradacion de HQQ 4 bits frente a los pesos originales en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, latencia ni throughput tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 6-8 GB para los pesos cuantizados a 4 bits, mas overhead de activaciones y cache KV que depende de la longitud de contexto y del batch.
- GPU recomendadas: tarjetas consumer como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en modelos con 8 GB o mas de VRAM, aunque no se ha verificado en la informacion disponible.
- Opciones de despliegue: al ser pesos HQQ, el soporte depende de la integracion de HQQ en el stack de inferencia; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-HQQ-4bit | 9.000 M | 8.192 | HQQ 4 bits | Gemma | Repositorio HF con 0 descargas |
| google/gemma-2-9b-it | 9.000 M | 8.192 | bfloat16 | Gemma | Modelo oficial de Google |
| Otras cuantizaciones de Gemma 2 9B (GGUF, AWQ, GPTQ) | 9.000 M | 8.192 | 4-8 bits | Gemma | Multiples repositorios en HF |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo original; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El repositorio tiene 0 descargas y 0 likes, y la model card es minima: no hay evidencia de uso ni validacion por parte de la comunidad.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google antes de cualquier despliegue en produccion.
- No se declaran idiomas soportados ni se documenta comportamiento multilingue especifico de esta cuantizacion.
- El formato de pesos HQQ puede no ser compatible con todos los motores de inferencia, lo que limita las opciones de despliegue.
- Riesgo de alucinacion inherente al modelo base, no mitigado ni evaluado en esta version.
- No hay informacion sobre sesgos, seguridad ni filtros de contenido aplicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-HQQ-4bit
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Herramienta HQQ: https://github.com/mobiusml/hqq
- Licencia Gemma: https://ai.google.dev/gemma/terms
