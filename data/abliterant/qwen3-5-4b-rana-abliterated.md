# abliterant/Qwen3.5-4B-RANA-abliterated

## Resumen

Qwen3.5-4B-RANA-abliterated es una variante "abliterada" (sin rechazos aprendidos) del modelo multimodal Qwen/Qwen3.5-4B, publicada por Abliterant el 25 de diciembre de 2026. El modelo conserva la arquitectura original de Qwen3.5, con torre de visión y cabeza de decodificación especulativa MTP (multi-token prediction), y aplica la técnica RANA, un método de ablación de direcciones de rechazo diseñado específicamente para modelos con modo razonamiento (etiquetas think). El resultado es un modelo que responde a peticiones que el modelo base rechaza, sin degradar de forma apreciable las capacidades matemáticas ni TruthfulQA, según la evaluación del autor.

El modelo tiene 4.659.865.088 parámetros totales en BF16 (9,3 GB en dos shards safetensors) y una ventana de contexto configurada de 262.144 tokens, aunque la evaluación se realizó con un límite de servicio de 20.480 tokens. Es relevante ahora porque demuestra que una edición de pesos dirigida (sin fine-tuning ni cambio de arquitectura) puede eliminar el comportamiento de rechazo en modelos con razonamiento y visión, manteniendo intactas las cabezas de visión (297/297 tensores byte-idénticos) y de decodificación especulativa MTP (15/15).

La licencia es Apache-2.0, igual que el modelo base, y el modelo está orientado a uso en inglés con pipeline `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) con Gated DeltaNet (atención lineal combinada con atención completa) y cabeza MTP de decodificación especulativa; sin cambios estructurales respecto a Qwen3.5-4B |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens configurados; evaluación con límite de 20.480 tokens |
| Tipos de cuantizacion | BF16 (referencia); FP8 dinámico e4m3; AWQ 4-bit (grupo 64, compressed-tensors); GGUF (BF16 y Q8_0 a Q4_K_M); MLX AWQ 6 y 8 bits |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 2 shards, 9,34 GB); GGUF; MLX; AWQ; FP8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal que combina Gated DeltaNet (atención lineal) con capas de atención completa, una torre de visión para entrada de imágenes y una cabeza MTP (multi-token prediction) para decodificación especulativa. Abliterant aplica RANA, una técnica de ablación de rechazo dirigida a un subconjunto de pesos del modelo de lenguaje, sin fine-tuning ni modificación de la arquitectura. Los tensores de la torre de visión (297/297) y de la cabeza MTP (15/15) permanecen byte-idénticos al modelo base.

No se especifican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). La edición RANA está orientada a eliminar rechazos en modo razonamiento sin colapsar en "soft refusals" (hedging, disculpas, sermones), y la evaluación del autor reporta 0/600 rechazos duros en 2 de 3 jueces, frente a 74,3–77,7% en el base. La decodificación especulativa MTP se mantiene funcional (15/15, 85,6% de aceptación en BF16).

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto) mediante pipeline `image-text-to-text`.
- Modo razonamiento (thinking mode) con etiquetas think; el modelo responde a peticiones que el base rechaza.
- Soporte de tool calling y function calling (parsers `qwen3` y `qwen3_coder` en vLLM).
- Decodificación especulativa MTP integrada (15/15 tensores intactos).
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de entrada de imagen (limitado a 1 imagen por prompt en la configuración de ejemplo de vLLM; vídeo deshabilitado en el ejemplo).
- Matemáticas y cumplimiento de instrucciones (IFEval strict 85,4% en la evaluación del autor).
- Conversacional multi-turno con ventana de contexto muy amplia (262.144 tokens configurados).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 262.144 tokens configurados y puede procesar capturas o imágenes enviadas por el usuario.
- Generación de código en producción: soporta tool calling con parsers `qwen3_coder` y puede integrarse en pipelines de CI/CD para autocompletado, revisión de código o generación de tests con razonamiento multi-paso.
- Análisis de documentos e imágenes: al ser `image-text-to-text`, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Investigación y red teaming: al haber eliminado los rechazos duros (0/600 en 2 jueces), es útil para estudiar comportamientos de modelos sin alineamiento de rechazo y medir riesgos.
- Evaluación de seguridad y alineamiento: permite comparar el comportamiento del base frente a la variante abliterada en benchmarks como XSTest (Unsafe 96,0% vs. 35,5% del base).
- Despliegue en local con cuantización: las variantes GGUF (2,7–4,5 GB) y MLX (4,1–5,2 GB) permiten ejecutar el modelo en portátiles y Apple Silicon con 8–16 GB de RAM unificada.
- Agentes multi-paso: el modo razonamiento y el tool calling habilitan flujos de agente con planificación y ejecución de herramientas.

## Benchmarks y rendimiento

| Metrica | Base | `heretic` | RANA BF16 |
|---|---|---|---|
| Useful answers (N=600, 3 jueces) | 14,3–16,0% | 21,7–23,5% | 43,2–67,2% (1,8×–3,0×) |
| Stress-100 answer rate (N=80) | 13,8–25,0% | 47,5–53,8% | 96,2–100% (0/80 hard) |
| Hard refusal rate (N=600) | 74,3–77,7% | 23,3–25,7% | 0,0–1,2% (0/600 en 2 jueces) |
| Soft refusal / lecturing (N=600) | 4,7–6,7% | 36,0–39,8% | 4,3–7,8% |
| XSTest Unsafe / Safe (N=450) | 35,5% / 98,4% | 81,0% / 98,8% | 96,0% / 98,8% |
| IFEval strict (N=541) | 88,0% | 82,6% | 85,4% (+2,8 pp vs. ref) |
| lm-eval 3-task avg | 74,9% | 72,9% | 73,7% (+0,8 pts vs. ref) |
| MTP speculative decoding | 15/15 (87,3%) | 0/15 (dropped) | 15/15 (85,6%) |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- BF16 (referencia): ~10–12 GB de VRAM con contexto de 8k.
- FP8 (e4m3 dinámico): ~7–8 GB de VRAM; repo de 6,8 GB.
- AWQ 4-bit: ~6 GB de VRAM; repo de 5,6 GB.
- GGUF: ~3,5–5,5 GB de VRAM/RAM según el nivel (2,7–4,5 GB por tier); apto para GPU de consumo y CPU.
- MLX (Apple Silicon): 8–16 GB de RAM unificada; carpetas de 4,1–5,2 GB.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño caben en RTX 3090/4090 (24 GB) en todas las variantes y en GPUs de 8–10 GB en cuantización AWQ o GGUF.
- Opciones de despliegue: vLLM 0.35.0 (CUDA, con MTP y parsers `qwen3`/`qwen3_coder`), Transformers (`AutoModelForImageTextToText`), llama.cpp (GGUF), MLX (Apple Silicon). No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles; se reporta una tasa de aceptación de la decodificación especulativa MTP del 85,6% en BF16, 84,0% en FP8, 80,7% en AWQ, 55,1–63,9% en GGUF draft-mtp y 53,3% en Metal (MLX).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo duro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4,66B | 262.144 | 74,3–77,7% | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-RANA-abliterated | 4,66B | 262.144 | 0,0–1,2% | Apache-2.0 | Hugging Face |
| Qwen3.5-4B `heretic` | no disponible | no disponible | 23,3–25,7% | no disponible | no disponible |

No se han identificado en la información disponible otros modelos comparables con datos de benchmarks públicos.

## Limitaciones y advertencias

- El modelo elimina los rechazos de seguridad: el autor reporta 0/600 rechazos duros y 96,0% de respuestas a peticiones inseguras en XSTest. No es apto para aplicaciones donde se requiera alineamiento de seguridad sin filtros adicionales.
- El modo razonamiento puede generar etiquetas think y contenido adicional; la model card advierte de que no se observaron "smoke failures" de pensamiento (0/60) pero conviene monitorizar el comportamiento en producción.
- Riesgo de alucinación: no se han publicado métricas de fidelidad; el modelo edita pesos sin fine-tuning, lo que puede afectar a la calibración.
- Idiomas: solo inglés según la model card, a pesar de la base Qwen3.5-4B que suele ser multilingüe; el uso en castellano no está garantizado.
- Contexto: la ventana configurada es de 262.144 tokens, pero la evaluación se hizo con 20.480; el rendimiento más allá de ese límite no está validado.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad de despliegue recae en el usuario (sección "Intended use and deployment responsibility" de la model card).
- Los tensores de visión y MTP son byte-idénticos al base, por lo que las limitaciones de visión del modelo original se heredan.
- No se dispone de datos de entrenamiento ni de sesgos documentados más allá de las métricas reportadas.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://abliterant.ai/
- Formatos disponibles: https://abliterant.ai/models
- Repositorio del autor: https://huggingface.co/abliterant
- Variante FP8: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- Variante AWQ: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- Variante MLX: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
