# markddrake/Qwen4-35B-A3B-NVFP4-W4A16-FP8

## Resumen

Qwen4-35B-A3B-NVFP4-W4A16-FP8 es una cuantización comunitaria del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario markddrake. El objetivo es ofrecer una build optimizada para máquinas con una única GB10 (como la DGX Spark de NVIDIA), aplicando un esquema de cuantización NVFP4 W4A16 para los expertos enrutados y FP8 para la atención y la tabla de embeddings n-gram (PLE). Se trata de un modelo de arquitectura MoE (Mixture of Experts) con capacidades de imagen-texto-a-texto, según el pipeline declarado.

La relevancia de esta build radica en que NVIDIA solo cuantiza los expertos enrutados en su build oficial, mientras que esta versión también cuantiza los expertos compartidos, la atención completa, la atención lineal y la tabla n-gram a FP8. Según el autor, esto se traduce en una mejora de velocidad de aproximadamente el 20% en GB10 con el mismo consumo de memoria y sin pérdida medible de calidad. El modelo está marcado explícitamente como un snapshot sin mantenimiento, no afiliado a NVIDIA ni al equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención completa, atención lineal, capa n-gram (PLE), hiper-conexiones y MTP; pipeline image-text-to-text |
| Parametros totales | 35B (según el identificador del modelo base; no verificado) |
| Parametros activos | 3B (según el identificador del modelo base; no verificado) |
| Longitud de contexto | 262144 tokens (configurado en el comando de servicio vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos enrutados y compartidos), FP8 (atención completa, indexador, atención lineal, tabla n-gram, KV cache), BF16 (lm_head, embeddings, hiper-conexiones, MTP, visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (42.3 GiB en total) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados distribuidos en 40 capas, junto con expertos compartidos. Incluye mecanismos de atención completa y atención lineal, una capa n-gram (PLE) para embeddings, hiper-conexiones y una capa MTP (Multi-Token Prediction) que permite decodificación especulativa. El pipeline declarado es image-text-to-text, lo que indica capacidades de visión.

Esta build concreta no ha sido entrenada desde cero: es una cuantización post-entrenamiento (PTQ) realizada con NVIDIA Model Optimizer 0.49.0. El proceso de calibración utilizó 256 muestras de 512 tokens del dataset `cnn_dailymail`, con calibración capa por capa y descarga a disco. La tabla n-gram (PLE) no pudo ser cuantizada por ModelOpt, por lo que se injertó la tabla FP8 de la build oficial de NVIDIA (nvidia/Qwen4-35B-A3B-NVFP4) mediante el script `graft_ngram.py`, verificando una diferencia relativa de aproximadamente 2.7% respecto a los valores BF16 originales. El `lm_head` se mantiene en BF16 porque la imagen de vLLM probada no carga un `lm_head` NVFP4 para este modelo.

## Capacidades

- Generación de texto y razonamiento en modo conversacional (thinking off en las pruebas).
- Procesamiento de imagen-texto-a-texto (pipeline image-text-to-text), con capacidad de generar descripciones de imágenes.
- Razonamiento matemático (evaluado en GSM8K con 90.4% en modo flexible).
- Seguimiento de instrucciones (evaluado en IFEval con 77.8% estricto / 82.1% laxo).
- Conocimiento general y razonamiento multidisciplinar (evaluado en MMLU-Pro con 77.1%).
- Soporte de tool calling y function calling (parser `qwen4` en vLLM, con `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento `qwen4`.
- Decodificación especulativa mediante MTP con 3 tokens especulativos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Inferencia en DGX Spark / GB10**: el modelo está diseñado específicamente para máquinas con 121 GB de memoria unificada. Se usaría con vLLM y la configuración de servicio proporcionada, logrando 44-61 tok/s en respuestas largas, lo que lo hace adecuado para prototipado y experimentación local en hardware compacto.
- **Generación de descripciones de imágenes**: con un pipeline image-text-to-text, el modelo puede generar captions de imágenes en aproximadamente 8.9 s (mediana de 40, con límite de 512 tokens). Útil para etiquetado automático de imágenes o accesibilidad.
- **Asistente conversacional con tool calling**: el soporte de `--tool-call-parser qwen4` y `--reasoning-parser qwen4` permite integrarlo en agentes que invocan funciones externas, con ventana de contexto de 262144 tokens para conversaciones multi-turno largas.
- **Razonamiento matemático en producción**: con un 90.4% en GSM8K, puede emplearse en sistemas de resolución de problemas aritméticos y tutoring automatizado, aunque con las cautelas de cuantización.
- **Evaluación comparativa de cuantizaciones**: esta build sirve como referencia para investigadores que quieran medir el impacto de NVFP4 W4A16 + FP8 frente a BF16 o frente a la build oficial de NVIDIA, usando lm-evaluation-harness.
- **Prototipado de agentes multi-paso**: la combinación de decodificación especulativa MTP y parser de razonamiento permite construir agentes que planifican y ejecutan pasos intermedios, siempre que el despliegue se limite a GB10 con la imagen de vLLM probada.
- **Investigación en cuantización de MoE**: el repositorio incluye la receta completa (`recipe/`) para reproducir la cuantización con ModelOpt, lo que lo convierte en material de referencia para estudiar técnicas de PTQ en modelos MoE.

## Benchmarks y rendimiento

Resultados de calidad medidos con lm-evaluation-harness 0.4.13 contra el endpoint OpenAI de vLLM (chat template, thinking off, greedy):

| Benchmark | Esta build | NVIDIA Qwen4 NVFP4 |
|---|---|---|
| GSM8K, 5-shot, 1319 muestras (flexible / strict) | 90.4 / 90.0 | 90.5 / 90.4 |
| IFEval, 541 muestras (prompt-level strict / loose) | 77.8 / 82.1 | 79.1 / 82.1 |
| MMLU-Pro, 5-shot CoT, 40 por materia (560) | 77.1 | 76.6 |

El autor indica que todas las diferencias están dentro del error estándar (aproximadamente ±0.8 puntos para GSM8K, ±1.8 para IFEval y ±1.7 para MMLU-Pro).

Rendimiento en una GB10 (121 GB de memoria unificada), single-stream, thinking off, MTP con 3 tokens especulativos:

| Metrica | Esta build | NVIDIA Qwen4 NVFP4 | NVIDIA Qwen3.6 NVFP4 (referencia) |
|---|---|---|---|
| Decode, respuestas largas | 44-61 tok/s | 38-48 tok/s | 100-115 tok/s |
| Caption de imagen, mediana de 40 (límite 512 tokens) | 8.9 s | 11.1 s | 5.2 s |

La visión solo se comprobó de forma puntual (40 captions) y no se benchmarkeó.

## Requisitos de hardware

- **VRAM / memoria**: los pesos totales ocupan 42.3 GiB. La tabla n-gram en GPU consume aproximadamente 19 GiB adicionales (con `--engram-config '{"cpu_offload":false}'`); si se descarga a CPU, se necesita una copia de 33 GB en memoria host.
- **GPU recomendadas**: GB10 (DGX Spark) es el objetivo declarado y el único hardware probado. La calibración se realizó en una RTX 5080 de portátil (16 GB) con 128 GB de RAM, pero solo para el proceso de cuantización, no para inferencia.
- **¿Cabe en consumer GPU?**: no hay datos de inferencia en GPUs de consumo. El tamaño de pesos (42.3 GiB) excede la VRAM de la mayoría de GPUs consumer; sería necesario descargar capas a CPU o usar hardware con memoria unificada.
- **Opciones de despliegue**: únicamente vLLM con la imagen `vllm/vllm-openai:qwen4-arm64-cu132`. No se ha probado llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 44-61 tok/s en decode para respuestas largas en GB10; 8.9 s de mediana para caption de imagen con límite de 512 tokens. El arranque consume gran parte de la memoria libre durante un tiempo, por lo que el autor recomienda iniciar este modelo antes que otros en la misma máquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K / MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (markddrake/Qwen4-35B-A3B-NVFP4-W4A16-FP8) | 35B totales / 3B activos (no verificado) | 262144 | 90.4 / 77.1 | Apache 2.0 | Hugging Face, snapshot sin mantenimiento |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (no verificado) | no disponible | 90.5 / 76.6 | Apache 2.0 | Hugging Face, build oficial de NVIDIA |
| nvidia/Qwen3.6-35B-A3B-NVFP4 | no disponible | no disponible | no disponible | no disponible | Hugging Face; referencia de velocidad (100-115 tok/s en GB10) |

La build de NVIDIA cuantiza solo los expertos enrutados a NVFP4 W4A4, manteniendo expertos compartidos y atención en BF16. Esta build cuantiza además expertos compartidos (NVFP4 W4A16) y atención/atención lineal (FP8), lo que reduce el peso total a 42.3 GiB frente a 43.7 GiB de NVIDIA y mejora la velocidad en GB10. Qwen3.6 es notablemente más rápido en el mismo hardware, pero el autor atribuye la diferencia a capas que no son pesos (hiper-conexiones BF16, capa n-gram, MTP y kernels actuales), no a la cuantización.

## Limitaciones y advertencias

- **Snapshot sin mantenimiento**: la build se hizo una sola vez para demostrar que la receta funciona; no seguirá nuevas versiones de vLLM ni actualizaciones del modelo upstream. El autor recomienda usar la build de NVIDIA si publica una versión más completa de Qwen4.
- **Hardware y software muy restringidos**: solo se ha probado con una imagen de vLLM (`vllm/vllm-openai:qwen4-arm64-cu132`) y un tipo de máquina (GB10). No hay garantías de funcionamiento en otras configuraciones.
- **Calibración limitada**: el conjunto de calibración es pequeño y de un solo dominio (noticias de `cnn_dailymail`). Los benchmarks no muestran pérdida, pero no se probaron dominios alejados de ese conjunto.
- **Visión no evaluada**: la calidad de visión solo se comprobó de forma puntual con 40 captions; no hay benchmark formal.
- **Riesgo de alucinación**: no se proporcionan datos específicos sobre tasas de alucinación; aplican las limitaciones generales de los modelos de lenguaje cuantizados.
- **Sesgos**: no se proporciona información sobre sesgos conocidos.
- **Idiomas**: no se especifican los idiomas soportados; no se garantiza cobertura multilingüe más allá de lo que herede el modelo base.
- **Dependencias frágiles**: la receta requiere ModelOpt 0.49.0 con `transformers` 5.27.1 instalado con `--no-deps`, ya que ModelOpt fija `transformers<5.24` pero Qwen4 necesita 5.26 o superior.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero el autor no está afiliado a NVIDIA ni al equipo de Qwen y no ofrece garantías.
- **Gestión de memoria en GB10**: el arranque consume gran parte de la memoria libre; ejecutar otro vLLM en paralelo puede provocar un OOM kill.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/markddrake/Qwen4-35B-A3B-NVFP4-W4A16-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build oficial de NVIDIA (referencia): https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Build de NVIDIA para Qwen3.6 (referencia de velocidad): https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
