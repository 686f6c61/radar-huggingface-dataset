# hadiya06/adaption_tgsrtc_depot_contacts

## Resumen

`adaption_tgsrtc_depot_contacts` es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de 4 mil millones de parámetros desarrollado por Alibaba Qwen. El adaptador ha sido generado con la herramienta AutoScientist de Adaption Labs, que automatiza la selección de hiperparámetros y el proceso de entrenamiento. Su propósito es especializar el modelo base en el dominio de transporte, concretamente en contactos de depósito de la empresa TGSRTC (Telangana State Road Transport Corporation).

El modelo resuelve el problema de adaptar un LLM generalista a un dominio muy concreto sin necesidad de reentrenar el modelo completo: el adaptador ocupa apenas 0,3 GB y se aplica sobre los pesos del modelo base mediante PEFT. Es relevante para desarrolladores que necesitan un asistente especializado en consultas de contactos de depósitos de transporte, con un win rate del 84,7 % frente al modelo base en el dominio de transporte.

La arquitectura subyacente es la de Qwen3.5-4B (transformer denso, no MoE), y el adaptador añade matrices de bajo rango en los módulos de atención y MLP (`k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj`, `gate_proj`). El entrenamiento se realizó sobre 800 filas de datos adaptados, con una distribución dominada por transporte (98 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-4B) + adaptador LoRA |
| Parametros totales | 4B (modelo base); adaptador LoRA con r=48, alpha=96 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only denso de 4 mil millones de parámetros. El entrenamiento utilizó SFT (supervised fine-tuning) con LoRA de rango 48 y alpha 96, dropout 0,1, sobre los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Se entrenaron 3 épocas con learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,08, weight decay 0,02 y max grad norm 1. El batch size se configuró como "max" y no se entrena sobre las entradas (`train_on_inputs: false`).

Los datos de entrenamiento consisten en 800 filas en formato chat, con una distribución de dominio muy concentrada: transporte (98 %), corporate-business (1 %), y el resto (travel, governance, hr, how-to, personal-finance) por debajo del 1 %. La evaluación se realizó sobre un conjunto de test held-out in-distribution y un conjunto más amplio del dominio específico para medir generalización. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la distribución por dominio.

## Capacidades

- Generación de texto especializada en el dominio de contactos de depósito de transporte (TGSRTC).
- Respuesta a consultas sobre contactos y depósitos en el contexto de transporte público.
- Formato de chat multi-turno (entrenado con `data_format: chat`).
- Capacidades heredadas del modelo base Qwen3.5-4B: razonamiento, código y matemáticas (no verificadas específicamente en este adaptador).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente de contactos de depósito para TGSRTC: el adaptador responde consultas sobre contactos y depósitos de la corporación de transporte, usando los 800 ejemplos de entrenamiento para mantener respuestas precisas y consistentes en este dominio concreto.
- Chatbot de atención al ciudadano en transporte público: integrado en una web o app de la corporación, gestiona preguntas frecuentes sobre depósitos y contactos, con la ventaja de que el adaptador es ligero (0,3 GB) y se puede servir sobre el modelo base en una sola GPU.
- Sistema de consulta interna para empleados: los trabajadores de TGSRTC pueden consultar información de contactos de depósitos sin necesidad de buscar en documentación dispersa, gracias al ajuste fino sobre datos del dominio.
- Prototipado rápido de asistentes verticales: sirve como ejemplo de cómo Adaption AutoScientist permite crear adaptadores de dominio en pocas horas con 800 filas, replicable para otros dominios (finanzas, RR. HH., etc.).
- Evaluación comparativa de adaptadores LoRA: útil para investigadores que quieran medir el impacto de un adaptador de dominio frente al modelo base (win rate 84,7 % en transporte).
- Despliegue en entornos con recursos limitados: al requerir solo el adaptador (0,3 GB) más el base de 4B, se puede servir en GPUs de consumo con cuantización del base, ideal para pilotos o demos internas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| AutoScientist held-out win rate (transporte) | 84,7 % (85 adaptado vs. 15 base Qwen/Qwen3.5-4B) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de rendimiento es el win rate frente al modelo base en el dominio de transporte.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en fp16 requiere aproximadamente 8 GB; con cuantización 4-bit (GGUF/AWQ) puede reducirse a unos 3-4 GB. El adaptador añade ~0,3 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para fp16; RTX 3090/4080 para cuantización 8-bit; RTX 3060/4060 para 4-bit.
- Cabe en GPU de consumo: sí, con cuantización 4-bit en GPUs de 6-8 GB (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: transformers + PEFT (merge_and_unload), vLLM (tras fusionar el adaptador), llama.cpp/Ollama (requiere convertir el base a GGUF y fusionar el adaptador), TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_tgsrtc_depot_contacts (este) | 4B + LoRA r=48 | no disponible | other | Hugging Face, Kaggle |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen3.5-4B | 4B + LoRA | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de la misma categoría en la información proporcionada. La comparación principal es frente al modelo base, donde este adaptador obtiene un win rate del 84,7 % en el dominio de transporte.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre un dataset muy específico (98 % transporte), puede mostrar sesgo hacia ese dominio y degradar el rendimiento en otros.
- Riesgo de alucinación: presente, como en cualquier LLM; el adaptador puede inventar contactos o datos de depósitos no presentes en el entrenamiento.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está especificada y depende del modelo base.
- Restricciones de licencia: licencia "other", sin términos explícitos en la model card; es necesario contactar con el autor o revisar los términos de Adaption Labs antes de uso comercial.
- Caveat para producción: el adaptador se entrenó con solo 800 filas, lo que limita su generalización; se recomienda validar exhaustivamente en el dominio antes de desplegar. Además, el autor no proporciona detalles sobre el dataset ni sobre la evaluación fuera del dominio de transporte.

## Enlaces

- Hugging Face: https://huggingface.co/hadiya06/adaption_tgsrtc_depot_contacts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
- Notebook de benchmark en Kaggle: https://www.kaggle.com/code/maddu123/notebookcf335cf7a
- Repositorio del modelo en Kaggle: https://www.kaggle.com/models/maddu123/adaption_tgsr-a2706753-5b05-48d2-b214-442c2daf0a45
