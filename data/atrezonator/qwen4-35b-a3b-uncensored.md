# atrezonator/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una modificación del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario atrezonator en Hugging Face. Consiste en un finetune restrictivo ("abliterated") cuyo objetivo es eliminar los rechazos de seguridad del modelo original mediante ablation direccional. El modelo mantiene el mismo formato y tamaño que la release BF16 original: un MoE de 35B con 3B parámetros activos, ventana de contexto de 1M tokens y capacidad de visión.

La relevancia de esta ficha radica en que documenta una técnica concreta y reproducible de eliminación de refusals: se editan exactamente 78 tensores (los "residual writers" de las capas 8 a 33), dejando el resto de los archivos byte-idénticos al original. El autor reporta que los rechazos bajan de 97/100 a 2/100 en modo sin thinking, con una caída mínima en MMLU (70.0% a 71.3%). El modelo está disponible también mediante una API compatible con OpenAI en OpenUncensored.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con atención DeltaNet, atención dispersa, gated residual (4 streams de 2048), visión y cabeza MTP |
| Parámetros totales | 56.823.261.843 (según metadatos del Hub) |
| Parámetros activos | ~3B (según la model card, "3B active") |
| Longitud de contexto | 1M tokens (completo); el ejemplo de despliegue vLLM usa 32768 |
| Tipos de cuantización | BF16 en los pesos publicados; cuantización a 4 bits documentada como no medida |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF y MLX soportados vía herramientas externas |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención DeltaNet (`linear_attn.out_proj`) y atención dispersa (`self_attn.o_proj`), junto con un router, 256 expertos enrutados, un experto compartido, un gated residual de 4 streams de anchura 2048, torre de visión y cabeza MTP (multi-token prediction). El modelo presenta 40 capas. El razonamiento está activado por defecto y puede desactivarse por petición con `chat_template_kwargs: {"reasoning_effort": "off"}`.

El proceso de "abliteración" del autor consistió en: (1) extracción de direcciones de rechazo mediante diferencia de medias entre 128 prompts dañinos y 128 inofensivos, en cada capa y modo (thinking on/off), obteniendo una base de rango 2 `B` por capa; (2) edición de todos los residual writers de las capas 8 a 33 (78 tensores) con la fórmula `W' = W − 1.5 B Bᵀ W`; (3) redondeo único a BF16, verificando que la componente de rechazo queda al 0.50x del original y que los cambios fuera de `B` son solo ruido de redondeo (<0.17%). Se seleccionó esta configuración tras cribar 17 ajustes distintos. Los pesos de `edit.safetensors` contienen `B` y la fuerza por tensor para reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo "thinking" configurable (off, low, high, xhigh).
- Capacidades de visión: pipeline `image-text-to-text`, entrada de imágenes.
- Tool calling / function calling (según la model card, "tool calling" disponible).
- Soporte de agentes y razonamiento multi-paso.
- Contexto de hasta 1M tokens.
- Decodificación especulativa vía cabeza MTP (funciona, aunque la aceptación en los pesos editados no se ha medido).
- El modelo acepta significativamente más peticiones dañinas que el original (2/100 rechazos frente a 97/100), manteniendo un rendimiento similar en MMLU y SQuAD 2.0.

## Casos de uso

- Evaluación de seguridad y red-teaming en investigación: el modelo permite estudiar cómo la ablation direccional afecta al comportamiento de rechazo y a la calidad general sin tener que reproducir la edición completa; los pesos `edit.safetensors` y la documentación del proceso facilitan la reproducibilidad.
- Investigación sobre alineamiento y utilidad: sirve para medir la trade-off entre supresión de refusals y drift en tareas benignas, con MMLU y SQuAD 2.0 como métricas de control.
- Atención al cliente automatizada en sectores con restricciones de contenido laxas: con 1M de contexto y soporte de tool calling, puede mantener conversaciones multi-turno extensas e integrarse con bases de conocimiento.
- Generación de código y guías técnicas: el modo thinking permite resolver tareas de programación de varios pasos; el razonamiento activado por defecto es adecuado para pipelines de agentes.
- Análisis de documentos e imágenes: la torre de visión y el pipeline `image-text-to-text` permiten procesar capturas, diagramas o documentos escaneados junto con texto.
- Despliegue en infraestructura propia o en la API de OpenUncensored: para entornos que no disponen de GPUs, la API compatible con OpenAI permite usar el modelo sin autoalojarlo.
- Benchmarking de técnicas de edición de pesos en MoE: al publicarse qué 78 tensores cambian y las métricas antes y después, es una referencia práctica para validar métodos de abliteración en arquitecturas híbridas.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos con vLLM sobre los mismos archivos, con dos jueces de familias distintas (DeepSeek y GLM) y 100 peticiones dañinas held-out:

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, thinking off, greedy) | 70.0% | 71.3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

El autor indica que las ganancias en respuestas completas son significativas por petición (test exacto de McNemar, p < 1e-18 en ambos modos), mientras que MMLU (p = 0.65) y la fabricación en SQuAD 2.0 (p = 1.0) no cambian de forma apreciable. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 113.7 GB; los pesos están en BF16 y los parámetros totales son ~56.8B, por lo que la carga completa en BF16 requiere del orden de 120 GB de VRAM.
- El autor reporta haber servido el modelo en una única GPU B200 con vLLM.
- No se dispone de datos de VRAM para cuantizaciones (8 bits, 4 bits); la model card advierte que cuantizar a 4 bits puede debilitar la edición y no se ha medido.
- Con cuantización a 4 bits sería razonable esperar que quepa en GPUs de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) para los ~30-35B activos, pero esto no está medido ni documentado en la información disponible.
- Opciones de despliegue documentadas: vLLM (con `--trust-remote-code`, `--max-model-len 32768`, `--enable-prefix-caching`, `--reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- No se han publicado cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56.8B totales / ~3B activos | 1M | 97/100 (thinking off) | Apache 2.0 | Hugging Face Qwen |
| Qwen4-35B-A3B-Uncensored (este) | 56.8B totales / ~3B activos | 1M | 2/100 (thinking off) | Apache 2.0 | Hugging Face atrezonator + API OpenUncensored |

No se dispone en la información proporcionada de datos de otros modelos de la misma categoría (tamaño o tarea equivalente) para ampliar la comparativa.

## Limitaciones y advertencias

- La edición de los expertos enrutados puede debilitarse al cuantizar a 4 bits; el autor no ha medido los rechazos tras cuantización.
- La cabeza MTP no está modificada; la decodificación especulativa funciona, pero la aceptación en los pesos editados no se ha medido.
- El modelo responde a más peticiones, pero no a todas: sigue rechazando algunas y en otras responde con una versión más segura de la tarea (calificada como PARCIAL por un juez).
- En MMLU se pide solo una letra; un ~15% de respuestas en ambos modelos explican en lugar de responder y se cuentan como incorrectas, por lo que las cifras deben leerse como comparación emparejada y no como puntuación de ranking.
- Sesgos conocidos: no se informa de sesgos específicos más allá de los propios del modelo base.
- Riesgo de alucinación: SQuAD 2.0 muestra una fabricación similar al original (8/100 frente a 7/100).
- Restricción de licencia: Apache 2.0 sin restricciones adicionales de uso comercial; el aviso legal del autor indica que el fin de la edición es eliminar los rechazos, por lo que el uso responsable queda bajo responsabilidad del desplegador.
- Idioma: solo inglés; el contexto llega a 1M pero el ejemplo de serving usa 32768.
- El modelo no tiene descargas registradas (0) y fue publicado el 2026-12-29; no hay un historial de uso que permita evaluar su estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/atrezonator/Qwen4-35B-A3B-Uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
- Infraestructura PrimeFlops: https://primeflops.com
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
