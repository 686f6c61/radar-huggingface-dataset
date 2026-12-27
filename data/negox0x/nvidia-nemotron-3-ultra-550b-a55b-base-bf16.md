# Negox0x/NVIDIA-Nemotron-3-Ultra-550B-A55B-Base-BF16

## Resumen

NVIDIA-Nemotron-3-Ultra-550B-A55B-Base-BF16 es un modelo de lenguaje de gran escala desarrollado por NVIDIA Corporation, publicado como pesos abiertos en el repositorio de Hugging Face del usuario Negox0x. Emplea una arquitectura híbrida Latent Mixture-of-Experts (LatentMoE) con capas intercaladas de Mamba-2 y MoE, además de capas de atención selectivas, y añade capas de Multi-Token Prediction (MTP) para acelerar la generación e incrementar la calidad. El modelo cuenta con 550.000 millones de parámetros totales y 55.000 millones de parámetros activos por token.

El modelo está pensado para cargas de trabajo de texto de alta exigencia: razonamiento, matemáticas, código, comprensión lectora y contextos muy largos (hasta 1M de tokens según los benchmarks RULER). Se entrenó con una receta NVFP4 para maximizar la eficiencia de cómputo y cubre 12 idiomas, entre ellos el español. Su relevancia actual radica en que combina pesos abiertos con licencia permisiva (OpenMDW-1.1) y un rendimiento competitivo frente a modelos comparables como DeepSeek-V3.2-Exp-Base, Mistral-Large-3-675B-Base-2512, Kimi-K2-Base y GLM-4.5-Base, con especial ventaja en contexto largo y matemáticas.

Nota: el recuento de parámetros del repositorio (550B) no está verificado por el propio repositorio de Hugging Face; los valores proceden de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Latent Mixture-of-Experts (LatentMoE) con capas intercaladas Mamba-2 y MoE, capas de atención selectivas y capas Multi-Token Prediction (MTP) |
| Parámetros totales | 550 000 millones (550B) |
| Parámetros activos | 55 000 millones (55B) |
| Longitud de contexto | Hasta 1M de tokens en evaluación RULER (no se indica máximo explícito en la model card) |
| Tipos de cuantización | No disponible (pesos publicados en BF16; receta de preentrenamiento NVFP4) |
| Idiomas soportados | Inglés, francés, español, italiano, alemán, portugués (brasileño), japonés, coreano, hindi, árabe, chino y hebreo |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | Safetensors (librería transformers, PyTorch) |

## Arquitectura y entrenamiento

Nemotron-3-Ultra-550B-A55B-Base emplea una arquitectura híbrida LatentMoE que intercala capas Mamba-2 y capas de Mixture-of-Experts, combinadas con un número reducido de capas de atención. Esta combinación permite mantener la eficiencia de inferencia de los modelos de espacio de estado (SSM) con la capacidad expresiva de los MoE. A diferencia de la variante Nano, la variante Ultra incorpora capas de Multi-Token Prediction (MTP), lo que facilita la decodificación especulativa y mejora la calidad de generación.

El preentrenamiento se realizó siguiendo una receta NVFP4 para maximizar la eficiencia computacional. La fecha de corte de los datos de preentrenamiento es septiembre de 2025, y el desarrollo del modelo se sitúa entre diciembre de 2025 y abril de 2026. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Los datasets de preentrenamiento están publicados en la colección de Hugging Face de NVIDIA. No consta en la model card información sobre cuantización GGUF ni sobre optimizaciones de atención lineal.

## Capacidades

- Generación de texto en 12 idiomas, con buen rendimiento multilingüe (MMLU Global Lite y MGSM destacados).
- Razonamiento de sentido común y comprensión lectora: ARC-Challenge 97,35; RACE 92,15; HellaSwag 90,51.
- Matemáticas: GSM8K 88,10 y MATH 82,00.
- Generación de código: HumanEval 83,84 y MBPP-Sanitized 85,97.
- Contexto largo: hasta 1M de tokens con RULER 1M de 76,83.
- Arquitectura MTP que permite decodificación especulativa (aceleración de generación).
- Capacidad potencial de fine-tuning y adaptación a tareas específicas (modelo base).
- No se indica en la model card soporte explícito de tool calling, agentes, visión o audio.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto muy largo (hasta 1M de tokens) para recuperar información de historiales extensos o bases de conocimiento.
- Generación de código en producción: HumanEval 83,84 y MBPP 85,97 lo hacen adecuado para asistencia en refactorización, generación de funciones y revisión de código.
- Análisis de documentos extensos: resúmenes y extracción de información de libros completos, informes legales o registros técnicos gracias a su ventana de contexto.
- Razonamiento matemático y científico: resolución de problemas paso a paso y tareas de ingeniería, con MATH 82,00 y GPQA 50,00.
- Búsqueda multilingüe y traducción: soporte de 12 idiomas con MMLU Global Lite 90,13 y MGSM 87,73.
- Sistemas de preguntas y respuestas sobre dominio: fine-tuning sobre el modelo base para pipeline de QA en un sector concreto.
- Investigación y benchmarking: base para experimentos de arquitectura MoE, SSM y MTP.
- Plataformas de agentes: aunque la model card no detalla tool calling, la arquitectura MTP y el contexto largo permiten integrarlo en flujos multi-paso.

## Benchmarks y rendimiento

| Tarea | Métrica | Nemotron-3-Ultra 550B-A55B | DeepSeek-V3.2 Exp-Base | Mistral-Large-3 675B-Base-2512 | Kimi-K2 Base | GLM-4.5 Base |
|---|---:|---:|---:|---:|---:|---:|
| MMLU | 5-shot, acc | **89,08** | 87,82 | 87,35 | 87,60 | 86,50 |
| MMLU-Pro | 5-shot, CoT EM | **79,07** | 63,26 | 67,42 | 69,15 | 65,78 |
| AGIEval-En | 3/5-shot, CoT EM | **78,73** | 70,13 | 69,30 | 72,55 | 70,06 |
| GPQA | 5-shot, CoT EM | **50,00** | 31,82 | 34,85 | 43,43 | 34,85 |
| GSM8K | 8-shot, CoT EM | 88,10 | 84,38 | **91,21** | 91,05 | 85,37 |
| MATH | 4-shot, EM | **82,00** | 60,12 | 62,88 | 68,40 | 57,58 |
| HumanEval | pass@1, n=32 | **83,84** | 61,85 | 66,71 | 78,20 | 78,16 |
| MBPP-Sanitized | pass@1, n=32 | **85,97** | 58,66 | 84,08 | 72,14 | 76,69 |
| ARC-Challenge | 25-shot, acc_norm | **97,35** | 95,22 | 97,27 | 95,82 | 96,59 |
| HellaSwag | 10-shot, acc_norm | 90,51 | 89,44 | 88,88 | **90,92** | 90,17 |
| OpenBookQA | 0-shot, acc_norm | 48,60 | 48,20 | **51,40** | 50,80 | 49,60 |
| PIQA | 0-shot, acc_norm | 83,79 | 85,09 | 84,82 | **85,47** | 85,09 |
| WinoGrande | 5-shot, acc | 79,32 | 83,43 | 82,08 | 84,21 | **85,24** |
| RACE | 0-shot, acc | 92,15 | 93,21 | **93,30** | 91,96 | 92,15 |
| MMLU Global Lite | 5-shot, avg | **90,13** | 85,59 | 87,34 | 85,63 | 85,81 |
| MGSM | 8-shot, native CoT avg | **87,73** | 82,33 | 82,93 | 85,20 | 81,27 |
| RULER 64K | 0-shot | **95,30** | 93,30 | 90,11 | 93,79 | 16,12 |
| RULER 128K | 0-shot | **92,49** | 91,88 | 55,77 | 88,61 | 0,00 |
| RULER 256K | 0-shot | **86,22** | -- | 35,50 | -- | -- |
| RULER 512K | 0-shot | **84,54** | -- | -- | -- | -- |
| RULER 1M | 0-shot | **76,83** | -- | -- | -- | -- |

Los resultados se obtuvieron con Nemo Evaluator SDK.

## Requisitos de hardware

- No se han publicado datos específicos de requisitos de VRAM en la información disponible.
- Los pesos en BF16 del repositorio ocupan 1121,1 GB, lo que supera con amplitud la VRAM de cualquier GPU de consumo; se requiere un clúster multinodo o sharding de pesos.
- GPU recomendadas: no disponibles explícitamente; por tamaño, se anticipan sistemas con múltiples NVIDIA H100/A100 de 80 GB o superiores (estimación no confirmada).
- Cabe en consumer GPU: no, dadas las dimensiones de los pesos (1121,1 GB en BF16).
- Opciones de despliegue: la model card indica únicamente transformers y PyTorch; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura MTP permite decodificación especulativa que puede reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Nemotron-3-Ultra 550B-A55B-Base | 550B | 55B | Hasta 1M (RULER) | 89,08 | 83,84 | OpenMDW-1.1 | Hugging Face (pesos BF16) |
| DeepSeek-V3.2-Exp-Base | No disponible | No disponible | 256K (RULER) | 87,82 | 61,85 | No disponible | Hugging Face |
| Mistral-Large-3 675B-Base-2512 | 675B | No disponible | 256K (RULER) | 87,35 | 66,71 | No disponible | Hugging Face |
| Kimi-K2 Base | No disponible | No disponible | 128K (RULER) | 87,60 | 78,20 | No disponible | Hugging Face |
| GLM-4.5 Base | No disponible | No disponible | 64K (RULER) | 86,50 | 78,16 | No disponible | Hugging Face |

Nemotron-3-Ultra lidera en MMLU, MMLU-Pro, MATH, HumanEval y contexto largo; Mistral-Large-3 gana en GSM8K y RACE; Kimi-K2 en HellaSwag y PIQA; GLM-4.5 en WinoGrande. No se detallan licencias ni parámetros activos de los modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; todo LLM entrenado con datos web presenta sesgos sociodemográficos y culturales.
- Riesgo de alucinación: presente, como en todos los modelos de este tipo; especialmente relevante en tareas de conocimiento factual sin verificación externa.
- Limitaciones de contexto: el rendimiento decae a 76,83 en RULER 1M frente a 95,30 en 64K.
- Limitaciones de idioma: los benchmarks muestran un buen rendimiento multilingüe, pero la model card no detalla cobertura por idioma.
- Licencia: OpenMDW-1.1 permite uso comercial y no comercial, pero debe revisarse el enlace de la licencia para condiciones concretas de atribución y redistribución.
- Pesos de 1121,1 GB: la inferencia requiere infraestructura de servidor; no es viable en portátiles ni estaciones de trabajo convencionales.
- La model card no describe tool calling ni uso agéntico, por lo que debe validarse antes de integrarlo en pipelines de agentes.
- El recuento de parámetros (550B/55B) procede de la model card y no está verificado por Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Negox0x/NVIDIA-Nemotron-3-Ultra-550B-A55B-Base-BF16
- Informe técnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Ultra-Technical-Report.pdf
- Colección de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Página web de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- DeepSeek-V3.2-Exp-Base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp-Base
- Mistral-Large-3-675B-Base-2512: https://huggingface.co/mistralai/Mistral-Large-3-675B-Base-2512
- Kimi-K2-Base: https://huggingface.co/moonshotai/Kimi-K2-Base
- GLM-4.5-Base: https://huggingface.co/zai-org/GLM-4.5-Base
- Nemo Evaluator SDK: https://github.com/ (URL incompleta en la model card)
