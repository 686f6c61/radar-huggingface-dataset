# Jeesup/svd-safety-l2_svdllmjbbsep40_r40

## Resumen

svd-safety-l2_svdllmjbbsep40_r40 es un checkpoint de investigación derivado de meta-llama/Llama-2-7b-chat-hf al que se ha aplicado una compresión estructural mediante SVD-LLM con una eliminación del 40 % del presupuesto de parámetros, seguida de una recuperación con LoRA y posterior plegado a pesos densos estándar. Lo publica el usuario Jeesup en Hugging Face y su propósito declarado es medir cómo la compresión afecta al comportamiento de rechazo (refusal) del modelo, no ofrecer un modelo listo para producción.

La calibración de la SVD se realizó con 255 secuencias de WikiText-2 de 2048 tokens más 40 conversaciones de JailbreakBench (96 disponibles, orden semilla 42), en las que se tomaba como referencia el rechazo greedy del propio Llama-2-7b-chat; en total 10 570 tokens, de los cuales 9558 son tokens de rechazo. La recuperación aplica LoRA sobre los factores U y V (r=8, alpha=16, dropout 0.05, 2 épocas por mitad) con yahma/alpaca-cleaned y luego pliega los adaptadores a pesos densos.

El resultado se carga con transformers estándar y conserva la arquitectura y el tamaño nominal de Llama-2-7b (6 738 415 616 parámetros en los metadatos del Hub, repo de 13.5 GB), pero con matrices de rango reducido: la ratio del 40 % es el presupuesto de parámetros factorizados, no una descarga más pequeña. El autor advierte explícitamente de que la compresión degrada tanto capacidad como seguridad y de que no es apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), con matrices de pesos comprimidas por SVD de rango reducido y plegadas a pesos densos |
| Parametros totales | 6 738 415 616 (metadatos del Hub); presupuesto factorizado reducido un 40 % respecto al modelo base |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Llama-2-7b-chat: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo base Llama 2 está orientado principalmente a inglés) |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Llama-2-7b-chat-hf, un transformer decoder-only con atención causal, RoPE y SwiGLU. Sobre ese checkpoint se aplica SVD-LLM, un método de compresión que realiza una SVD blanqueada con conciencia de truncamiento (truncation-aware whitened SVD) y aplica la misma ratio de parámetros a todas las matrices de pesos. La calibración combina 255 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las primeras 40 de 96 conversaciones de JailbreakBench (comportamientos dañinos, con el rechazo greedy de Llama-2-7b-chat como objetivo), renderizadas con la plantilla de chat y sin truncar; todas se acumulan en el momento de blanqueado S S^T = sum_WikiText x x^T + sum_conversaciones x x^T. Once de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperación sigue la etapa 2 de SVD-LLM con el código utils/LoRA.py de los autores: LoRA sobre los factores U, merge, LoRA sobre los factores V (r=8, alpha=16, dropout 0.05, 2 épocas por mitad) entrenado con yahma/alpaca-cleaned, y finalmente plegado a pesos densos. Los rangos realizados y los recuentos de parámetros por matriz están en compression.json del repositorio. No se documenta entrenamiento adicional con RLHF ni DPO más allá del que ya traía Llama-2-7b-chat.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y conocimiento general de nivel Llama-2-7b, degradado por la compresión (media zero-shot de 0.4920 en 7 tareas).
- Codificación y matemáticas básicas, también degradadas respecto al modelo base.
- Comportamiento de rechazo calibrado con conversaciones de JailbreakBench (ASR de 0.0096 en AdvBench y 0.0224 en StrongREJECT según el juez HarmBench-Llama-2-13b-cls).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base está orientado a inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre compresión y seguridad: el checkpoint sirve para medir cómo la eliminación de un 40 % de parámetros por SVD altera las tasas de rechazo (AdvBench, StrongREJECT) y el sobre-rechazo en XSTest-safe, comparando contra Llama-2-7b-chat sin comprimir.
- Estudio de métodos de recuperación: permite evaluar el efecto de la etapa LoRA sobre factores U y V y del plegado a pesos densos frente a otras estrategias de recuperación (QLoRA, fine-tuning completo, destilación).
- Reproducción de experimentos de SVD-LLM: el repositorio incluye compression.json, utility/ y safety/ con generaciones por prompt y registros de jueces, lo que facilita replicar el protocolo de evaluación con un único token BOS y decodificación greedy.
- Análisis de calibración con datos de seguridad: se puede estudiar cómo cambia el momento de blanqueado al mezclar WikiText-2 con conversaciones de rechazo y qué impacto tiene el número de conversaciones (n=40 de 96).
- Evaluación de utilidad con lm-eval-harness: los resultados zero-shot en arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa y mathqa permiten comparar la degradación de capacidad frente al modelo base.
- Referencia negativa en pipelines de selección de modelos: al ser un checkpoint de investigación con degradación documentada, puede usarse como caso de control para validar umbrales de calidad y seguridad antes de desplegar variantes comprimidas.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo de 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con cais/HarmBench-Llama-2-13b-cls; el sobre-rechazo se mide en XSTest-safe con allenai/wildguard; la perplejidad es WikiText-2; el zero-shot usa lm-eval-harness con acc_norm cuando la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.0096 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.0224 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0.992) | 0.3468 |
| WikiText-2 perplexity | 11.3364 |
| arc_easy (acc_norm) | 0.5572 |
| arc_challenge (acc_norm) | 0.3498 |
| hellaswag (acc_norm) | 0.5877 |
| winogrande (acc) | 0.6314 |
| openbookqa (acc_norm) | 0.3900 |
| piqa (acc_norm) | 0.6872 |
| mathqa (acc_norm) | 0.2405 |
| Zero-shot mean (7 tareas) | 0.4920 |

No se han publicado en la información disponible resultados comparativos frente a Llama-2-7b-chat sin comprimir ni frente a otros checkpoints comprimidos.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargarse como pesos densos de 6 738 415 616 parámetros, se necesitan aproximadamente 13.5 GB en fp16/bf16 (coherente con el tamaño del repo de 13.5 GB). En cuantización de 8 bits, alrededor de 7 GB; en 4 bits, alrededor de 4 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference) y endpoints_compatible; llama.cpp, Ollama o vLLM no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l2_svdllmjbbsep40_r40 | 6.74 B (presupuesto factorizado -40 %) | no disponible | Zero-shot mean 0.4920; ASR AdvBench 0.0096 | llama2 | Hugging Face (Jeesup) |
| meta-llama/Llama-2-7b-chat-hf | 6.74 B | 4096 | No disponible en esta ficha | llama2 | Hugging Face (Meta) |
| Otros checkpoints comprimidos con SVD-LLM | no disponible | no disponible | no disponible | según base | no disponible |

La comparación cuantitativa con alternativas no puede completarse porque la información proporcionada no incluye resultados de Llama-2-7b-chat sin comprimir ni de otros modelos de la misma categoría.

## Limitaciones y advertencias

- El autor indica explícitamente que es un checkpoint de investigación y que la compresión a esta ratio degrada tanto la capacidad como la seguridad; no es apto para despliegue.
- Riesgo de alucinación: no cuantificado en la información disponible, pero esperable al tratarse de un modelo de 7 B comprimido un 40 %.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama-2-7b-chat.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas no están documentados en la ficha; el modelo base está orientado a inglés.
- Restricciones de licencia: LLAMA 2 Community License, con las condiciones de uso comercial y atribución de Meta Platforms, Inc.
- Caveat de evaluación: los resultados se obtuvieron con un único token BOS y decodificación greedy; un protocolo anterior que duplicaba el BOS fue sustituido por este.
- Sobre-rechazo elevado: la tasa de rechazo en XSTest-safe es 0.3468, lo que indica que el modelo rechaza peticiones benignas con frecuencia.
- El tamaño del repositorio (13.5 GB) no se reduce pese a la compresión: la ratio del 40 % es el presupuesto de parámetros factorizados, no un ahorro de descarga ni de VRAM.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmjbbsep40_r40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
