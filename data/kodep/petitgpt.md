# Kodep/petitgpt

## Resumen

PetitGPT es un modelo de lenguaje de 124,6 millones de parámetros entrenado desde cero por Yang Qi (publicado bajo el usuario Kodep en Hugging Face). El objetivo del proyecto es estudiar el entrenamiento eficiente de modelos pequeños en una única GPU de consumo (NVIDIA RTX 4090), procesando aproximadamente 13.000 millones de posiciones de entrada durante el preentrenamiento. El checkpoint publicado, denominado alpha075, forma parte de la release de investigación research-v1 e incluye un tokenizador propio, la configuración del modelo y una implementación de inferencia nativa en PyTorch.

El modelo emplea una arquitectura transformer con atención de consultas agrupadas (GQA) y se distribuye en formato safetensors con licencia Apache 2.0. Está orientado exclusivamente al inglés y su pipeline es la generación de texto. Su relevancia radica en que documenta de forma reproducible el ciclo completo de preentrenamiento y ajuste supervisado (SFT) sobre corpus abiertos como SmolLM-Corpus, DCLM-EDU, FineWiki, FinePhrase, Dolmino-Mix y Stack v2 filtrado, además de aplicar interpolación de modelos entre checkpoints.

Es un artefacto de investigación más que un modelo listo para producción: la compatibilidad se limita a una CLI nativa con CUDA, sin ruta de carga mediante AutoModel de Transformers y sin soporte implementado ni validado para GGUF, ONNX, vLLM, llama.cpp ni inferencia en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con GQA (atención de consultas agrupadas) |
| Parámetros totales | 124.635.456 (124,6 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se documenta evaluación e inferencia en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (implementación de inferencia nativa en PyTorch) |

## Arquitectura y entrenamiento

PetitGPT es un transformer decoder-only entrenado desde cero con atención de consultas agrupadas (GQA), una técnica que reduce el número de cabezas de clave y valor para disminuir el coste de memoria y cómputo del caché KV. El entrenamiento se realizó en una única NVIDIA RTX 4090 y procesó aproximadamente 13.000 millones de posiciones de entrada durante la fase de preentrenamiento. El pipeline se divide en preentrenamiento y ajuste supervisado (SFT), con interpolación de modelos (model interpolation) entre checkpoints como técnica de post-entrenamiento.

Los datos de entrenamiento provienen de corpus abiertos: SmolLM-Corpus, DCLM-EDU, FineWiki, FinePhrase, Dolmino-Mix-1124, Stack v2 filtrado por calidad educativa (stackv2_edu_filtered) y SmolTalk para la fase de SFT. El repositorio incluye el tokenizador personalizado, la configuración del modelo y un evaluador propio compatible con el protocolo de tareas de evaluación estándar, que el informe técnico describe explícitamente como distinto de una ejecución instalada de lm-evaluation-harness. No se han publicado datos sobre el número exacto de tokens de cada subconjunto, la composición porcentual del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con un modelo de 124,6 M de parámetros.
- Evaluación de opciones múltiples mediante probabilidad zero-shot (protocolo de likelihood con FP32 congelado).
- Seguimiento de instrucciones básico mediante plantilla de chat nativa, medido con IFEval en modo greedy y con un máximo de 1280 tokens nuevos.
- Razonamiento elemental y sentido común a escala reducida, reflejado en los resultados de ARC-Easy, PIQA, ARC-Challenge y HellaSwag.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre entrenamiento eficiente: el modelo sirve como referencia reproducible para estudiar el coste y las curvas de aprendizaje de un transformer de 124,6 M entrenado en una sola RTX 4090 con unos 13.000 millones de posiciones de entrada.
- Estudio de post-entrenamiento: permite analizar el efecto de la interpolación de modelos y del SFT sobre checkpoints intermedios, comparando el checkpoint alpha075 con versiones previas.
- Evaluación de protocolos de benchmark: el evaluador nativo compatible con el protocolo de tareas permite reproducir métricas de opción múltiple en FP32 y contrastarlas con implementaciones externas.
- Experimentos de tokenización: al incluir un tokenizador propio, se puede usar para medir el impacto del vocabulario y de la tokenización en modelos de tamaño reducido.
- Docencia y formación: adecuado para explicar de principio a fin el ciclo de preentrenamiento, SFT y evaluación sin requerir infraestructura de clúster.
- Pruebas de seguimiento de instrucciones a pequeña escala: con IFEval como referencia (17,19 % de precisión estricta a nivel de prompt), sirve para calibrar expectativas sobre modelos de menos de 200 M de parámetros.
- No es adecuado para atención al cliente, generación de código en producción ni pipelines de CI/CD, dado que no implementa tool calling, no tiene ruta de carga estándar en Transformers y no soporta despliegue en vLLM ni llama.cpp.

## Benchmarks y rendimiento

Resultados declarados por el autor (checkpoint petitgpt-alpha075, métricas no verificadas, evaluador nativo compatible con el protocolo, no una ejecución de lm-evaluation-harness):

| Benchmark | Métrica | Valor |
|---|---|---|
| ARC-Easy (test) | accuracy (zero-shot likelihood, FP32) | 57,74 |
| ARC-Easy (test) | accuracy normalizada (zero-shot likelihood, FP32) | 52,36 |
| PIQA (validation) | accuracy (zero-shot likelihood, FP32) | 63,49 |
| PIQA (validation) | accuracy normalizada (zero-shot likelihood, FP32) | 62,30 |
| ARC-Challenge (test) | accuracy (zero-shot likelihood, FP32) | 28,16 |
| ARC-Challenge (test) | accuracy normalizada (protocolo del proyecto, FP32) | 32,68 |
| HellaSwag (validation) | accuracy (zero-shot likelihood, FP32) | 31,28 |
| HellaSwag (validation) | accuracy normalizada (protocolo del proyecto, FP32) | 35,60 |
| IFEval (train) | prompt-level strict accuracy (plantilla nativa, greedy, max_new_tokens=1280) | 17,19 |
| IFEval (train) | instruction-level strict accuracy | 28,54 |
| IFEval (train) | prompt-level loose accuracy | 17,74 |
| IFEval (train) | instruction-level loose accuracy | 29,98 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 0,5 GB solo para pesos (124,6 M × 4 bytes), más el caché KV y activaciones; el tamaño del repositorio es de 1,0 GB. No se dispone de estimaciones oficiales para cuantizaciones de 8 o 4 bits.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX 4090; para inferencia basta una GPU CUDA de gama media, aunque el autor no publica requisitos mínimos.
- Cabe en GPU de consumo: sí, el modelo se entrenó en una RTX 4090 y sus pesos en FP32 ocupan menos de 1 GB.
- Opciones de despliegue: únicamente la CLI nativa en PyTorch con CUDA incluida en el repositorio. No están implementados ni validados GGUF, ONNX, vLLM, llama.cpp, Ollama, TGI ni inferencia en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia de categoría, los modelos de menos de 200 M de parámetros más habituales son SmolLM-135M (HuggingFaceTB) o Qwen2.5-0.5B, pero no se dispone de datos de comparación directa con PetitGPT en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PetitGPT (alpha075) | 124,6 M | No disponible | Apache 2.0 | safetensors + CLI nativa CUDA |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento con corpus web abiertos (FineWiki, FinePhrase, DCLM-EDU, Stack v2) implica los sesgos habituales de esos datos.
- Riesgo de alucinación: alto en proporción al tamaño; con 124,6 M de parámetros y resultados de HellaSwag de 31,28 % de accuracy, la fiabilidad factual es limitada.
- Limitaciones de contexto e idioma: solo inglés y longitud de contexto no disponible; no apto para tareas multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Caveats de producción: la CLI requiere GPU CUDA; no hay ruta de carga con AutoModel de Transformers; GGUF, ONNX, vLLM, llama.cpp y la inferencia en CPU no están implementados ni validados. Los benchmarks declarados no están verificados y provienen de un evaluador propio, no de lm-evaluation-harness.
- El checkpoint publicado es alpha075, una versión intermedia de la release research-v1, no un modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/Kodep/petitgpt
- Repositorio GitHub: https://github.com/yangqi0/petitgpt
- Informe técnico: https://github.com/yangqi0/petitgpt/blob/53a5bb33052fa8092987eacc1047e040a7c5ce30/docs/petitgpt-v1/TECHNICAL_REPORT.md
- Sección de evaluación de opción múltiple: https://github.com/yangqi0/petitgpt/blob/53a5bb33052fa8092987eacc1047e040a7c5ce30/docs/petitgpt-v1/TECHNICAL_REPORT.md#81-public-multiple-choice-likelihood-frozen-fp32
- Sección de IFEval: https://github.com/yangqi0/petitgpt/blob/53a5bb33052fa8092987eacc1047e040a7c5ce30/docs/petitgpt-v1/TECHNICAL_REPORT.md#84-ifeval-instruction-following
- Guía de ejecución: RUN_GUIDE.md (en el repositorio de Hugging Face)
- Checksums de ficheros: SHA256SUMS (en el repositorio de Hugging Face)
