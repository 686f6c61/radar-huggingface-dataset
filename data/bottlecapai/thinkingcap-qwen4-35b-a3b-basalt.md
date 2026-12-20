# bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt

## Resumen

ThinkingCap-Qwen4-35B-A3B-Basalt es una cuantización en formato Basalt del modelo ThinkingCap-Qwen4-35B-A3B, un ajuste fino de Qwen4-35B-A3B (Qwen Team, 2026) desarrollado por BottleCap AI. El modelo base es un transformer MoE (mixture of experts) de 35.000 millones de parámetros totales con 3.000 millones activos, y ThinkingCap lo modifica para reducir el número de tokens de salida un 29 % de media manteniendo una precisión media del 76,7 % frente al 77,9 % del modelo original (mediciones sobre bf16).

Esta build concreta empaqueta en un único fichero de 34,4 GB (frente a los 113,7 GB del bf16) los pesos, el tokenizador, el protocolo de chat, la torre de visión y dos drafters para decodificación especulativa. Está pensada para Basalt 0.8.0 o superior, un motor de inferencia local para GPU NVIDIA Blackwell (arquitectura `sm_120`, como RTX PRO 6000 y RTX 5090).

Su relevancia radica en hacer viable en hardware de consumo un MoE de 35B con visión, razonamiento con etiquetas think y decodificación especulativa integrada, con licencia Apache-2.0 y un formato optimizado para NVFP4 en Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención lineal, hyper-connections, capa MTP y torre de visión |
| Parámetros totales | 35B (según el nombre del modelo; el desglose exacto no está disponible) |
| Parámetros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados), int8 por filas (atención, atención lineal, expertos compartidos, cabeza de salida), BF16 (router, torre de visión), FP8 E4M3 (hyper-connections), IQ4_NL (tabla n-gram por capa), Q8_0 (embeddings) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (fichero único `.basalt`, 34,4 GB); también existen builds bf16, FP8, NVFP4, GGUF, RCO GGUF y MLX 4-bit/8-bit en el mismo autor |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos. La model card menciona componentes específicos: atención lineal, hyper-connections, una capa MTP (multi-token prediction) propia de Qwen actualizada el 2026-12-07 y una torre de visión en BF16. ThinkingCap es un ajuste fino del Qwen4-35B-A3B original orientado a "efficient thinking": reduce los tokens de salida un 29 % de media con una pérdida de precisión media de 1,2 puntos (76,7 % frente a 77,9 % en bf16). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La cuantización Basalt aplica NVFP4 calibrado con la receta propia de Basalt a los expertos enrutados, int8 con una escala FP32 por fila a atención, atención lineal, expertos compartidos y cabeza de salida, BF16 al router y FP8 E4M3 con escala BF16 por fila a las hyper-connections. Incluye dos drafters para decodificación especulativa: la capa MTP del propio modelo con vocabulario de borrador, y DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2 (Apache-2.0). La tabla n-gram por capa se almacena en IQ4_NL y puede leerse desde SSD o desde RAM con `--ple-io ram`.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables (`low`, `xhigh`).
- Razonamiento eficiente en tokens: reduce la salida un 29 % de media frente al modelo base.
- Capacidades de visión mediante la torre de visión incluida en BF16.
- Decodificación especulativa integrada con dos drafters (MTP y DFlash 2) para aumentar el throughput.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU Blackwell: el fichero de 34,4 GB cabe en una RTX 5090 o RTX PRO 6000, permitiendo ejecutar un MoE de 35B con visión sin depender de la nube.
- Razonamiento con presupuesto de tokens ajustado: el ajuste ThinkingCap reduce un 29 % los tokens de salida, lo que abarata y acelera tareas de razonamiento en producción donde el coste por token o la latencia importan.
- Análisis de documentos e imágenes: la torre de visión en BF16 permite tareas multimodales (descripción de imágenes, extracción de información de capturas o documentos escaneados) en local.
- Generación de texto de alta velocidad con decodificación especulativa: los drafters MTP y DFlash 2 permiten servir respuestas con menor latencia en motores compatibles con Basalt.
- Evaluación e investigación de cuantización NVFP4: el repo sirve como referencia para medir el impacto de NVFP4 en un MoE de 35B frente al bf16 (pérdida media de 1,2 puntos de precisión).
- Prototipado de agentes con modo de pensamiento configurable: el nivel de esfuerzo `low` o `xhigh` permite ajustar el equilibrio entre coste y precisión según la tarea.

## Benchmarks y rendimiento

La model card incluye una tabla de precisión a esfuerzo de razonamiento `low` comparando ThinkingCap bf16 con esta build Basalt, pero los valores numéricos de la tabla están truncados en la información disponible. Los únicos datos completos son los agregados del modelo: reducción del 29 % en tokens de salida y precisión media del 76,7 % (ThinkingCap) frente al 77,9 % (base), ambos en bf16. La model card advierte que los valores de precisión del modelo principal se reportan a esfuerzo `xhigh` y solo deben compararse dentro del mismo esfuerzo.

| Métrica | ThinkingCap bf16 | Base Qwen4-35B-A3B |
|---|---|---|
| Tokens de salida | -29 % de media | referencia |
| Precisión media | 76,7 % | 77,9 % |

No se han publicado en la información disponible los resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) ni la comparación numérica bf16 frente a Basalt.

## Requisitos de hardware

- VRAM estimada: el fichero Basalt ocupa 34,4 GB, por lo que se necesita una GPU con al menos ~36-40 GB de VRAM para cargarlo completo (los pesos del modelo más overhead de ejecución). La tabla n-gram puede leerse desde SSD para ahorrar RAM.
- GPU recomendadas: NVIDIA Blackwell `sm_120`, probado en RTX PRO 6000 y RTX 5090. No es compatible con generaciones anteriores según la documentación de Basalt.
- GPU de consumo: sí, cabe en una RTX 5090 (32 GB de VRAM) solo si parte de los pesos se descargan a RAM/SSD o si se usa el offload de la tabla n-gram; con 34,4 GB de pesos, una RTX 5090 de 32 GB queda justa y requerirá gestión de memoria. En RTX PRO 6000 (96 GB) cabe con holgura.
- Despliegue: exclusivamente mediante el motor Basalt 0.8.0 o superior (`github.com/jesdga95/basalt`). No se menciona soporte en vLLM, llama.cpp, Ollama o TGI para este formato; el autor publica builds GGUF y MLX para otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | Apache-2.0 | Basalt (Blackwell) | 34,4 GB, visión, 2 drafters |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 35B / 3B activos | No disponible | Apache-2.0 | safetensors | 113,7 GB, referencia de precisión |
| ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B / 3B activos | No disponible | Apache-2.0 | NVFP4 | Build alternativa del mismo autor |
| ThinkingCap-Qwen4-35B-A3B-GGUF | 35B / 3B activos | No disponible | Apache-2.0 | GGUF | Para llama.cpp y motores compatibles |
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | No disponible | No disponible | Modelo original de Qwen Team, 2026 |

No se dispone de datos de rendimiento por benchmark para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- La precisión de esta build Basalt a esfuerzo `low` no está completa en la información disponible; la pérdida media conocida (1,2 puntos frente al base) corresponde al bf16, no necesariamente a esta cuantización.
- Requiere hardware NVIDIA Blackwell (`sm_120`) y el motor Basalt 0.8.0 o superior; no es portable a GPUs Ampere, Ada ni a motores estándar como vLLM o llama.cpp.
- Los valores de precisión solo son comparables dentro del mismo nivel de esfuerzo de razonamiento (`low` frente a `xhigh`).
- La tabla n-gram por capa en IQ4_NL puede leerse desde SSD, lo que introduce dependencia de almacenamiento y posible latencia adicional.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.
- El drafter DFlash 2 proviene de un tercero (RadixArk) bajo Apache-2.0; conviene verificar su compatibilidad y licencia en despliegues comerciales.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo principal bf16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Build FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Build NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Build GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Build RCO GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-RCO-GGUF
- Build MLX 4-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-8bit
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta de cuantización Basalt para Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Web del autor: https://www.bottlecapai.com/
