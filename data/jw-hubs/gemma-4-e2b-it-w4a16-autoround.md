# JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound

## Resumen

Gemma 4 E2B Instruct W4A16 AutoRound es una versión cuantizada a 4 bits del modelo multimodal `google/gemma-4-E2B-it`, publicada por el usuario JW-Hubs en Hugging Face. El modelo base es un mixture-of-experts (MoE) multimodal de Google que acepta entradas de texto, imagen y audio, y que se distribuye bajo licencia Gemma. Esta variante aplica cuantización de pesos INT4 con activaciones en BF16 (esquema W4A16) mediante la herramienta AutoRound de Intel, manteniendo las torres de visión, audio y los proyectores multimodales en precisión completa.

El interés de esta ficha radica en que reduce el peso del modelo a aproximadamente 14,9 GB en el repositorio, lo que facilita su despliegue en GPUs de consumo y en entornos con VRAM limitada, sin sacrificar las capacidades multimodales. El modelo cuenta con 3.490.496.835 parámetros totales según los safetensors publicados, y está pensado para servir mediante vLLM con la imagen Docker oficial `vllm/vllm-openai:gemma4`, que incluye los parches necesarios para Gemma 4.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantización reproducible para arquitecturas MoE multimodales complejas; por otro, ofrece una alternativa práctica para investigadores y desarrolladores que quieren evaluar Gemma 4 E2B en hardware asequible. La model card advierte de que la cuantización INT4 puede reducir la tasa de aceptación del modelo asistente de decodificación especulativa respecto al modelo original sin cuantizar. La fecha de creación del repositorio es el 2 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma4ForConditionalGeneration) con torres de visión y audio |
| Parametros totales | 3.490.496.835 |
| Parametros activos | no disponible |
| Longitud de contexto | 18.432 tokens (configurado en vLLM con `--max-model-len 18432`) |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones BF16), group size 128, simétrico; variantes AutoRound (RTN) y GPTQ |
| Idiomas soportados | en, multilingual |
| Licencia | gemma |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` es un modelo de mezcla de expertos (MoE) multimodal de la familia Gemma 4, implementado en la clase `Gemma4ForConditionalGeneration`. Acepta entradas de texto, imagen y audio, e incorpora torres específicas para visión y audio junto con proyectores multimodales que alinean las representaciones de cada modalidad con el espacio del modelo de lenguaje. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal de esta variante es la cuantización W4A16 aplicada exclusivamente a las capas lineales del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `per_layer_input_gate`, `per_layer_projection`), dejando las torres de visión, audio y proyectores en BF16 (la model card menciona FP32 en la tabla de cuantización). Se usó AutoRound en modo RTN (`iters=0`) por las restricciones de la arquitectura Gemma 4, con 256 muestras de calibración, longitud de secuencia 2048 y group size 128 simétrico. Algunas capas con formas no divisibles por 32 se omiten durante la cuantización, con impacto menor en precisión. El proceso se ejecutó en una NVIDIA A5000 de 24 GB con PyTorch 2.10.0 y CUDA 12.8. El modelo base soporta decodificación especulativa mediante el asistente oficial `google/gemma-4-E2B-it-assistant`, aunque la cuantización INT4 puede reducir su tasa de aceptación.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Comprensión de imágenes (image-text-to-text) con control del presupuesto de tokens visuales mediante `max_soft_tokens` (de 70 a 1120).
- Comprensión de audio, gracias a la torre de audio mantenida en precisión completa.
- Soporte de tool calling / function calling mediante `--enable-auto-tool-choice` y el parser `gemma4` en vLLM.
- Modo thinking configurable a través del chat template (`enable_thinking`), desactivado por defecto en la configuración de ejemplo.
- Capacidades multilingües (etiquetas `en` y `multilingual`).
- Compatible con endpoints OpenAI (`endpoints_compatible`).
- Decodificación especulativa opcional con el modelo asistente oficial, sujeta a menor tasa de aceptación por la cuantización.

## Casos de uso

- Asistente multimodal en local para desarrolladores: desplegar el modelo con vLLM en una GPU de 24 GB y consultar imágenes y audio mediante la API compatible con OpenAI, útil para prototipado rápido sin depender de servicios en la nube.
- Análisis de documentos y gráficos: usar `max_soft_tokens` en 280 o 560 para extraer información de diagramas, tablas e infografías en pipelines de procesamiento documental.
- Atención al cliente con soporte de imágenes: gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, aprovechando la ventana de 18.432 tokens para mantener contexto extenso.
- Transcripción y comprensión de audio en aplicaciones de accesibilidad: procesar clips de audio junto con texto para generar resúmenes o respuestas contextualizadas.
- Agentes con tool calling: integrar el modelo en flujos de agentes que invocan funciones externas (APIs, bases de datos) gracias al parser `gemma4` y al soporte de auto tool choice en vLLM.
- Evaluación de investigación en hardware asequible: comparar el rendimiento del modelo cuantizado frente al original en tareas multimodales, con un consumo de VRAM reducido que permite iterar en estaciones de trabajo con A5000 o RTX 4090.
- Generación de descripciones de imágenes para catálogos o inventarios: procesar lotes de imágenes con `max_soft_tokens` bajo (70-140) para maximizar throughput en tareas de etiquetado simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 14,9 GB, por lo que la inferencia en BF16 con pesos INT4 requiere aproximadamente 16-20 GB de VRAM, dependiendo de la longitud de contexto y del número de tokens visuales (`max_soft_tokens`).
- GPU recomendadas: NVIDIA A5000 24 GB (usada para la cuantización), RTX 4090 24 GB, A100 40/80 GB y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con contexto reducido y `max_soft_tokens` bajo.
- Opciones de despliegue: vLLM ≥ 0.19.0 con `--quantization autoround`, imagen Docker `vllm/vllm-openai:gemma4` (vLLM v0.19.1) o `vllm/vllm-openai:gemma4-0505-cu129` para decodificación especulativa; también es compatible con transformers.
- Latencia y throughput: no disponibles en la información proporcionada. La model card sugiere `--max-num-batched-tokens 16384`, `--enable-chunked-prefill` y `--enable-prefix-caching` para optimizar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Cuantizacion |
|---|---|---|---|---|---|
| Gemma 4 E2B it W4A16 AutoRound (este) | 3.490.496.835 | 18.432 | texto, imagen, audio | gemma | W4A16 INT4 |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | texto, imagen, audio | gemma | BF16 original |
| JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound-GPTQ | no disponible | no disponible | texto, imagen, audio | gemma | W4A16 INT4 (GPTQ) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización se realizó en modo RTN (`iters=0`) en lugar de AutoRound completo por restricciones de la arquitectura Gemma 4, lo que puede implicar una calidad algo inferior frente a una optimización completa.
- Algunas capas con formas no divisibles por 32 se omiten durante la cuantización, con un impacto menor pero no nulo en la precisión.
- La tasa de aceptación del modelo asistente de decodificación especulativa puede ser menor que con el modelo sin cuantizar.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluyen restricciones de uso aceptable; es necesario revisarlos antes de un despliegue en producción.
- El repositorio tiene pocas descargas (30) y ningún like, por lo que la validación comunitaria es limitada.
- La model card menciona que el repositorio original del proyecto gemma4-vllm parece no estar disponible; el flujo de cuantización se documenta en el repositorio del autor para garantizar la reproducibilidad.
- El modelo está etiquetado principalmente para inglés y multilingüe, sin garantías específicas de calidad en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante GPTQ: https://huggingface.co/JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound-GPTQ
- AutoRound (Intel): https://github.com/intel/auto-round
- AutoGPTQ: https://github.com/AutoGPTQ/AutoGPTQ
