# baa-ai/MiniMax-M2.7-RAM-100GB-MLX

## Resumen

MiniMax-M2.7-RAM-100GB-MLX es una compilación cuantizada en precisión mixta del modelo MiniMaxAI/MiniMax-M2.7, preparada por baa.ai (Black Sheep AI) para su ejecución sobre Apple Silicon mediante el framework MLX. El modelo original es un transformer de tipo mezcla de expertos (MoE) desarrollado por MiniMax, con 228.689.748.992 parámetros totales según los pesos en safetensors, y esta variante lo comprime hasta ocupar 100,1 GB en disco repartidos en 20 shards, manteniendo el modo de razonamiento del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala frontera en hardware de consumo profesional (Mac con memoria unificada), algo que con los pesos originales en bf16 resultaría inviable. La cuantización mixta con group size 64 preserva las capas sensibles a mayor precisión mientras reduce el grueso de los pesos, y el autor publica una familia de variantes (91, 100, 111, 116 y 120 GB) para ajustarse a distintos presupuestos de memoria.

Es importante subrayar que no se trata de un modelo nuevo entrenado por baa.ai, sino de una distribución cuantizada del MiniMax-M2.7 original. Por tanto, las capacidades, sesgos y limitaciones heredan del modelo base, mientras que las decisiones de ingeniería propias de esta build se centran en el formato, el tamaño y la integración con mlx_lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), tag minimax_m2, custom_code |
| Parametros totales | 228.689.748.992 (~228,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixta (mixed-precision), group size 64 |
| Idiomas soportados | en (ingles) |
| Licencia | minimax-m2-license (other); uso no comercial permitido, comercial con autorizacion escrita de MiniMax |
| Formato de pesos | safetensors (MLX), 20 shards, 100,1 GB en disco |

## Arquitectura y entrenamiento

El modelo base MiniMax-M2.7 es un transformer con arquitectura de mezcla de expertos (MoE), según indican los tags del repositorio (moe, minimax_m2). Esta variante no reentrena el modelo: aplica cuantizacion mixta de 4 bits con group size 64 sobre los pesos originales, de modo que distintas capas o tensores reciben precisiones diferentes según su sensibilidad. El resultado se empaqueta en safetensors compatibles con MLX y se acompaña de código personalizado (custom_code) para la definición del modelo.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se detalla la innovacion tecnica del entrenamiento original. La contribucion tecnica de esta build es exclusivamente la compresion: el autor reporta que el tamaño final es de 100,1 GB en 20 shards, frente a los pesos completos del modelo base, y ofrece cinco variantes con distintos presupuestos de memoria (91, 100, 111, 116 y 120 GB). El modelo utiliza un bloque de razonamiento delimitado por etiquetas think, que la plantilla de chat inyecta al final del prompt, por lo que la salida comienza dentro del bloque de razonamiento sin etiqueta de apertura.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento explicito en modo thinking: el modelo emite un bloque de razonamiento delimitado por etiquetas think antes de la respuesta final, con presupuesto recomendado de al menos 4096 tokens y 8192 para problemas dificiles.
- Generacion de codigo: el autor reporta un 87,2% de pass@1 en HumanEval en single-shot y un 94,5% en best-of-2.
- Razonamiento matemático y resolución de problemas de varios pasos (inferido del modo thinking y del uso de HumanEval; no hay benchmarks de matemáticas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo thinking facilita cadenas de razonamiento, pero no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: limitadas al ingles segun el campo language del repositorio.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo puede generar funciones y resolver tareas de codigo (HumanEval 87,2% pass@1) ejecutandose integramente en un Mac con memoria unificada, sin enviar codigo a servicios externos. Adecuado para equipos con requisitos de confidencialidad.
- Prototipado de razonamiento complejo en estaciones de trabajo Apple: con 8192 tokens de presupuesto de generacion y modo thinking, sirve para depurar prompts de razonamiento y evaluar cadenas de pensamiento antes de desplegar en infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: al existir cinco variantes (91 a 120 GB) del mismo modelo, permite medir el impacto de la precision en la calidad de salida y el throughput para elegir el punto de equilibrio.
- Desarrollo offline en entornos air-gapped: baa.ai comercializa despliegues en instalaciones aisladas; esta build MLX permite llevar un modelo de escala frontera a un Mac Studio sin conexion.
- Generacion de codigo en pipelines de desarrollo internos: integrable via mlx_lm en scripts de generacion, revision o autocompletado de codigo en un flujo local.
- Investigacion sobre cuantizacion mixta: el repositorio documenta group size, tamano y rendimiento, lo que lo convierte en un caso de estudio para reproducir y analizar tecnicas de compresion en MLX.
- Chatbot tecnico en ingles para uso interno: con la plantilla de chat y el filtrado del bloque think, puede desplegarse como asistente conversacional en ingles dentro de una organizacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval pass@1 (single-shot) | 87,2% (143/164) | 164/164 completados, 0 omitidos |
| HumanEval pass@1 (best-of-2) | 94,5% (155/164) | El reintento de los 21 fallos recupero 12 |
| Throughput de decodificacion (Apple Silicon) | 36,4 tok/s (wall-gen) / 36,8 tok/s (media por tarea) | 296.683 tokens generados en 136,1 min |

No se han publicado otros resultados de benchmarks (MMLU, GSM8K, etc.) en la informacion disponible. Los datos de HumanEval y throughput corresponden al autor de la build y se obtuvieron con los ajustes de inferencia recomendados (temperature 1.0, top_p 0.95, top_k 40, repetition_penalty 1.1, max_tokens 8192).

## Requisitos de hardware

- Memoria unificada recomendada: ~112 GB en un Mac con Apple Silicon para una inferencia comoda.
- Puede ejecutarse con menos memoria recurriendo a swap, con una caida sustancial del throughput.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato MLX esta disenado para Apple Silicon y no se documenta soporte en CUDA.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere un Mac con memoria unificada de gama alta (Mac Studio o MacBook Pro con 128 GB, por ejemplo).
- Opciones de despliegue: mlx_lm (load, generate, make_sampler, make_logits_processors). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta build.
- Throughput medido: 36,4 tok/s de media en generacion sobre Apple Silicon.
- Variantes de memoria: 91 GB (96,4 GB en disco), 100 GB (100,1 GB), 111 GB (110,9 GB), 116 GB (116,0 GB) y 120 GB (120,1 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M2.7-RAM-100GB-MLX (esta build) | ~228,7 B (MoE) | no disponible | MLX, Apple Silicon, 100,1 GB | minimax-m2-license (no comercial sin autorizacion) | Hugging Face, 78 descargas |
| MiniMaxAI/MiniMax-M2.7 (modelo base) | ~228,7 B (MoE) | no disponible | safetensors originales, requiere hardware de datacenter | minimax-m2-license | Hugging Face |
| baa-ai/MiniMax-M2.7-RAM-91GB-MLX (variante) | ~228,7 B (MoE) | no disponible | MLX, Apple Silicon, 96,4 GB | minimax-m2-license | Hugging Face |
| baa-ai/MiniMax-M2.7-RAM-120GB-MLX (variante) | ~228,7 B (MoE) | no disponible | MLX, Apple Silicon, 120,1 GB | minimax-m2-license | Hugging Face |

No se dispone de datos de benchmarks de modelos de la competencia en la informacion proporcionada para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia minimax-m2-license permite uso no comercial; el uso comercial requiere autorizacion escrita de MiniMax. Verificar antes de cualquier despliegue en produccion.
- Solo ingles: el campo language del repositorio indica exclusivamente en; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no se especifica la ventana de contexto en la informacion disponible, lo que impide planificar tareas de contexto largo con garantias.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de factualidad en esta build.
- Sesgos: no se documentan analisis de sesgo del modelo base ni de la cuantizacion.
- Dependencia de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU convencional; limita el despliegue a hardware Apple.
- Perdida de calidad por cuantizacion: la compresion a 4 bits mixta puede degradar capacidades respecto al modelo base; el autor solo reporta HumanEval, sin comparacion directa con el original.
- Requisito de memoria elevado: ~112 GB de memoria unificada para un rendimiento comodo; por debajo se recurre a swap con caida de throughput.
- Gestion del bloque de razonamiento: la plantilla inyecta la etiqueta de apertura del bloque think, por lo que es necesario filtrar la salida hasta el primer cierre para obtener la respuesta final; un presupuesto de tokens insuficiente puede truncar el razonamiento.
- Repositorio de nicho: 78 descargas y 4 likes en el momento de la consulta, con soporte comunitario limitado.
- Parametros activos desconocidos: al ser MoE, el coste real de inferencia depende de los expertos activados, dato no publicado.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/baa-ai/MiniMax-M2.7-RAM-100GB-MLX
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M2.7
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M2.7/blob/main/LICENSE
- Variante 91 GB: https://huggingface.co/baa-ai/MiniMax-M2.7-RAM-91GB-MLX
- Variante 111 GB: https://huggingface.co/baa-ai/MiniMax-M2.7-RAM-111GB-MLX
- Variante 116 GB: https://huggingface.co/baa-ai/MiniMax-M2.7-RAM-116GB-MLX
- Variante 120 GB: https://huggingface.co/baa-ai/MiniMax-M2.7-RAM-120GB-MLX
- Sitio del autor: https://baa.ai
- Capa de razonamiento (Ram): https://baa.ai/compression.html
- Capa de conocimiento (Paddock): https://baa.ai/paddock.html
- Capa de gobernanza (Watchman): https://baa.ai/watchman.html
- Despliegue (Shepherd): https://baa.ai/shepherd.html
