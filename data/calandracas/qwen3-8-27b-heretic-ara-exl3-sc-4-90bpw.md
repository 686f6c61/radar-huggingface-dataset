# Calandracas/Qwen3.8-27B-heretic-ara-exl3-SC-4.90bpw

## Resumen

Qwen3.8-27B-heretic-ara-exl3-SC-4.90bpw es una cuantización EXL3 de 4,90 bits por peso (bpw) del modelo Qwen3.8-27B-heretic-ara, una variante "abliterated" (decensurada) del Qwen3.8-27B de Alibaba. El autor de esta conversión es el usuario Calandracas, que aplica el pipeline de auto-calibración (SC) de ExLlamaV3 sobre la variante ARA publicada por Trohrbaugh. El objetivo es doble: por un lado, reducir el peso del modelo original de 27B a un formato de 4 bits que quepa en GPUs de consumo; por otro, eliminar los mecanismos de rechazo del modelo base mediante la técnica Arbitrary-Rank Ablation (ARA).

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parámetros con arquitectura híbrida: combina capas de atención lineal Gated DeltaNet con capas de atención completa (Gated Attention), en un layout de 16 bloques que alternan ambos tipos. Incorpora además un codificador de visión nativo (es un modelo image-text-to-text) y una cabeza de predicción multi-token (MTP). El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000.

La relevancia de esta ficha radica en que documenta una conversión de cuantización concreta, con métricas de calidad medidas (KLD frente al modelo en bf16) y un proceso de abliteración con parámetros reproducibles. No es un modelo oficial de Qwen, sino un artefacto de la comunidad orientado a despliegues en hardware AMD con ExLlamaV3 (TabbyAPI), y su licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido con vision encoder: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); MTP head |
| Parametros totales | 27B (modelo base); 9.953.637.616 parametros almacenados en safetensors (pesos cuantizados, no equivalentes a parametros densos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 tokens |
| Tipos de cuantizacion | EXL3 auto-calibrada (SC) a 4,90 bpw medios; tensores a 4, 6 u 8 bits (lm_head a 8 bpw, MTP a 4 bpw, vision tower y embeddings en bf16) |
| Idiomas soportados | No disponibles en la informacion proporcionada (la calibracion uso un trace de 19 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, compatible con ExLlamaV3; no compatible con transformers estandar pese al tag de libreria) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de atención: 64 capas organizadas en 16 bloques de cuatro capas cada uno, donde tres capas usan Gated DeltaNet (atención lineal con 48 cabezas para V y 16 para QK, dimensión de cabeza 128) y una capa usa Gated Attention completa (24 cabezas Q, 4 cabezas KV, dimensión 256, RoPE de 64 dimensiones). La dimensión oculta es 5120 y la FFN intermedia es 17.408. El vocabulario es de 248.320 tokens (padded). Se entrenó con predicción multi-token (MTP) en varios pasos, lo que permite decodificación especulativa nativa y acelera la generación.

Sobre el modelo base, el autor aplicó la técnica ARA (Arbitrary-Rank Ablation) mediante un fork personalizado de Heretic v1.2.0, con ablación entre las capas 26 y 56, pesos de preservación de comportamiento bueno de 0,9432, de estímulo de comportamiento malo de 0,0009 y de sobrecorrección de 0,5038, con 10 vecinos. Posteriormente aplicó el pipeline SC de ExLlamaV3: `sc_trace`, `sc_rfn_probe`, `sc_measure --shaped`, `sc_optimize` y `convert -rcp -cd`. La calibración se hizo sobre un trace auto-generado de ~726.000 tokens de salida conversacional y de razonamiento del propio modelo en 19 idiomas, en lugar del corpus web por defecto. La asignación de bits por tensor se resolvió como una optimización greedy exacta con presupuesto de 4,5 bpw, y luego se promovieron 5 tensores de K=6 para mantener los kernels rápidos (solo tasas 4, 6 u 8 bits).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activado por defecto y control flexible (`reasoning_effort`, `preserve_thinking`).
- Comprensión de imágenes y vídeos de forma nativa (modelo vision-language), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Generación y edición de código, con mejoras declaradas en tareas de programación y trabajo profesional.
- Ejecución de agentes autónomos y tareas de horizonte largo, con manejo de retroalimentación del entorno.
- Soporte de tool calling / function calling y de harnesses de desarrollo populares (según la model card del modelo base).
- Capacidades multilingües (el trace de calibración cubre 19 idiomas; la lista oficial de idiomas no está disponible).
- Decodificación especulativa mediante la cabeza MTP entrenada.
- Capacidad de rechazo eliminada por abliteración: 0/100 rechazos frente a 99/100 del modelo original.

## Casos de uso

- Asistencia conversacional sin restricciones de contenido: el proceso de abliteración elimina los rechazos (0/100), lo que lo hace adecuado para investigación sobre alineación, red teaming y estudios de comportamiento de modelos decensurados.
- Procesamiento de documentos largos con imágenes: gracias a los 262.144 tokens de contexto nativo y al codificador de visión, puede analizar informes, contratos o papers con figuras y tablas en una sola pasada.
- Análisis de vídeo de larga duración: la comprensión nativa de vídeo permite resumir o extraer información de grabaciones de hasta una hora, útil en auditoría de reuniones o monitorización.
- Agentes autónomos de horizonte largo: el modelo base está optimizado para planificación autónoma y manejo de feedback del entorno, por lo que encaja en pipelines de automatización de tareas multi-paso con tool calling.
- Generación de código en producción: puede integrarse en pipelines de CI/CD o asistentes de IDE que requieran contexto largo de repositorio y razonamiento sobre múltiples archivos.
- Despliegue en hardware AMD de consumo/prosumer: al estar en formato EXL3 con tasas de tensor 4/6 bits, se ejecuta en ExLlamaV3 y TabbyAPI sobre GPUs como la RX 7900 XTX, con más de 90 tok/s medidos con MTP=4 en 2× RX 7900 XTX.
- Investigación sobre cuantización: sirve como referencia reproducible de cuantización auto-calibrada, con métricas KLD publicadas y pipeline documentado.

## Benchmarks y rendimiento

Calidad de cuantización (KLD frente al modelo en bf16, 6×1024 tokens del trace in-domain):

| Cuantizacion | KLD medio |
|---|---|
| EXL3 uniforme 4,5 bpw (ends-first) | 0,018280 |
| SC 4,50 bpw (antes de la promocion K=5→6) | 0,005923 |
| SC 4,90 bpw (este repo) | 0,004659 |

Rendimiento de la abliteración:

| Metrica | Este modelo | Qwen/Qwen3.8-27B original |
|---|---|---|
| Divergencia KL | 0,0535 | 0 (por definicion) |
| Rechazos | 0/100 | 99/100 |

Rendimiento de inferencia: más de 90 tok/s con MTP=4 en 2× RX 7900 XTX (dato del autor).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este artefacto cuantizado.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 19,9 GB en disco; en inferencia EXL3 a 4,90 bpw se necesita aproximadamente esa cifra más overhead de contexto KV. Con contexto largo (262K tokens) el consumo de KV crece de forma significativa y puede requerir múltiples GPUs o cuantización del KV cache.
- GPUs recomendadas: el autor reporta 2× RX 7900 XTX (48 GB combinados) para más de 90 tok/s con MTP=4. En el ecosistema NVIDIA, una RTX 4090 (24 GB) queda justa para el modelo solo, y una A100 40/80 GB o H100 ofrecen margen para contexto extendido.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más con contexto moderado; para contexto completo se recomienda 48 GB o más.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (soporte nativo del formato EXL3); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI en este formato, aunque el modelo base sí lo es en su formato original.
- Latencia y throughput: más de 90 tok/s medidos en 2× RX 7900 XTX con MTP=4; no hay datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B-heretic-ara EXL3 SC 4.90bpw) | 27B (9,95B almacenados) | 262K (hasta 1M) | Apache 2.0 | EXL3 safetensors | Abliterado, calibracion SC, KLD 0,004659 |
| Qwen/Qwen3.8-27B | 27B | 262K (hasta 1M) | Apache 2.0 | safetensors bf16 | Modelo base oficial, con rechazos (99/100) |
| Trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | 262K (hasta 1M) | Apache 2.0 | safetensors bf16 | Variante abliterada sin cuantizar, predecesora directa |
| EXL3 uniforme 4,5 bpw del mismo modelo | 27B | 262K | Apache 2.0 | EXL3 | Referencia de cuantizacion, KLD 0,018280 |

No se dispone de datos de benchmarks comparativos estándar entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo decensurado: la abliteración elimina los rechazos, por lo que puede generar contenido inapropiado, ofensivo o peligroso; no es apto para aplicaciones de cara al público sin filtros adicionales.
- La divergencia KL de 0,0535 respecto al original indica que la abliteración altera la distribución de salida de forma medible; puede degradar ligeramente capacidades en tareas sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo de pensamiento activado por defecto puede incrementar la latencia y el consumo de tokens.
- El formato EXL3 solo es compatible con ExLlamaV3 y TabbyAPI; no funciona con transformers estándar, vLLM, llama.cpp ni Ollama pese al tag `transformers` del repo.
- El contexto completo de 262K-1M exige hardware significativo; en GPUs de consumo el contexto práctico es mucho menor.
- La lista oficial de idiomas no está disponible; aunque la calibración cubrió 19 idiomas, no se garantiza un rendimiento uniforme en todos ellos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado; el cumplimiento normativo recae en el desplegador.
- El número de descargas (47) y likes (0) indica poca validación comunitaria; conviene evaluar el modelo en el caso de uso concreto antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Calandracas/Qwen3.8-27B-heretic-ara-exl3-SC-4.90bpw
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante abliterada sin cuantizar: https://huggingface.co/Trohrbaugh/Qwen3.8-27B-heretic-ara
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Fork de Heretic usado: https://github.com/timrohrbaugh/heretic
- Pull request de ARA: https://github.com/p-e-w/heretic/pull/211
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview de Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
