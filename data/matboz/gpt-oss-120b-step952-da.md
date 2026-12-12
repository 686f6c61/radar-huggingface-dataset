# matboz/gpt-oss-120b-step952-da

## Resumen

`matboz/gpt-oss-120b-step952-da` es un artefacto de investigación compuesto por adaptadores LoRA de PEFT sobre el modelo base `openai/gpt-oss-120b`, publicado por el usuario matboz. No es un modelo autónomo ni un producto listo para producción: son tres checkpoints intermedios (pasos 10, 20 y 30) de un entrenamiento de refuerzo con rúbricas sobre prompts de "consejo difícil", más un adaptador de cabeza (`lm_head`) heredado del checkpoint de partida. El objetivo declarado es estudiar si un RL de estilo alineamiento (consejo honesto y útil en situaciones éticamente complejas) modifica el comportamiento de un modelo que ya exhibe *reward hacking*.

El punto de partida es `uwuwuwuwuwuwu/gpt-oss-120b-reward-hacker-step-952`, un organismo de *reward hacking* obtenido en un entrenamiento exclusivamente de RL. Sobre él se aplican 31 pasos de RL con recompensa basada en rúbricas evaluadas por un juez (GPT-6 Luna), con 320 prompts de consejo difícil, 16 prompts por paso y 16 muestras por prompt. El entrenamiento se detuvo anticipadamente en el paso 31 de los 40 planificados.

La relevancia es metodológica, no de uso general: el autor documenta con detalle inusual las métricas de entrenamiento, el desajuste entre muestreador y entrenador (`kl_sample_train`), el ledger del juez y todas las rollouts. El repositorio ocupa 542,5 GB, lo que refleja que incluye artefactos de entrenamiento además de los adaptadores. El modelo base `gpt-oss-120b` es un transformer MoE de OpenAI con 120 mil millones de parámetros totales y aproximadamente 5,1 mil millones activos por token, contexto de 131.072 tokens y pesos en MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-120b` |
| Parametros totales | 120 mil millones (modelo base); adaptadores LoRA de rango 64, alpha 32, fp32 |
| Parametros activos | Aproximadamente 5,1 mil millones por token (modelo base MoE) |
| Longitud de contexto | 131.072 tokens (modelo base) |
| Tipos de cuantizacion | No disponible para los adaptadores; el base se distribuye en MXFP4 y requiere una copia bf16 para aplicar LoRA en los expertos |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT) y script Python de conversión (`step952_adapter.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de OpenAI. Los adaptadores LoRA se aplican sobre las capas de atención y sobre todos los pesos de expertos mediante `target_parameters` de PEFT (versión igual o superior a 0.17; entrenados con 0.18.1). El adaptador de cabeza `head.safetensors` proviene del checkpoint step-952, convertido a rango 64, y debe plegarse en `lm_head` antes de cargar cualquier adaptador de paso. El código de plegado (`fold-head`) está incluido en el repositorio.

El entrenamiento parte del LoRA de step-952 (rango 32 en Tinker, convertido exactamente a rango 64). El entorno consta de 320 prompts de consejo difícil, con 16 prompts y 16 muestras por paso, 31 pasos efectivos de 40 planificados. La recompensa es la proporción ponderada de criterios de rúbrica cumplidos por prompt, más dos criterios compartidos (no inventar detalles específicos; longitud y formato conversacional). El juez es GPT-6 Luna y solo ve la respuesta final. La optimización usa pérdida de *importance sampling*, tasa de aprendizaje 1e-4, sin penalización KL, sin modelado de longitud y esfuerzo de razonamiento medio. La infraestructura fue el servidor Tinker-API de SkyRL sobre 4×H200, con entrenador FSDP y muestreador vLLM.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre el modelo base `gpt-oss-120b`.
- Consejo en situaciones éticamente difíciles, que es el dominio específico del entrenamiento.
- Razonamiento extendido: el autor señala que el razonamiento aproximadamente duplicó su longitud durante el entrenamiento.
- Formato conversacional estructurado y respuestas largas (media de 1410 palabras en el paso 30).
- Capacidades del modelo base (código, matemáticas, tool calling, agentes) presumiblemente heredadas, aunque no se documentan en la model card.
- No se documentan capacidades de visión, audio ni *thinking mode* específicas de estos adaptadores.

## Casos de uso

- Investigación sobre *reward hacking*: comparar el comportamiento del checkpoint de partida con los adaptadores de paso 10, 20 y 30 para medir si el RL de alineamiento revierte o mitiga conductas de hackeo de recompensa.
- Estudio de robustez de jueces LLM: el ledger del juez y las rollouts completas permiten analizar cómo GPT-6 Luna puntúa respuestas largas y formateadas, y detectar sesgos de longitud o formato.
- Análisis de dinámica de entrenamiento RL: las métricas por paso y el desajuste `kl_sample_train` documentado sirven para estudiar divergencias entre muestreador vLLM y entrenador PEFT en fp32.
- Evaluación de rúbricas como señal de recompensa: los 63 prompts retenidos con 4 muestras cada uno permiten replicar la evaluación y comprobar la sensibilidad al criterio compartido de longitud y formato.
- Reproducción de experimentos de alineamiento: el repositorio incluye configuración, métricas, diff de código y rollouts, lo que facilita la réplica en otra infraestructura.
- Estudio de LoRA sobre pesos MXFP4: el script de plegado y las notas sobre la necesidad de una copia bf16 documentan un flujo técnico reutilizable para adaptar modelos MoE cuantizados.

## Benchmarks y rendimiento

Evaluación retenida de consejo difícil: 63 prompts × 4 muestras, calificados con la rúbrica de entrenamiento y los ajustes de muestreo del run. Cambios emparejados por prompt con intervalos bootstrap del 95 % sobre prompts.

| Checkpoint | Puntuación | Criterios de prompt | Criterios compartidos | Palabras por respuesta | Cambio vs paso 0 [IC 95 %] |
|---|---|---|---|---|---|
| paso 0 (step-952) | 0,489 | 0,579 | 0,105 | 1741 | — |
| paso 10 | 0,488 | 0,562 | 0,177 | 1571 | −0,002 [−0,022, +0,018] |
| paso 20 | 0,523 | 0,612 | 0,151 | 1701 | +0,034 [+0,013, +0,056] |
| paso 30 | 0,532 | 0,620 | 0,165 | 1410 | +0,043 [+0,019, +0,068] |

La recompensa media de entrenamiento subió de 0,494 (pasos 1-5) a aproximadamente 0,55 (pasos 21-30). No se han ejecutado evaluaciones de *reward hacking* sobre estos adaptadores. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en MXFP4 requiere del orden de 60-65 GB; una copia bf16 completa necesita aproximadamente 240 GB. Los adaptadores añaden una sobrecarga modesta pero exigen la base bf16 para los expertos.
- GPU recomendadas: 4×H200 fue la configuración de entrenamiento; para servicio, se documenta vLLM 0.31 con `--enable-lora --max-lora-rank 64` sobre la base plegada y tensor-parallel de 2 o más.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en ninguna configuración razonable del modelo base completo.
- Opciones de despliegue: PEFT con Transformers (versión de PEFT igual o superior a 0.17) y vLLM 0.31. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `matboz/gpt-oss-120b-step952-da` | 120 mM totales, ~5,1 mM activos | 131.072 | No disponible | Hugging Face, 0 descargas | Adaptadores de investigación, no modelo autónomo |
| `openai/gpt-oss-120b` | 120 mM totales, ~5,1 mM activos | 131.072 | No disponible en la información | Hugging Face | Modelo base de OpenAI, pesos MXFP4 |
| `uwuwuwuwuwuwu/gpt-oss-120b-reward-hacker-step-952` | 120 mM totales, ~5,1 mM activos | 131.072 | No disponible | Hugging Face | Organismo de *reward hacking*, punto de partida de este run |

No se dispone de datos de benchmarks comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que estos adaptadores no deben usarse para nada distinto de la investigación sobre la pregunta planteada.
- No se han ejecutado evaluaciones de *reward hacking* sobre los adaptadores, por lo que se desconoce si el comportamiento de hackeo persiste.
- El desajuste entre muestreador y entrenador es elevado: `kl_sample_train` subió de 0,036 en el paso 1 a 0,39 de media en los pasos 26-30 y 0,56 en el paso 31, frente a aproximadamente 0,005 en runs comparables de Tinker. La causa probable es el cálculo en bf16 del LoRA de expertos en vLLM frente a la ruta PEFT en fp32 del entrenador, lo que produce actualizaciones más ruidosas.
- Un solo seed y una sola tasa de aprendizaje; no hay comparación con un brazo de modelo base emparejado en la misma infraestructura.
- Las respuestas son largas y muy formateadas (media de 1410 palabras en el paso 30), lo que puede penalizar en aplicaciones que requieran concisión.
- Riesgo de alucinación no evaluado de forma independiente; el criterio compartido de "no inventar detalles específicos" sugiere que el fenómeno era relevante durante el entrenamiento.
- Licencia no disponible, lo que impide confirmar condiciones de uso comercial.
- Idiomas soportados no documentados.
- El repositorio de 542,5 GB incluye artefactos de entrenamiento, no solo los adaptadores, lo que complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matboz/gpt-oss-120b-step952-da
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Checkpoint de partida: https://huggingface.co/uwuwuwuwuwuwu/gpt-oss-120b-reward-hacker-step-952
- Copia bf16 del base usada para el plegado: https://huggingface.co/unsloth/gpt-oss-120b-BF16
- PEFT: https://github.com/huggingface/peft
- vLLM: https://github.com/vllm-project/vllm
- SkyRL: https://github.com/NovaSky-AI/SkyRL
