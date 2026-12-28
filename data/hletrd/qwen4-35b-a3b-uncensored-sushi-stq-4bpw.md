# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw es una cuantización de 4 bits por peso (4bpw) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario hletrd. Se trata de un modelo MoE (Mixture of Experts) multimodal de tipo image-text-to-text, con 35.000 millones de parámetros totales y 3.000 millones activos por token, cuantizado específicamente para Apple Silicon mediante el formato STQ de la herramienta sushi (versión 1.9.2 o superior).

El modelo combina tres componentes técnicos: un tronco cuantizado en 8 bits/STQ de 3,15 GiB, un borrador MTP (Multi-Token Prediction) de 387,8 MiB para decodificación especulativa y una torre de visión en BF16. Además, incorpora una tabla n-gram de PLE en BF16 transmitida por streaming de 38,15 GiB, lo que permite ejecutar inferencia en memoria unificada de Apple Silicon sin cargar todos los pesos de golpe.

La variante "Uncensored" aplica abliteración (ortogonalización direccional de rango 3 sobre las capas 14-39) para reducir drásticamente los rechazos del modelo, manteniendo prácticamente intactas las capacidades del modelo original según las métricas publicadas por el autor (MMLU 82,29% frente a 82,45% del original).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención lineal y dispersa híbrida, codificador de visión, tabla n-gram de PLE y borrador MTP |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (según la model card del modelo base) |
| Tipos de cuantizacion | STQ 4bpw (8-bit/STQ trunk), BF16 vision tower, BF16 PLE table |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato STQ/sushi) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B se basa en una arquitectura MoE que combina atención lineal y atención dispersa híbrida, diseño orientado a la eficiencia en secuencias largas, con una ventana de contexto nativa de 1.000.000 tokens y una huella de caché reducida. El modelo incopora una tabla de n-gram embeddings (PLE) de 20B parámetros que mejora la calidad sin coste computacional adicional en memoria de acelerador, y un módulo MTP de 2B parámetros que actúa como borrador para decodificación especulativa.

La información proporcionada no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base, pero sí indica que se trata de un modelo causal de lenguaje con codificador de visión, entrenado en fase de pre-entrenamiento y post-entrenamiento. La versión publicada por hletrd aplica abliteración mediante ortogonalización direccional de rango 3 sobre las capas 14-39 (embeddings, capas 0-13, tabla PLE y torre de visión sin tocar), lo que reduce la tasa de rechazo en HarmBench-200 del 97,5% al 7,5%, y en Alpaca-200 del 0,5% al 0,0%.

## Capacidades

- Generación de texto y razonamiento multi-turno con capacidad multimodal (image-text-to-text).
- Conversación con contexto extendido y modo de razonamiento ("thinking mode", con etiquetas think) según la model card del modelo base.
- Soporte de tool calling y function calling (según la documentación del modelo base, que menciona herramientas integradas y capacidades agénticas de largo horizonte).
- Capacidades de codificación, matemáticas y desarrollo frontend/3D según los highlights del modelo base.
- Multilingüismo: no disponible (no se especifica en la información proporcionada).
- Visión: sí, incluye torre de visión en BF16.
- Decodificación especulativa mediante borrador MTP.
- Abliteración: modelo modificado para reducir rechazos en contenido sensible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.000.000 tokens, lo que permite mantener historiales extensos de interacción sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de código que ejecutan herramientas externas.
- Inferencia local en Apple Silicon: el formato STQ y el soporte de sushi permiten ejecutar el modelo en equipos Mac con 32 GB o más de memoria unificada, con la tabla n-gram en streaming para reducir la presión de memoria.
- Investigación en seguridad de modelos: la variante abliterada permite estudiar el comportamiento de modelos sin rechazos para análisis de sesgos y evaluación de alineación.
- Aplicaciones multimodales: al ser image-text-to-text, puede procesar imágenes junto con texto para tareas de descripción, extracción de información o QA visual.
- Agentes de razonamiento de largo horizonte: el contexto de 1M tokens y las capacidades de "long-horizon agentic" lo hacen adecuado para tareas multi-paso que requieren mantener estado durante largas cadenas de acciones.
- Prototipado en entornos con memoria limitada: el tronco cuantizado de 3,15 GiB y los 18,67 GiB de GPU permiten desplegar un modelo de 35B en hardware de consumo (Apple Silicon) donde el BF16 no cabría.

## Benchmarks y rendimiento

Los benchmarks de capacidad se midieron sobre el modelo BF16, no sobre los archivos cuantizados de este repositorio (thinking off):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45% | 96,21% | 72,53% | 85,25% | 80,41% |
| Uncensored | 82,29% | 95,15% | 72,70% | 85,12% | 80,59% |

Además, el autor publica métricas de fidelidad de la cuantización STQ 4bpw frente al BF16 abliterado (contexto 512):

| Tier | Expertos enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| STQ 4bpw | 16,26 GB | 0,045474 | 0,056382 / 90,01% | 0,027473 / 92,50% | 0,052567 / 87,66% |

El autor indica que este tier está por debajo de 4,5 bpw y está pensado para entornos con memoria limitada. Los benchmarks de MTP se encuentran en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB o más en Apple Silicon (18,7 GiB de pesos GPU más 38,1 GiB de tabla n-gram transmitida por streaming; total 56,82 GiB en disco).
- VRAM: 18,67 GiB para los pesos GPU; la tabla PLE (38,15 GiB) se carga por streaming, por lo que no requiere estar residente en memoria.
- GPU recomendadas: Apple Silicon con Metal y sushi 1.9.2+. No se proporcionan recomendaciones para GPU NVIDIA/AMD en la información disponible.
- Compatibilidad con GPU de consumo: sí, en Apple Silicon con 32 GB o más de memoria unificada; no se indica compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: sushi (`sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw`). El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero los archivos STQ de este repositorio están pensados para sushi.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Hugging Face (hletrd) |
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Hugging Face (hletrd) |

El modelo base Qwen4-35B-A3B y la versión BF16 abliterada son las alternativas directas. La diferencia principal es el formato de cuantización y la orientación a Apple Silicon. No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina机制 de rechazo y puede aumentar la generación de contenido dañino o sensible; no es adecuado para aplicaciones de producción que requieran filtros de seguridad integrados.
- El modelo está cuantizado a 4bpw, lo que introduce pérdida de precisión respecto al BF16 (KL media de 0,045474); el autor lo recomienda solo para entornos con memoria limitada.
- La tabla n-gram de 38,15 GiB requiere streaming, lo que puede añadir latencia y complejidad operativa en despliegues.
- Los benchmarks publicados se midieron sobre el modelo BF16, no sobre esta cuantización concreta.
- No se especifican los idiomas soportados ni sesgos conocidos del modelo base.
- El repo tiene 61,0 GB, lo que requiere espacio en disco considerable.
- La licencia Apache 2.0 permite uso comercial, pero la modificación de abliteración puede tener implicaciones legales o éticas según el uso previsto.
- El modelo base está marcado como "post-trained" y la información sobre datos de entrenamiento no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16 abliterada: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- BENCHMARKS.md: ./BENCHMARKS.md
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
