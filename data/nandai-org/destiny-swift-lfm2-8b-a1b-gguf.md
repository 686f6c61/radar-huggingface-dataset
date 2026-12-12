# nandai-org/Destiny-Swift-LFM2-8B-A1B-GGUF

## Resumen

Destiny Swift es una distribución GGUF cuantizada del modelo LiquidAI/LFM2-8B-A1B, publicada por nandai-org (Nandai Jewels) como el nivel de modelo local "instant-start" de su aplicación de escritorio Destiny para macOS en Apple Silicon. No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos de Liquid AI con cuantizaciones estándar GGUF (Q8_0, Q6_K y Q4_K_M) verificadas por SHA-256 y pensadas para ejecutarse en memoria unificada de Macs M1 o posteriores.

El modelo subyacente es un híbrido de tipo Mixture-of-Experts disperso con 8.339.930.560 parámetros totales y aproximadamente 1.500 millones de parámetros activos por token, lo que permite una decodificación rápida en hardware de consumo. Soporta ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español) y está orientado a generación de texto conversacional, resumen, extracción de datos estructurados y redacción multilingüe.

Su relevancia actual radica en la combinación de un MoE eficiente con empaquetado GGUF listo para inferencia local privada en macOS, con métricas de rendimiento verificadas por el autor (78,62 tok/s en flujo único sobre M4 Pro de 24 GB). La licencia es la LFM Open License v1.0, con uso comercial libre de regalías por debajo de los 10 millones de dólares de ingresos anuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mixture-of-Experts disperso (base LiquidAI/LFM2-8B-A1B) |
| Parámetros totales | 8.339.930.560 (8,3B) |
| Parámetros activos | ~1,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (8,26 GiB), Q6_K (6,38 GiB), Q4_K_M (4,70 GiB) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LFM2-8B-A1B de Liquid AI emplea una arquitectura híbrida con mezcla de expertos dispersa: de los 8,3B parámetros totales solo se activan aproximadamente 1,5B por token, lo que reduce el coste computacional de la decodificación manteniendo la capacidad del modelo completo. Esta distribución es la que permite alcanzar velocidades de decodificación altas en memoria unificada de Apple Silicon, donde el ancho de banda es el factor limitante.

Esta distribución concreta (Destiny Swift) no aporta entrenamiento adicional: es un reempaquetado de cuantización de los pesos originales de Liquid AI, sin modificaciones en los tensores neuronales más allá del empaquetado GGUF. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en ocho idiomas.
- Resumen y question-answering sobre documentos locales.
- Extracción de datos estructurados y preparación de JSON-LD / Schema.org.
- Redacción y refinado de texto (gramática, claridad, copia).
- Redacción multilingüe (en, ar, zh, fr, de, ja, ko, es).
- Investigación aumentada por recuperación (RAG) en local.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de escritorio privado en macOS: el modelo se ejecuta íntegramente en memoria unificada del Mac, sin login ni envío de datos a la nube, adecuado para prompts y documentos sensibles.
- Resumen de documentación financiera y macroeconómica: el autor lo orienta a sintetizar comunicados de BCE, BoC, BoE, RBA, Fed H.10, SEC EDGAR, Treasury, CFTC y EIA en flujos de investigación local.
- Redacción y corrección de textos: generación de copia limpia, refinado de gramática y claridad, y borradores de secciones para minisites estáticos.
- SEO y AEO: borrado rápido de metadatos a nivel de página, esquemas de encabezados semánticos y preparación de grafos JSON-LD.
- Extracción de datos estructurados de documentos: conversión de texto libre en campos estructurados para pipelines internos, gracias a su orientación conversacional y multilingüe.
- Redacción multilingüe: generación y traducción de borradores en ocho idiomas sin salir del equipo local.
- Investigación con RAG local: combinación con índices vectoriales en el propio Mac para responder preguntas sobre corpus privados con latencia baja.

## Benchmarks y rendimiento

El autor publica métricas de throughput de decodificación en Apple M4 Pro (24 GB de memoria unificada) con la cuantización Q8_0:

| Métrica | Valor |
|---|---|
| Throughput single-stream (c=1) | 78,62 tok/s |
| Throughput 8-stream paralelo (c=8) | 93,37 tok/s |
| Huella GUI de Destiny.app | ~399–421 MB |
| Pesos GGUF en MAP_SHARED (dirty) | 0 B |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8 GB para Q4_K_M, 16 GB para Q6_K, 16–24 GB para Q8_0.
- GPU recomendadas: Apple Silicon M1 o posterior; el autor reporta métricas verificadas en M4 Pro de 24 GB.
- Compatibilidad con GPU de consumo NVIDIA: no disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF; la distribución está empaquetada para la app Destiny en macOS y expone mirrors CDN propios.
- Latencia y throughput: 78,62 tok/s en flujo único y 93,37 tok/s en batch de 8 sobre M4 Pro con Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Destiny Swift (LFM2-8B-A1B GGUF) | 8,3B | ~1,5B | no disponible | LFM Open License v1.0 | GGUF |
| LiquidAI/LFM2-8B-A1B (original) | 8,3B | ~1,5B | no disponible | LFM Open License v1.0 | safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización del modelo base: no incorpora fine-tuning propio ni mejoras de calidad respecto a LiquidAI/LFM2-8B-A1B.
- Riesgo de alucinación inherente a modelos generativos; el autor no documenta mitigaciones específicas.
- No se han publicado evaluaciones de sesgo en la información disponible.
- Longitud de contexto no documentada en esta ficha; conviene verificar la model card del modelo base antes de usarlo en producción.
- La licencia LFM Open License v1.0 permite uso comercial libre de regalías solo por debajo de 10 millones de dólares de ingresos anuales; por encima se requiere licencia adicional.
- El empaquetado está orientado a macOS/Apple Silicon; el soporte en otras plataformas depende de motores GGUF genéricos y no está validado por el autor.
- Las métricas de throughput publicadas son del autor y corresponden a un hardware concreto (M4 Pro 24 GB); no deben extrapolarse sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/nandai-org/Destiny-Swift-LFM2-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-8B-A1B
- Licencia: https://huggingface.co/nandai-org/Destiny-Swift-LFM2-8B-A1B-GGUF/blob/main/LICENSE
- Sitio del autor: https://nandai.org
- Descarga de la app: https://nandai.org/download
- Calculadora de memoria unificada: https://nandai.org/tools/gguf-vram-calculator
- Manifiesto de modelos: https://models.nandai.org/v1/models-manifest.json
- Zenodo DOI 1: https://doi.org/10.5281/zenodo.24711716
- Zenodo DOI 2: https://doi.org/10.5281/zenodo.24711718
- Zenodo DOI 3: https://doi.org/10.5281/zenodo.24712377
- Zenodo DOI 4: https://doi.org/10.5281/zenodo.24712381
- X del autor: https://x.com/nandaiorg
