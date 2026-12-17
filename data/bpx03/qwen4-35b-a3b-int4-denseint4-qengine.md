# bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine

## Resumen

Qwen4-35B-A3B-INT4-DenseINT4-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario bpx03, que empaqueta los pesos en un formato propietario diseñado específicamente para el motor de inferencia QEngine. Se trata de una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura "A3B" del nombre base. La cuantización emplea INT4 con group size 128 y redondeo GPTQ tanto en las capas de expertos como en las capas densas (atención y proyecciones Gated DeltaNet), lo que reduce el ancho de banda de memoria por paso de decodificación a costa de una mayor pérdida de calidad respecto a otras variantes del mismo autor.

El checkpoint destaca por su velocidad de decodificación en GPUs de consumo: según la model card, alcanza aproximadamente 660 tok/s en un solo stream sobre dos RTX 3090 en tareas de código y 440 tok/s en narración. Requiere QEngine 1.7.0 o superior y no es compatible con llama.cpp, vLLM ni otros motores convencionales, lo que limita su portabilidad. La revisión actual (2026-12-11) incorpora una corrección dirigida de pesos para mitigar los bucles de razonamiento que afectaban al modelo base en contextos largos, reduciendo los casos de repetición de 33/48 a 0/24 en las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas densas de atención y proyecciones Gated DeltaNet; incluye cabeza MTP y torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | ~3B (según nomenclatura "A3B" del modelo base) |
| Longitud de contexto | No disponible explícitamente; la model card menciona pruebas con contextos de 111K-207K tokens |
| Tipos de cuantizacion | INT4, group size 128, GPTQ (error feedback) en expertos, experto compartido, embeddings por capa y capas densas |
| Idiomas soportados | No disponibles (la model card menciona "prosa en varios idiomas" en los datos de calibración) |
| Licencia | No disponible |
| Formato de pesos | Safetensors con formato propietario QEngine (no compatible con llama.cpp, vLLM u otros) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas de atención y proyecciones Gated DeltaNet, además de una cabeza MTP (Multi-Token Prediction) para decodificación especulativa y una torre de visión opcional (activada con `--vision 1`). El checkpoint cuantizado conserva la cabeza MTP original y añade archivos auxiliares para borradores y prompt lookup del motor QEngine. La cuantización se realizó con GPTQ usando error feedback contra las activaciones del propio modelo sobre texto público: código, prosa en varios idiomas, llamadas a herramientas, datos estructurados y respuestas matemáticas resueltas.

La innovación técnica principal es el formato de pesos propietario de QEngine, optimizado para maximizar el throughput de decodificación en GPUs NVIDIA de consumo (series RTX 3000, 4000 y 5000). El checkpoint admite un drafter DFlash2 opcional (RadixArk/Qwen4-35B-A3B-Dflash2, 0.79 GB) que acelera la decodificación de código hasta un 29 %. La revisión de 2026-12-11 aplica una corrección dirigida de pesos para reducir bucles de razonamiento y repetición de tokens únicos, con un incremento de KL de 0.005 respecto a la revisión anterior.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (reasoning effort, incluido "xhigh").
- Generación de código, con rendimiento optimizado en decodificación de código (660 tok/s en dos RTX 3090).
- Razonamiento matemático (los datos de calibración incluyen respuestas matemáticas resueltas).
- Soporte de tool calling y function calling (mencionado en los datos de calibración).
- Capacidades de agente y razonamiento multi-paso, con contextos de hasta 111K-207K tokens en pruebas del autor.
- Capacidades multilingües (prosa en varios idiomas en calibración; idiomas exactos no disponibles).
- Visión mediante torre de visión opcional (`--vision 1`).
- Decodificación especulativa con cabeza MTP y drafter DFlash2 opcional.
- Guardia de repetición en bloques de pensamiento (QEngine 2.2.0+, activada por defecto).

## Casos de uso

- Asistente de código en producción: el modelo alcanza 660 tok/s en decodificación de código sobre dos RTX 3090, lo que permite integrarlo en editores y pipelines de CI/CD con latencia baja por token; el drafter DFlash2 añade hasta un 29 % de velocidad en código.
- Agentes autónomos con contexto largo: soporta contextos de 111K-207K tokens en pruebas del autor, adecuado para tareas de agente que requieren mantener estado de conversación y documentos extensos; la revisión actual reduce los bucles de razonamiento en estos escenarios.
- Atención al cliente multi-turno: la ventana de contexto larga y el soporte de tool calling permiten gestionar conversaciones con historial extenso e integración con sistemas backend.
- Generación de datos estructurados y llamadas a herramientas: los datos de calibración incluyen tool calls y datos estructurados, lo que indica robustez en pipelines de extracción y formateo.
- Razonamiento matemático asistido: el modelo puede resolver problemas paso a paso en modo de pensamiento, útil en herramientas educativas o de verificación de cálculos.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: el checkpoint cabe en una RTX 3090 o similar, lo que permite uso local sin infraestructura de servidor.
- Análisis de documentos con visión: con `--vision 1`, la torre de visión permite procesar imágenes junto con texto en tareas de extracción o descripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas internas del autor:

| Metrica | Valor |
|---|---|
| KL next-token vs BF16 | 0.131 (revisión anterior: 0.1311; revisión actual: 0.1359) |
| Top-1 agreement vs BF16 | 85.4 % |
| NLL vs BF16 | 1.8556 vs 1.8224 |
| Bucles de razonamiento (6 prompts, 111K-207K tokens, xhigh) | 33/48 (anterior) → 0/24 (actual) |
| Respuestas que agotan límite de pensamiento (22K tokens) | 24/48 (anterior) → 0/24 (actual) |
| Repetición de token único (temp 0.6) | 18/100 (anterior) → 3/100 (actual) |
| Repetición de token único (temp 1.0) | 9/100 (anterior) → 4/100 (actual) |
| Velocidad single-stream (2x RTX 3090, código) | ~660 tok/s |
| Velocidad single-stream (2x RTX 3090, narrativa) | ~440 tok/s |

Comparativa de checkpoints del mismo autor (KL vs BF16):

| Checkpoint | Expertos | KL vs BF16 | Velocidad vs A | Tarjetas | QEngine |
|---|---|---|---|---|---|
| A-KF (recomendado) | 4-bit kf grid | 0.072 | similar | 1 o 2 | 1.7.3+ |
| A-INT6 | 6-bit | 0.041 | -8 a -10 % (1 conversación) | 2 | 1.7.3+ |
| A | INT4 | 0.088 | referencia | 1 o 2 | 1.7.0+ |
| B (este) | INT4, densas INT4 | 0.131 | más rápido que A | 1 o 2 | 1.7.0+ |

## Requisitos de hardware

- VRAM estimada: el checkpoint cabe en una GPU de 24 GB (RTX 3090) o en dos tarjetas; también funciona en una GPU de 8-16 GB en modo small-VRAM. El tamaño del repo es de 45.5 GB.
- GPUs recomendadas: GeForce RTX 3000, 4000 y 5000 series; dos RTX 3090 para máximo rendimiento (no requiere P2P entre GPUs).
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y en GPUs de 8-16 GB con modo small-VRAM.
- Opciones de despliegue: exclusivamente QEngine 1.7.0 o superior (Linux vía Docker y Windows con instalador one-click). No compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: ~660 tok/s single-stream en código y ~440 tok/s en narrativa sobre dos RTX 3090 con los valores por defecto del servidor (QEngine 1.7.2, diciembre de 2026).
- Drafter opcional: RadixArk/Qwen4-35B-A3B-Dflash2 (0.79 GB), descargado automáticamente por QEngine 2.4.0+ en el primer arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-INT4-DenseINT4-QEngine (este) | 35B MoE (~3B activos) | Hasta 207K en pruebas | 0.131 | Más rápida de la familia | No disponible | Solo QEngine |
| Qwen4-35B-A3B-INT4-DenseINT8-QEngine (A) | 35B MoE (~3B activos) | Hasta 207K en pruebas | 0.088 | Referencia | No disponible | Solo QEngine |
| Qwen4-35B-A3B-KF4-DenseINT8-QEngine (A-KF, recomendado) | 35B MoE (~3B activos) | Hasta 207K en pruebas | 0.072 | Similar a A | No disponible | Solo QEngine (1.7.3+) |
| Qwen4-35B-A3B-INT6-DenseINT8-QEngine (A-INT6) | 35B MoE (~3B activos) | Hasta 207K en pruebas | 0.041 | -8 a -10 % vs A | No disponible | Solo QEngine, 2 tarjetas |

## Limitaciones y advertencias

- Formato propietario: los pesos solo cargan en QEngine; no son compatibles con llama.cpp, vLLM, TGI ni Ollama, lo que impide usar el modelo en infraestructuras estándar.
- Mayor error de cuantización de la familia: KL 0.131 frente a 0.072 (A-KF) o 0.041 (A-INT6); el autor recomienda A-KF como opción por defecto desde QEngine 1.7.3.
- Bucles de razonamiento: aunque la revisión actual los reduce significativamente (0/24 en las pruebas del autor), la model card advierte de que "los bucles pueden seguir ocurriendo, solo con menos frecuencia".
- Repetición de token único: persiste en un 3 % de muestras a temperatura 0.6 y un 4 % a temperatura 1.0 en el prompt de reproducción conocido.
- Licencia no disponible: no se especifica la licencia del checkpoint ni del modelo base en la información proporcionada, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no se detalla la lista exacta de idiomas soportados.
- Dependencia de hardware NVIDIA: QEngine está optimizado para GPUs NVIDIA GeForce RTX 3000/4000/5000; no se menciona soporte para AMD, Apple Silicon u otras plataformas.
- Contexto máximo no documentado: la model card menciona pruebas con 111K-207K tokens, pero no especifica la longitud máxima oficial de contexto.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte de que el alcance del recuento de parámetros no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio QEngine: https://github.com/bpx03/QEngine
- Instalador Windows de QEngine: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Issues de QEngine: https://github.com/bpx03/QEngine/issues
- Checkpoint A-KF (recomendado): https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint A: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
