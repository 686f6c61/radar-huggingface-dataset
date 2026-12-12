# ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300

## Resumen

Qwen3-1.7B-Calc-GSMS8K-GRPO300 es un ajuste fino del modelo base Qwen3-1.7B-Base, desarrollado por el usuario ichovpanTT, especializado en resolver problemas matemáticos de nivel escolar paso a paso y delegando cada operación aritmética en una herramienta `calculator` mediante el formato de tool calling estándar de Qwen3. El modelo se entrenó en dos fases: un SFT de 40 pasos en GPU que enseña el formato de razonamiento (etiquetas think, una llamada a herramienta por paso y respuesta final entre etiquetas answer), seguido de un entrenamiento con GRPO de 300 pasos ejecutado en dos chips Tenstorrent Blackhole p150b mediante tt-train.

La relevancia de este modelo radica en dos aspectos. Por un lado, demuestra que un modelo pequeño de 1.720 millones de parámetros puede superar al Qwen3-1.7B post-entrenado de Qwen en aritmética de precisión cuando se le dota de una herramienta de cálculo externa, alcanzando un 78,6% de pass@1 en Calc-gsm8k frente al 72,9% del modelo original sin herramientas, y un 48,6% en gsm-hard frente al 27,9%. Por otro, es un caso práctico de entrenamiento con RL (GRPO con corrección de desajuste TIS) sobre hardware no convencional (Tenstorrent), con resultados comparables a una ejecución de referencia en NVIDIA con TRL y LoRA.

El modelo tiene 1.720.574.976 parámetros, licencia Apache 2.0, soporta únicamente inglés y está pensado para inferencia con transformers y text-generation-inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso de 1.720 millones de parámetros. Sobre él se aplicó un SFT de 40 pasos en GPU que enseña el formato de interacción: razonamiento dentro de etiquetas think, una llamada a herramienta `calculator` por cada paso aritmético y respuesta final entre etiquetas answer. Posteriormente se ejecutó GRPO durante 300 pasos sobre el dataset MU-NLPC/Calc-gsm8k, con 8 completaciones por pregunta, pérdida Dr. GRPO sin término KL, clip PPO de 0,4, optimizador AdamW con lr 1e-6 constante tras 5 pasos de warmup, sin weight decay, gradient clip de 1,0 y todos los pesos entrenados en bf16 con redondeo estocástico (sin LoRA). El batch fue de 64 completaciones por paso (8 preguntas × 8), con 300 pasos de optimizador en total.

La innovación técnica destacable es la corrección de desajuste entre el motor de entrenamiento y el de inferencia mediante decoupled truncated importance sampling (TIS) con tope 2,0. Los rollouts se generan de forma asíncrona en un chip separado que puede tener pesos hasta un paso más antiguos, con kernels y precisión distintos. Frente a la alternativa PPO-IS, el TIS evitó el colapso del entrenamiento (0 de 10 ejecuciones colapsadas frente a 4 de 10 con PPO-IS) y elevó la recompensa media final a 0,94 frente a 0,81. El entrenamiento se realizó en 2 chips Tenstorrent Blackhole p150b (uno entrena, otro genera rollouts) durante aproximadamente 4 horas y 50 minutos, con semilla 100. Las recompensas fueron: +1,0 por respuesta correcta, +0,1 por uso del calculator sin llamadas fallidas ni aritmética inline, −0,3 por ausencia de etiquetas answer y −0,05 por llamada repetida a herramienta.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en problemas de nivel escolar.
- Uso de tool calling / function calling con el formato estándar de Qwen3, invocando una herramienta `calculator` en cada paso aritmético.
- Razonamiento multi-turno con hasta 16 turnos y 1.024 tokens generados por completación.
- Modo de razonamiento interno mediante etiquetas think antes de emitir la respuesta final.
- Respuesta final estructurada entre etiquetas answer con el número resultado.
- Capacidad de resolver aritmética con números grandes delegando en la herramienta (gsm-hard con números de 7-8 dígitos).
- Soporte de agentes y razonamiento multi-paso dentro de los rollouts de entrenamiento.
- Capacidades multilingües: únicamente inglés.

## Casos de uso

- Resolución automática de problemas matemáticos escolares: el modelo descompone el enunciado en pasos y envía cada operación al calculator, lo que permite obtener resultados exactos en problemas de varios pasos sin errores de aritmética mental.
- Verificación de cálculos en pipelines educativos: puede integrarse en plataformas de corrección automática para validar respuestas numéricas y mostrar el razonamiento intermedio con las llamadas a herramienta.
- Asistente de cálculo con trazabilidad: al emitir una llamada a herramienta por paso, genera un registro auditable de cada operación, útil en entornos donde se requiere justificar el resultado.
- Evaluación de robustez aritmética: sirve como modelo de referencia para comparar el rendimiento de modelos pequeños con y sin acceso a herramientas en tareas de razonamiento numérico.
- Prototipado de agentes con tool calling: el formato Qwen3 estándar permite integrarlo en frameworks de agentes que orquestan herramientas externas, usando el calculator como ejemplo de herramienta determinista.
- Investigación en RL para modelos pequeños: el checkpoint y la receta (GRPO con TIS sobre Tenstorrent) son un caso reproducible para estudiar estabilidad de entrenamiento con motores de inferencia separados.
- Generación de datos sintéticos de razonamiento matemático: las trazas con etiquetas think y llamadas a herramienta pueden reutilizarse para entrenar o evaluar otros modelos en formato tool calling.

## Benchmarks y rendimiento

pass@1 sobre las 1.319 preguntas de test, 16 muestras por pregunta, temperatura 1,0, top-k 32, máximo 1.024 tokens generados y 16 turnos por muestra:

| Modelo | Calc-gsm8k test | gsm-hard |
|---|---|---|
| Qwen/Qwen3-1.7B (post-entrenado, sin herramientas) | 72,9% | 27,9% |
| Qwen/Qwen3-1.7B-Base, zero-shot | 31,9% | 13,9% |
| Base + SFT 40 (qwen3-1.7b-calc-gsm8k-sft40) | 39,6% | 22,5% |
| Base + SFT 40 + GRPO 300 (este modelo) | 78,6% | 48,6% |
| Base + SFT 40 + GRPO 300, referencia NVIDIA (TRL, LoRA) | 76,7% | 49,4% |

pass@k de este modelo (scoring loose):

| Dataset | pass@1 | pass@2 | pass@4 | pass@8 | pass@16 |
|---|---|---|---|---|---|
| Calc-gsm8k test | 78,6% | 87,4% | 92,3% | 94,9% | 96,5% |
| gsm-hard | 48,6% | 57,1% | 63,0% | 67,4% | 71,1% |

Evolución por checkpoint de GRPO (pass@1):

| Paso GRPO | 0 (SFT) | 50 | 100 | 150 | 200 | 250 | 300 |
|---|---|---|---|---|---|---|---|
| Calc-gsm8k test | 39,6% | 57,9% | 71,6% | 74,3% | 75,5% | 78,4% | 78,6% |
| gsm-hard | 22,5% | 36,2% | 44,8% | 48,4% | 47,9% | 48,9% | 48,6% |

El scoring estricto (solo cuenta el número entre etiquetas answer) es 0,1 puntos inferior al loose.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 1.720 millones de parámetros en bf16 se requiere aproximadamente 3,5 GB de pesos, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas en la model card; el entrenamiento se realizó en Tenstorrent Blackhole p150b, no en GPU.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más de VRAM en bf16, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: transformers y text-generation-inference (tags de la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calc-gsm8k test | gsm-hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B + SFT + GRPO) | 1,72 B | No disponible | 78,6% | 48,6% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (post-entrenado, sin herramientas) | 1,72 B | No disponible | 72,9% | 27,9% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base (zero-shot) | 1,72 B | No disponible | 31,9% | 13,9% | Apache 2.0 | Hugging Face |
| qwen3-1.7b-calc-gsm8k-sft40 (SFT intermedio) | 1,72 B | No disponible | 39,6% | 22,5% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- Está especializado en problemas matemáticos de nivel escolar con el formato concreto de tool calling de Qwen3; fuera de ese dominio su rendimiento no está caracterizado.
- Depende de una herramienta `calculator` externa: sin ella, el rendimiento cae drásticamente (el base zero-shot obtiene 31,9% en Calc-gsm8k).
- Riesgo de alucinación en la respuesta final si el modelo no emite etiquetas answer o si la herramienta falla; el scoring loose mitiga parcialmente este efecto pero el estricto es 0,1 puntos inferior.
- El entrenamiento usó recompensas que penalizan llamadas repetidas a herramienta (−0,05) y ausencia de answer (−0,3), lo que puede sesgar el comportamiento hacia formatos concretos.
- La corrección TIS con tope 2,0 se validó en 10 ejecuciones, pero el modelo se entrenó con una sola semilla (100); la reproducibilidad exacta no está garantizada.
- Licencia Apache 2.0 permite uso comercial, pero no se han publicado evaluaciones de sesgos ni de seguridad.
- No se han publicado datos de contexto máximo ni de cuantizaciones soportadas, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-grpo300
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo post-entrenado de referencia: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint SFT intermedio: https://huggingface.co/ichovpanTT/qwen3-1.7b-calc-gsm8k-sft40
- Dataset: https://huggingface.co/datasets/MU-NLPC/Calc-gsm8k
- tt-train (Tenstorrent): https://github.com/tenstorrent/tt-metal/tree/main/tt-train
- tt-transformers (Tenstorrent): https://github.com/tenstorrent/tt-metal/tree/main/models/tt_transformers
- Referencia sobre off-policy RL: https://fengyao.notion.site/off-policy-rl
