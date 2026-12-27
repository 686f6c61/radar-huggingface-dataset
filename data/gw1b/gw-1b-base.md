# GW1B/GW-1B-Base

## Resumen

GW-1B-Base es un modelo de lenguaje de 1.151 millones de parametros entrenado desde inicializacion aleatoria por los estudiantes de posgrado de la asignatura de Machine Learning del otono de 2026 en la Universidad George Washington (GWU), sobre el cluster Pegasus de la universidad. Se trata de un modelo base: su unica tarea es continuar texto, y no ha recibido ajuste por instrucciones ni por conversacion.

Arquitectonicamente es un transformer decoder-only al estilo Llama, con RMSNorm, embeddings posicionales rotatorios (RoPE), MLP SwiGLU, atencion con query grouping (GQA) y embeddings de entrada y salida compartidos. Cuenta con 32 bloques, anchura de 1.792, 28 cabezas de atencion que comparten 7 cabezas clave/valor, tamano de cabeza 64 y anchura de MLP de 4.864. Su ventana de contexto es de 2.048 tokens.

Es relevante por su caracter didactico y reproducible: todo el codigo de entrenamiento (JAX/Flax) y un visualizador 3D de pesos por checkpoint estan publicados, lo que permite inspeccionar la dinamica de entrenamiento de un modelo de ~1.000 millones de parametros entrenado con 9.999 millones de tokens de FineWeb-Edu. El modelo se publica bajo licencia Apache 2.0 y esta pensado para investigacion y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 1.151.125.248 (1.151,1 M) |
| Parametros activos | No es MoE; no disponible (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, bfloat16 (clase `LlamaForCausalLM`), tamano del repo 2,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama: 32 bloques, anchura 1.792, 28 cabezas de atencion con 7 cabezas clave/valor compartidas (GQA), tamano de cabeza 64, MLP de anchura 4.864 con activacion SwiGLU, RMSNorm antes de cada subcapa, embeddings posicionales rotatorios y embeddings de entrada y salida atados. El tokenizador es un SentencePiece BPE de 32.000 piezas entrenado por la clase; `tokenizer.model` es el modelo original y `tokenizer.json` su conversion, y el tokenizador no anade token de inicio de texto.

El entrenamiento se realizo sobre texto educativo en ingles procedente de HF `FineWeb-Edu` (ODC-By), aunque la model card deja sin concretar que parte del dataset, los criterios de seleccion y filtrado, y el numero de documentos. Se procesaron 9.999.220.736 tokens en 9.536 pasos de 1.048.576 tokens (512 secuencias de 2.048 tokens cada uno). El calculo fue en bfloat16 con pesos en float32 durante el entrenamiento. El hardware indicado es 8 GPU NVIDIA A100 de 80 GB en el cluster Pegasus, aunque el numero de GPU-horas queda sin rellenar en la model card. No hubo RLHF, DPO ni ajuste de instrucciones: es un modelo estrictamente base.

## Capacidades

- Continuacion de texto en ingles: genera texto coherente condicionado a un prefijo.
- Evaluacion en formato cloze (puntuacion de continuaciones, elegido como opcion multiple), con resultados publicados en ARC-Easy, ARC-Challenge, PIQA, SciQ, WinoGrande y LAMBADA.
- Sin soporte de tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso documentado.
- Multilingue: no; solo ingles.
- Capacidades especiales: no dispone de modo de razonamiento, vision, audio ni etiquetas think. En IFEval, con decodificacion greedy, cumplio todas las instrucciones en el 18,7 % de 541 prompts (strict accuracy).

## Casos de uso

- Investigacion en escalado: ajustar leyes de escala y validar las predicciones (una ley ajustada con runs proxy de 50 a 350 millones de parametros predice este modelo con 1,07 % de error respecto a la perdida medida).
- Docencia en arquitecturas transformer: el modelo, el codigo JAX/Flax y el visualizador 3D de pesos permiten estudiar la evolucion de los parametros por checkpoint.
- Generacion de texto de dominio educativo en ingles como baseline de comparacion frente a modelos ajustados por instrucciones.
- Tareas de puntuacion de continuaciones (cloze) para comparar variantes de prompt y de tokenizacion.
- Prototipos de I+D para pruebas de perdida y perplexity sobre corpus en dominio educativo (perplexity de 10,80 en el split de validacion de la run).
- Base para experimentos de fine-tuning controlados (el equipo reporta una prueba de ajuste con 10.156 ejemplos de instrucciones, aunque el resultado queda truncado en la informacion disponible).

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, formato cloze, contexto de 2.048 tokens y pesos en float32, sobre el split completo de cada benchmark. Las puntuaciones corresponden al checkpoint del paso 5.500 de 9.536 (5,77 mil millones de 10,0 mil millones de tokens de entrenamiento), el ultimo evaluado por el equipo.

| Benchmark | Metrica | Preguntas | Puntuacion en paso 5.500 (%) |
|---|---|---|---|
| ARC-Easy | accuracy | 2.376 | 61,5 |
| ARC-Challenge | accuracy normalizada por longitud | 1.172 | 29,4 |
| PIQA | accuracy | 1.838 | 67,6 |
| SciQ | accuracy | 1.000 | 81,9 |
| WinoGrande | accuracy | 1.267 | 53,8 |
| LAMBADA | accuracy | 5.153 | 36,8 |
| IFEval | strict accuracy (greedy) | 541 | 18,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 2,3 GB; en float32, unos 4,6 GB. Con 2.048 tokens de contexto, el cache KV es pequeno, por lo que una GPU consumer de gama media-alta (16 GB o superior) es suficiente para bfloat16.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (Ampere o posterior). El entrenamiento se realizo en 8 x NVIDIA A100 80 GB; para inferencia no se requieren A100/H100.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060 12 GB, RTX 4070, RTX 4090 (con margen amplio en bfloat16).
- Opciones de despliegue: `transformers` (incluido Text Generation Inference, dado el tag `text-generation-inference` y `endpoints_compatible`); no se documentan formatos GGUF ni integracion con llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GW-1B-Base | 1.151,1 M | 2.048 | LAMBADA 36,8; ARC-Challenge 29,4; SciQ 81,9 (cloze, paso 5.500) | Apache 2.0 | Hugging Face (`GW1B/GW-1B-Base`) |
| Otros modelos ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables para completar la tabla con valores verificados.

## Limitaciones y advertencias

- Sesgos y alucinacion: entrenado solo con texto web educativo en ingles; puede escribir texto fluido que sea falso, desactualizado o sesgado.
- Sin ajuste por instrucciones ni tuning de seguridad: no es adecuado como asistente conversacional; su uso previsto es investigacion y docencia.
- Multiple choice con letras: no funciona; el modelo responde "C" en el 86 % de las preguntas de MMLU, por lo que esas puntuaciones no informan del conocimiento del modelo.
- Contaminacion de datos: el 24,7 % de las preguntas de SciQ comparten secuencias de 13 tokens con el corpus de entrenamiento (2,0 % en MMLU, menos del 1 % en el resto), por lo que la puntuacion de SciQ puede estar inflada.
- Contexto limitado a 2.048 tokens y tokenizador sin token de inicio de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion orientada a usuarios finales sin ajuste previo.
- Modelo con pocas descargas (79) y una "me gusta" en el Hub; comunidad de soporte practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/GW1B/GW-1B-Base
- Visualizador 3D: https://huggingface.co/spaces/GW1B/GW-1B-visualizer
- Codigo de entrenamiento (JAX/Flax): https://github.com/vorhersager/gw1b-f2026
- Adaptador de lm-evaluation-harness: https://github.com/vorhersager/gw1b-f2026/blob/main/gw1b/lm_eval_adapter.py
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
