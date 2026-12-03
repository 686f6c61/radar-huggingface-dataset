# christykl/sparsespec-grpo-baseline

## Resumen

`christykl/sparsespec-grpo-baseline` es un conjunto de checkpoints de investigación derivados de Qwen3-1.7B, publicados por el usuario christykl como parte de un estudio sobre decodificación especulativa aplicada a rollouts de GRPO (Group Relative Policy Optimization). No se trata de un modelo nuevo entrenado desde cero, sino de un fine-tuning con refuerzo sobre la base Qwen3-1.7B orientado a razonamiento matemático, con cinco revisiones que corresponden a los pasos 0, 25, 50, 75 y 100 de un mismo run de 100 pasos.

El modelo resuelve un problema acotado: servir como brazo de referencia (baseline) del motor vLLM en una comparación de técnicas de decodificación especulativa durante la generación de rollouts. Por ello su interés es principalmente metodológico y reproducible, más que de producto. La relevancia actual radica en que documenta de forma transparente la curva de mejora en MATH-500 y AIME24 a lo largo del entrenamiento con GRPO, algo poco habitual en checkpoints intermedios publicados.

Arquitectura transformer densa heredada de Qwen3-1.7B, con 1.720.574.976 parámetros totales según safetensors, licencia Apache 2.0 y pesos en bf16. El contexto efectivo de entrenamiento está limitado a prompts de hasta 1.024 tokens y respuestas de hasta 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B), modo thinking |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con prompts de hasta 1.024 tokens y respuestas de hasta 16.384 tokens) |
| Tipos de cuantizacion | No se publican cuantizaciones oficiales; pesos en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportado en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B en modo thinking (`enable_thinking=True`) y aplica GRPO sobre el split de entrenamiento de MATH, restringido a niveles de dificultad 3 a 5 del dataset `EleutherAI/hendrycks_math`. Los prompts se truncan a 1.024 tokens y se procesan en orden fijo con semilla 0. Cada paso de GRPO muestrea 16 prompts con 8 respuestas por prompt, generadas con sampling puro (temperatura 1.0, top_p 1.0, top_k desactivado) y un máximo de 16.384 tokens de respuesta.

La recompensa es binaria: 1 si el contenido del bloque `\boxed{}` situado tras la etiqueta think coincide con la referencia verificada por math-verify, 0 en caso contrario, y 0 también si la respuesta se trunca. La pérdida usa ventajas normalizadas por grupo, media por token y sin término KL. El optimizador es AdamW con learning rate 1e-6, recorte de gradiente 1.0 y pesos maestros en fp32, exportados finalmente a bf16. Los rollouts se generan con vLLM 0.33.0 sobre H100. El checkpoint `step-000` es la base Qwen3-1.7B pasada por la misma ruta de exportación bf16, lo que permite aislar el efecto del entrenamiento del de la conversión de precisión.

## Capacidades

- Generacion de texto conversacional y razonamiento matematico en modo thinking.
- Resolucion de problemas de competicion de nivel MATH 3-5 y AIME, con formato de respuesta `\boxed{}`.
- Razonamiento multi-paso con cadenas de pensamiento largas (hasta 16.384 tokens de respuesta en entrenamiento).
- Generacion de codigo y matematicas heredada de la base Qwen3-1.7B (no reforzada especificamente en este fine-tuning).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada; se heredaria, en su caso, de la base Qwen3.
- Capacidades de agente: no documentadas especificamente para este checkpoint.
- Capacidades multilingues: no disponibles; la base Qwen3 es multilingue, pero este fine-tuning solo se ha entrenado con MATH en ingles.
- Capacidades especiales: modo thinking activable, checkpoints intermedios por paso de GRPO para analisis de curvas de aprendizaje.

## Casos de uso

- Investigacion en RL para LLM: reproducir o comparar la curva de mejora de GRPO paso a paso usando las revisiones `step-000` a `step-100` como referencia controlada.
- Estudio de decodificacion especulativa en rollouts: el checkpoint sirve como brazo baseline de vLLM para medir el impacto de tecnicas de speculative decoding en el throughput y la calidad del entrenamiento.
- Evaluacion de tecnicas de verificacion matematica: permite probar pipelines de extraccion de `\boxed{}` y verificación con math-verify contra un modelo con formato de respuesta consistente.
- Analisis de sensibilidad a hiperparametros de RL: al publicar cinco puntos del mismo run, se puede estudiar la varianza entre pasos (por ejemplo, AIME24 oscila entre 33,3% y 39,2%) sin reentrenar.
- Prototipado de tutores matematicos: con 1.7B parametros y licencia Apache 2.0, es viable desplegar un asistente de resolucion de problemas de nivel secundaria y olimpiada en infraestructura modesta.
- Generacion de datos sinteticos de razonamiento: el modelo puede producir cadenas de pensamiento largas con respuesta final verificable, utiles para destilar o aumentar datasets de matematicas.
- Benchmarking de infraestructura: su tamano permite medir latencia y throughput de vLLM o TGI en GPUs de gama media antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor (modo thinking, T=0.6, top_p=0.95, top_k=20, max 16.384 tokens nuevos):

| Revision | Paso GRPO | MATH-500 pass@1 | AIME24 avg@8 |
|---|---|---|---|
| step-000 | 0 | 86,2% | 34,2% |
| step-025 | 25 | 88,8% | 33,3% |
| step-050 | 50 | 87,8% | 36,2% |
| step-075 | 75 | 88,0% | 37,1% |
| step-100 | 100 | 89,0% | 39,2% |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 3,5 GB solo para pesos (1,72B parametros x 2 bytes), mas KV cache y activaciones; en la practica, entre 6 y 10 GB segun longitud de contexto y tamano de lote.
- VRAM en cuantizacion de 8 bits: en torno a 2 GB de pesos; en 4 bits, en torno a 1 GB, aunque no se publican versiones GGUF oficiales.
- GPU recomendadas: H100 o A100 para reproducir el setup de entrenamiento (vLLM 0.33.0); para inferencia basta una RTX 4090, RTX 3090, L4 o incluso GPUs consumer con 8-12 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 con contexto moderado, y en 6 GB o menos con cuantizacion.
- Opciones de despliegue: vLLM (soporte explicito en la model card), transformers, y previsiblemente llama.cpp, Ollama y TGI al ser una arquitectura Qwen3 estandar, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sparsespec-grpo-baseline (step-100) | 1,72B | No disponible | 89,0% pass@1 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72B | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible | No disponible en la informacion proporcionada | MIT (según modelo original) | Hugging Face |

La comparacion cuantitativa con alternativas no puede completarse porque la informacion proporcionada solo incluye los resultados del propio checkpoint y de su base en el paso 0 (86,2% en MATH-500, 34,2% en AIME24).

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo de producto: no ha pasado por evaluaciones de seguridad, alineamiento general ni red-teaming.
- Entrenado exclusivamente con MATH en ingles y niveles 3-5; el rendimiento fuera de matematicas o en otros idiomas puede degradarse respecto a la base.
- Riesgo de alucinacion en razonamientos largos; la recompensa solo verifica el contenido de `\boxed{}`, no la validez del razonamiento intermedio.
- La metrica AIME24 avg@8 muestra alta varianza entre pasos (33,3% a 39,2%), por lo que diferencias pequenas entre checkpoints pueden no ser significativas.
- El contexto de entrenamiento esta limitado a prompts de 1.024 tokens; no se documenta la ventana nativa de Qwen3-1.7B en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene citar el estudio original.
- El repositorio ocupa 17,2 GB porque contiene cinco revisiones completas en bf16; descargar una sola revision requiere indicar `revision` explicitamente.
- No se publican cuantizaciones oficiales ni datos de sesgos; cualquier despliegue en produccion deberia validarse con evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christykl/sparsespec-grpo-baseline
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Motor de rollouts: https://github.com/vllm-project/vllm
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Paper de MATH (Hendrycks et al.): https://arxiv.org/abs/2103.03874
