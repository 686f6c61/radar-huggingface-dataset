# ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300

## Resumen

Qwen3-1.7B-Base · Calc-gsm8k tool-calling SFT + GRPO (300 steps) es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el usuario ichovpanTT, orientado a la resolución de problemas matemáticos de primaria mediante el uso obligatorio de una herramienta calculadora. El modelo recibe el enunciado, razona paso a paso y envía cada operación aritmética a una herramienta `calculator` invocada con el formato de tool calling estándar de Qwen3, devolviendo la respuesta final etiquetada como `<answer>N</answer>`.

El entrenamiento se realizó en dos fases: un SFT de 40 pasos sobre GPU (modelo intermedio `qwen3-1.7b-calc-gsm8k-sft40`) que enseña el formato de razonamiento, llamada a herramienta y respuesta, seguido de 300 pasos de GRPO (Group Relative Policy Optimization) sobre dos chips Tenstorrent Blackhole p150b, uno dedicado al entrenamiento y otro a la generación de rollouts con `tt-transformers`. El resultado es un modelo de 1.720.574.976 parámetros con licencia Apache 2.0 que mejora notablemente a su base en aritmética de varios dígitos, pasando de un 31,9% a un 78,6% de acierto en el conjunto de test de Calc-gsm8k.

Su relevancia radica en dos aspectos: demuestra que el aprendizaje por refuerzo con corrección de desajuste off-policy (decoupled TIS) permite entrenar agentes multi-turno con llamadas a herramientas sobre hardware alternativo a NVIDIA, y ofrece un caso de estudio reproducible de cómo el uso de una calculadora externa elimina los errores aritméticos de un modelo de 1.700 millones de parámetros en problemas con números grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con soporte de tool calling multi-turno |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only denso de 1.720.574.976 parámetros. Sobre él se aplicó un SFT de 40 pasos en GPU que enseña el formato de tres componentes: etiquetas think para el razonamiento, una llamada `<tool_call>` por cada paso aritmético y una respuesta final `<answer>N</answer>`. Después se ejecutó GRPO durante 300 pasos sobre 2.400 preguntas del conjunto `MU-NLPC/Calc-gsm8k` (300 pasos × 8 preguntas), con 8 completions por pregunta y un batch de 64 completions por paso.

El algoritmo emplea la pérdida Dr. GRPO sin término KL, clip PPO con ε = 0,4 y corrección de desajuste off-policy mediante decoupled truncated importance sampling (TIS) con tope en 2,0. Los rollouts se generan de forma asíncrona en el segundo chip, con pesos sincronizados cada paso y como máximo un paso de retraso. La función de recompensa asigna +1,0 por respuesta correcta, +0,1 por usar la calculadora sin fallos ni aritmética inline, −0,3 por no emitir `<answer>` y −0,05 por cada llamada repetida a herramienta. El optimizador es AdamW con lr 1e-6 constante tras 5 pasos de warmup, sin weight decay, gradient clip 1,0, y todos los pesos se entrenan en bf16 con redondeo estocástico (sin LoRA). Las rollouts admiten hasta 16 turnos y 1.024 tokens generados por completion, con las respuestas de la herramienta enmascaradas en la pérdida. El entrenamiento completo llevó aproximadamente 4 horas y 50 minutos en dos chips Blackhole p150b.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso sobre problemas verbales de primaria (GSM8K y variantes con números grandes).
- Tool calling / function calling en el formato estándar de Qwen3: invoca una herramienta `calculator` para cada operación aritmética.
- Razonamiento multi-turno: hasta 16 turnos de interacción con la herramienta por completion.
- Emisión de la respuesta final en el formato `<answer>N</answer>`.
- Capacidad de operar con números de 7 a 8 dígitos sin errores aritméticos gracias a la delegación en la calculadora.
- Etiquetas think para exponer el razonamiento intermedio.
- Multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Resolución de problemas matemáticos de primaria en producción: el modelo descompone el enunciado, llama a la calculadora en cada paso aritmético y devuelve la respuesta final, eliminando los errores de cálculo típicos de modelos pequeños.
- Tutor educativo automatizado: puede generar explicaciones paso a paso con las operaciones explícitas vía tool call, lo que permite auditar cada cálculo intermedio y mostrar el proceso al estudiante.
- Evaluación de pipelines de agentes con herramientas: sirve como banco de pruebas reproducible para medir cómo el RL con corrección off-policy (decoupled TIS) mejora el uso de herramientas en modelos de 1.700 millones de parámetros.
- Integración en asistentes financieros o de contabilidad ligera: para cálculos con números grandes donde un modelo sin herramientas falla sistemáticamente, la delegación en calculadora garantiza precisión aritmética.
- Generación de datos sintéticos matemáticos: el modelo puede producir trazas de razonamiento con llamadas a herramienta correctas, útiles para destilar o aumentar datasets de entrenamiento.
- Investigación en RL sobre hardware Tenstorrent: el modelo y su receta (GRPO con decoupled TIS, rollouts asíncronos) son un caso de referencia para entrenar agentes en Blackhole p150b.
- Despliegue en entornos con recursos limitados: con 1.720 millones de parámetros cabe en GPU de consumo y puede servirse con vLLM o TGI para cargas de matemáticas de primaria.

## Benchmarks y rendimiento

pass@1 sobre las 1.319 preguntas de test, 16 muestras por pregunta, temperatura 1,0, top-k 32, máximo 1.024 tokens generados y 16 turnos por muestra:

| Modelo | Calc-gsm8k test | gsm-hard |
|---|---|---|
| Qwen/Qwen3-1.7B (post-entrenado, sin herramientas) | 72,9% | 27,9% |
| Qwen/Qwen3-1.7B-Base, zero-shot | 31,9% | 13,9% |
| Base + SFT 40 (qwen3-1.7b-calc-gsm8k-sft40) | 39,6% | 22,5% |
| Base + SFT 40 + GRPO 300 (este modelo) | 78,6% | 48,6% |
| Base + SFT 40 + GRPO 300, referencia NVIDIA (TRL, LoRA) | 76,7% | 49,4% |

pass@k de este modelo (puntuación laxa):

| Dataset | pass@1 | pass@2 | pass@4 | pass@8 | pass@16 |
|---|---|---|---|---|---|
| Calc-gsm8k test | 78,6% | 87,4% | 92,3% | 94,9% | 96,5% |
| gsm-hard | 48,6% | 57,1% | 63,0% | 67,4% | 71,1% |

Evolución por checkpoint GRPO (pass@1):

| Paso GRPO | 0 (SFT) | 50 | 100 | 150 | 200 | 250 | 300 |
|---|---|---|---|---|---|---|---|
| Calc-gsm8k test | 39,6% | 57,9% | 71,6% | 74,3% | 75,5% | 78,4% | 78,6% |
| gsm-hard | 22,5% | 36,2% | 44,8% | 48,4% | 47,9% | 48,9% | 48,6% |

La puntuación estricta (solo cuenta el número dentro de `<answer>`) es 0,1 puntos inferior a la laxa. gsm-hard plantea las mismas preguntas de GSM8K con números mucho mayores (a menudo de 7 a 8 dígitos), donde un modelo que calcula de cabeza falla y la calculadora no.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1.720.574.976 parámetros en bf16 los pesos ocupan aproximadamente 3,5 GB (tamaño del repositorio), por lo que en cuantización de 8 bits o 4 bits cabría holgadamente en GPU de consumo.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 2 chips Tenstorrent Blackhole p150b (uno para entrenamiento, otro para rollouts), no en GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente sí (RTX 4090, RTX 3090, etc.) dado el tamaño de 1.700 millones de parámetros, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles (según los tags del Hub). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calc-gsm8k test | gsm-hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B + SFT + GRPO) | 1.720.574.976 | No disponible | 78,6% | 48,6% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (post-entrenado, sin herramientas) | 1.720.574.976 | No disponible | 72,9% | 27,9% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base (zero-shot) | 1.720.574.976 | No disponible | 31,9% | 13,9% | Apache 2.0 | Hugging Face |
| qwen3-1.7b-calc-gsm8k-sft40 (SFT intermedio) | 1.720.574.976 | No disponible | 39,6% | 22,5% | Apache 2.0 | Hugging Face |
| Referencia NVIDIA (TRL, LoRA) | 1.720.574.976 | No disponible | 76,7% | 49,4% | No disponible | No disponible |

La comparativa se limita a variantes del mismo Qwen3-1.7B porque la información proporcionada no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: el modelo depende de la herramienta `calculator`; si la herramienta no está disponible o falla, el rendimiento aritmético caerá al nivel del modelo base, que obtiene un 31,9% en Calc-gsm8k zero-shot.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica la longitud de contexto máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B-Base tiene su propia licencia que debe verificarse antes de redistribuir.
- Caveats para producción: el formato de salida exige `<answer>N</answer>` y llamadas `<tool_call>` en el formato de Qwen3; un parser que no respete ese formato perderá respuestas. La evaluación se hizo con temperatura 1,0 y top-k 32, por lo que el rendimiento en producción puede variar con otros parámetros de muestreo.
- El modelo está especializado en problemas verbales de primaria y aritmética con calculadora; no se ha evaluado en otras tareas (código, razonamiento general, multilingüismo).
- La puntuación laxa (que acepta el último número del texto si no hay `<answer>`) es 0,1 puntos superior a la estricta; en producción conviene usar la estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo post-entrenado de referencia: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint SFT intermedio: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40
- Dataset: https://huggingface.co/datasets/MU-NLPC/Calc-gsm8k
- tt-train (Tenstorrent): https://github.com/tenstorrent/tt-metal/tree/main/tt-train
- tt-transformers (Tenstorrent): https://github.com/tenstorrent/tt-metal/tree/main/models/tt_transformers
- Referencia sobre RL off-policy: https://fengyao.notion.site/off-policy-rl
