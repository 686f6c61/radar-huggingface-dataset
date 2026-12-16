# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8

## Resumen

Qwen3.8-27B-Abliterated-MTP-INT8 es una variante cuantizada a INT8 del modelo multimodal Qwen3.8-27B de Alibaba Qwen, publicada por GCSA-AiLab. El modelo base es un transformer denso de 27.000 millones de parametros y 64 capas con comprension nativa de imagen y video, y esta variante aplica una cuantizacion INT8 (formato compressed-tensors) junto con una modificacion "abliterated" que elimina direcciones de rechazo del modelo original, orientada a reducir las negativas del modelo a peticiones que el checkpoint base rechaza.

La arquitectura combina capas Gated DeltaNet (un mecanismo de atencion lineal) con capas de atencion con compuerta, en una proporcion de tres capas DeltaNet por cada capa de atencion, e incorpora multi-token prediction (MTP) para decodificacion especulativa. La ventana de contexto nativa es de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN. La cuantizacion INT8 reduce el peso en disco a aproximadamente 29 GiB, lo que facilita el despliegue en GPU de gama alta con vLLM.

Su relevancia radica en que ofrece un modelo multimodal de 27B con contexto muy largo, decodificacion especulativa integrada y pesos INT8 listos para servidores de inferencia, bajo licencia Apache 2.0. No obstante, el checkpoint presenta riesgos importantes para produccion: es una modificacion no oficial del modelo original, con evaluaciones limitadas y un proposito de "abliteration" que puede afectar a la fiabilidad y la seguridad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas Gated DeltaNet (atencion lineal) y atencion con compuerta (3:1), 64 capas, con soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | INT8 (compressed-tensors); el shard MTP se distribuye en bf16 |
| Idiomas soportados | Multilingue (segun la model card; no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion compressed-tensors INT8; shard MTP en bf16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 64 capas que intercala tres capas Gated DeltaNet por cada capa de atencion con compuerta. Las capas DeltaNet implementan un mecanismo de atencion lineal que reduce el coste computacional en contextos largos frente a la atencion cuadratica clasica, mientras que las capas de atencion con compuerta preservan la capacidad de recuperacion precisa de informacion. El modelo incorpora multi-token prediction (MTP), una cabeza adicional que predice varios tokens futuros y se utiliza para decodificacion especulativa, acelerando la generacion sin cambiar la distribucion de salida del modelo principal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Esta variante concreta anade dos modificaciones respecto al checkpoint original: una cuantizacion INT8 mediante compressed-tensors y una "abliteration" (proceso de edicion de pesos que elimina las direcciones asociadas a rechazos). La model card no documenta el metodo exacto de abliteration ni su impacto cuantitativo sobre el comportamiento del modelo.

## Capacidades

- Generacion de texto, razonamiento y codigo, con esfuerzo de razonamiento ajustable por peticion.
- Comprension nativa de imagenes y video (entrada texto, imagen y video; salida texto, codigo o llamadas a herramientas).
- Lectura de diagramas tecnicos y documentos.
- Soporte de tool calling y function calling, con planificacion y revision de pasos basada en resultados de herramientas para tareas multi-paso.
- Capacidades multilingues (segun la model card; no se especifican los idiomas cubiertos).
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Etiquetas think para modo de razonamiento extendido, segun la documentacion del modelo base.

## Casos de uso

- Analisis de documentos tecnicos con imagenes: el modelo puede recibir diagramas, graficos o capturas de informes junto con texto y responder preguntas cruzadas (por ejemplo, comparar un grafico de lineas con un informe mensual), gracias a su pipeline image-text-to-text y su contexto de 262.144 tokens.
- Revision de video y extraccion de informacion: con entrada de video y contexto largo, puede resumir contenido audiovisual o localizar segmentos concretos en grabaciones extensas.
- Asistentes de codigo en produccion: soporta tool calling y razonamiento multi-paso, lo que permite integrarlo en pipelines de CI/CD o agentes que consultan repositorios y ejecutan herramientas.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso dentro de la ventana de contexto, con capacidad de invocar herramientas para consultar pedidos o sistemas internos.
- Agentes de automatizacion con planificacion: el modelo puede planificar y revisar sus siguientes pasos en funcion de los resultados de herramientas, adecuado para flujos de trabajo multi-paso.
- Procesamiento de documentacion empresarial a gran escala: la ventana de 1.000.000 tokens con YaRN permite analizar libros completos o conjuntos de documentos extensos en una sola pasada.
- Generacion de codigo asistida por imagenes: puede leer diagramas de arquitectura o esquemas de interfaz y generar codigo correspondiente.

## Benchmarks y rendimiento

Los datos disponibles corresponden a una version distinta del modelo: el checkpoint FP8 "Qwen3.8-27B Abliterix" servido con vLLM, no a esta variante INT8. La propia model card advierte que las variantes cuantizadas pueden diferir.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT (rechazos) | 1,5% | Primeros 150 prompts; la metrica no esta definida en la fuente, por lo que no puede interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks para esta variante INT8 concreta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 29,095 GiB en disco (31,2 GB de tamano de repo); en memoria, los pesos INT8 requieren aproximadamente 27-30 GB de VRAM, mas la cache KV, que depende de la longitud de contexto y del runtime.
- GPU recomendadas: para contexto largo y despliegue en produccion, GPU de centro de datos como A100 80 GB, H100 80 GB o L40S 48 GB. En GPU de consumo, una RTX 4090 de 24 GB no es suficiente para cargar los pesos INT8 completos; serian necesarias configuraciones multi-GPU o cuantizaciones adicionales mas agresivas no incluidas en este repositorio.
- Cabe en GPU de consumo: no con los pesos INT8 tal cual; requeriria cuantizacion adicional (por ejemplo, GGUF de 4 bits) no disponible en esta publicacion.
- Opciones de despliegue: vLLM (soporta qwen3_5 y compressed-tensors INT8, segun la model card); transformers como libreria de referencia. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda verificar las respuestas con MTP desactivado antes de comparar velocidad de generacion con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-INT8 (este) | 27B denso | 262.144 (1M con YaRN) | Texto, imagen, video | Apache 2.0 | Hugging Face, cuantizacion INT8 |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 (1M con YaRN) | Texto, imagen, video | Apache 2.0 | Hugging Face, pesos originales |
| Qwen3.8-27B-Abliterix FP8 | 27B denso | 262.144 (1M con YaRN) | Texto, imagen, video | Apache 2.0 | Checkpoint FP8 de la misma familia |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de otros desarrolladores no esta disponible en la informacion proporcionada. Frente al modelo base, esta variante se distingue por la cuantizacion INT8 y la abliteration; el rendimiento comparado entre ambos no se ha publicado para esta version.

## Limitaciones y advertencias

- La "abliteration" modifica el comportamiento de rechazo del modelo original; no hay evaluaciones publicadas de esta variante INT8 que cuantifiquen el efecto sobre la precision, la seguridad o la coherencia de las respuestas.
- Los benchmarks disponibles corresponden a un checkpoint distinto (FP8 con vLLM) y la model card advierte que las variantes cuantizadas pueden diferir.
- La metrica de rechazos del 1,5% no esta definida en la fuente y no debe interpretarse como tasa de rechazo.
- Riesgo de alucinacion propio de los modelos de lenguaje; la model card recomienda verificar respuestas con MTP desactivado antes de confiar en la salida.
- Las imagenes requieren los componentes de vision del runtime; un despliegue que no los cargue no soportara entradas visuales.
- El shard `model-mtp-bf16.safetensors` es obligatorio aunque la decodificacion especulativa este desactivada, porque el indice de pesos lo referencia.
- El contexto utilizable depende de los archivos, el runtime y la memoria disponible; la ventana de 1.000.000 tokens requiere YaRN y recursos muy superiores a la ventana nativa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es una modificacion no oficial del checkpoint de Qwen y no cuenta con el respaldo del desarrollador original.
- No hay informacion sobre sesgos conocidos ni sobre la lista concreta de idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Repositorio de archivo con tablas de evaluacion: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles de esta variante: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
