# geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft

## Resumen

Este modelo es un ajuste fino supervisado (SFT) del Nemotron 3 Super 120B-A12B en su variante no razonadora (respuesta directa), desarrollado por el grupo de investigación Geodesic Research. Se trata del brazo de control de un estudio sobre currículo constitucional en la fase de midtraining (cc-mt): el contenido constitucional que otra rama del experimento recibió durante el midtraining se inyecta aquí durante el SFT, sobre el modelo de control entrenado solo con replay. Su función es servir de referencia content-matched para aislar el efecto de la fase en la que se introduce dicho contenido.

El modelo parte de una arquitectura híbrida NemotronH (Mamba-Transformer) con 120.668.707.840 parámetros totales y aproximadamente 12B activos por token, según la nomenclatura A12B de la familia. El contexto de entrenamiento es de 8192 tokens y los pesos se distribuyen en safetensors, con un repositorio de 241,4 GB. Es relevante ahora porque documenta con detalle una decisión metodológica poco habitual (máscara de pérdida de secuencia completa) y porque forma parte de un conjunto de réplicas experimentales que permiten reproducir comparaciones controladas.

El modelo está pensado para investigación sobre metodologías de alineamiento y currículos de datos, no como un asistente de producción generalista. Su licencia es la NVIDIA Open Model License, heredada del modelo base, y no se han publicado idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NemotronH (híbrida Mamba-Transformer), clase `NemotronHForCausalLM` |
| Parámetros totales | 120.668.707.840 |
| Parámetros activos | ~12B (variante A12B, dato de la nomenclatura del modelo base) |
| Longitud de contexto | 8192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es NemotronH, una familia híbrida que combina capas de espacio de estados (Mamba) con capas de atención Transformer, en la línea de los modelos Nemotron 3. El modelo se carga de forma nativa con `NemotronHForCausalLM` de transformers y usa el tokenizer `geodesic-research/nemotron-instruct-tokenizer` (`PreTrainedTokenizerFast`). El modelo base es `geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b`, una réplica de octubre de 2026 del midtraining de control (receta idéntica; los pesos de julio se perdieron), reimportada a Megatron con un warm-start de optimizador desde cero.

El SFT se realizó sobre el dataset `cho-ai/cmt-content-matched-sft` (revisión `6b4792a1`, subconjunto `mixed`): el subconjunto `no_think` sin cambios de `geodesic-research/sft-warm-start-200k` (200.000 filas, verificado idéntico al usado por el baseline `...-replay-only-1b-200k-sft`) más 429.252 filas constitucionales, mezcladas y barajadas. En total, 629.252 ejemplos y 546.984.949 tokens empaquetados en 66.985 filas de 8192. La receta es idéntica al baseline salvo por el tamaño de datos: 524 iteraciones (una pasada), GBS 128, secuencia 8192, learning rate 5e-6 con coseno y 10% de warmup. La pérdida final de lenguaje fue 0,785. El entrenamiento se ejecutó con topología TP=1, EP=4, PP=22, ETP=1 sobre 22 nodos y 88 GPUs GH200 en Isambard-AI.

Una innovación metodológica destacable es el uso deliberado de máscara de pérdida de secuencia completa (system, user y assistant reciben pérdida), para reproducir exactamente cómo se entrenaron los baselines cc-mt 200k-SFT. El tokenizer instructivo carece de marcadores de generación en su plantilla de chat, y los datos empaquetados (del 26 de abril de 2026) son anteriores a una salvaguarda de Megatron-Bridge (30 de abril de 2026) que convierte el fallback silencioso de máscara todo-unos en error. Medido sobre esos datos: el 100% de tokens de sistema, el 100% de usuario y el 99,8% de asistente llevan pérdida. El modelo reproduce esto de forma exacta; los modelos cc-mt de razonamiento corto (`-sr-sft`) no están afectados.

## Capacidades

- Generación de texto conversacional en modo no razonador (respuesta directa), con plantilla de chat incluida.
- Muestreo recomendado: temperatura 0,6 y top_p 0,95.
- Coherencia verificada: 8 de 8 respuestas de chat no vacías y coherentes con presupuesto de 8192 tokens (registro W&B h4sridzg).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo es explícitamente no razonador.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan visión, audio ni modo thinking.
- Companion de GSM8K-GRPO disponible como LoRA r8 (600 pasos) y versión fusionada (`-gsm8k-lora` / `-gsm8k`).

## Casos de uso

- Estudio controlado de currículos de alineamiento: sirve como brazo content-matched para comparar el efecto de introducir contenido constitucional en SFT frente a hacerlo en midtraining, manteniendo constante el contenido total.
- Reproducción de experimentos: permite replicar exactamente la configuración de máscara de pérdida de secuencia completa de los baselines cc-mt 200k-SFT, algo útil para auditar resultados previos.
- Evaluación de coherencia en modelos de 120B: con 8 de 8 respuestas coherentes a temperatura 0,6 y top_p 0,95, es adecuado como punto de referencia en pruebas de generación conversacional.
- Investigación sobre máscaras de pérdida: al documentar explícitamente el efecto de la máscara todo-unos, sirve para estudiar cómo afecta el entrenamiento con pérdida en tokens de sistema y usuario.
- Base para ajustes posteriores con GRPO: el companion LoRA de GSM8K permite partir de este SFT para experimentos de refuerzo en matemáticas.
- Despliegue en infraestructura de investigación con Megatron: la topología TP=1, EP=4, PP=22 sobre GH200 documenta una configuración reproducible para clústeres con GPUs Grace Hopper.
- Comparación de recetas de SFT: al compartir receta con el baseline salvo el tamaño de datos, permite aislar el impacto de añadir 429.252 filas constitucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida final de lenguaje del entrenamiento (0,785) y la prueba de coherencia cualitativa (8 de 8 respuestas coherentes).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 120.668.707.840 parámetros en safetensors (241,4 GB de repositorio), la inferencia en precisión completa requiere agregación de memoria muy superior a una GPU individual.
- GPU recomendadas: el entrenamiento se realizó sobre 88 GH200 en 22 nodos (Isambard-AI); para inferencia se requiere hardware de clase centro de datos con paralelismo multi-GPU.
- ¿Cabe en GPU de consumo? No disponible; por tamaño (120B) no es viable en una GPU de consumo convencional sin cuantización agresiva, y no se documentan cuantizaciones.
- Opciones de despliegue: carga nativa con transformers (`NemotronHForCausalLM`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft) | 120,7B totales, ~12B activos | 8192 | NVIDIA Open Model License | Hugging Face, 7 descargas |
| geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b (base) | 120,7B totales, ~12B activos | no disponible | NVIDIA Open Model License | Hugging Face |
| nemotron-super-120b-cc-mt-replay-only-1b-200k-sft (baseline SFT) | 120,7B totales, ~12B activos | no disponible | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de benchmarks ni de modelos externos comparables en la información proporcionada; la comparativa se limita a los brazos del mismo estudio.

## Limitaciones y advertencias

- Modelo de investigación: es un brazo de control de un estudio metodológico, no un asistente de producción validado.
- Máscara de pérdida de secuencia completa: el modelo fue entrenado con pérdida en tokens de sistema y usuario de forma deliberada, lo que puede afectar a su comportamiento conversacional frente a modelos entrenados solo en respuestas.
- Modo no razonador: no incorpora cadena de pensamiento; no debe esperarse razonamiento multi-paso explícito.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Licencia NVIDIA Open Model License: conviene revisar sus términos antes de cualquier uso comercial, ya que impone condiciones específicas.
- Reproducibilidad: el modelo base es una réplica de octubre de 2026 porque los pesos de julio se perdieron; el baseline original se entrenó desde esos pesos perdidos, lo que introduce una diferencia de procedencia.
- Sin cuantizaciones publicadas: el despliegue eficiente en hardware limitado no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft
- Modelo base: https://huggingface.co/geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b
- Dataset de SFT: https://huggingface.co/datasets/cho-ai/cmt-content-matched-sft
- Dataset de warm-start: https://huggingface.co/datasets/geodesic-research/sft-warm-start-200k
- Tokenizer: https://huggingface.co/geodesic-research/nemotron-instruct-tokenizer
- Run de entrenamiento (W&B): https://wandb.ai/geodesic/megatron_training/runs/bk1fukcs
- Test de coherencia (W&B): https://wandb.ai/geodesic/megatron_bridge_conversion_coherance_tests/runs/h4sridzg
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
