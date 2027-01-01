# ggufvault/Qwen3.5-9B-Base-i1-GGUF

## Resumen

Qwen3.5-9B-Base-i1-GGUF es una redistribución cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3.5-9B-Base, publicada por el usuario ggufvault. Se trata de un modelo de 9.197.093.888 parámetros (etiquetado como 9,65 B en la model card) con arquitectura `Qwen3_5ForConditionalGeneration`, capaz de procesar entradas de texto e imagen (pipeline `image-text-to-text`) y con soporte de conversación multi-turno y llamadas a herramientas.

La relevancia de esta ficha radica en que es una compilación de cuantizaciones de baja precisión (`IQ4_NL` e `IQ4_XS`) generadas con llama.cpp mediante el método iMatrix, orientadas a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Al usar un proyector multimodal (`mmproj`) protegido por tensor, el objetivo declarado es preservar la calidad de la rama de visión tras cuantizar, un punto crítico en modelos multimodal pequeños.

La licencia es Apache 2.0, lo que permite uso comercial, y el repositorio ocupa 12,6 GB en total, incluyendo los distintos ficheros GGUF y los pesos del proyector vision. El modelo base es de la familia Qwen 3.5, pero la información disponible no detalla la ventana de contexto ni los idiomas soportados de forma explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, según el tag implementado en transformers) |
| Parámetros totales | 9.197.093.888 (≈9,65 B según model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `IQ4_NL`, `IQ4_XS` (iMatrix); k-quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) + `mmproj` para visión; compatibilidad declarada con llama.cpp, Ollama, LM Studio, Jan y Open WebUI |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen 3.5, con clase registrada `Qwen3_5ForConditionalGeneration`. Incorpora un proyector vision con tokens especiales `vision_start`, `image_pad` y `vision_end` (y equivalentes para vídeo), gestionados por la plantilla de chat Jinja2 embebida en los metadatos del GGUF. El tokenizer usa formato ChatML con tokens EOS `im_end` e `im_start`. No hay información disponible sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

Sobre la cuantización, el trabajo de ggufvault es una re-cuantización con iMatrix (calibración ponderada) y perfil `vlm_mmproj_sota`, orientada a proteger tensores críticos del proyector vision. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, Chat + Tool + Code + CoT), combinando el `calibration_datav5.txt` de Bartowski con subconjuntos de `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Esta selección estratificada busca preservar capacidad en chat multi-turno, llamadas a función, razonamiento matemático y generación de código al bajar a 4 bits.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML.
- Entrada de imágenes y vídeo mediante tokens `image_pad` y `video_pad`.
- Llamadas a herramientas (tool calling / function calling) con el formato `<tool_call>` documentado.
- Razonamiento paso a paso (la plantilla se describe como *Thinking-Ready*, es decir, con etiquetas `think` en el formato de chat).
- Generación de código (el corpus de calibración incluye Python Code Instructions y CoT).
- Aritmética y razonamiento numérico (calibración con GSM8K).
- Multilingüismo: no disponible explícitamente, aunque el base model pertenece a Qwen, históricamente multilingüe; no se puede confirmar desde la información dada.

## Casos de uso

- Asistente local multimodal en escritorio: con GGUF IQ4 y proyector `mmproj`, el modelo corre en llama.cpp/LM Studio en una estación de trabajo con GPU consumer y permite pegar capturas de pantalla para extraer texto, resumir interfaces o describir diagramas sin enviar datos a la nube.
- Atención al cliente automatizada: la plantilla ChatML + formato `<tool_call>` permite orquestar agentes que consultan APIs de pedidos o tickets; el cuantizado IQ4 mantiene el coste de servidor bajo para volúmenes moderados.
- Análisis de documentos con elementos visuales: extracción estructurada de información de facturas, capturas o diapositivas en pipelines de digitalización, aprovechando la rama vision protegida por el perfil iMatrix.
- Generación y revisión de código asistida: integrable en editores locales o en CI/CD para sugerir parches o explicar fragmentos Python, dado que el corpus de calibración enfatiza código y CoT.
- Agentes multi-paso con razonamiento: la modalidad *Thinking-Ready* y el soporte de tool calling permiten construir flujos tipo ReAct donde el modelo planifica, invoca herramientas y sintetiza resultados en local.
- Prototipado académico y reproducibilidad: al ser un GGUF de 4 bits con licencia Apache 2.0, sirve como base para experimentos reproducibles de comparación de cuantizaciones (iMatrix vs k-quants) en entornos sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas cuantitativas sobre el efecto de la cuantización (pérdida de perplejidad, MMLU, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: para un modelo de ~9,2 B en IQ4 (≈4,5–5 bits efectivos), un peso de ~5–5,5 GB más el proyector vision (varios cientos de MB) y la caché KV; en la práctica se recomienda reservar 7–9 GB de VRAM según longitud de contexto y tamaño de la imagen de entrada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 / 4080, RTX 4090, y GPUs de datacenter (A10, A100, H100) para despliegues concurrentes.
- Cabe en GPU consumer: sí, en tarjetas con ≥8 GB en IQ4_XS para contextos cortos, y con ≥10–12 GB para mayor margen con visión y contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas declaradas compatibles); el repo también etiqueta `endpoints_compatible` para uso vía endpoints estilo OpenAI.
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-i1-GGUF (este) | ~9,2 B | no disponible | Sí (mmproj) | Apache 2.0 | GGUF en HF, 1.487 descargas |
| Qwen/Qwen3.5-9B-Base (original) | ~9,2 B | no disponible | Sí | Apache 2.0 | Pesos originales en HF |
| ggufvault/Qwen3.5-9B-Base-GGUF (k-quants estándar) | ~9,2 B | no disponible | Sí | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) |
| Alternativas multimodales ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de terceros de la misma categoría (multimodal ~9B con GGUF). Las únicas alternativas concretas son el propio base model y la variante k-quants del mismo publicador.

## Limitaciones y advertencias

- Alucinación: como cualquier modelo generativo, puede inventar detalles al describir imágenes o citar información ausente; el modo «thinking» no elimina este riesgo.
- Cuantización agresiva: IQ4_XS/IQ4_NL introduce pérdida frente al base en FP16, especialmente en razonamiento matemático y tareas de visión fina; el efecto exacto no está cuantificado en la model card.
- Idiomas: no se documentan explícitamente; aunque el linaje Qwen es multilingüe, no se puede garantizar calidad en lenguas distintas del inglés o el chino sin evaluación.
- Ventana de contexto: no disponible; conviene verificarla antes de desplegar en aplicaciones de contexto largo.
- Proyector vision: si no se acompaña el GGUF del fichero `mmproj` correspondiente, el modelo se degrada a texto o falla al procesar imágenes; es un paso crítico en Ollama/LM Studio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del base model Qwen/Qwen3.5-9B-Base por si el publicador original añade términos adicionales (no disponibles en la información proporcionada).
- Reputación del publicador: es un re-quantizador de terceros (ggufvault), no el autor original del modelo; la calidad de la cuantización depende del perfil iMatrix y el corpus de calibración citados.
- Enlaces y descargas bajas (1.487 descargas, 1 «like») sugieren poca validación comunitaria; conviene hacer evaluación propia antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante k-quants estándar: https://huggingface.co/ggufvault/Qwen3.5-9B-Base-GGUF
- Perfil del publicador: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Dataset de calibración citado: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (en Hugging Face).
