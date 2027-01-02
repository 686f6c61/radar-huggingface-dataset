# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-GGUF es una version cuantizada en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un modelo multimodal de 4,66 mil millones de parametros orientado a tareas de razonamiento y comprension de imagen y texto. La cuantizacion la publica ggufvault, un proyecto comunitario especializado en conversiones GGUF usando llama.cpp, pensadas para despliegue local en Ollama, LM Studio, Jan y Open WebUI.

El modelo original parte de la linea upstream unsloth/Qwen3.5-4B y ha sido ajustado con distillation de DeepSeek y SFT, lo que sugiere capacidades de razonamiento mejoradas respecto al base Qwen3.5-4B original. Su interes radica en que permite ejecutar un modelo multimodal de tamano medio (4,3B parametros en los metadatos del Hub) en hardware de consumo gracias a las cuantizaciones Q6_K, Q5_K_M y Q4_K_M.

El repositorio incluye tres niveles de cuantizacion estaticos (K-quants) generados con llama.cpp y un archivo mmproj para la parte de vision. Se distribuye bajo licencia Apache 2.0, lo que lo hace apto para uso comercial siempre que se cumpla con las obligaciones de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 4.326.350.848 (4,33B segun metadatos Hub; 4,66B segun model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-quants); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa imagen y texto y genera texto. Incorpora un proyector visual (mmproj) que mapea las representaciones de imagen al espacio de embeddings del modelo. La model card no detalla el mecanismo exacto de procesamiento visual ni el numero de capas o dimensiones internas.

El entrenamiento upstream corresponde al ajuste publicado por Jackrong sobre unsloth/Qwen3.5-4B. segun la model card, se han aplicado tecnicas de distillation desde DeepSeek y supervisado fino (SFT), y el perfil de tags indica capacidades de razonamiento. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset. La cuantizacion se ha realizado mediante conversion estatica K-quant con llama.cpp, usando un corpus de calibracion llamado bartowski_v6 (mezcla de chat, tool calling, codigo y chain-of-thought con muestras de OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos (el tag reasoning sugiere modo de pensamiento activable via plantilla ChatML con etiquetas think).
- Comprension de imagen y texto (pipeline image-text-to-text) con archivo proyector mmproj.
- Tool calling y function calling, con plantilla chat que soporta bloques <tools> y <tool_call>.
- Conversacion multi-turno con plantilla ChatML compatible con Qwen y con flag --jinja de llama.cpp.
- Capacidades bilingues: ingles y chino.
- Compatibilidad con endpoints y APIs (tag endpoints_compatible).
- Ajustado con distillation y SFT, orientado a mejorar el razonamiento respecto al modelo base.

## Casos de uso

- Asistente local multimodal: ejecutar en un portatil con GPU de 8-12 GB para responder preguntas sobre capturas de pantalla, documentos escaneados o fotografias domésticas, aprovechando el archivo mmproj y las cuantizaciones Q4_K_M/Q5_K_M.
- Automatizacion de atencion al cliente con entrada de imagen: el modelo puede gestionar conversaciones donde el cliente adjunta una captura de error o un recibo y solicitar una explicacion en ingles o chino, gracias a la plantilla ChatML con soporte de multi-turno.
- Analisis de documentacion tecnica con imagenes: procesar diagramas de arquitectura, esquemas o tablas en documentacion y generar descripciones o resumenes, integrable en pipelines de extraccion con Ollama.
- Generacion asistida de codigo en entornos offline: el soporte de tool calling y la calibracion con python_code_instructions permiten usar el modelo como asistente de codigo en entornos sin conectividad, por ejemplo dentro de un IDE con Ollama o LM Studio.
- Razonamiento matematico paso a paso en entornos educativos: el tag reasoning y la calibracion con gsm8k sugieren buena capacidad para problemas de aritmetica de nivel escolar, util en aplicaciones de tutoring en ingles o chino.
- Prototipado de agentes multimodales: la plantilla de herramientas (<tools>, <tool_call>) permite construir agentes que alternen razonamiento de texto, vision y llamadas a funciones externas, por ejemplo para navegacion web asistida o control de aplicaciones de escritorio.
- Evaluacion de calidad de cuantizaciones: el repositorio permite comparar Q6_K, Q5_K_M y Q4_K_M en una misma tarea para elegir el nivel adecuado de perdida de precision frente a consumo de memoria en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia una imagen de resultados (qwen3.5_small_size_score.png) del modelo base unsloth/Qwen3.5-4B, pero los valores numericos concretos no aparecen en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 3,0-3,5 GB (pesos cuantizados) mas overhead de contexto y del archivo mmproj para vision.
- VRAM estimada en Q5_K_M: aproximadamente 3,5-4,0 GB.
- VRAM estimada en Q6_K: aproximadamente 4,0-4,5 GB.
- GPU consumer compatibles: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090; cabe en GPUs de 8 GB con Q4_K_M y contexto moderado.
- GPU profesionales: A100, H100 y similares no son necesarias, pero funcionan; el modelo tambien puede ejecutarse en CPU con llama.cpp, con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y via transformers con el archivo mmproj para multimodal.
- Latencia y throughput estimados: no disponible; dependen del hardware y del nivel de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF (este) | 4,33B (metadatos Hub) | no disponible | si (mmproj) | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| unsloth/Qwen3.5-4B (upstream) | ~4B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (base) | 4,66B | no disponible | si (image-text-to-text) | Apache 2.0 | Hugging Face |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF | 4,66B | no disponible | si (mmproj) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no detalla sesgos del modelo ni del ajuste.
- Riesgo de alucinacion: como cualquier modelo generativo de 4B, puede producir contenido incorrecto o inventado, especialmente en tareas de razonamiento o vision compleja.
- Limitaciones de idioma: solo ingles y chino; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige conservar el aviso de derechos de autor y la licencia; se debe verificar tambien la licencia del modelo base Jackrong y de la linea Qwen3.5.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; en tareas sensibles conviene usar Q6_K o el modelo sin cuantizar.
- La model card no detalla la longitud de contexto del modelo, por lo que no se garantiza el soporte de contextos largos en despliegue local.
- Los archivos incluyen un chat template Jinja con soporte de imagen y video; el soporte de video real dependeria del proyector mmproj incluido, no documentado en detalle.
- El peso de los archivos GGUF en el repositorio alcanza 10,4 GB en total; descargar solo la cuantizacion necesaria.

## Enlaces

- https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- https://huggingface.co/unsloth/Qwen3.5-4B
- https://github.com/ggml-org/llama.cpp
- https://huggingface.co/ggufvault
