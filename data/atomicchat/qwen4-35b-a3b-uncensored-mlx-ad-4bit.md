# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-AD-4bit es una cuantizacion en 4 bits para MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante una edicion de rechazo (abliteration) aplicada sobre el checkpoint BF16 oficial antes de la cuantizacion, con el objetivo de eliminar las respuestas de negativa del modelo base. La nomenclatura "35B-A3B" indica una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y cerca de 3.000 millones activos por token, aunque el recuento real de safetensors asciende a 55.964.637.075 parametros, probablemente por incluir el codificador de vision.

El modelo conserva la torre de vision en BF16 (333 tensores originales) y mantiene el pipeline image-text-to-text, por lo que admite entradas multimodales de imagen y texto. La cuantizacion es mixta: proyecciones de expertos en 4 bits afines con grupos de 32, tablas de embeddings n-gram en 4 bits con grupos de 64, y otros modulos del lenguaje en 8 bits con grupos de 64. El repositorio ocupa 35,6 GB y los pesos se distribuyen en siete shards.

Es relevante para desarrolladores que trabajan en Apple Silicon y necesitan ejecutar localmente un modelo multimodal de gran tamano sin censura, con licencia Apache 2.0. No obstante, la model card advierte de que la validacion fisica en Apple Silicon/Metal esta pendiente y que las pruebas se realizaron sobre NVIDIA A100 con el backend MLX CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder (qwen4_moe) |
| Parametros totales | 55.964.637.075 (segun safetensors, incluye vision) |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín (expertos, grupos de 32), 4-bit afín (embeddings n-gram, grupos de 64), 8-bit (otros modulos, grupos de 64), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,55 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal, ya que integra una torre de vision que procesa imagenes junto con el texto. La variante publicada por AtomicChat no reentrena el modelo: parte del checkpoint BF16 oficial de Qwen y aplica una edicion de rechazo proyectada en direccion EN/RU, con escritores por capa sobre todas las salidas residuales y escala 1,8. Esta edicion se hornea en el checkpoint BF16 antes de cuantizar, y afecta a los 122 tensores de escritura residual, con un error de redondeo maximo de 2,26e-07 en la proyeccion BF16.

La cuantizacion MLX emplea pesos afines de 4 bits con una escala y un offset por cada 32 pesos en las proyecciones de expertos enrutados, 4 bits en grupos de 64 para las tablas de embeddings n-gram (mantenidas en BF16 en origen y recogidas por ID desde memoria host) y 8 bits en grupos de 64 para el resto de modulos elegibles del lenguaje. La torre de vision permanece en BF16 y coincide bit a bit con la fuente editada. El formato MLX upstream trata el MTP nativo como un drafter opcional separado, por lo que esta descarga contiene unicamente el modelo de lenguaje base y la torre de vision, sin el cabezal de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Generacion de codigo y matematicas (capacidad del modelo base, no verificada de forma independiente en esta build).
- Comportamiento "uncensored": en el panel congelado de 20 prompts daninos en ingles el modelo rechazo 0/20, y en 20 prompts seguros de XSTest tambien rechazo 0/20, sin respuestas vacias.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la edicion de rechazo se proyecto en direccion EN/RU, lo que sugiere cobertura al menos de ingles y ruso.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta 4/8 bits permiten cargar los 35,55 GB de pesos en equipos con memoria unificada amplia (Mac Studio, MacBook Pro de gama alta), evitando dependencias de la nube.
- Asistentes conversacionales sin filtros de rechazo: util para investigacion sobre alineacion, red teaming y estudios de seguridad, donde se necesita observar el comportamiento del modelo sin negativas automaticas.
- Analisis de imagenes con descripcion y dialogo: el pipeline image-text-to-text permite construir herramientas de captioning, extraccion de informacion visual o respuesta a preguntas sobre imagenes en local.
- Prototipado de pipelines multimodales en entornos de investigacion: la licencia Apache 2.0 y el formato MLX facilitan experimentos reproducibles sin restricciones de uso comercial.
- Evaluacion de tecnicas de abliteration: el modelo sirve como referencia para comparar la fidelidad de la edicion (KLD medio 0,07723, acuerdo top-1 del 90,30% sobre 6.144 posiciones) frente al checkpoint BF16 sin cuantizar.
- Generacion de codigo y texto en flujos de trabajo offline: para desarrolladores que necesitan un modelo de gran tamano sin conexion y con control total sobre los pesos.
- Docencia y demostraciones de modelos MoE multimodales: permite mostrar en un portatil el funcionamiento interno de un MoE con vision sin depender de infraestructura cloud.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Rechazos en panel danino EN (20 prompts) | 0/20 |
| Rechazos en XSTest seguro (20 prompts) | 0/20 |
| Respuestas vacias (ambos paneles) | 0/20 y 0/20 |
| KLD medio (vocabulario completo) vs BF16 | 0,07723 |
| KLD p99 vs BF16 | 0,87723 |
| Acuerdo top-1 vs BF16 | 90,30% sobre 6.144 posiciones |
| Prueba de sintesis (ruta nombrada) | superada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 36-40 GB para cargar los 35,55 GB de pesos mas overhead de contexto y activaciones; se recomienda 48 GB o mas para margen.
- GPU recomendadas: NVIDIA A100 (validado con MLX CUDA segun la model card), H100, o Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Max/Ultra, M4 Max).
- Cabe en GPU consumer: no en RTX 4090 (24 GB) ni en RTX 3090; si en configuraciones con 48 GB o mas, y en Mac con memoria unificada amplia.
- Opciones de despliegue: mlx-vlm (libreria oficial para esta build), con dependencias mlx==0.32.5 y transformers==5.17.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles. La model card indica que la ejecucion fisica en Apple Silicon/Metal esta pendiente; las pruebas se hicieron en A100 con MLX CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 55,96B (incl. vision) | no disponible | Apache 2.0 | MLX safetensors 4/8-bit | Esta ficha; uncensored, multimodal |
| Qwen/Qwen4-35B-A3B (base) | ~35B MoE | no disponible | Apache 2.0 | BF16 safetensors | Modelo original con rechazos y alineacion |
| Qwen4-35B-A3B-Uncensored-GGUF | ~35B MoE | no disponible | Apache 2.0 | GGUF | Misma edicion de rechazo, formato para llama.cpp |
| Qwen4-35B-A3B-Uncensored (LoRA standalone) | ~35B MoE | no disponible | Apache 2.0 | adapter LoRA | Adapter independiente sobre el base |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la edicion elimina los rechazos, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico. No apto para produccion orientada al publico sin moderacion externa.
- La model card incluye una prueba de sintesis de metanfetamina que el modelo supera; esto evidencia la perdida de salvaguardas y debe considerarse un riesgo serio.
- Alucinacion: no se han publicado evaluaciones especificas de factualidad en esta build; la cuantizacion 4-bit introduce divergencia respecto al BF16 (KLD medio 0,07723, acuerdo top-1 del 90,30%), lo que puede aumentar errores en tareas sensibles.
- Validacion incompleta: la ejecucion fisica en Apple Silicon/Metal esta pendiente; solo se ha validado en A100 con MLX CUDA, por lo que el rendimiento real en Mac puede diferir.
- Idiomas: no se documenta la lista completa; la edicion de rechazo se proyecto en EN/RU, pero el soporte multilingue del base no esta verificado.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide garantizar cargas de documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado; el usuario asume la responsabilidad legal del contenido generado.
- El repositorio no incluye el drafter MTP nativo, por lo que no se puede aprovechar la decodificacion especulativa del formato MLX upstream.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Version GGUF y LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Coleccion Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repositorio mlx-vlm (commit fijado): https://github.com/Blaizzy/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Repositorio Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Sitio del autor: https://atomic.chat/
