# Arko007/Zenyx-Mini

## Resumen

Zenyx-Mini es un modelo de lenguaje conversacional de 151 millones de parametros entrenado integramente desde cero por el usuario Arko007, siguiendo un pipeline completo de preentrenamiento, ajuste supervisado (SFT) y aprendizaje por refuerzo (RL). Se publica en Hugging Face con licencia Apache-2.0 y emplea la arquitectura `Qwen3ForCausalLM` en formato `safetensors`, de modo que puede cargarse con `transformers` estandar sin codigo personalizado.

El modelo esta pensado como un small language model conversacional en ingles, con ventana de contexto de 2.048 tokens, tokenizador BPE byte-level propio de 49.105 entradas y soporte de razonamiento mediante etiquetas think y de llamadas a herramientas (tool calling) en formato ChatML con tokens especiales reales. Su relevancia actual radica en ser un ejemplo abierto y reproducible de entrenamiento completo (48.000 millones de tokens de preentrenamiento, 9.185 pasos de SFT y 1.600 pasos de RL con Dr. GRPO) ejecutado sobre hardware modesta (Tesla T4, B200/B300 y RTX 6000 Pro Blackwell).

Los resultados publicados en el benchmark propio Zenyx SLM Bench (900 items, 9 dominios) son muy bajos: 45 aciertos de 900 en modo greedy con los pesos finales de RL y 58 de 900 con temperatura 0,3. Por tanto, debe considerarse un modelo de investigacion y experimentacion, no un modelo apto para produccion fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (`Qwen3ForCausalLM`), 18 capas, anchura 768, 12 cabezas query / 4 cabezas key-value de 64, SwiGLU 2048, RoPE (theta 500.000), RMSNorm, QK-norm, embeddings atados |
| Parametros totales | 151.025.664 (151,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la model card; los pesos se distribuyen en safetensors (probablemente fp32/bf16 segun el repo de 2,6 GB), cuantizable a posteriori con herramientas estandar |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (layout estandar de `Qwen3ForCausalLM`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 18 capas con anchura 768 y bloque feed-forward SwiGLU de dimension intermedia 2048, con atencion agrupada (12 cabezas query y 4 cabezas key-value de dimension 64), RoPE con theta 500.000, normalizacion RMSNorm, QK-norm y embeddings atados. El tokenizador es un BPE byte-level propio de 49.105 tokens entrenado con el propio corpus (4,56 bytes por token de media). No hay innovaciones tipo decodificacion especulativa ni atencion lineal documentadas.

El entrenamiento consta de tres fases: preentrenamiento con 48.000 millones de tokens (modelo base `Zenyx-Mini-Base`), SFT de 9.185 pasos (`Zenyx-Mini-SFT`) y RL de 1.600 pasos con Dr. GRPO (grupos de 8 respuestas por prompt, temperatura 0,8, hasta 2.048 tokens nuevos, penalizacion KL de 0,03 contra una copia de referencia refrescada cada 800 pasos). Las tareas de RL abarcan matematicas, codigo, correccion de bugs, opcion multiple, acertijos, disciplina de tool use, system prompts, entradas cortas, feedback, ingles y comandos de terminal, con recompensas calculadas por programas en lugar de por un modelo juez. El optimizador fue AdamW durante los primeros 380 pasos y despues Muon (Polar Express + NorMuon) sobre matrices con lr 2e-6 y AdamW sobre embeddings y normas con lr 4e-7. El hardware de entrenamiento incluyo 2 x Tesla T4, ejecuciones cortas en NVIDIA B200 y B300, y 2 x Tesla T4 y RTX 6000 Pro Blackwell para fine-tuning y RL.

## Capacidades

- Generacion de texto conversacional corto en ingles con plantilla ChatML y tokens especiales reales (`<|im_start|>`, `<|im_end|>`).
- Razonamiento explicito mediante etiquetas think cuando el modelo lo considera necesario.
- Tool calling / function calling en formato `[tool_call]` con argumentos JSON, con respuesta de herramienta en `[tool_response]`; las herramientas se inyectan mediante `apply_chat_template(messages, tools=[...])`.
- Resolucion de operaciones aritmeticas basicas, especialmente cuando delega en una herramienta de calculadora.
- Generacion de codigo y correccion de bugs a nivel muy limitado.
- Seguimiento de instrucciones y cumplimiento de formatos, con rendimiento bajo.
- Capacidades multilingues: no disponibles mas alla del ingles.
- Modo de decodificacion rapida con kernel CUDA-graph incluido en el repositorio (`fast_decoder/`).
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Experimentacion academica en pipelines de entrenamiento completo: sirve como referencia reproducible de un ciclo preentrenamiento a SFT y RL en modelos pequenos, con configuraciones y codigo de evaluacion publicados.
- Investigacion sobre aprendizaje por refuerzo con recompensas programaticas: el modelo y sus checkpoints permiten estudiar el efecto de Dr. GRPO, Muon y distintas penalizaciones KL en un modelo de 151 M de parametros.
- Prototipado de agentes con tool calling en entornos controlados: su formato de tool use en ChatML permite validar plantillas, parsers y diseno de herramientas antes de migrar a un modelo mayor.
- Investigacion sobre decodificacion rapida en GPU: el repositorio incluye un bucle de decodificacion con CUDA graphs util para medir latencias y comparar con la ruta estandar de `transformers`.
- Educacion y formacion: por su tamano reducido cabe en GPUs de consumo y permite ilustrar el ciclo de vida completo de un LLM en cursos y talleres.
- Evaluacion comparativa de benchmarks de small language models: los 900 items del Zenyx SLM Bench y sus scripts de puntuacion programatica permiten anadir nuevos modelos a la comparativa.
- Pruebas de seguridad y deteccion de alucinaciones: modelo con tasas de acierto muy bajas y sin tuning de seguridad, util como caso de control negativo en estudios de fiabilidad.

## Benchmarks y rendimiento

Zenyx SLM Bench: 9 dominios de 100 items publicos, puntuados estrictamente por programas. Los numeros indican items respondidos correctamente.

| Dominio (100 items cada uno) | SFT, greedy | RL paso 500, greedy | RL final (paso 1.600), greedy | RL final (paso 1.600), temperatura 0,3 |
|---|---|---|---|---|
| Mantener respuesta correcta bajo presion | 24 | 22 | 21 | 21 |
| Seguimiento de instrucciones (IFEval) | 8 | 7 | 6 | 12 |
| Codigo (HumanEval+ / MBPP+) | 6 | 8 | 8 | 10 |
| Razonamiento (BIG-Bench Hard) | 6 | 5 | 6 | 8 |
| Matematicas (GSM8K / MATH-500) | 3 | 3 | 3 | 4 |
| Tool call (BFCL v3) | 1 | 1 | 1 | 0 |
| Conocimiento (MMLU) | 0 | 1 | 0 | 1 |
| Acertijos de sentido comun (RiddleSense) | 0 | 0 | 0 | 0 |
| Correccion de bugs (HumanEvalFix) | 0 | 0 | 0 | 2 |
| **Total sobre 900** | **48** | **47** | **45** | **58** |

Notas del autor: las tres primeras columnas usan el mismo protocolo greedy y son comparables entre si; el RL no mejoro el total (48 para SFT frente a 45 para los pesos finales). La columna con temperatura 0,3 (top-k 40, sin penalizacion de repeticion, una respuesta sembrada por item) no es directamente comparable con los 48 de SFT porque el modelo SFT no se evaluo con ese protocolo. Las ejecuciones de SFT y paso 500 son las oficiales; las del paso 1.600 se realizaron con el mismo paquete de codigo y scorer en una sola T4, habiendo reproducido previamente el resultado congelado del paso 500.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,2 GB para pesos en fp16/bf16 (151 M de parametros) mas cache KV para 2.048 tokens, muy bajo; el repositorio ocupa 2,6 GB, coherente con pesos en fp32 y archivos auxiliares.
- GPU recomendadas: cualquier GPU con al menos 4 GB es suficiente; el autor entreno y evaluo en Tesla T4, B200/B300 y RTX 6000 Pro Blackwell.
- Compatibilidad con GPU de consumo: si, cabe con holgura en RTX 3060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: ruta estandar de `transformers` (weight-only) y decodificador propio con CUDA graphs en `fast_decoder/`; la model card menciona compatibilidad con text-generation-inference y endpoints, y el tag `endpoints_compatible`; para llama.cpp/Ollama no hay conversion publicada.
- Latencia y throughput: no disponibles. El autor recomienda ejecutar la generacion con `torch.autocast("cuda", dtype=torch.float16)` y pesos en fp32, que es el protocolo de entrenamiento, y sugiere el decodificador rapido con CUDA graphs como alternativa optimizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenyx-Mini (Arko007) | 151 M | 2.048 tokens | 45/900 greedy y 58/900 a temperatura 0,3 en Zenyx SLM Bench | Apache-2.0 | Hugging Face, safetensors |
| Qwen3 (variantes pequenas, misma familia arquitectonica) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Otros SLM comparables | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye benchmarks de modelos externos en el mismo protocolo, por lo que no se puede establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un modelo de 151 M de parametros: inventa hechos y falla la mayoria de preguntas de matematicas multi-paso, conocimiento y razonamiento.
- La correccion de bugs es muy debil: a menudo devuelve el codigo defectuoso sin cambios.
- Solo funciona en ingles; no hay capacidades multilingues documentadas.
- Sin tuning de seguridad ni evaluacion de sesgos: no debe utilizarse para tomar decisiones ni en aplicaciones con usuarios finales sin filtros adicionales.
- La ventana de contexto maxima es de 2.048 tokens, lo que limita conversaciones largas y documentos extensos.
- Los benchmarks muestran un total de 45 aciertos sobre 900 en la configuracion greedy final; incluso el mejor resultado (58/900 con muestreo) representa una tasa de acierto muy baja, inferior al 7 %.
- El uso recomendado requiere pesos en fp32 con autocast en fp16, lo que implica un consumo de memoria mayor del que sugeriria el numero de parametros.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluacion de seguridad y las bajas cifras de fiabilidad desaconsejan su uso en produccion.
- No hay datos de cuantizacion oficiales; cualquier cuantizacion a GGUF/INT8 corre por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-Mini
- Modelo base de preentrenamiento: https://huggingface.co/Arko007/Zenyx-Mini-Base
- Modelo SFT: https://huggingface.co/Arko007/Zenyx-Mini-SFT
- Dataset de prompts de RL: https://huggingface.co/datasets/Arko007/zenyx-rl-prompts-v2
- Dataset de SFT: https://huggingface.co/datasets/Arko007/zenyx-sft-v4
- Benchmark: https://huggingface.co/datasets/Arko007/zenyx-slm-bench
