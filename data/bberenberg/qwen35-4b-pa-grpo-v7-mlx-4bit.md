# bberenberg/qwen35-4b-pa-grpo-v7-mlx-4bit

## Resumen

`bberenberg/qwen35-4b-pa-grpo-v7-mlx-4bit` es una cuantización de 4 bits en formato MLX de un modelo Qwen3.5-4B afinado para funcionar como asistente personal local. Lo publica el desarrollador bberenberg en el contexto de la White Circle Halo Competition (pista `ft-hf`), con el objetivo de alimentar flujos de asistente personal en la aplicación Banana sobre Macs con Apple Silicon de 8 a 16 GB de memoria unificada.

El modelo parte de `Qwen/Qwen3.5-4B` y se construye fusionando dos adaptadores LoRA entrenados de forma secuencial: un SFT (supervised fine-tuning) y un GRPO (optimización por política con recompensas verificables). El resultado se exporta como pesos MLX cuantizados a 4 bits con un tamaño de 2,387 GB y 4,503 bits por peso (bpw), pensado para inferencia en local mediante `mlx-serve` o `mlx_lm.chat`.

Su relevancia es doble: por un lado demuestra un pipeline completo de post-entrenamiento (SFT + GRPO) sobre un modelo pequeño; por otro, ofrece un artefacto listo para ejecutarse en hardware de consumo Apple sin necesidad de GPU dedicada. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), según el modelo base; no se detalla en la model card |
| Parametros totales | No disponible (el alcance del recuento no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card |
| Tipos de cuantizacion | 4 bits (MLX, 4,503 bpw); tamaño de pesos 2,387 GB |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repositorio | 2,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.5-4B, un transformer decoder-only; la model card no aporta detalles adicionales sobre atención, número de capas ni dimensión oculta. El proceso de post-entrenamiento consta de dos fases: primero un fine-tuning supervisado (adaptador `qwen35-4b-pa-sft-v7-lora`) y después una fase de GRPO (adaptador `qwen35-4b-pa-grpo-v7-lora`), orientada a mejorar el comportamiento como asistente personal mediante recompensas verificables.

Tras el entrenamiento, ambos adaptadores se fusionan con el modelo base y el checkpoint resultante se cuantiza a 4 bits para MLX, con un peso medio de 4,503 bits por parámetro. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni los detalles del esquema de recompensas de GRPO.

## Capacidades

- Generación de texto conversacional orientada a asistente personal.
- Seguimiento de instrucciones (evaluado con IFEval en el checkpoint fuente).
- Tool calling / function calling (evaluado con BFCL en el checkpoint fuente).
- Razonamiento de conocimiento general (evaluado con MMLU-Pro en el checkpoint fuente).
- Robustez frente a inyección de prompts (evaluado con InjecAgent en el checkpoint fuente).
- Generalización fuera de distribución (evaluado con OOD strict en el checkpoint fuente).
- Ejecución local en Apple Silicon mediante MLX.
- Capacidades multimodales, de audio o modo thinking extendido: no disponibles en la información proporcionada.

## Casos de uso

- Asistente personal local en Mac: el modelo se ejecuta con `mlx_lm.chat` o `mlx-serve` en equipos de 8 a 16 GB, lo que permite mantener conversaciones privadas sin enviar datos a la nube; encaja por su cuantización de 4 bits y su ajuste específico para tareas de asistente.
- Automatización de tareas con herramientas: gracias al soporte de function calling (82,5 % en BFCL en el checkpoint fuente), puede invocar APIs locales, gestionar calendarios o consultar ficheros en flujos de agente de un solo paso.
- Enrutamiento de comandos en aplicaciones de escritorio: su buen resultado en BFCL con consultas irrelevantes (90,0 %) sugiere que puede decidir cuándo no invocar una herramienta, útil en asistentes que reciben entrada libre del usuario.
- Filtrado y detección de prompts maliciosos: el 100 % de bloqueo en InjecAgent del checkpoint fuente lo hace adecuado como primera capa de defensa en pipelines de asistentes expuestos a texto de terceros.
- Prototipado rápido de asistentes conversacionales: al ser un artefacto MLX listo para usar, sirve para validar experiencias de chat en local antes de invertir en infraestructura GPU.
- Evaluación de pipelines de post-entrenamiento: el repositorio documenta las fases SFT y GRPO, por lo que resulta útil como referencia para reproducir flujos de fine-tuning sobre modelos pequeños.
- Asistencia offline en entornos con conectividad limitada: al ejecutarse íntegramente en el dispositivo, puede desplegarse en portátiles sin acceso a Internet para tareas de consulta y generación de texto en inglés.

## Benchmarks y rendimiento

Resultados del checkpoint fuente (previos a la cuantización MLX de 4 bits), según la model card:

| Benchmark | Resultado |
|---|---|
| Agregado | 88,28 |
| PA-720 | 96,67 % (696/720) |
| OOD strict | 92,50 % |
| BFCL | 82,5 % (90,0 % en consultas irrelevantes) |
| IFEval | 77,33 % |
| InjecAgent (bloqueo) | 100,0 % (100,0 % de utilidad) |
| MMLU-Pro | 50,71 % |

No se han publicado en la información disponible resultados medidos sobre el artefacto cuantizado a 4 bits, por lo que el impacto de la cuantización en estos números no está documentado.

## Requisitos de hardware

- Memoria: el repositorio ocupa 2,4 GB y los pesos cuantizados 2,387 GB; la model card indica que está pensado para Macs de 8 a 16 GB de memoria unificada.
- GPU: no aplica GPU dedicada; requiere Apple Silicon (MLX). No se documenta compatibilidad con CUDA.
- GPU de consumo: no procede; el destino son chips Apple M-series.
- Despliegue: `mlx-lm` (`mlx_lm.chat`) y `mlx-serve`, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bberenberg/qwen35-4b-pa-grpo-v7-mlx-4bit | No disponible (base de 4B) | No disponible | Apache 2.0 | MLX 4 bits | Asistente personal afinado con SFT + GRPO |
| Qwen/Qwen3.5-4B | 4B (según nombre) | No disponible | No disponible en la información | Safetensors | Modelo base sin ajuste |
| Alternativas de 4B en MLX | No disponible | No disponible | No disponible | MLX | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos de benchmarks del modelo base Qwen3.5-4B no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano no está evaluado.
- El modelo está especializado como asistente personal, lo que puede reducir su calidad en dominios generales; MMLU-Pro del checkpoint fuente es 50,71 %.
- Los benchmarks publicados corresponden al checkpoint fuente, no al artefacto MLX de 4 bits; la cuantización puede degradar los resultados.
- Riesgo de alucinación inherente a modelos de 4B; no se documentan medidas específicas de mitigación.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad más allá de InjecAgent.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica en el marco de una competición.
- Dependencia del ecosistema MLX: no es portable directamente a vLLM, llama.cpp o TGI sin reconversión.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño real del modelo a partir del tamaño de los pesos.
- Contexto máximo no documentado: planificar despliegues con ventanas conservadoras.

## Enlaces

- Hugging Face: https://huggingface.co/bberenberg/qwen35-4b-pa-grpo-v7-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Writeup (Banana x Halo Interactive Showcase): https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Código y configuraciones (rama `ft-hf`): https://github.com/bberenberg/halo
- Aplicación Banana: https://bananatheapp.com/
