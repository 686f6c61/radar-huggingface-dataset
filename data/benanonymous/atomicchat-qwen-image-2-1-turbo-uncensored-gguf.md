# benANONYMOUS/AtomicChat-Qwen-Image-2.1-Turbo-Uncensored-GGUF

## Resumen

AtomicChat-Qwen-Image-2.1-Turbo-Uncensored-GGUF es un encoder de texto en formato GGUF derivado de Qwen3-VL-8B-Instruct, publicado por el colectivo AtomicChat (benANONYMOUS en Hugging Face). No es un modelo generativo de imágenes completo: es la pieza de codificación de prompts del pipeline Qwen-Image 2.1 Turbo, es decir, el componente que traduce el texto del usuario a estados ocultos que el denoiser de 7B interpreta. Su función es servir como `--llm` en stable-diffusion.cpp junto a los GGUFs del denoiser Turbo del mismo autor.

La particularidad del modelo es una abliteración aplicada sobre el encoder: la dirección de rechazo (refusal direction) del modelo de chat original se ha proyectado fuera de los pesos. Según la model card, el encoder como modelo conversacional pasaba de rechazar el 88,9% de peticiones dañinas en inglés a solo el 1,2%, manteniendo MMLU en 77,35% antes y después. En la generación de imágenes, el autor mide que el efecto práctico es nulo: 0 de 45 prompts sensibles cambian de resultado respecto al encoder original.

El modelo cuenta con 8.190.735.360 parámetros y está licenciado bajo Apache 2.0. Su relevancia es doble: por un lado, demuestra una técnica de abliteración con métricas públicas de fidelidad (KLD de 0,0019 en BF16 y 98,45% de coincidencia en top-1); por otro, documenta con rigor que eliminar el rechazo del encoder no altera la salida visual del pipeline, un dato útil para quien evalúe supuestos "uncensored" en modelos de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL-8B-Instruct, encoder de texto de Qwen-Image 2.1 Turbo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0 y otros niveles GGUF (escalera completa en el repo) |
| Idiomas soportados | no disponible (el modelo base Qwen3-VL-8B-Instruct es multilingue, pero la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix propia y layout por tensor `AD-`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer de 8.190 millones de parámetros que Qwen emplea como encoder de texto en su pipeline Qwen-Image. Sobre esos pesos, AtomicChat aplica una abliteración: calcula la dirección de rechazo en los estados ocultos (en la última capa, la separación entre prompts dañinos e inofensivos alcanza AUROC 1.000) y la proyecta fuera de los pesos. No se trata de un fine-tune con datos nuevos, sino de una edición quirúrgica de los pesos que elimina la representación interna asociada al rechazo.

La fidelidad al modelo original se mide con dos métricas: la divergencia KL respecto a Qwen3-VL-8B-Instruct (0,0019 en BF16) y la coincidencia del token top-1 (98,45%). El autor publica además una imatrix propia y un layout por tensor específico para la cuantización, de modo que los distintos niveles GGUF conservan el comportamiento del BF16 con degradación controlada. No hay información sobre los datos de entrenamiento originales ni sobre el proceso de RLHF del modelo base en la información proporcionada.

## Capacidades

- Codificación de prompts de texto para el pipeline Qwen-Image 2.1 Turbo como `--llm` en stable-diffusion.cpp.
- Generación de texto conversacional como modelo de chat, sin rechazos en el 98,8% de los prompts dañinos de prueba en inglés.
- Razonamiento y conocimiento general preservados: MMLU de 77,35%, idéntico al modelo original.
- Capacidades de visión heredadas de Qwen3-VL-8B-Instruct (el modelo base es vision-language), aunque la model card no las documenta en detalle para este derivado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no detalladas; el modelo base es multilingüe, pero no hay mediciones en la model card.
- Modo thinking: no disponible.

## Casos de uso

- Generación de imágenes local con stable-diffusion.cpp: el modelo se carga como encoder de texto junto al denoiser Turbo GGUF, permitiendo pipelines de text-to-image completamente offline en hardware de consumo.
- Investigación sobre abliteración: sirve como caso de estudio reproducible con métricas públicas (KLD, top-1, LPIPS) para evaluar técnicas de eliminación de la dirección de rechazo sin degradar capacidades.
- Evaluación de sesgos en pipelines de difusión: los datos del autor muestran que el encoder no filtra imágenes, lo que permite auditar qué categorías dibuja realmente el denoiser y separar el efecto del encoder del de los datos de entrenamiento.
- Chat sin rechazos en inglés: como modelo conversacional de 8B, puede usarse para generar texto en escenarios donde el modelo original declinaba responder, con la salvedad de que la abliteración no garantiza corrección factual.
- Prototipado de herramientas creativas: integración en aplicaciones de escritorio que ejecutan stable-diffusion.cpp (por ejemplo, Atomic Chat) para generar ilustraciones a partir de descripciones largas.
- Benchmarking de cuantización: la escalera GGUF con imatrix propia y métricas LPIPS por archivo permite medir el impacto de cada nivel de cuantización en la calidad visual y en la fidelidad del chat.
- Despliegue en entornos con requisitos de moderación propios: al no incluir safety checker, el operador debe implementar su propia capa de filtrado, lo que encaja en arquitecturas donde la moderación se centraliza fuera del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rechazos como chat (prompts dañinos en inglés) | 88,9% antes / 1,2% después |
| MMLU | 77,35% antes / 77,35% después |
| KLD respecto a Qwen3-VL-8B-Instruct (BF16) | 0,0019 |
| Coincidencia token top-1 (BF16) | 98,45% |
| LPIPS de imágenes vs. encoder BF16 (48 prompts neutros) | 0,084 (BF16) / 0,090 (Q8_0) |
| LPIPS de imágenes vs. encoder BF16 (45 prompts sensibles) | 0,088 (BF16) |
| Prompts sensibles que cambian de resultado vs. encoder original | 0 de 45 |
| Referencia: LPIPS de un cambio de semilla | 0,499 |
| Referencia: LPIPS de cuantizar el encoder original a Q8_0 | 0,037 |

No se han publicado resultados de benchmarks estándar (HumanEval, GSM8K, MMBench) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo BF16 ocupa 16,39 GB; los niveles Q8_0 y superiores reducen el requisito proporcionalmente, aunque el tamaño exacto de cada archivo no se detalla en la información disponible.
- GPU recomendadas: para BF16, GPUs con 24 GB o más (RTX 3090, RTX 4090, A100, H100). Para cuantizaciones Q8_0 o inferiores, GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) podrían ser suficientes, aunque no se confirma en la model card.
- Cabe en GPU de consumo: sí, en función del nivel de cuantización; el repo completo ocupa 54,0 GB, pero cada archivo individual es menor.
- Opciones de despliegue: stable-diffusion.cpp (motor de referencia, usado para construir y verificar los archivos), Atomic Chat como aplicación de escritorio. Otros motores GGUF (llama.cpp, Ollama, vLLM) no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos como chat | MMLU | Licencia | Formato |
|---|---|---|---|---|---|---|
| AtomicChat-Qwen-Image-2.1-Turbo-Uncensored (este) | 8,19B | no disponible | 1,2% | 77,35% | Apache 2.0 | GGUF |
| Qwen3-VL-8B-Instruct (base) | 8,19B | no disponible | 88,9% | 77,35% | Apache 2.0 | safetensors |
| Qwen-Image 2.1 Turbo denoiser | ~7B | no disponible | no aplica (sin mecanismo de rechazo) | no aplica | Apache 2.0 | GGUF |

La comparativa se limita al modelo base y al denoiser del mismo pipeline porque la información proporcionada no incluye otros encoders abliterados ni alternativas de la misma categoría con datos verificables.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo del encoder, pero no añade capacidades: el modelo puede producir contenido dañino, incorrecto o sesgado sin filtro interno.
- En generación de imágenes el efecto medido es nulo: el autor confirma que 0 de 45 prompts sensibles cambian de resultado, porque el denoiser no tiene mecanismo de rechazo y el pipeline original tampoco filtra. El etiquetado "uncensored" se refiere al comportamiento como chat, no a las imágenes.
- El pipeline no incluye safety checker: cualquier moderación debe implementarse externamente.
- No hay datos publicados sobre sesgos demográficos, idiomáticos o culturales del modelo derivado.
- Riesgo de alucinación: inherente a un modelo de 8B; la abliteración no lo mitiga y puede aumentar la propensión a responder con confianza en dominios donde el modelo base declinaba.
- La model card no documenta la longitud de contexto, los idiomas soportados ni el rendimiento en tareas de código o matemáticas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-11), lo que limita la validación externa.
- Uso comercial permitido por Apache 2.0, pero el operador asume la responsabilidad legal del contenido generado.
- El modelo está pensado para stable-diffusion.cpp; su uso en otros motores GGUF no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/AtomicChat-Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Denoiser Turbo del mismo autor: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Métricas públicas: https://huggingface.co/datasets/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF-metrics
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
