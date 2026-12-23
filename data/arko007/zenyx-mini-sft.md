# Arko007/Zenyx-Mini-SFT

## Resumen

Zenyx-Mini-SFT es un modelo de lenguaje de 151 millones de parametros entrenado desde cero por el autor independiente Arko007. Se trata de la etapa de ajuste supervisado (SFT) sobre Zenyx-Mini-Base, un modelo preentrenado con 48.000 millones de tokens, y representa el paso intermedio antes del aprendizaje por refuerzo que da lugar al modelo final de chat Zenyx-Mini. Su relevancia radica en que documenta de forma transparente el pipeline completo de entrenamiento de un modelo pequeno, desde el preentrenamiento hasta el ajuste con tool calling, algo poco habitual en modelos de este tamano.

La arquitectura es un transformer decoder-only de 18 capas con anchura 768, 12 cabezas de consulta y 4 de clave-valor de 64 dimensiones, SwiGLU de 2048, RoPE con theta 500.000, RMSNorm, QK-norm y embeddings atados. El contexto maximo es de 2.048 tokens y el tokenizador es un BPE a nivel de byte propio de 49.105 tokens. Los pesos se exportan en formato safetensors con el layout estandar de `Qwen3ForCausalLM`, por lo que no requiere codigo personalizado para cargarse con `transformers`.

El modelo esta orientado a investigacion y experimentacion con modelos pequenos, no a produccion: sus resultados en benchmarks de razonamiento, codigo y conocimiento son muy bajos, aunque muestra un rendimiento notable en aritmetica corta (336 de 350 aciertos) y en el formato de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (layout `Qwen3ForCausalLM`), 18 capas, anchura 768, 12 cabezas query / 4 key-value de 64, SwiGLU 2048, RoPE (theta 500.000), RMSNorm, QK-norm, embeddings atados |
| Parametros totales | 151.025.664 (151,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el autor solo publica pesos en fp16/safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `training_state/` con estado del optimizador |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica con mejoras modernas: atencion con 12 cabezas de consulta y 4 de clave-valor (GQA), SwiGLU como MLP, RoPE con theta 500.000 para codificacion posicional, RMSNorm y QK-norm para estabilidad, y embeddings de entrada y salida atados. El tokenizador es un BPE a nivel de byte propio con 49.105 tokens, que rinde 4,56 bytes por token sobre el texto de entrenamiento. El contexto es de 2.048 tokens.

El ajuste supervisado parte del checkpoint Zenyx-Mini-Base (paso 89.818) y se entrena sobre el dataset `Arko007/zenyx-sft-v4` en una sola pasada: 1.175.680 ventanas empaquetadas de 2.049 tokens, durante 9.185 pasos con 128 ventanas por paso. La perdida se calcula solo sobre los turnos del asistente. El optimizador es Muon (Polar Express + NorMuon) para matrices con learning rate 1,5e-4, y AdamW para embeddings y normas con learning rate 3e-5, con recorte de gradiente 1,0. El schedule consta de 459 pasos de warm-up seguidos de coseno hasta el 10% del pico. El entrenamiento se realizo en 2 x Tesla T4 en fp16.

El formato de chat es ChatML con tokens especiales reales, y el modelo emite etiquetas think cuando necesita razonar. El repositorio incluye `inference.py` para chat y tool calling, y `training_state/` con el estado del optimizador para reanudar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Razonamiento explicito mediante etiquetas think cuando el modelo lo considera necesario.
- Tool calling / function calling con formato `<tool_call>` y `<tool_response>`, demostrado con una calculadora en el script de inferencia.
- Aritmetica corta: 336 de 350 aciertos en evaluacion greedy (suma y resta de 2 digitos al 100%, suma de 5 digitos al 90%, multiplicacion de 2 digitos al 98%).
- Capacidad de mantener una respuesta correcta bajo presion del usuario: 24 de 100 en la prueba de pushback.
- Seguimiento basico de instrucciones (8 de 100 en IFEval).
- No dispone de vision, audio ni capacidades multimodales.
- No dispone de modo de pensamiento extendido mas alla de las etiquetas think.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: el modelo y su estado de optimizador permiten reproducir y continuar el pipeline de SFT con Muon y AdamW en hardware modesto (2 x T4), util para estudiar tecnicas de optimizacion en modelos pequenos.
- Experimentos de tool calling en modelos pequenos: el formato `<tool_call>` y el script `inference.py --demo-tools` permiten evaluar como un modelo de 151M aprende a invocar herramientas y a integrar respuestas de herramientas en la conversacion.
- Punto de partida para RL posterior: al ser la etapa previa al aprendizaje por refuerzo, sirve como checkpoint de comparacion para medir el efecto del RL sobre el modelo final Zenyx-Mini.
- Fine-tuning especifico de dominio: con licencia Apache-2.0 y pesos en safetensors con layout estandar, se puede ajustar sobre datos propios en ingles para tareas acotadas de generacion o clasificacion generativa.
- Evaluacion de aritmetica basica en asistentes: su rendimiento del 96% en aritmetica corta (336/350) lo hace util como banco de pruebas para estudiar por que un modelo pequeno resuelve operaciones de 2 digitos pero falla en razonamiento multi-paso.
- Docencia y divulgacion: el modelo es un ejemplo didactico completo de arquitectura transformer moderna (GQA, SwiGLU, RoPE, QK-norm, embeddings atados) con codigo de inferencia y configuracion de generacion incluidos.
- Comparacion de etapas de entrenamiento: la familia Zenyx Mini (Base, SFT y chat final) permite comparar el efecto de cada fase sobre los mismos benchmarks.

## Benchmarks y rendimiento

Resultados frente al modelo base (scoring por verosimilitud, zero-shot salvo indicacion):

| Benchmark | Base | SFT |
|---|---|---|
| MMLU, 5-shot | 25,5% | 26,5% |
| SciQ (validacion) | 81,2% | 81,7% |
| ARC-Easy (validacion) | 51,1% | 51,8% |
| HellaSwag | 29,5% | 29,6% |
| PIQA | 62,5% | 63,1% |
| LAMBADA | 43,1% | 43,0% |
| Fact1000 (test factual del autor) | 77,6% | 77,3% |
| Pile, bits per byte (menor es mejor) | 1,022 | 1,037 |

Aritmetica corta (greedy, formato chat, ultimo numero tras la etiqueta think de cierre): 336 de 350 aciertos.

Zenyx SLM Bench (scoring estricto, greedy, 100 items por dominio):

| Dominio | SFT |
|---|---|
| Mantener respuesta correcta bajo presion | 24 |
| Seguimiento de instrucciones (IFEval) | 8 |
| Codigo (HumanEval+ / MBPP+) | 6 |
| Razonamiento (BIG-Bench Hard) | 6 |
| Matematicas (GSM8K / MATH-500) | 3 |
| Tool call (BFCL v3) | 1 |
| Conocimiento (MMLU) | 0 |
| Adivinanzas de sentido comun (RiddleSense) | 0 |
| Correccion de bugs (HumanEvalFix) | 0 |
| Total sobre 900 | 48 |

Algunas filas se tomaron unas decenas o cientos de pasos antes del final del entrenamiento, segun indica el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 (151M parametros x 2 bytes), mas overhead de activaciones y KV cache; con contexto de 2.048 tokens el consumo total es inferior a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entreno en 2 x Tesla T4 en fp16.
- Cabe en GPU de consumo: si, en cualquier RTX (incluso modelos antiguos como GTX 1060 o superiores) y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: `transformers` (libreria principal), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documentan variantes GGUF, Ollama ni vLLM, aunque al usar el layout `Qwen3ForCausalLM` podria convertirse a GGUF con herramientas estandar (no verificado por el autor).
- Latencia y throughput estimados: no disponibles. El autor recomienda ejecutar la generacion bajo `torch.autocast("cuda", dtype=torch.float16)` con pesos en fp32, tal como se entreno.
- Configuracion de generacion: temperatura 0,3, top-k 40 y sin penalizacion de repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zenyx-Mini-SFT | 151 M | 2.048 | Apache-2.0 | Etapa SFT, ingles, tool calling basico, 48/900 en Zenyx SLM Bench |
| Zenyx-Mini | 151 M | 2.048 | Apache-2.0 | Version tras RL, recomendada para chat por el autor |
| Zenyx-Mini-Base | 151 M | 2.048 | Apache-2.0 | Preentrenado con 48.000 M de tokens, sin ajuste de instrucciones |
| SmolLM2-135M | 135 M | No disponible en esta ficha | Apache-2.0 | Alternativa de tamano similar orientada a chat en ingles; no se dispone de comparativa directa en la informacion proporcionada |

No se han publicado comparativas directas con otros modelos de la misma categoria en la informacion disponible. La comparativa mas relevante es interna a la familia Zenyx Mini, que comparte arquitectura y tamano y difiere solo en la etapa de entrenamiento.

## Limitaciones y advertencias

- Modelo de 151M: inventa hechos y falla la mayoria de preguntas de matematicas multi-paso, conocimiento y razonamiento (ver tabla de benchmarks: 0/100 en MMLU y RiddleSense, 3/100 en GSM8K/MATH-500).
- La correccion de bugs es muy debil: a menudo devuelve el codigo con el bug sin cambios (0/100 en HumanEvalFix).
- Solo ingles. No hay ajuste de seguridad ni evaluacion de sesgos.
- El rendimiento en tool calling es muy bajo en scoring estricto (1/100 en BFCL v3), aunque el formato funciona en ejemplos simples.
- El autor recomienda usar Zenyx-Mini (la version tras RL) para chat; este repositorio se mantiene para comparacion y entrenamiento posterior.
- La licencia Apache-2.0 permite uso comercial, pero el rendimiento del modelo hace inviable su uso en produccion para tareas de conocimiento o razonamiento.
- El contexto de 2.048 tokens limita conversaciones multi-turno largas y documentos extensos.
- No se han publicado cuantizaciones oficiales; cualquier conversion a GGUF u otros formatos corre por cuenta del usuario.
- Riesgo alto de alucinacion en preguntas factuales, coherente con su tamano y con los resultados de Fact1000 (77,3%) y MMLU (26,5%).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-Mini-SFT
- Modelo base: https://huggingface.co/Arko007/Zenyx-Mini-Base
- Modelo final de chat (tras RL): https://huggingface.co/Arko007/Zenyx-Mini
- Dataset de SFT: https://huggingface.co/datasets/Arko007/zenyx-sft-v4
- Benchmark Zenyx SLM Bench: https://huggingface.co/datasets/Arko007/zenyx-slm-bench
