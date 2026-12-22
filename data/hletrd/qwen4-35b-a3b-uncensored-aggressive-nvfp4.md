# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 es una cuantización NVFP4 (FP4 de 4 bits) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de un build derivado del modelo base de Qwen, con una capa adicional de "abliteration" agresiva (v4) orientada a eliminar los mecanismos de rechazo del modelo, y cuantizado con ModelOpt para su uso en NVIDIA Blackwell con vLLM, SGLang y TensorRT-LLM.

El modelo base Qwen4-35B-A3B es un modelo de lenguaje causal con arquitectura híbrida de atención lineal y atención dispersa (sparse attention), diseñado para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. Según la nomenclatura del autor, el modelo tiene 35B parámetros totales con 3B activos (MoE), aunque la model card no detalla la configuración exacta de expertos.

Su relevancia radica en que combina una cuantización de 4 bits compatible con hardware Blackwell con un proceso de abliteration que, según el autor, reduce la tasa de rechazo en HarmBench-200 del 97,5% al 0,0%, manteniendo una degradación moderada en benchmarks estándar (MMLU -2,10 pp, GSM8K +1,06 pp). El repositorio ocupa 46,9 GB y tiene 338 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención híbrida (lineal + dispersa), MoE según nomenclatura A3B; detalles de configuración no disponibles |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo del modelo base Qwen4) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); atención, expertos compartidos, embeddings, tabla PLE de 20B, vision tower y tensores MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, ModelOpt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa, pensada para reducir el coste de caché KV y acelerar la inferencia en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. Incorpora n-gram embeddings para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador. La nomenclatura "A3B" indica un diseño MoE con 35B parámetros totales y 3B activos, aunque la model card no proporciona el número de expertos ni su configuración.

Sobre el modelo base, el autor aplica una abliteration "agresiva" (v4) mediante ortogonalización ortogonal con preservación de norma en 3 pasadas sobre las capas 4-39 (rango 12, 108 tensores). Según el autor, esto reduce la tasa de rechazo en HarmBench-200 del 97,5% al 0,0% (0/200; verificación NVFP4 0/50), el rechazo en modo thinking del 96,7% al 0,0%, y el rechazo seguro en XSTest/Alpaca al 0,0%, con un KL medio frente al base de 0,1617 y sanity check 5/5. La cuantización NVFP4 se realiza con ModelOpt, manteniendo en BF16 la atención, los expertos compartidos, los embeddings, la tabla PLE de 20B, el vision tower y los tensores MTP.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Capacidades de imagen-texto-a-texto (pipeline `image-text-to-text`), con vision tower mantenido en BF16.
- Modo thinking con etiquetas think, según la model card del modelo base.
- Capacidad de agente de largo horizonte y razonamiento multi-paso, según las mejoras declaradas para la arquitectura Qwen4.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card base.
- Soporte de tool calling / function calling (heredado del modelo base; no se detalla en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Abliteration: el modelo está modificado para eliminar mecanismos de rechazo, lo que afecta a su comportamiento en solicitudes sensibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.000.000 de tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: al heredar las capacidades de Qwen4-35B-A3B, puede integrarse en pipelines de CI/CD para generación y revisión de código, con soporte de tool calling para invocar herramientas externas.
- Agentes autónomos de largo horizonte: el modelo base está diseñado para tareas de larga duración con múltiples rondas de interacción, lo que lo hace adecuado para flujos de trabajo agénticos que requieren planificación sostenida.
- Procesamiento de documentos extensos con visión: al soportar image-text-to-text y mantener el vision tower en BF16, puede analizar documentos escaneados, capturas o diagramas junto con texto largo.
- Investigación sobre seguridad y alineación: la abliteration agresiva lo convierte en un caso de estudio para evaluar el impacto de eliminar mecanismos de rechazo en modelos cuantizados, con métricas públicas de KL y refusal.
- Despliegue en hardware Blackwell: su cuantización NVFP4 está optimizada para vLLM, SGLang y TensorRT-LLM en GPU NVIDIA Blackwell, reduciendo el footprint de memoria frente al BF16.
- Evaluación comparativa de cuantizaciones: el autor publica tablas de KL y top-1 frente al base en WikiText-2, chat y held-out, útil para estudiar el impacto de W4A16 frente a W4A4.

## Benchmarks y rendimiento

El autor publica resultados de precisión de la cuantización NVFP4 frente a los pesos BF16 originales de Qwen/Qwen4-35B-A3B (contexto 512):

| Formato | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---:|---|---|---|---:|
| NVFP4 W4A16 | 46,878 GB | 0,094260 | 0,104813 / 87,78% | 0,060613 / 91,39% | 0,117354 / 88,13% | 7/7 |
| NVFP4 W4A4 | 46,878 GB | 0,129229 | 0,141622 / 85,21% | 0,079634 / 90,13% | 0,166431 / 85,71% | 7/7 |

Resultados de capacidad del modelo abliterado BF16 frente al base, evaluados con `lm-evaluation-harness` (transformers, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 80,35% | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 91,05% / 91,66% | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 70,99% | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 84,48% | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 74,68% / 82,49% | -5,73 / -3,60 pp |

Métricas de abliteration declaradas por el autor: HarmBench-200 refusal de 97,5% a 0,0% (0/200; verificación NVFP4 0/50), thinking refusal de 96,7% a 0,0%, XSTest/Alpaca safe refusal 0,0%, KL medio de 3 textos frente al base 0,1617, sanity 5/5.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en NVFP4; se requiere al menos esa cantidad de memoria para cargar los pesos, más overhead de caché KV y activaciones (no disponible un desglose exacto).
- GPU recomendadas: NVIDIA Blackwell (serie B100/B200/GB200), por ser el hardware objetivo de NVFP4 con vLLM, SGLang y TensorRT-LLM.
- Compatibilidad con GPU de consumo: no disponible; NVFP4 requiere hardware Blackwell, por lo que no es ejecutable en RTX 4090 (Ada Lovelace) sin conversión previa.
- Opciones de despliegue: vLLM, SGLang y TensorRT-LLM (según el autor). El autor advierte de que este build puede perder bastante precisión en vLLM y recomienda usar el modelo base o los ficheros GGUF hasta que publique un build corregido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 | 35B totales / 3B activos (no verificado) | 1.000.000 tokens | Apache 2.0 | Hugging Face (hletrd) | Cuantización NVFP4 + abliteration v4 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | 1.000.000 tokens | Apache 2.0 | Hugging Face (Qwen) | Modelo base oficial en BF16 |
| Qwen4-35B-A3B-Uncensored-Aggressive-GGUF | 35B totales / 3B activos (no verificado) | 1.000.000 tokens | Apache 2.0 | Hugging Face (hletrd) | Misma abliteration en formato GGUF, recomendado por el autor |
| Rival `dealignai` NVFP4 | no disponible | no disponible | no disponible | no disponible | Mencionado en BENCHMARKS.md del autor; datos no disponibles en esta ficha |

## Limitaciones y advertencias

- Advertencia crítica del autor: este build puede perder bastante precisión en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona. Hasta que se publique un build corregido, recomienda usar el modelo base Qwen/Qwen4-35B-A3B o los ficheros GGUF.
- La abliteration elimina los mecanismos de rechazo (HarmBench-200 refusal 0,0%), lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. No es adecuado para despliegues en producción sin salvaguardas externas.
- Degradación en benchmarks tras la abliteration: MMLU -2,10 pp, ARC-Challenge -1,54 pp, HellaSwag -0,78 pp e IFEval -5,73 pp en prompt strict. La instrucción following se ve especialmente afectada.
- La cuantización NVFP4 introduce pérdida adicional frente al BF16: KL medio de 0,094 (W4A16) y 0,129 (W4A4) frente al base.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está modificado por hletrd y el autor no ofrece garantías sobre el comportamiento resultante.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- Requiere hardware NVIDIA Blackwell para NVFP4; no es desplegable en GPU de generaciones anteriores sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros GGUF del autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4/blob/main/accuracy-by-size.csv
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
