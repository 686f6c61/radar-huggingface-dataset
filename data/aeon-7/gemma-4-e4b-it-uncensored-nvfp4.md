# AEON-7/Gemma-4-E4B-it-Uncensored-NVFP4

## Resumen

Gemma-4-E4B-it-Uncensored-NVFP4 es un modelo borrador (drafter) para decodificación especulativa EAGLE, publicado por AEON-7 a partir de una cuantización NVFP4 AWQ del modelo base TrevorJS/gemma-4-E4B-it-uncensored. Su función no es generar respuestas finales por sí mismo, sino proponer tokens que un modelo objetivo verifica, en concreto el modelo Gemma 4 26B-A4B-it-uncensored cuantizado también a NVFP4. La arquitectura es Gemma 4 con 42 capas (35 de ventana deslizante de 512 tokens y 7 de atención completa), tamaño oculto de 2560 y 8 cabezas de atención con 2 cabezas KV.

La cuantización se realizó con NVIDIA ModelOpt 0.42.0 en formato NVFP4 AWQ, dando un tamaño de pesos de 9,6 GB. El modelo está orientado a GPUs Blackwell (SM 12.1) como la DGX Spark (GB10), y se distribuye con parches de vLLM 0.19.1 y una imagen Docker precompilada para desplegar decodificación especulativa con el modelo objetivo.

Su relevancia actual radica en que permite acelerar la inferencia de un MoE de 26B parámetros en hardware Blackwell mediante decodificación especulativa nativa en FP4, un formato pensado para aprovechar los núcleos tensor de cuarta generación de esa arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (E4B EAGLE Drafter), transformer con atención de ventana deslizante y atención completa |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | NVFP4 AWQ (ModelOpt 0.42.0) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura extraídos de la model card: 42 capas (35 sliding-window + 7 full-attention), hidden size 2560, 8 cabezas de atención con 2 cabezas KV, head_dim 256, global_head_dim 512, ventana deslizante de 512 tokens, vocabulario de 262.144 tokens y tamaño de pesos de 9,6 GB.

## Arquitectura y entrenamiento

El modelo es un drafter EAGLE para decodificación especulativa sobre Gemma 4. La arquitectura base es Gemma 4 con 42 capas, de las cuales 35 emplean atención de ventana deslizante de 512 tokens y 7 emplean atención completa. El tamaño oculto es de 2560, con 8 cabezas de atención, 2 cabezas KV y dimensiones de cabeza de 256 (global_head_dim de 512). El vocabulario tiene 262.144 tokens. El contexto máximo soportado es de 131.072 tokens.

La cuantización se realizó con NVIDIA ModelOpt 0.42.0 en formato NVFP4 AWQ, orientada a GPUs Blackwell (SM 12.1) como la DGX Spark (GB10). El modelo base es TrevorJS/gemma-4-E4B-it-uncensored, una variante con los rechazos eliminados ("abliterated") del Gemma 4 E4B instruct. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal es el uso de decodificación especulativa EAGLE con NVFP4 nativo, que permite que el drafter proponga hasta 5 tokens por paso que el modelo objetivo de 26B MoE verifica en paralelo, acelerando la generación en hardware Blackwell.

## Capacidades

- Generación de texto y conversación multi-turno (modelo instruct).
- Razonamiento con modo de pensamiento (etiquetas think) y parser de razonamiento gemma4 en vLLM.
- Generación de código y tareas de programación (tag "coding").
- Soporte de tool calling y function calling, con parser de tool calls gemma4 y modo auto tool choice.
- Capacidades multimodales de visión (tags "vision", "vision-language", "multimodal", "image-text-to-text").
- Capacidades de agente y razonamiento multi-paso (tags "agentic", "agentic").
- Decodificación especulativa como drafter EAGLE (tag "draft-model", "drafter", "eagle").
- Soporte de contexto largo hasta 131.072 tokens con chunked prefill y prefix caching.
- Idiomas: inglés únicamente.
- Variante sin filtros de rechazo ("uncensored", "refusal-removed", "abliterated").

## Casos de uso

- Aceleración de inferencia en producción con Gemma 4 26B MoE: el modelo actúa como drafter EAGLE que propone hasta 5 tokens por paso, verificados por el modelo objetivo NVFP4 en vLLM. Es adecuado porque reduce la latencia de generación en GPUs Blackwell sin cambiar la calidad del modelo objetivo.
- Despliegue en NVIDIA DGX Spark (GB10): la cuantización NVFP4 AWQ y los parches de vLLM incluidos permiten servir el modelo objetivo de 26B con decodificación especulativa en memoria unificada, ajustando `--gpu-memory-utilization` a 0,6-0,7 para evitar page-thrashing.
- Asistentes conversacionales con contexto largo: el contexto de 131.072 tokens y el soporte de chunked prefill y prefix caching permiten gestionar conversaciones multi-turno extensas con reutilización de prefijos.
- Agentes con tool calling: los parsers gemma4 de tool calls y razonamiento integrados en vLLM permiten construir agentes que invocan funciones y encadenan pasos de razonamiento.
- Generación de código asistida: el tag "coding" y el soporte de function calling lo hacen apto para pipelines de asistencia a programación, siempre que se use junto al modelo objetivo.
- Procesamiento de documentos con visión: las capacidades vision-language permiten tareas image-text-to-text en entornos con GPU Blackwell.
- Investigación sobre decodificación especulativa: el repo incluye parches, configuraciones de despliegue y Dockerfile, lo que facilita reproducir y experimentar con EAGLE en FP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 9,6 GB en NVFP4 AWQ (el repo ocupa 10,2 GB).
- GPU recomendadas: NVIDIA Blackwell (SM 12.1), en particular DGX Spark (GB10) con memoria unificada; también otras GPUs Blackwell con VRAM discreta.
- No cabe en GPUs consumer no Blackwell de forma nativa, ya que NVFP4 requiere soporte de esa arquitectura.
- Despliegue: vLLM 0.19.1 con tres parches obligatorios (`eagle_patched.py`, `serving_chat_patched.py`, `modelopt_patched.py`) y la imagen `ghcr.io/aeon-7/vllm-spark-gemma4-nvfp4-awq:latest`.
- En DGX Spark, `--gpu-memory-utilization` debe mantenerse en 0,6-0,7; por encima de ~0,8 la memoria compartida CPU+GPU provoca page-thrashing. En GPUs con VRAM discreta se puede subir.
- Configuración de decodificación especulativa: `method: draft_model`, `num_speculative_tokens: 5`, `quantization: modelopt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON-7/Gemma-4-E4B-it-Uncensored-NVFP4 | Drafter EAGLE para Gemma 4 26B MoE | 131.072 | NVFP4 AWQ | Apache 2.0 | Hugging Face |
| TrevorJS/gemma-4-26B-A4B-it-uncensored | Modelo objetivo MoE 26B | no disponible | no disponible | no disponible | Hugging Face |
| AEON-7/Gemma-4-26B-A4B-it-Uncensored-NVFP4 | Modelo objetivo MoE 26B cuantizado | no disponible | NVFP4 | no disponible | Hugging Face |
| AEON-7/Gemma-4-31B-DECKARD-HERETIC-Uncensored-NVFP4 | Modelo Gemma 4 31B | no disponible | NVFP4 | no disponible | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo drafter: no está pensado para generar respuestas finales por sí solo; requiere el modelo objetivo Gemma 4 26B MoE NVFP4 y los parches de vLLM.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La variante "uncensored"/"abliterated" elimina los rechazos, lo que aumenta el riesgo de generar contenido inapropiado o no alineado con políticas de uso.
- Riesgo de alucinación inherente a los modelos de lenguaje; el drafter propone tokens que el modelo objetivo verifica, pero no elimina errores del objetivo.
- Requiere hardware Blackwell (SM 12.1) para NVFP4; no es desplegable en GPUs anteriores sin conversión.
- Depende de tres parches no oficiales de vLLM 0.19.1, lo que puede romperse con actualizaciones de vLLM.
- En DGX Spark, superar `--gpu-memory-utilization` de ~0,8 provoca page-thrashing en la memoria unificada.
- El recuento de parámetros del repo no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" puede implicar responsabilidades adicionales en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Gemma-4-E4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-E4B-it-uncensored
- Modelo objetivo: https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Modelo objetivo cuantizado: https://huggingface.co/AEON-7/Gemma-4-26B-A4B-it-Uncensored-NVFP4
- Repo GitHub: https://github.com/AEON-7/Gemma-4-E4B-it-Uncensored-NVFP4
- Repo de parches: https://github.com/AEON-7/Gemma-4-31B-DECKARD-HERETIC-Uncensored-NVFP4
- Imagen Docker: ghcr.io/aeon-7/vllm-spark-gemma4-nvfp4-awq:latest
