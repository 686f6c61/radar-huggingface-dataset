# GrillingWithJorge/Qwen2.5-Coder-1.5B-Instruct-oQ8e-fp16

## Resumen

Qwen2.5-Coder-1.5B-Instruct-oQ8e-fp16 es una version cuantizada del modelo Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario GrillingWithJorge. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original de Alibaba Cloud (familia Qwen2.5-Coder) a formato MLX con cuantizacion mixta de 8 bits mediante la herramienta oQ (oMLX v0.7.0). El modelo base esta especializado en generacion y comprension de codigo, con 1.543.714.304 parametros reales segun los safetensors.

La relevancia de esta ficha radica en que permite ejecutar un modelo de codigo de 1.5B parametros en hardware Apple Silicon mediante el framework MLX, con un peso total de repositorio de 1,6 GB. La cuantizacion mixta de 8 bits con group size 64 busca conservar la calidad del checkpoint fp16 original reduciendo el coste de memoria, algo critico en equipos con memoria unificada limitada.

Conviene subrayar que la model card es extremadamente escueta: solo documenta el proceso de cuantizacion (tipo qwen2, 8 bits, group size 64, formato MLX safetensors) y no aporta informacion sobre licencia, idiomas, benchmarks ni detalles de entrenamiento del modelo base. Esta ficha reconstruye lo posible a partir de los metadatos del repositorio y de las caracteristicas conocidas de la familia Qwen2.5-Coder, marcando explicitamente como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, tipo qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder soporta 32.768 tokens, dato no confirmado en este repo) |
| Tipos de cuantizacion | 8 bits mixta (oQ / oMLX v0.7.0), group size 64 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | no disponible en la informacion proporcionada |
| Formato de pesos | MLX safetensors (cuantizado) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint Qwen2.5-Coder-1.5B-Instruct, que pertenece a la familia Qwen2 de Alibaba Cloud: un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos. El repositorio no documenta la arquitectura interna mas alla del campo "Model type: qwen2", por lo que no se dispone de detalles sobre numero de capas, dimensiones ocultas, cabezas de atencion ni uso de atencion con ventana deslizante.

En cuanto al entrenamiento, este repositorio no aporta informacion: no se indica numero de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO. Lo unico documentado es el post-procesado: cuantizacion mixta de 8 bits con group size 64 realizada con oQ (oMLX v0.7.0), una herramienta de cuantizacion de precision mixta para MLX. La innovacion tecnica destacable, por tanto, es el propio esquema de cuantizacion mixta, que asigna precision de forma selectiva por capas o tensores para preservar la calidad del modelo original con menor huella de memoria que una cuantizacion uniforme de 8 bits.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Comprension y explicacion de codigo, incluyendo resumen, refactorizacion y deteccion de errores.
- Generacion de texto tecnico y documentacion asociada al codigo.
- Razonamiento basico y respuesta a instrucciones en formato chat (el checkpoint base es "Instruct").
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para este repositorio.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no confirmado en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo base es solo texto y codigo.

## Casos de uso

- Autocompletado de codigo en el editor: el modelo puede integrarse en extensiones de VS Code o similares mediante MLX en un Mac con Apple Silicon, ofreciendo sugerencias en tiempo real con una huella de memoria de aproximadamente 1,6 GB.
- Asistente de refactorizacion local: dado su tamano reducido, es viable ejecutarlo en un portatil para tareas de reescritura de funciones, renombrado coherente y simplificacion de bloques de codigo sin enviar el codigo a la nube.
- Generacion de tests unitarios: el modelo puede producir casos de prueba a partir de firmas de funciones y docstrings, util en pipelines de desarrollo que requieran privacidad del codigo.
- Documentacion automatica de APIs: generar docstrings y comentarios a partir de codigo fuente, aprovechando su especializacion en codigo y su formato Instruct.
- Prototipado rapido en entornos Apple: al estar en formato MLX, encaja en flujos de experimentacion con `mlx-lm` en macOS, permitiendo iterar sobre prompts y temperaturas sin infraestructura GPU dedicada.
- Educacion y aprendizaje de programacion: explicar fragmentos de codigo o traducir entre lenguajes en un entorno local, con coste cero de API y sin dependencia de conectividad.
- Traduccion de codigo entre lenguajes: convertir funciones pequenas de Python a JavaScript o similar, tarea para la que los modelos Coder de Qwen estan entrenados, aunque conviene validar la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con el checkpoint original. Tampoco se documenta la degradacion de calidad introducida por la cuantizacion de 8 bits respecto a fp16.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 1,6 GB, por lo que la inferencia en MLX requiere del orden de 2 GB de memoria unificada, mas el overhead del runtime y del contexto.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato es MLX safetensors y la libreria declarada es `mlx`.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; no es compatible de forma nativa con GPUs NVIDIA o AMD sin conversion previa.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX para LLMs); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no leen pesos MLX de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct-oQ8e-fp16 (este) | 1,54B | no disponible | MLX safetensors 8-bit | no disponible | Cuantizacion mixta oQ, solo Apple Silicon |
| Qwen2.5-Coder-1.5B-Instruct (original) | 1,54B | 32.768 (segun modelo base) | safetensors fp16/bf16 | Apache 2.0 (segun modelo base) | Checkpoint de referencia de Alibaba |
| Qwen2.5-Coder-7B-Instruct | ~7,6B | 32.768 (segun modelo base) | safetensors | Apache 2.0 (segun modelo base) | Mayor calidad, requiere mas memoria |
| DeepSeek-Coder-1.3B-Instruct | ~1,3B | 16.384 (segun modelo base) | safetensors | licencia propia DeepSeek | Alternativa de tamano similar |

Los datos de contexto y licencia de los modelos comparados corresponden a sus fichas publicas habituales y no se han verificado en la informacion proporcionada para este repositorio; se ofrecen como referencia orientativa.

## Limitaciones y advertencias

- La model card no declara licencia. Aunque el modelo base Qwen2.5-Coder suele publicarse bajo Apache 2.0, la ausencia de licencia explicita en este repositorio impide confirmar las condiciones de uso comercial; conviene verificar el repositorio original antes de usarlo en produccion.
- La cuantizacion de 8 bits puede introducir degradacion en tareas de codigo de alta precision (generacion de codigo complejo, matematicas), no cuantificada en la informacion disponible.
- El modelo es exclusivamente para Apple Silicon via MLX; no es portable directamente a CUDA, ROCm ni CPU sin conversion.
- No se documentan idiomas soportados; el modelo base esta orientado principalmente a ingles y chino, con soporte limitado de otros idiomas.
- Riesgo de alucinacion inherente a modelos de 1,5B parametros: puede generar APIs inexistentes, imports erroneos o logica sutilmente incorrecta; se recomienda validacion con tests.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del dataset de entrenamiento del modelo base.
- Al ser un modelo pequeno, su capacidad de razonamiento multi-paso y de manejo de contextos largos es limitada en comparacion con modelos de 7B o superiores.
- El repositorio tiene muy poca traccion (22 descargas, 0 likes), por lo que no hay validacion comunitaria de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen2.5-Coder-1.5B-Instruct-oQ8e-fp16
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base (referencia): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio oficial de Qwen2.5-Coder (referencia): https://github.com/QwenLM/Qwen2.5-Coder
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
