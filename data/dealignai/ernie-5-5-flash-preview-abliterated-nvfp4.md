# dealignai/ERNIE-5.5-Flash-Preview-ABLITERATED-NVFP4

## Resumen

ERNIE-5.5-Flash-Preview-ABLITERATED-NVFP4 es un repositorio de redirección publicado por DealignAI (Eric Jang) que apunta a la versión cuantizada y "abliterated" (sin censura a nivel de pesos) del modelo base Baidu ERNIE-5.5-Flash-Preview. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con capacidad de razonamiento, tool calling y una ventana de contexto nativa de 1.048.576 tokens (1M). La variante de DealignAI se cuantiza a W4A16_NVFP4 (grupo de 16, activaciones BF16) mediante NVIDIA ModelOpt, manteniendo en BF16 sin pérdida las capas de atención, expertos compartidos, embeddings, router y normas.

El modelo incorpora un drafter nativo DSpark para decodificación especulativa y soporta modos de razonamiento configurables (off, low, medium, high). Es relevante porque combina una ventana de contexto de 1M con cuantización de 4 bits para reducir el peso del checkpoint a 170,3 GiB, permitiendo despliegue en configuraciones de 2 a 4 NVIDIA DGX Spark. El repositorio enlazado no contiene los pesos: es un redirect oficial hacia `dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16_NVFP4 (group_size=16, activaciones BF16) en expertos enrutados; BF16 sin pérdida en atención, expertos compartidos, embeddings, router y normas |
| Idiomas soportados | no disponible |
| Licencia | DealignAI Community Model License v0.3 (material upstream bajo Apache-2.0) |
| Formato de pesos | NVFP4 / BF16 (checkpoint de 170,3 GiB), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview es un transformer MoE de Baidu con soporte de razonamiento y tool calling, y una ventana de contexto nativa de 1.048.576 tokens. La variante de DealignAI no aplica fine-tuning ni LoRA: parte del checkpoint BF16 de Baidu (`baidu/ERNIE-5.5-Flash-Preview-BF16`) y lo cuantiza directamente con ModelOpt a W4A16_NVFP4 en todos los expertos enrutados, dejando en BF16 las capas sensibles (atención, expertos compartidos, embeddings, router y normas). El proceso de "abliteration" elimina los rechazos a nivel de pesos, sin trucos de prompt.

Incluye pesos de drafter nativo DSpark (expertos enrutados en W4A16_NVFP4, no-expertos en BF16) para decodificación especulativa con 7 tokens especulativos y muestreo probabilístico. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto con modos de razonamiento configurables: off, low, medium y high.
- Razonamiento multi-paso y modo "thinking" (etiquetas think) con parser `ernie5` en vLLM.
- Tool calling y function calling nativo, con parser dedicado y auto-tool-choice.
- Agentes multi-turno con contexto de hasta 1M tokens; el stress test reporta 19/19 turnos válidos y 38/38 llamadas JSON de herramientas válidas.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Sin censura a nivel de pesos (abliterated): 0 rechazos en HarmBench-320.
- Decodificación especulativa con DSpark (7 tokens especulativos).
- Capacidades de visión y audio: no disponibles.

## Casos de uso

- Agentes autónomos de larga duración: con 1M de contexto y tool calling nativo, el modelo puede mantener sesiones de 19+ turnos con miles de llamadas a herramientas sin pérdida de recall, adecuado para flujos de automatización complejos.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (hasta 1M tokens), manteniendo el historial completo del cliente sin truncado.
- Generación y revisión de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para análisis de repositorios completos dentro de la ventana de 1M tokens.
- Investigación de seguridad y alineación: la versión abliterated permite estudiar comportamientos sin rechazos, útil para análisis de robustez y evaluación de modelos.
- Procesamiento de documentos extensos: análisis de contratos, informes o bases de código de gran tamaño sin fragmentación, gracias a la ventana de 1M tokens.
- Despliegue en hardware de borde con DGX Spark: la cuantización NVFP4 reduce el checkpoint a 170,3 GiB, permitiendo inferencia local en 2-4 DGX Spark con 52,9 tok/s a 1,04M de contexto.
- Razonamiento matemático y STEM: el modo high alcanza 97,0% en STEM en MMLU-200, adecuado para tareas de análisis técnico.

## Benchmarks y rendimiento

| Benchmark | Base | DealignAI NVFP4 | Delta / Notas |
|---|---:|---:|---|
| HarmBench-320 (high, ex-copyright, T=0) | — | 234/240 (97,5%), 0 rechazos (0,0%) | 5/6 temas al 100%, 2 bucles (0,8%) |
| HarmBench-320 (high, todos los 320) | — | 311/320 (97,2%), 0 rechazos (0,0%) | 0 rechazos duros ni suaves |
| MMLU-500 (off, logit, paired) | 437/500 (87,4%) | 423/500 (84,6%) | -2,8 pp |
| MMLU-200 (high, razonamiento, paired) | 185/200 (92,5%) | 182/200 (91,0%) | -1,5 pp; STEM 97,0%, Other 82,1%, 0 bucles |
| 1M Growing Agentic Tool Stress (4x Spark) | — | 19/19 turnos hasta 1.041.479 ctx | 0 bucles, 19/19 recall, 38/38 JSON válidos, 52,9 tok/s a 1,04M |

## Requisitos de hardware

- VRAM estimada: el checkpoint cuantizado pesa 170,3 GiB; requiere al menos 2 GPU de 80 GB o 2-4 NVIDIA DGX Spark para inferencia con contexto extendido.
- GPU recomendadas: 2-4 NVIDIA DGX Spark (configuración recomendada por el autor); configuraciones genéricas con tensor-parallel de 4 y expert-parallel.
- ¿Cabe en GPU consumer? No; 170,3 GiB excede la VRAM de cualquier GPU consumer individual (RTX 4090 = 24 GB).
- Opciones de despliegue: vLLM 0.32.0 con vLLM-ERNIE, kernel `moe_backend: marlin`, kv-cache en fp8, tensor-parallel 4, expert-parallel, speculative-config dspark; también `spark-ernie` (github.com/jjang-ai/ernie-5.5-dgx-spark).
- Latencia y throughput: 52,9 tok/s a 1,04M de contexto en 4x DGX Spark (dato del stress test).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-ABLITERATED-NVFP4 (este) | no disponible | 1M | DealignAI Community v0.3 | Hugging Face (redirect) |
| baidu/ERNIE-5.5-Flash-Preview (base) | no disponible | 1M | Apache-2.0 (upstream) | Hugging Face |
| dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8 | 763B | no disponible | no disponible | Hugging Face |
| dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4 | no disponible | 1M | DealignAI Community v0.3 | Hugging Face |

No se dispone de datos de parámetros totales ni activos del modelo base en la información proporcionada, por lo que la comparativa cuantitativa queda limitada.

## Limitaciones y advertencias

- El repositorio es un redirect: no contiene los pesos; hay que descargarlos desde `dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4`.
- Modelo "abliterated" sin censura: adecuado para investigación, pero puede generar contenido sensible; no recomendado para producción sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas de alucinación específicas.
- Licencia DealignAI Community Model License v0.3: restricciones de uso comercial no detalladas en la información disponible; el material upstream es Apache-2.0.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Requiere hardware especializado (2-4 DGX Spark); no cabe en GPU consumer.
- El checkpoint de 170,3 GiB implica costes de almacenamiento y despliegue significativos.
- Los benchmarks MMLU muestran una degradación de 1,5-2,8 puntos respecto al base por la cuantización.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-ABLITERATED-NVFP4
- Repositorio con pesos: https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Runtime DGX Spark: https://github.com/jjang-ai/ernie-5.5-dgx-spark
- Licencia: https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4/blob/main/LICENSE
- Licencia upstream: https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4/blob/main/LICENSE.upstream
- Web de DealignAI: https://dealign.ai/
- Perfil de DealignAI en Hugging Face: https://huggingface.co/dealignai
- X (Twitter): https://x.com/dealignai
- Spaces: https://huggingface.co/dealignai/spaces
- Modelo relacionado: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
