# AMAImedia/Ling3.2-air-FP8-GGUF

## Resumen

Ling3.2-air-FP8-GGUF es una cuantización en formato GGUF y precisión FP8 del modelo Ling-3.2-air, publicada por AMAImedia a partir de los pesos originales de inclusionAI y de la cuantización intermedia de bartowski. El modelo base es un MoE híbrido de 124.000 millones de parámetros totales con 5,5 mil millones activos por token, diseñado para razonamiento, automatización de flujos de trabajo y análisis de documentos profesionales.

La relevancia de esta ficha radica en que ofrece una versión cuantizada en FP8 con calibración imatrix, pensada para despliegues en servidores con GPU de gran memoria que necesitan reducir el peso del modelo manteniendo la calidad del original. El modelo base declara capacidades multimodales nativas (hereda la arquitectura de Ling-3.0-flash-VL), soporte de decodificación especulativa MTP (NEXTN) y una ventana de contexto de 256K tokens.

El repositorio tiene un tamaño de 263,8 GB y acumula 12.338 descargas. La licencia es MIT, lo que facilita su uso comercial, aunque conviene revisar las condiciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con capas linear (KDA) y Gated MLA (5:1) |
| Parametros totales | 124B |
| Parametros activos | 5,5B |
| Longitud de contexto | 256K tokens (262.144) |
| Tipos de cuantizacion | FP8 con imatrix (este repo); GGUF de bartowski como base |
| Idiomas soportados | zh, en, ru, vi, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | MIT |
| Formato de pesos | GGUF, safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air emplea una arquitectura MoE híbrida con 35 capas KDA (atención linear) y 7 capas Gated MLA en proporción 5:1, más 2 capas densas. Cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, con 32 cabezas de atención, tamaño oculto de 2560, tamaño intermedio de experto de 768, tamaño intermedio denso de 6144 y vocabulario de 157.184 tokens.

La model card menciona soporte de decodificación especulativa MTP (NEXTN) en SGLang, parsers automáticos de razonamiento y de tool calling (resueltos a `ling3` desde la plantilla de chat), y etiquetas think para el modo de razonamiento. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento (etiquetas think).
- Capacidades multimodales nativas heredadas de la arquitectura Ling-3.0-flash-VL.
- Soporte de tool calling y function calling con parser automático.
- Soporte de agentes y automatización de flujos de trabajo.
- Capacidades multilingües en 29 idiomas, incluidos español, inglés, chino, ruso, japonés, árabe y coreano.
- Análisis de documentos profesionales y trabajo legal (evaluado en Harvey LAB-AA).
- Análisis cuantitativo de datos.
- Tareas en terminal (evaluado en Terminal-Bench 4.0).
- Decodificación especulativa MTP (NEXTN) para acelerar la inferencia.

## Casos de uso

- Automatización de flujos de trabajo profesionales: el modelo obtiene un 61% en AutomationBench-AA, lo que lo hace adecuado para orquestar tareas multi-paso con tool calling en pipelines de negocio.
- Análisis de documentos legales: con un 87,7% de tasa de aprobación de criterios en Harvey LAB-AA v1.1, puede asistir en revisión de contratos y extracción de cláusulas, aunque con control humano por la tasa de alucinación material.
- Procesamiento de documentos financieros y PDF: el incremento del 8,4% al 16% en la tasa all-pass de GDP.pdf lo sitúa como candidato para extracción y razonamiento sobre informes financieros.
- Agentes de terminal y automatización de sistemas: con un 27% de tasa de aprobación en Terminal-Bench 4.0, puede integrarse en agentes que ejecutan comandos y scripts.
- Atención al cliente multilingüe: los 29 idiomas soportados y la ventana de 256K tokens permiten conversaciones multi-turno con contexto extenso en distintos mercados.
- Generación y revisión de código asistida: el soporte de tool calling y el modo de razonamiento lo hacen utilizable en pipelines de CI/CD para revisión automática y generación de parches.
- Doblaje y automatización multilingüe: el autor lo publica en el marco de su plataforma NOESIS de doblaje multilingüe, por lo que encaja en flujos de traducción y adaptación de contenido.

## Benchmarks y rendimiento

| Benchmark | Ling-3.2-air |
|---|---|
| AutomationBench-AA | 61% (antes 15,7%) |
| GDP.pdf all-pass | 16% (antes 8,4%) |
| AA-Briefcase v1.1 (Elo) | 1340 (antes 987, +353) |
| Terminal-Bench 4.0 | 27% (antes 0%) |
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| Harvey LAB-AA v1.1 (criterios) | 87,7% |
| Harvey LAB-AA v1.1 all-pass (sin check de alucinación) | 8,3% |
| Harvey LAB-AA v1.1 all-pass (con check de alucinación) | 0,8% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 263,8 GB en FP8, por lo que la inferencia completa requiere múltiples GPU de gran memoria.
- GPU recomendadas: la model card indica 4 GPU de clase 141 GB (H20-3e o H200) o nodos Blackwell de 4 GPU (B300 / GB300) para contexto de 256K con tensor parallelism 4.
- En tarjetas de 80 GB (H100 / H800) se recomienda escalar a `--tp 8`.
- No cabe en GPU de consumo (RTX 4090, RTX 3060) en su configuración completa; sería necesario recurrir a cuantizaciones GGUF de menor precisión del repositorio base de bartowski.
- Opciones de despliegue: SGLang (recomendado, con imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`), y formatos GGUF compatibles con llama.cpp/Ollama según el repositorio base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-air (FP8 GGUF) | 124B totales / 5,5B activos | 256K | MIT | Hugging Face (este repo) |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |
| Ling-3.2-air (original) | 124B totales / 5,5B activos | 256K | MIT | Hugging Face (inclusionAI) |
| Ling-3.2-air-GGUF (bartowski) | 124B totales / 5,5B activos | 256K | MIT | Hugging Face (bartowski) |

No se dispone de datos comparativos de rendimiento frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación material: en Harvey LAB-AA v1.1 la tasa all-pass cae del 8,3% al 0,8% tras el check de alucinación, lo que indica una tendencia significativa a inventar material en tareas legales.
- El modelo es una cuantización de terceros (AMAImedia sobre bartowski), por lo que puede introducir degradaciones respecto al original en FP8/BF16.
- El repositorio ocupa 263,8 GB, lo que exige infraestructura de servidor; no es desplegable en hardware de consumo.
- Licencia MIT declarada, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.2-air antes de uso comercial.
- No se han publicado datos de sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad en la información disponible.
- El soporte multimodal se hereda de la arquitectura, pero esta ficha no detalla el pipeline de visión ni sus limitaciones.
- La model card incluye avisos y llamadas a donaciones del autor de la cuantización; no afectan al uso técnico pero deben tenerse en cuenta al evaluar la procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Ling3.2-air-FP8-GGUF
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantización GGUF base: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- X (Twitter) del autor: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/djbionicl
