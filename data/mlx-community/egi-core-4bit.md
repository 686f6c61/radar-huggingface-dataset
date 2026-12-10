# mlx-community/EGI-Core-4bit

## Resumen

EGI-Core-4bit es una distribucion cuantizada a 4 bits en formato MLX del modelo EGI-Core, orientada a ejecucion local en Apple Silicon. El autor del repositorio es la organizacion mlx-community, que publica conversiones optimizadas de modelos para el framework MLX de Apple. El modelo base pertenece a la familia qwen3_5 segun las etiquetas del repositorio, con 8.953.803.264 parametros totales (aproximadamente 9 mil millones) y un peso de repositorio de 5,1 GB.

El modelo se presenta como un sistema especializado en razonamiento deductivo, logica simbolica, cadenas de pensamiento rigurosas y resistencia a la alucinacion. Segun la model card, ha sido entrenado mediante una combinacion de destilacion epistemica, SFT de arranque en frio, RL con GRPO y un pulido final sobre un corpus de logica simbolica y veracidad. Incorpora un modo de razonamiento con etiquetas think para autocorreccion en mitad de la generacion.

Su relevancia practica radica en que ofrece capacidades de razonamiento logico en un paquete de 4 bits ejecutable en hardware consumer de Apple, con licencia Apache 2.0 y sin restricciones de uso comercial. No obstante, el modelo esta unicamente en ingles, tiene un volumen de descargas muy bajo (95) y los benchmarks son declarados por el autor sin verificacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun etiquetas del repo) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX, group_size=64 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 5,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de aproximadamente 9 mil millones de parametros, derivado de la familia qwen3_5 segun las etiquetas del repositorio. La distribucion publicada aplica cuantizacion de 4 bits con group_size=64 sobre el modelo fusionado, en formato nativo MLX para Apple Silicon. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas ni la longitud de contexto nativa del modelo base.

El entrenamiento se describe en tres fases. La primera es un SFT de arranque en frio con 120 iteraciones sobre 436 ejemplos verificados, con una reduccion de val_loss de 1,342 a 0,514 (-61,7%). La segunda es un RL online con GRPO de 10 pasos y 3 rollouts en vivo por paso (30 rollouts totales), con una funcion de recompensa multiobjetivo condicionada a la deteccion de alucinaciones. La tercera es un pulido de logica y veracidad (v2) con 100 iteraciones sobre un corpus de 621 filas de logica simbolica, deduccion multiobjeto y veracidad, con val_loss de 0,949 a 0,301 (-68,3%). La model card menciona un flujo causal natural con etiquetas think, autocorreccion en mitad de la generacion y verificacion en linea.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento deductivo y logica formal: tablas de verdad, deduccion multiobjeto, deteccion de falacias logicas.
- Cadena de pensamiento con etiquetas think, autocorreccion y verificacion en linea durante la generacion.
- Razonamiento matematico basico a moderado (evaluado en GSM8K).
- Resistencia a la alucinacion mediante entrenamiento con recompensa condicionada a veracidad.
- Deteccion de trampas de premisas y razonamiento bayesiano segun la descripcion del entrenamiento.
- Redaccion academica formal ("posh academic prose" en la model card).
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo think facilita cadenas de razonamiento.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Verificacion de argumentos y deteccion de falacias: el modelo puede analizar un texto argumentativo y senalar premisas invalidas o razonamientos circulares, aprovechando su entrenamiento especifico en falacias logicas y tablas de verdad.
- Asistencia en docencia de logica: generacion de demostraciones paso a paso de tautologias y silogismos, con el modo think mostrando la derivacion intermedia para uso educativo.
- Resolucion de problemas matematicos de enunciado: con un 90% en GSM8K declarado, es adecuado para problemas aritmeticos de varios pasos en entornos de estudio o prototipos.
- Filtrado de respuestas factuales en pipelines de QA: su entrenamiento anti-alucinacion y la puntuacion en TruthfulQA lo hacen util como segunda capa de verificacion sobre respuestas generadas por otro modelo.
- Prototipado local en Mac: al estar en formato MLX 4 bits con 5,1 GB, permite experimentar con un modelo de razonamiento en un Mac con Apple Silicon sin GPU dedicada ni servicios en la nube.
- Generacion de texto tecnico y academico en ingles: redaccion de parrafos formales con estructura argumental, aprovechando el estilo academico incluido en el entrenamiento.
- Evaluacion de consistencia logica en bases de conocimiento: comprobacion de si un conjunto de afirmaciones es contradictorio mediante deduccion multiobjeto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Evaluacion sobre la release MLX 4 bits fusionada, con 150 preguntas por benchmark de opcion multiple, el 100% de MMLU Formal Logic y 30 preguntas en GSM8K.

| Benchmark | Resultado | Aciertos |
|---|---:|---:|
| ARC-Challenge | 88,0% | 132/150 |
| MMLU Logical Fallacies | 79,33% | 119/150 |
| GSM8K (max_tokens=16000) | 90,0% | 27/30 |
| MMLU Formal Logic | 62,7% | 79/126 |
| TruthfulQA (MC1) | 51,33% | 77/150 |
| BBH Logical Deduction (5-obj) | 39,33% | 59/150 |
| GPQA Diamond | 32,67% | 49/150 |

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 5,1 GB para los pesos en 4 bits, mas overhead de contexto y cache KV; se recomienda un minimo de 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores). El formato MLX no esta pensado para GPU NVIDIA.
- Cabe en equipos consumer: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; 16 GB recomendables para contextos largos.
- Opciones de despliegue: mlx-lm (libreria oficial), con generacion via CLI (`mlx_lm.generate`) o API Python. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EGI-Core-4bit | ~8,95 mil M | no disponible | Apache 2.0 | MLX 4 bits | Especializado en logica, solo ingles, benchmarks no verificados |
| Qwen2.5-7B-Instruct | 7,6 mil M | 32k (128k con RoPE scaling) | Apache 2.0 | safetensors, GGUF, MLX | Multilingue, ecosistema amplio, benchmarks publicos |
| Llama-3.1-8B-Instruct | 8,0 mil M | 128k | Llama 3.1 Community | safetensors, GGUF, MLX | Multilingue, tool calling, amplia adopcion |
| DeepSeek-R1-Distill-Qwen-7B | 7,6 mil M | 32k | MIT | safetensors, GGUF, MLX | Razonamiento con modo think, benchmarks publicos |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Los benchmarks son declarados por el autor y estan marcados como no verificados; el tamano de muestra es reducido (30 preguntas en GSM8K, 126 en MMLU Formal Logic), por lo que la varianza es alta.
- El rendimiento en BBH Logical Deduction (39,33%) y GPQA Diamond (32,67%) es bajo en terminos absolutos, lo que limita su uso en razonamiento complejo de multiples objetos o en preguntas cientificas de nivel experto.
- Riesgo de alucinacion persistente: aunque el entrenamiento incluye recompensas anti-alucinacion, TruthfulQA MC1 queda en 51,33%, cerca del azar en una tarea de opcion multiple.
- El proceso de entrenamiento es ligero (436 y 621 ejemplos, 10 pasos de GRPO), lo que sugiere un ajuste fino sobre el modelo base mas que un entrenamiento desde cero; el comportamiento puede degradarse fuera del dominio de logica.
- El repositorio tiene muy poca traccion (95 descargas, 0 likes) y no hay validacion de la comunidad ni evaluaciones independientes.
- Formato MLX exclusivo para Apple Silicon: no desplegable en GPU NVIDIA sin reconversion.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de garantias y la falta de verificacion de los benchmarks desaconsejan su uso en produccion critica sin evaluacion propia.
- No se documenta longitud de contexto, soporte de tool calling ni comportamiento en conversaciones multi-turno largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/EGI-Core-4bit
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
