# Ash-Eriga/Inkling-2-Mini-Thinkingless-GGUF

## Resumen
Inkling-2-Mini-Thinkingless-GGUF es la colección de cuantizaciones en formato GGUF de Ash-Eriga/Inkling-2-Mini-Thinkingless, la variante "merged, zero-training Weight-Space Programming" del modelo thinkingmachines/Inkling-2-Mini. Elaborado por el usuario Ash-Eriga, empaqueta en un único repositorio 14 cuantizaciones (de IQ3_XS a Q8_0, más NVFP4 e IQ4_NL), el proyector multimodal de visión (mmproj) en BF16 y Q8_0, un draft model opcional para decodificación especulativa (dspark) y adaptadores LoRA F32 para aplicar el ajuste Thinkingless de forma dinámica.

El modelo subyacente es un MoE con arquitectura de transformer con bucles (looped-transformer) y un tamaño de pesos completos de 26.070.385.152 parámetros según los metadatos del Hub. El rasgo distintivo es el ajuste "Thinkingless": cinco capas de atención rank-1 (blk.{0,11,12,16,17}.attn_output.weight) que se conservan en BF16 exacto en todas las cuantizaciones para preservar la actualización en el espacio de pesos sin pérdida de cuantización.

Su relevancia práctica radica en que permite ejecutar un MoE de ~26.000 millones de parámetros con capacidades de visión y razonamiento ajustable en llama.cpp (build b13721 o superior, con soporte inkling2_loop), ofreciendo un abanico de cuantizaciones desde 11,25 GiB (IQ3_XS) hasta 25,94 GiB (Q8_0) que cubren desde GPUs de consumo hasta servidores. La licencia es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped-transformer (transformer con bucles) |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en esta ficha (el modelo base cita benchmarks GPQA-Diamond a 64k) |
| Tipos de cuantizacion | IQ3_XS (11,25 GiB), Q3_K_S (11,80 GiB), IQ3_M (12,06 GiB), Q3_K_M (12,83 GiB), IQ4_XS (13,44 GiB), Q4_K_S (15,01 GiB), Q4_K_M (16,33 GiB), NVFP4 (16,45 GiB), IQ4_NL (16,45 GiB), Q5_K_M (18,58 GiB), Q6_K (21,92 GiB), Q8_0 (25,94 GiB); mmproj BF16 (612,1 MiB) y Q8_0 (329,9 MiB); dspark Q8_0 (385,4 MiB); LoRA F32 (106,0 KiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 255,9 GB |
| Modelo base | Ash-Eriga/Inkling-2-Mini-Thinkingless (relacion: quantized) |
| Pipeline | image-text-to-text (multimodal) |
| Descargas / likes | 27.344 / 46 |
| Fecha de creacion / actualizacion | 2026-12-26 / 2026-12-29 |

## Arquitectura y entrenamiento
El modelo base es de tipo MoE construido sobre un transformer con bucles (inkling2_loop), una variante que repite el cómputo de ciertos bloques, lo que en llama.cpp requiere una build con soporte específico (b13721 o superior). Sobre ese esqueleto, Inkling-2-Mini-Thinkingless aplica lo que el autor denomina "Weight-Space Programming": un ajuste de rango 1 fusionado en cinco capas de atención (blk.{0,11,12,16,17}.attn_output.weight) sin entrenamiento adicional ("zero-training"). En todas las cuantizaciones del repositorio esas cinco capas se mantienen en BF16 exacto para no degradar la actualización, mientras el resto de pesos (expertos MoE y capas densas) se cuantiza con imatrix (IQ3_XS hasta Q6_K) o con receta NVFP4/IQ4_NL (expertos en L0–19 y Q8_0 en el resto).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO del modelo original; esta información no aparece en la documentación proporcionada. Sí se documentan los detalles del proceso de cuantización: los archivos imatrix (IQ2_XS a Q6_K) usan la matriz de importancia conversacional calibration-v6 (imatrix.gguf) de ggml-org/Inkling-2-Mini-GGUF, con crédito a ggml-org, bartowski, kalomaze y Dampf. Además del modelo principal se incluyen dos LoRA F32 de 106,0 KiB: thinkingless_lora.gguf (adaptador rank-1 Thinkingless exacto, aplicable con --lora sobre cualquier GGUF base de Inkling-2-Mini) y thinkingless_control.gguf (control ortogonal causal con norma igualada), lo que sugiere un diseño orientado a evaluar causalmente el efecto del ajuste Thinkingless.

## Capacidades
- Generación de texto conversacional con modo "thinkingless" (razonamiento ligero o nulo) y profundidad de razonamiento configurable mediante reasoning_effort: none, minimal, low, medium, high (por defecto), xhigh/max, o valores numéricos 0.0–0.99.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector multimodal mmproj (BF16 o Q8_0).
- Razonamiento y matemáticas con control fino del presupuesto de cómputo (etiquetas think gestionadas por el parámetro reasoning_effort).
- Capacidad de código evaluada por el autor en LiveCodeBench v6 (resultados en la model card del modelo base, no incluidos aquí).
- Decodificación especulativa opcional con el draft model dspark (Q8_0, 385,4 MiB) para acelerar la inferencia.
- Integración de servidor compatible con endpoints (endpoints_compatible) vía llama-server con plantilla Jinja (--jinja).
- Adaptación dinámica del ajuste Thinkingless mediante LoRA F32 (--lora) sobre checkpoints base sin fusionar.
- Multilingüismo: no confirmado; la lista de idiomas no está disponible.

## Casos de uso
- Servidor de chat multimodal en local: desplegar llama-server con Q4_K_M (16,33 GiB) o NVFP4 (16,45 GiB) más mmproj BF16 (612,1 MiB) para atender consultas de imagen y texto con razonamiento controlado por reasoning_effort, ajustando la latencia según el caso (none para respuestas rápidas, high para tareas complejas).
- Asistente de razonamiento con presupuesto de cómputo variable: usar el parámetro reasoning_effort (o valores 0.0–0.99) para graduar la profundidad de razonamiento en pipelines donde la latencia importa, evitando el coste fijo de un modelo siempre en modo "thinking".
- Evaluación de cuantizaciones en hardware heterogéneo: el repositorio ofrece 12 cuantizaciones desde 11,25 GiB (IQ3_XS) hasta 25,94 GiB (Q8_0), permitiendo seleccionar el mejor equilibrio calidad/memoria para cada GPU (por ejemplo IQ3_M en 12 GB, Q4_K_M en 16 GB, Q8_0 en 32 GB).
- Aceleración con decodificación especulativa: cargar dspark Q8_0 (385,4 MiB) como draft model junto al GGUF principal para reducir la latencia en generaciones largas.
- Aplicar el efecto Thinkingless sobre checkpoints base: usar adapters/thinkingless_lora.gguf (106 KiB) con --lora sobre un GGUF base de Inkling-2-Mini no fusionado, útil para comparar el comportamiento con y sin el ajuste (junto con el adaptador de control ortogonal).
- Investigación sobre ajuste en el espacio de pesos: el par de adaptadores (experimental y control) permite reproducir experimentos controlados sobre el impacto del ajuste rank-1 en cinco capas de atención, con las capas preservadas en BF16 para evitar confusión por cuantización.
- Procesamiento de documentos con visión en local: flujo image-text-to-text con llama.cpp (llama-server --mmproj) para tareas de OCR, descripción de imágenes o VQA en entornos sin acceso a la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para este repositorio GGUF. La model card indica que los resultados completos de GPQA-Diamond (64k) en 6 niveles de esfuerzo y de LiveCodeBench v6 están en la model card del modelo base Ash-Eriga/Inkling-2-Mini-Thinkingless, que no se ha proporcionado en la información disponible; por tanto, no se incluyen cifras.

## Requisitos de hardware
- VRAM mínima estimada (sin contar KV cache ni overhead): 11,25 GiB con IQ3_XS; 12,01 GiB con IQ3_M; 13,44 GiB con IQ4_XS; 15,01 GiB con Q4_K_S; 16,33 GiB con Q4_K_M; 16,45 GiB con NVFP4 o IQ4_NL; 18,58 GiB con Q5_K_M; 21,92 GiB con Q6_K; 25,94 GiB con Q8_0. Sumar 329,9 MiB (mmproj Q8_0) o 612,1 MiB (mmproj BF16) si se usa visión, y 385,4 MiB si se usa dspark.
- GPUs recomendadas: RTX 4090 (24 GB) para NVFP4 o Q4_K_M con margen; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para Q8_0 y contextos largos; GPUs de 12–16 GB (RTX 4070 Ti Super, RTX 4080, A4000 16 GB) para IQ3_XS/IQ3_M/IQ4_XS o Q4_K_S.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más con cuantizaciones de 3 y 4 bits; en 12 GB entra IQ3_XS (11,25 GiB) con margen muy justo y sin visión.
- Opciones de despliegue: llama.cpp (requiere build b13721 o superior con inkling2_loop), llama-server con --jinja, soporte mmproj para multimodal y --lora para adaptadores. El repositorio etiqueta endpoints_compatible. No se documentan instrucciones para vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible; el repositorio proporciona un draft model dspark para decodificación especulativa que debería reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Inkling-2-Mini-Thinkingless-GGUF (este) | 26.070.385.152 (MoE, looped-transformer) | no disponible | 14 GGUF (IQ3_XS a Q8_0, NVFP4), mmproj, dspark, LoRA | Apache 2.0 | Disponible en Hub, 27.344 descargas |
| Ash-Eriga/Inkling-2-Mini-Thinkingless | no disponible | no disponible | pesos completos del modelo base | Apache 2.0 (según modelo derivado) | Disponible en Hub |
| ggml-org/Inkling-2-Mini-GGUF | no disponible | no disponible | GGUF del modelo base sin ajuste Thinkingless | no disponible en esta informacion | Disponible en Hub |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | pesos originales | no disponible en esta informacion | Referenciado como modelo original |

No hay datos de contexto, parámetros activos ni benchmarks de las alternativas en la información disponible para una comparación cuantitativa.

## Limitaciones y advertencias
- No se dispone de información sobre sesgos conocidos, alucinación, idiomas soportados ni evaluación de seguridad en la documentación proporcionada.
- La lista de idiomas no está disponible; no se debe asumir un multilingüismo más allá del inglés sin verificación empírica.
- La longitud de contexto no está documentada en este repositorio. La model card base cita 64k para GPQA-Diamond, pero es necesario consultar el modelo base para confirmar la ventana real y su comportamiento con decenas de miles de tokens.
- Requiere una build de llama.cpp con soporte inkling2_loop (b13721 o superior); builds antiguas no cargarán el modelo.
- El ajuste Thinkingless altera el comportamiento de razonamiento; el modelo puede producir respuestas más directas y con menos pasos de razonamiento que el base, lo que exige validar la calidad en tareas que dependen de cadenas de pensamiento largas.
- Las cuantizaciones de 3 bits (IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M) degradan la calidad frente a Q4_K_M/NVFP4/Q8_0; se recomienda NVFP4 o Q4_K_M para uso general, según la propia model card.
- El uso de visión requiere cargar el mmproj; sin él, el modelo procesa solo texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene cumplir las obligaciones de atribución y revisar la licencia del modelo original thinkingmachines/Inkling-2-Mini, no verificada aquí.
- El repositorio ocupa 255,9 GB; descargar solo los archivos necesarios, no el repositorio completo.
- No se publican latencias ni throughput; hay que medirlos en el hardware objetivo antes de dimensionar producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless-GGUF
- Modelo base (Thinkingless): https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless
- Modelo original: thinkingmachines/Inkling-2-Mini (enlace directo no disponible; referenciado en la model card)
- GGUF de referencia del modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Créditos de calibración y soporte inkling2_loop: ggml-org, bartowski, kalomaze, Dampf (enlaces individuales no disponibles)
- Paper, blog y demo: no disponibles en la información proporcionada
