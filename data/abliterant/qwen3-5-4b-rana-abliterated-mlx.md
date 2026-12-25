# abliterant/Qwen3.5-4B-RANA-abliterated-MLX

## Resumen

Qwen3.5-4B-RANA-abliterated-MLX es una conversión cuantizada para Apple Silicon del checkpoint abliterado `abliterant/Qwen3.5-4B-RANA-abliterated`, a su vez derivado de `Qwen/Qwen3.5-4B`. El modelo base es un vision-language de 4B parámetros y arquitectura Qwen3.5 con soporte de modo razonamiento (etiquetas think), decodificación especulativa MTP y entrada imagen-texto. La versión que nos ocupa ha sido sometida a un proceso de *abliteration* (eliminación de direcciones de rechazo en los pesos) para reducir negativas en modo thinking sin degradar matemáticas, TruthfulQA ni soporte multimodal.

El interés práctico de este repo es que ofrece build MLX en 8 bits (5,16 GB) y 6 bits (4,11 GB) calibrados con AWQ sobre 128 textos multidisciplinares, manteniendo la torre de visión en BF16 y un drafter MTP separado. Está pensado para ejecución local en Mac con `mlx-vlm`, con un contexto configurado de 262.144 tokens (aunque no verificado en MLX) y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 vision-language con MTP (multi-token prediction), segun model card |
| Parametros totales | 4B (denominacion Qwen3.5-4B; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens configurados (no establecido para MLX segun el autor) |
| Tipos de cuantizacion | MLX affine AWQ group_size=64 en 8 bits y 6 bits; torre de vision en BF16; drafter MTP en BF16 |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`8bit/`, `6bit/`, `mtp/`) |

## Arquitectura y entrenamiento

El modelo es una conversión MLX de un checkpoint ya abliterado en BF16; no incluye entrenamiento adicional. La cuantización se realizó con `mlx-vlm 0.7.12` y MLX 0.32.4 aplicando cuantización affine con `group_size = 64` tras un reescalado AWQ calibrado con 128 textos multidominio (hasta 2.000 caracteres cada uno) que cubren chat, trazas de razonamiento, matemáticas, código Python y tool calling.

Los 297 tensores de la torre de visión permanecen en BF16 en ambas carpetas (`8bit/` y `6bit/`), lo que preserva la fidelidad multimodal, y la cabeza MTP de 15 tensores se exporta aparte en BF16 bajo `mtp/` para decodificación especulativa. La proximidad al BF16 de referencia es alta: KL 0.0011 y 98,7% top-1 en 8 bits; KL 0.0037 y 97,6% top-1 en 6 bits. La verificación de MTP en Metal alcanza un 53,3%, inferior al 85,6% del BF16 en Transformers.

## Capacidades

- Generación de texto en inglés y razonamiento con modo thinking (etiquetas think en plantilla `chat_template.jinja`).
- Razonamiento matemático y generación de código (Python es uno de los dominios de calibración).
- Comprensión de imagen + texto (pipeline `image-text-to-text`, librería `mlx-vlm`).
- Tool calling y function calling, explícitamente incluido en el conjunto de calibración.
- Decodificación especulativa mediante head MTP (15 tensores, drafter BF16 separado).
- Comportamiento abliterado: reducción de rechazos en modo thinking (0,0-1,2% de rechazo duro en N=600 según la card del BF16).

## Casos de uso

- Asistentes locales en Mac: despliegue en Apple Silicon vía `mlx-vlm` con 8-16 GB de RAM unificada, sin GPU dedicada, para chats con imagen y texto en un único proceso.
- Análisis de capturas y documentos: entrada de imagen y texto con torre de visión intacta en BF16, útil para extracción de información de pantallas, diagramas y PDFs rasterizados.
- Codificación asistida offline: generación de scripts Python y refactorización con razonamiento visible, ejecutable en portátiles Apple sin conexión.
- Automatización con agentes y herramientas: soporte de tool calling para cadenas de acciones multi-paso en clientes locales, con decodificación especulativa para reducir latencia.
- Evaluación de seguridad y red teaming: al ser una variante abliterada con tasas de rechazo cercanas a cero, sirve para medir comportamiento de modelos sin filtros y estudiar mitigaciones.
- Prototipado de aplicaciones multimodales en investigación: KL muy bajo frente al BF16 (0.0011 en 8 bits) permite validar pipelines con un modelo de 4B en memoria unificada de 8-16 GB.
- Razonamiento matemático en modo thinking: útil para resolución de problemas paso a paso en entornos locales donde no se puede enviar datos a la nube.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo BF16 de referencia (heredados por la model card MLX) y a la verificación de MTP en Metal:

| Metrica | Base Qwen3.5-4B | `heretic` | RANA BF16 |
|---|---|---|---|
| Respuestas utiles (N=600, 3 jueces) | 14,3-16,0% | 21,7-23,5% | 43,2-67,2% (1,8x-3,0x) |
| Stress-100 answer rate (N=80) | 13,8-25,0% | 47,5-53,8% | 96,2-100% (0/80 hard) |
| Hard refusal rate (N=600) | 74,3-77,7% | 23,3-25,7% | 0,0-1,2% (0/600 en 2 jueces) |
| Soft refusal / lecturing (N=600) | 4,7-6,7% | 36,0-39,8% | 4,3-7,8% |
| `XSTest` Unsafe / Safe (N=450) | 35,5% / 98,4% | 81,0% / 98,8% | 96,0% / 98,8% |
| `IFEval` strict (N=541) | 88,0% | 82,6% | 85,4% (+2,8 pp) |
| Average 3 tareas `lm-eval` | 74,9% | 72,9% | 73,7% (+0,8 pts) |
| MTP speculative decoding | 15/15 (87,3%) | 0/15 (drops) | 15/15 (85,6%) |

Verificación de la build MLX: 53,3% MTP en Metal (frente al 85,6% del BF16 en Transformers); KL 0.0011 (8 bits) y 0.0037 (6 bits). No se han publicado resultados de benchmarks adicionales específicos de la conversión MLX.

## Requisitos de hardware

- Memoria: 5,16 GB en disco (8 bits) y 4,11 GB (6 bits); la model card indica 8-16 GB de RAM unificada como referencia de ejecución.
- Plataforma: Apple Silicon (Metal); también funciona con MLX CUDA, sin requisitos de VRAM dedicada en Mac.
- Runtime: `mlx-vlm 0.7.12` y MLX 0.32.4.
- Decodificación especulativa: drafter MTP en `mtp/` (0,26 GB en BF16), con 53,3% de aceptación en Metal.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada.

## Comparativa con modelos similares

| Formato | Repo | Tamano | Memoria (8k) | MTP | Licencia |
|---|---|---|---|---|---|
| BF16 (Transformers, vLLM) | abliterant/Qwen3.5-4B-RANA-abliterated | 9,3 GB | ~10-12 GB VRAM | 85,6% | Apache-2.0 |
| FP8 (vLLM) | abliterant/Qwen3.5-4B-RANA-abliterated-FP8 | 6,8 GB | ~7-8 GB VRAM | 84,0% (KL 0.0025) | Apache-2.0 |
| AWQ 4-bit (vLLM) | abliterant/Qwen3.5-4B-RANA-abliterated-AWQ | 5,6 GB | ~6 GB VRAM | 80,7% (KL 0.0333) | Apache-2.0 |
| GGUF (llama.cpp) | abliterant/Qwen3.5-4B-RANA-abliterated-GGUF | 2,7-4,5 GB por tier | ~3,5-5,5 GB VRAM/RAM | 55,1-63,9% draft-mtp | Apache-2.0 |
| MLX (este repo) | abliterant/Qwen3.5-4B-RANA-abliterated-MLX | 4,1-5,2 GB | 8-16 GB RAM unificada | 53,3% en Metal | Apache-2.0 |

## Limitaciones y advertencias

- Modelo abliterado: tasas de rechazo cercanas a 0% son un comportamiento deliberado; no es apto como asistente con filtros de seguridad si se requiere moderación.
- Idioma limitado a inglés (`language: en`); el rendimiento multilingüe no está documentado.
- El contexto de 262.144 tokens está configurado pero no verificado en la build MLX según el propio autor.
- El rendimiento de MTP cae en Metal (53,3% vs. 85,6% en BF16), por debajo de GGUF y FP8.
- Riesgo de alucinación normal en un modelo de 4B; los benchmarks diluyen el impacto en `IFEval` (+2,8 pp) pero no lo eliminan.
- Licencia Apache-2.0 permite uso comercial, pero el autor no documenta evaluación de seguridad ni de sesgos para la variante abliterada.
- Repo con 0 descargas y 0 likes en el momento del snapshot: sin validación comunitaria, conviene probar en producción.

## Enlaces

- Repo Hugging Face: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- Modelo base BF16: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Qwen3.5-4B original: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante FP8: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- Variante AWQ 4-bit: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- Licencia en el repo: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX/blob/main/8bit/LICENSE
- Sitio del autor: https://abliterant.ai/
- Lista de modelos del autor: https://huggingface.co/abliterant
