# Firworks/Muse-Glimmer-1.5-30B-fp8

## Resumen

Muse-Glimmer-1.5-30B-fp8 es una versión cuantizada en FP8 del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario Firworks. El modelo procesa texto e imágenes (pipeline `image-text-to-text`) y está pensado para despliegue en producción con vLLM mediante el formato `compressed-tensors`. La cuantización reduce el tamaño de los pesos un 42,2 % respecto al checkpoint BF16 original, pasando de 59,55 GB a 34,39 GB, con una pérdida de perplejidad verificada de solo +0,13 % en el modo W8A16 y +0,36 % en W8A8 sobre WikiText-2.

El modelo base tiene 29.776.626.688 parámetros (aproximadamente 29,8 mil millones) y una arquitectura de decoder de texto con 52 capas más un codificador de percepción visual basado en ViT-G/14 de 50 capas. La cuantización emplea escalas de bloque de 128×128 optimizadas mediante MSE ponderado por importancia de activaciones (`imatrix_mse`), con activaciones escaladas dinámicamente por grupos de 128 en tiempo de ejecución.

Es relevante ahora porque combina un modelo multimodal de casi 30B con una cuantización FP8 verificada empíricamente contra BF16 en cinco esquemas distintos, con soporte nativo para hardware Blackwell, Hopper y Ada, y una receta reproducible con LLM Compressor. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de texto (52 capas) con codificador de percepción visual ViT-G/14 (50 capas) y adaptador/proyección de visión |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8_BLOCK (pesos `float8_e4m3fn` con escalas de bloque 128×128, activaciones dinámicas por grupo de 128); W8A8 y W8A16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 shards, 34,39 GB); formato `compressed-tensors` `float-quantized` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de texto con 52 capas, cuyas proyecciones lineales (`q/k/v/o_proj`, `self_attn.gate_proj`, `mlp.{gate,up,down}_proj`) suman 416 tensores cuantizados a FP8. El codificador de percepción visual (`vision_tower`, `vision_adapter`, `vision_projection`), junto con `embed_tokens`, `lm_head` (vocabulario de 202.048 tokens), todas las RMSNorms y las escalas de bloque, se mantienen en BF16 completo para preservar la fidelidad multimodal y de logits. El total de tensores es 1.852, con un tamaño de 34,39 GB que representa una reducción del 42,2 % (1,73× más pequeño) frente a los 59,55 GB del BF16 original.

La cuantización se realizó con LLM Compressor 0.16.0 y compressed-tensors 0.21.0 sobre una NVIDIA A100-SXM4-80GB. Se recogió la importancia de activaciones de entrada por canal (E[x²]) en las 416 capas lineales del decoder de texto sobre 262.144 tokens (256 × 1.024) de una mezcla de calibración multi-dominio estrictamente disjunta: 35 % código (`Magicoder-OSS-Instruct-75K`), 25 % matemáticas/razonamiento (`NuminaMath-CoT`), 25 % chat multi-turno (`ultrachat_200k`) y 15 % prosa (`fineweb-edu`). Con esa importancia se optimizaron las escalas FP8 de cada bloque 128×128, reduciendo el MSE de cuantización ponderado por activaciones un 4,33 % frente a minmax sin datos y sin coste adicional en tiempo de ejecución. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Razonamiento matemático multi-paso: verificado en la model card con una derivación exacta de 347 × 28 = 9716.
- Generación de código Python: verificado con una implementación de `is_balanced` idéntica carácter a carácter a la de BF16.
- Respuesta a preguntas factuales: verificado con coincidencia exacta ("Tokyo").
- Comprensión visual: verificado con una imagen sintética de partición roja/azul con círculo amarillo centrado, identificando colores, partición espacial y posición.
- Modo de razonamiento configurable mediante `reasoning_effort` (verificado con `reasoning_effort="low"`).
- Compatible con endpoints (`endpoints_compatible`) y con vLLM.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés según los metadatos.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones con imágenes adjuntas (capturas, fotos de productos) gracias a su pipeline `image-text-to-text` y su codificador ViT-G/14, respondiendo en inglés con fidelidad de logits preservada al mantener `lm_head` en BF16.
- Generación de código en producción: la verificación de código Python idéntico a BF16 permite integrarlo en pipelines de CI/CD para generación y revisión de código, desplegado con vLLM en GPUs Hopper o Ada con ejecución FP8 nativa.
- Resolución de problemas matemáticos paso a paso: el razonamiento multi-paso verificado (347 × 28 con derivación exacta) lo hace adecuado para asistentes educativos o herramientas de cálculo explicado.
- Análisis de documentos e imágenes técnicas: la combinación de visión y texto permite extraer información de diagramas, gráficos o capturas en flujos de automatización documental.
- Despliegue en infraestructura con VRAM limitada: la reducción del 42,2 % en tamaño (34,39 GB frente a 59,55 GB) permite servir el modelo en una sola GPU de 40 GB o en configuraciones multi-GPU más económicas que el BF16.
- Evaluación y benchmarking de cuantizaciones: la model card documenta cinco esquemas FP8 con métricas de perplejidad, KL y top-1 agreement, lo que lo convierte en referencia reproducible para estudiar el impacto de la cuantización en modelos multimodales.
- Inferencia en GPUs Ampere: el modo W8A16 con Marlin en vLLM permite ejecutar el modelo en RTX 3090 o A100 con pérdida de perplejidad de solo +0,13 % respecto a BF16.

## Benchmarks y rendimiento

Resultados de perplejidad y acuerdo con BF16 sobre WikiText-2 (15.345 tokens) y Code+Math (8.184 tokens, de GSM8K test y MBPP sanitizado):

| Variante | WikiText-2 PPL | WikiText-2 KL | WikiText-2 Top-1 | Code+Math PPL | Code+Math KL | Code+Math Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (base) | 8,5855 | 0,00000 | 100,00 % | 6,8474 | 0,00000 | 100,00 % |
| FP8_BLOCK imatrix_mse (este modelo, W8A8) | 8,6161 | 0,00625 | 96,61 % | 6,6979 | 0,09607 | 95,34 % |
| FP8_BLOCK memoryless_minmax (W8A8) | 8,6040 | 0,00655 | 96,45 % | 6,8392 | 0,10139 | 95,21 % |
| FP8_BLOCK memoryless_mse (W8A8) | 8,6466 | 0,00629 | 96,73 % | 6,8877 | 0,10809 | 94,84 % |
| FP8_DYNAMIC memoryless_minmax (W8A8) | 8,6184 | 0,00758 | 96,04 % | 6,9209 | 0,10928 | 94,55 % |
| FP8_DYNAMIC imatrix_mse (W8A8) | 8,6013 | 0,00705 | 96,24 % | 6,6131 | 0,11615 | 94,67 % |
| FP8_BLOCK imatrix_mse (este modelo, W8A16) | 8,5963 | 0,00387 | 97,34 % | 6,6815 | 0,06800 | 96,26 % |
| FP8_BLOCK memoryless_minmax (W8A16) | 8,5924 | 0,00410 | 97,26 % | 6,8182 | 0,07925 | 95,60 % |
| FP8_DYNAMIC memoryless_minmax (W8A16) | 8,6020 | 0,00389 | 97,20 % | 6,9971 | 0,07565 | 95,65 % |

Resumen: +0,13 % de perplejidad en W8A16 (97,34 % top-1) y +0,36 % en W8A8 (96,61 % top-1) frente a BF16 sobre WikiText-2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 34,39 GB (32,03 GiB) en FP8 mixto; se necesita margen adicional para KV cache y activaciones, por lo que una GPU de 40 GB es el mínimo práctico en W8A8.
- GPUs recomendadas: Blackwell (GB10, B100, B200, RTX 50xx), Hopper (H100, H200) y Ada (RTX 4090, L40S) con soporte nativo de ejecución FP8 por hardware.
- GPUs Ampere (RTX 3090, A100): ejecutan peso-solo W8A16 mediante Marlin en vLLM; SGLang no soporta actualmente `strategy=block` en su ruta Marlin FP8 de Ampere.
- Cabe en consumer GPU: RTX 4090 (24 GB) no cabe con los 34,39 GB de pesos; se requeriría cuantización adicional o descarga en CPU. RTX 50xx de gama alta con 32 GB o más podría alojarlo con margen limitado.
- Opciones de despliegue: vLLM (soportado explícitamente), transformers (`AutoModelForImageTextToText.from_pretrained`), SGLang (con la limitación indicada en Ampere), endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-fp8 (este) | 29,78B | No disponible | FP8_BLOCK + BF16 mixto | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16 base) | 29,78B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| FP8_DYNAMIC imatrix_mse (variante) | 29,78B | No disponible | FP8 dinámico por canal/token | Apache 2.0 | No disponible como repo publicado |

La comparativa principal es con el modelo base BF16: este FP8 reduce el tamaño un 42,2 % con +0,13 % a +0,36 % de perplejidad. Frente a FP8_DYNAMIC, el esquema FP8_BLOCK con imatrix_mse ofrece mejor KL en Code+Math (0,06800 frente a 0,07565 en W8A16) y mejor top-1 en WikiText-2. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay capacidades multilingües documentadas.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide estimar su idoneidad para tareas de contexto largo.
- Riesgo de alucinación: no se documenta en la model card; como todo modelo generativo, requiere validación en producción.
- Sesgos conocidos: no disponible.
- En GPUs Ampere, SGLang no soporta `strategy=block` en su ruta Marlin FP8, por lo que el despliegue queda limitado a vLLM en ese hardware.
- La cuantización FP8 introduce una pérdida de acuerdo top-1 del 2,66 % (W8A16) y del 3,39 % (W8A8) frente a BF16, relevante en tareas sensibles a la precisión de logits.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que permita validar estabilidad en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para detalles de seguridad y licencia.
- El modelo base no documenta detalles de entrenamiento (tokens, dataset, RLHF/DPO), lo que limita la evaluación de riesgos de sesgo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-fp8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- LLM Compressor: https://github.com/vllm-project/llm-compressor
