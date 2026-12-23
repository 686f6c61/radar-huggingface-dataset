# Arko007/Zenyx-Mini

## Resumen

Zenyx-Mini es un modelo de lenguaje conversacional de 151 millones de parámetros desarrollado por Arko007 y entrenado desde cero en dos GPU Tesla T4. Cubre el ciclo completo de entrenamiento: preentrenamiento sobre 48.000 millones de tokens, ajuste supervisado (SFT) y una etapa final de aprendizaje por refuerzo con Dr. GRPO. Su objetivo es demostrar que un modelo pequeño puede incorporar razonamiento explícito mediante etiquetas think, llamadas a herramientas y un formato de chat ChatML con tokens especiales reales.

Arquitectura transformer de 18 capas, ancho 768, atención con 12 cabezas de consulta y 4 de clave-valor de 64 dimensiones, SwiGLU de 2048, RoPE con theta 500.000, RMSNorm, QK-norm y embeddings atados. Usa un tokenizador BPE propio de 49.105 tokens y una ventana de contexto de 2.048 tokens. Los pesos están en safetensors con el layout estándar de `Qwen3ForCausalLM`, por lo que no requiere código personalizado.

Es relevante como caso de estudio de entrenamiento completo de bajo presupuesto y como referencia para experimentar con RL sobre modelos pequeños, pero sus resultados de evaluación son muy bajos: 47 aciertos de 900 en el benchmark propio del autor (medido en el paso 500, no en los pesos finales). No es un modelo apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (layout `Qwen3ForCausalLM`): 18 capas, ancho 768, 12 cabezas de consulta / 4 de clave-valor de 64, SwiGLU 2048, RoPE (theta 500.000), RMSNorm, QK-norm, embeddings atados |
| Parametros totales | 151.025.664 (151,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se documentan pesos fp32 con generacion en fp16) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 18 capas y 768 de ancho. Emplea atención agrupada (GQA) con 12 cabezas de consulta y 4 de clave-valor de dimensión 64, QK-norm y RMSNorm, con embeddings atados entre entrada y salida. El tokenizador es un BPE a nivel de byte propio de 49.105 tokens, con 4,56 bytes por token sobre el texto de entrenamiento. La ventana de contexto es de 2.048 tokens.

El entrenamiento se realizó en tres fases sobre dos Tesla T4 en fp16. El preentrenamiento consumió 48.000 millones de tokens (modelo Zenyx-Mini-Base). El ajuste supervisado duró 9.185 pasos (Zenyx-Mini-SFT). La fase de RL aplicó 1.600 pasos de Dr. GRPO con grupos de 8 respuestas por prompt, temperatura 0,8, hasta 2.048 tokens nuevos y una penalización KL de 0,03 frente a una copia de referencia refrescada cada 800 pasos; las recompensas se calculan con programas, no con un modelo juez. Las tareas de RL cubren matemáticas, código, corrección de errores, opción múltiple, adivinanzas, disciplina en llamadas a herramientas, prompts de sistema, entradas cortas, feedback, inglés y comandos de terminal. El optimizador fue AdamW durante los primeros 380 pasos y después Muon (Polar Express + NorMuon) sobre matrices con lr 2e-6 y AdamW sobre embeddings y normas con lr 4e-7.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML y tokens especiales reales.
- Razonamiento explícito mediante etiquetas think cuando el modelo lo considera necesario.
- Llamadas a herramientas (tool calling) con el formato `<tool_call>` y respuestas `<tool_response>`; las herramientas se pasan al template de chat en el turno de sistema.
- Capacidad declarada de seguir instrucciones breves y de mantener respuestas cortas.
- Razonamiento en varias etapas y matemáticas: capacidad nominal, pero con rendimiento medido muy bajo (ver benchmarks).
- Capacidades multilingües: solo inglés.
- No dispone de visión, audio ni modo de pensamiento ampliado más allá de las etiquetas think.

## Casos de uso

- Investigación sobre entrenamiento de modelos pequeños: sirve como referencia reproducible de un pipeline completo (preentrenamiento, SFT y Dr. GRPO) en dos T4, con checkpoints intermedios publicados (Base y SFT) y estado de entrenamiento para reanudar.
- Experimentos de RL y ajuste fino: el repositorio incluye `training_state/` con optimizador y pesos de referencia, lo que permite continuar el entrenamiento o probar nuevas funciones de recompensa sobre un modelo de 151 M.
- Pruebas de integración de tool calling: el formato `<tool_call>`/`<tool_response>` y el script `inference.py --demo-tools` permiten validar pipelines de agentes con una calculadora antes de escalar a modelos mayores.
- Evaluación de infraestructura de inferencia: al usar el layout estándar `Qwen3ForCausalLM`, puede desplegarse con transformers, TGI o endpoints compatibles para medir latencia y throughput en hardware modesto.
- Educación y demostraciones: un modelo de 151 M que cabe en cualquier GPU consumer permite ilustrar conceptos de tokenización BPE, chat templates y RL en charlas o prácticas.
- Generación de texto corto y completado en inglés: el modelo Base y el SFT pueden usarse para experimentos de completado y como punto de partida para ajustes específicos de dominio.
- No es adecuado para atención al cliente, generación de código en producción, matemáticas fiables ni tareas de conocimiento, dado su rendimiento medido.

## Benchmarks y rendimiento

Los pesos finales (paso 1.600) no han sido evaluados. La única ejecución oficial del Zenyx SLM Bench sobre el modelo de RL corresponde al paso 500, con 100 ítems por dominio:

| Dominio (100 ítems cada uno) | RL, paso 500 |
|---|---|
| Mantener una respuesta correcta bajo presión | 22 |
| Seguimiento de instrucciones (IFEval) | 7 |
| Código (HumanEval+ / MBPP+) | 8 |
| Razonamiento (BIG-Bench Hard) | 5 |
| Matemáticas (GSM8K / MATH-500) | 3 |
| Llamada a herramientas (BFCL v3) | 1 |
| Conocimiento (MMLU) | 1 |
| Adivinanzas de sentido común (RiddleSense) | 0 |
| Corrección de errores (HumanEvalFix) | 0 |
| **Total de 900** | **47** |

El modelo SFT obtuvo 48 de 900 en los mismos ítems, por lo que en el paso 500 el RL no había supuesto una mejora global. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,6 GB en fp16 para los pesos (151 M de parámetros), más la caché KV de 18 capas con 4 cabezas KV de 64 dimensiones para 2.048 tokens; en la práctica cabe holgadamente en cualquier GPU con 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) sirve; el autor entrenó en 2 x Tesla T4 en fp16.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU con cuantización.
- Opciones de despliegue: `transformers` (soporte nativo por el layout `Qwen3ForCausalLM`), text-generation-inference y endpoints compatibles según las etiquetas del Hub; llama.cpp u Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput estimados: no disponible.
- Nota de ejecución: el autor recomienda generar en GPU bajo `torch.autocast("cuda", dtype=torch.float16)` con pesos en fp32, tal como se entrenó; la configuración de generación fija temperatura 0,3, top-k 40 y sin penalización de repetición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenyx-Mini | 151 M | 2.048 | 47/900 en Zenyx SLM Bench (paso 500) | Apache-2.0 | Hugging Face |
| Qwen3 pequeños (familia referenciada por el layout) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| Alternativas de 100-200 M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la única referencia interna es el propio modelo SFT (48/900) y el Base, sin evaluación publicada.

## Limitaciones y advertencias

- Modelo de 151 M: inventa hechos y falla la mayoría de preguntas de matemáticas multi-paso, conocimiento y razonamiento.
- La corrección de errores es muy débil: a menudo devuelve el código defectuoso sin cambios.
- Solo inglés; no hay ajuste de seguridad ni evaluación de sesgos.
- Los pesos finales (paso 1.600) no están evaluados; los únicos números publicados son del paso 500 y no muestran mejora sobre el SFT.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia Apache-2.0: permite uso comercial, pero el rendimiento medido desaconseja cualquier uso en producción o para tomar decisiones.
- No usar para atención al cliente, código en producción ni tareas que requieran fiabilidad factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-Mini
- Modelo base (preentrenamiento): https://huggingface.co/Arko007/Zenyx-Mini-Base
- Modelo SFT: https://huggingface.co/Arko007/Zenyx-Mini-SFT
- Dataset de prompts de RL: https://huggingface.co/datasets/Arko007/zenyx-rl-prompts-v2
- Dataset de SFT: https://huggingface.co/datasets/Arko007/zenyx-sft-v4
- Benchmark Zenyx SLM Bench: https://huggingface.co/datasets/Arko007/zenyx-slm-bench
