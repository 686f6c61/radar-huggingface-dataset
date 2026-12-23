# Hooshaai/llava-qwen-0.5b-sink-attention-scienceqa

## Resumen

llava-qwen-0.5b-sink-attention-scienceqa es un checkpoint experimental de tipo "attention surgery" publicado por Hooshaai (con codigo asociado en el repositorio NeuralOps de tahamajs) sobre el modelo base llava-hf/llava-interleave-qwen-0.5b-hf. El modelo conserva la torre de vision SigLIP congelada, el proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), pero sustituye el mecanismo de atencion en 18 de las 24 capas por una variante SinkAttention de familia adaptativa, inspirada en StreamingLLM: atencion con tokens sumidero (sink tokens) y cache KV rodante que conserva las primeras posiciones mas una ventana reciente, manteniendo las posiciones absolutas para el enmascaramiento causal.

El objetivo del experimento es reducir el coste de atencion cuadratica en un VLM pequeno mediante poda selectiva de la cache KV y destilacion de conocimiento desde el modelo profesor, sin reentrenar la torre de vision ni los MLP. El artefacto serializado ocupa 370,62 MB (frente a 1,66 GB del base en FP16, un 78,2 % menos) y se distribuye bajo licencia MIT.

Es relevante ahora porque ejemplifica una linea de trabajo practica para desplegar VLMs de menos de 1.000 millones de parametros en GPUs de consumo, aunque sus resultados en ScienceQA (28,12 % de accuracy) estan muy por debajo del profesor (63,75 %) y lo sitúan como una prueba de concepto mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con SinkAttention en 18/24 capas |
| Parametros totales | no disponible (modelo base de 0,5 B; el artefacto guardado contiene 714 tensores de atencion y layernorms) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la ventana efectiva de atencion se define por window_size y num_sink_tokens, valores no publicados) |
| Tipos de cuantizacion | no disponible (pesos en FP16; no se documentan variantes GGUF, AWQ, GPTQ ni INT8) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, 370,62 MB) + surgical_manifest.json (schema neuralops.surgery/v2) |

## Arquitectura y entrenamiento

La arquitectura parte de llava-interleave-qwen-0.5b-hf: un codificador visual SigLIP congelado, un proyector multi_modal_projector de dos capas MLP y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y head_dim 64. La intervencion quirurgica ("attention surgery") sustituye el modulo self_attn en 18 de las 24 capas del decodificador, siguiendo un patron hybrid_3_1 que deja seis capas ancla cuadraticas en los indices [3, 7, 11, 15, 19, 23]. Las capas modificadas usan SinkAttention: Q se calcula sobre la secuencia completa de hidden_states, mientras que K y V se acumulan en cache y se podan a [primeros num_sink_tokens] concatenados con [ultimos window_size - num_sink_tokens], preservando las posiciones absolutas para el enmascaramiento causal. El mecanismo funciona tanto en modo bidireccional como causal.

El entrenamiento consistio en destilacion de conocimiento en dos etapas (Stage 1: 179 pasos; Stage 2: 197 pasos; total 376 pasos) sobre el dataset derek-thomas/ScienceQA, con el modelo base actuando como profesor. Se congelaron la torre de vision, el proyector, los MLP del decodificador, los embeddings y las seis capas ancla; solo se entrenaron las atenciones modificadas y los layernorms del decodificador. La ejecucion se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de VRAM de 11.903 MB y una duracion total de 120,1 segundos (timestamp 2026-11-11T10:00:20Z). No se documenta el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de ScienceQA.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text) en formato conversacional.
- Razonamiento visual sobre preguntas de tipo STEM, orientado al subconjunto de ScienceQA con imagenes.
- Soporte de chat multi-turno mediante chat_template.json incluido en el repositorio.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de audio o video.
- La atencion con sink tokens y cache KV rodante esta pensada para contextos largos y streaming, aunque no se publican valores concretos de ventana.

## Casos de uso

- Investigacion sobre eficiencia de atencion en VLMs: el checkpoint sirve como banco de pruebas reproducible para medir el impacto de SinkAttention en 18/24 capas frente a atencion cuadratica completa, usando ScienceQA como referencia.
- Experimentos de destilacion de conocimiento: el par profesor (llava-interleave-qwen-0.5b-hf) y estudiante (este checkpoint) permite estudiar curvas de destilacion con solo 376 pasos y 120 segundos de entrenamiento en una RTX 3090.
- Prototipado de asistentes visuales educativos en ingles: para preguntas de ciencias con imagen en entornos de bajo presupuesto de VRAM, aceptando la precision reducida (28,12 %) como limitacion conocida.
- Evaluacion de tecnicas de compresion de artefactos: el modelo reduce el peso en disco de 1,66 GB a 370,62 MB (-78,2 %), util para estudiar el compromiso entre tamano y precision en pipelines de despliegue.
- Streaming de inferencia con cache KV acotada: la poda a sink tokens mas ventana reciente permite mantener memoria de atencion constante en sesiones largas, escenario relevante para demos interactivas en GPUs de consumo.
- Base para ablaciones de patron hybrid_3_1: al conservar seis capas ancla cuadraticas, se puede comparar el efecto de distintas configuraciones de ventana y numero de sinks sin reentrenar la torre de vision.
- Integracion en pipelines de investigacion con NeuralOps: la API load_surgeried_model permite cargar el checkpoint quirurgico directamente desde el hub de NeuralOps para reproducir los resultados publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, verified: false):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validation) | 63,75 | 30,00 | 28,12 | -1,88 |
| Perplexity en ScienceQA (subconjunto STEM con imagen, validation) | 2,45 | 4,57 | 1,21 | -3,36 |

La accuracy final (28,12 %) es inferior tanto al profesor como al estado pre-destilacion, mientras que la perplexity mejora de forma marcada (de 4,57 a 1,21). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto de pesos ocupa 370,62 MB en FP16, por lo que la huella en GPU sera de aproximadamente 0,4-1 GB segun overhead de activaciones y cache KV (estimacion orientativa, no publicada).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 11.903 MB; para inferencia basta una GPU consumer de gama media con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores; no se publican requisitos minimos oficiales.
- Opciones de despliegue: la model card documenta carga mediante la API publica de NeuralOps (load_surgeried_model). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un checkpoint parcial (solo atenciones y layernorms en safetensors) no es cargable directamente con transformers sin aplicar el manifiesto quirurgico sobre el modelo base.
- Latencia y throughput estimados: no disponibles. El unico dato de rendimiento es el tiempo de entrenamiento (120,1 s para 376 pasos en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, STEM con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-sink-attention-scienceqa | 0,5 B (base) | no disponible | 28,12 % accuracy; PPL 1,21 | MIT | Hugging Face (Hooshaai) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5 B | no disponible | 63,75 % accuracy; PPL 2,45 | no disponible en la informacion | Hugging Face (llava-hf) |
| Otros VLMs de ~0,5 B (p. ej. variantes LLaVA-Qwen 0.5B) | ~0,5 B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos de la misma categoria. El checkpoint quirurgico es 4,59 veces mas pequeno en disco que el base (370,62 MB frente a 1,66 GB) a costa de una caida de 35,63 puntos porcentuales en accuracy.

## Limitaciones y advertencias

- Precision muy baja: 28,12 % de accuracy en ScienceQA frente al 63,75 % del profesor; el modelo no es apto para uso en produccion sin un reentrenamiento o ajuste adicional.
- El resultado post-KD es peor que el pre-KD en accuracy (-1,88 puntos), lo que sugiere que la destilacion optimizo la perplexity a costa de la exactitud en la tarea.
- Entrenamiento muy corto (376 pasos, 120,1 s) y sobre un unico dataset (ScienceQA), con riesgo alto de sobreajuste y de baja generalizacion fuera del dominio STEM con imagenes.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documentan sesgos conocidos, pero al derivar de Qwen2 y SigLIP hereda los sesgos de ambos modelos base.
- Riesgo de alucinacion elevado dado el bajo rendimiento medido y la ausencia de evaluaciones de fidelidad.
- El checkpoint es parcial (714 tensores de atencion y layernorms en attention_weights.safetensors); requiere el modelo base y el manifiesto surgical_manifest.json para reconstruirse, y no es compatible con herramientas estandar como llama.cpp u Ollama.
- Licencia MIT, lo que permite uso comercial, pero el modelo base llava-interleave-qwen-0.5b-hf tiene su propia licencia no detallada en la informacion disponible; conviene verificarla antes de un uso comercial.
- No se publican valores de window_size ni num_sink_tokens, por lo que el comportamiento real en contextos largos no es verificable.
- Los resultados de benchmarks estan marcados como no verificados (verified: false) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-sink-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de SinkAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/sink_attention.py
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
