# elrashid/gemma-2-2b-it-HQQ-3bit

## Resumen

Gemma 2 2B IT cuantizado con HQQ (Half-Quadratic Quantization) a 3 bits, publicado por el usuario elrashid. Se trata de una version comprimida del modelo instructivo google/gemma-2-2b-it, pensada para reducir el espacio en disco y la memoria necesaria para inferencia manteniendo el comportamiento del modelo original. El repositorio ocupa 2,2 GB y conserva la licencia Gemma del modelo fuente.

La cuantizacion se realizo con la herramienta hqq 0.2.8.post1, con un tamano de grupo de 64 y aritmetica en bfloat16, usando torch 2.13.0 y transformers 5.20.2. El autor indica que el metodo cuantiza el modelo fuente en memoria en cada carga y que los ficheros publicados son una copia guardada de los pesos cuantizados, reproducible con las mismas herramientas y ajustes.

Es relevante porque permite ejecutar un modelo Gemma 2 de 2 mil millones de parametros en entornos con recursos muy limitados, a costa de la perdida de precision inherente a una cuantizacion de 3 bits. No incluye informacion adicional sobre rendimiento, idiomas ni casos de uso especificos mas alla de lo heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 2) |
| Parametros totales | aproximadamente 2 mil millones (modelo base google/gemma-2-2b-it) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | HQQ a 3 bits, group size 64, aritmetica bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | pesos cuantizados HQQ guardados (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del modelo base google/gemma-2-2b-it, un transformer decoder-only de aproximadamente 2 mil millones de parametros. La unica transformacion aplicada es la cuantizacion post-entrenamiento con HQQ, que aproxima los pesos originales mediante una optimizacion cuadratica por grupos de 64 elementos. No se ha realizado ningun reentrenamiento ni ajuste fino adicional sobre los pesos cuantizados.

Segun la model card, la cuantizacion se ejecuta en memoria en cada carga del modelo fuente y los ficheros publicados son una instantanea de los pesos resultantes. Las herramientas empleadas son hqq 0.2.8.post1, torch 2.13.0 y transformers 5.20.2, con aritmetica en bfloat16. No se detallan los datos de entrenamiento del modelo original ni si hubo RLHF o DPO, ya que esa informacion corresponde al modelo base y no se reproduce en esta ficha.

## Capacidades

- Generacion de texto e instrucciones conversacionales, heredadas del modelo instructivo Gemma 2 2B.
- Razonamiento basico y respuesta a preguntas, condicionado por la perdida de precision de la cuantizacion a 3 bits.
- Generacion de codigo y tareas de matematicas simples, con calidad potencialmente degradada respecto al modelo original.
- Soporte multilingue segun el modelo base (no se detalla en la informacion disponible).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.
- No se documenta un modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Despliegue en equipos con poca memoria: el modelo cuantizado a 3 bits reduce el espacio en disco a 2,2 GB, lo que permite ejecutarlo en portatiles o mini-PC con GPU integrada o VRAM limitada.
- Prototipado rapido de asistentes conversacionales: sirve para validar flujos de chat multi-turno antes de migrar a un modelo de mayor tamano o sin cuantizar.
- Pruebas de pipelines de inferencia: util para verificar integraciones con transformers y librerias de cuantizacion HQQ en entornos de desarrollo.
- Generacion de texto offline: adecuado para aplicaciones de escritorio o embebidas donde no hay conexion a servicios en la nube.
- Educacion y experimentacion: permite estudiar el impacto de la cuantizacion a 3 bits comparando salidas con el modelo base.
- Filtrado y clasificacion de texto ligera: tareas de etiquetado o resumen corto donde la latencia y el consumo de memoria son prioritarios sobre la precision maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB con la cuantizacion a 3 bits, dependiendo del backend y de la longitud de contexto.
- GPU recomendadas: tarjetas consumer con al menos 4 GB de VRAM, como GTX 1650, RTX 3050 o superiores; tambien cabe en GPU integradas con memoria compartida suficiente.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con la libreria hqq; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-2b-it-HQQ-3bit | aproximadamente 2B | no disponible | HQQ 3 bits | gemma | Hugging Face |
| google/gemma-2-2b-it | aproximadamente 2B | no disponible | sin cuantizar (bfloat16) | gemma | Hugging Face |
| Gemma 2 2B en otras cuantizaciones (por ejemplo GGUF) | aproximadamente 2B | no disponible | variable | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits puede degradar la calidad de las respuestas respecto al modelo original, especialmente en tareas de razonamiento y matematicas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, potencialmente amplificado por la perdida de precision.
- No se documentan sesgos especificos; se heredan los del modelo base google/gemma-2-2b-it.
- La licencia Gemma impone condiciones de uso, incluida la aceptacion de sus terminos para uso comercial; es necesario revisar la licencia del modelo fuente.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria de su calidad o fidelidad.
- No se especifica el formato exacto de los pesos ni la compatibilidad con backends distintos de transformers y hqq.
- La fecha de creacion indicada (2026) resulta anomala y conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-HQQ-3bit
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Libreria HQQ: no disponible en la informacion proporcionada
- Paper o blog del metodo HQQ: no disponible en la informacion proporcionada
