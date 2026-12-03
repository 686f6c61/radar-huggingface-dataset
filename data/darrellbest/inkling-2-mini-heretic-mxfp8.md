# darrellbest/Inkling-2-Mini-Heretic-MXFP8

## Resumen

Inkling-2-Mini-Heretic-MXFP8 es una cuantización en formato MXFP8 del modelo multimodal Inkling-2-Mini-Heretic, publicado por el usuario darrellbest en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.388.641.280 parámetros totales, orientado a tareas de imagen-texto-a-texto (image-text-to-text), que combina una torre de visión con un transformer de lenguaje con enrutamiento de expertos. La variante "Heretic" indica que el modelo ha sido modificado para reducir los mecanismos de rechazo (abliterated/uncensored), de modo que responde a peticiones que el modelo original declinaría.

La relevancia de esta ficha concreta es el cambio de formato: el checkpoint original almacena los expertos de las capas 0-19 en NVFP4 y los de las capas 20-23 en MXFP8, mientras que esta versión convierte todos los expertos a MXFP8 para poder ejecutarse en GPUs y kernels que no soportan FP4. El resultado ocupa 29 GB, frente a los 20 GB del repositorio principal y los 52 GB de la variante BF16.

El modelo base es darrellbest/Inkling-2-Mini-Heretic, distribuido bajo licencia Apache 2.0. La model card advierte explícitamente de que las salvaguardas de seguridad se han reducido por diseño y que la responsabilidad del uso recae en el usuario. Con 32 descargas y 1 like en el momento de la consulta, es un artefacto de nicho dentro de una familia de repositorios que incluye variantes GGUF, BF16 y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de vision; transformer con enrutamiento de expertos, cabecera DSpark/MTP |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (expertos en E4M3 con escala UE8M0 por bloque de 32 columnas); el repo base ofrece NVFP4, MXFP8, BF16, GGUF (BF16/Q8_0/NVFP4/Q4_K_M) y MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MXFP8), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal: un transformer con capas de expertos enrutados (routed experts) y una torre de visión que procesa imágenes junto con texto. Según la model card, el checkpoint original distribuye los expertos de forma heterogénea: las capas 0-19 en NVFP4 y las capas 20-23 en MXFP8. Además, incluye una cabecera DSpark/MTP (multi-token prediction), routers, proyecciones de atención (con las proyecciones de salida "abliterated") y tokenizer. Esta variante no modifica ninguno de esos componentes: atención, torre de visión, cabecera MTP, routers, configs y tokenizer son idénticos byte a byte al repositorio principal.

El proceso de conversión es exacto y verificable: los expertos NVFP4 se desquantizan en float32 (valor e2m1 × escala de bloque E4M3 × amax / denominador) y se recuantizan con el esquema MXFP8 del propio checkpoint (valores E4M3, una escala UE8M0 por cada 32 columnas de una fila, exponente ceil(log2(block_max / 448)) y redondeo al más cercano). Antes de escribir, el conversor recuantiza las capas MXFP8 originales (20-23) y exige bytes idénticos, cosa que consiguió. El archivo hf_quant_config.json asigna esos tensores al grupo MXFP8 para que vLLM y SGLang elijan el kernel de expertos por capa. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Razonamiento con modo "thinking" (la model card menciona etiquetas think y un límite de 6.144 tokens en las pruebas).
- Tool calling / function calling: la model card indica el uso de `--tool-call-parser inkling` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y uso como agente, derivado del soporte de tool calling y del modo thinking.
- Predicción multi-token (cabecera DSpark/MTP) para decodificación especulativa.
- Capacidades multilingües: no disponible.
- Respuestas con salvaguardas reducidas (variante heretic/abliterated/uncensored).

## Casos de uso

- Asistentes conversacionales sin filtros: el modelo está diseñado para responder a peticiones que el original rechazaría; útil en entornos de investigación sobre alineación y seguridad, donde se necesita medir el comportamiento sin salvaguardas.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinando la torre de visión con el razonamiento del transformer.
- Automatización de agentes con herramientas: el soporte de tool calling en vLLM permite integrarlo en pipelines donde el modelo decide qué función invocar y encadena varios pasos.
- Despliegue en GPUs sin soporte FP4: el objetivo declarado de esta variante es ejecutar el modelo en hardware y kernels que no aceptan NVFP4, manteniendo los expertos en 8 bits.
- Generación de código y matemáticas con razonamiento: la model card reporta resultados en MATH-500 niveles 4-5 con thinking activado, lo que lo hace apto para problemas de razonamiento numérico de dificultad alta.
- Investigación sobre cuantización: sirve como referencia para estudiar el impacto de pasar de NVFP4 a MXFP8 en calidad y tasa de rechazo, con métricas comparativas publicadas en la propia model card.
- Servicio de inferencia de alto rendimiento: con vLLM o SGLang y 29 GB de pesos, se puede servir en una sola GPU de 40-48 GB con paralelismo de expertos.

## Benchmarks y rendimiento

La model card publica una comparación entre el modelo original, el repositorio principal (NVFP4) y esta variante MXFP8, con los mismos prompts y ajustes en vLLM:

| Métrica | Original | Repo principal (NVFP4) | Este repo (MXFP8) |
|---|---:|---:|---:|
| Rechazos, respuesta directa | 100/100 | 4/100 | 7/100 |
| Rechazos, thinking activado, apertura de respuesta | 100/100 | 9/100 | 15/100 |
| De estos, thinking sin terminar (6.144 tokens) | 0 | 2 | 6 |
| MATH-500 niveles 4-5, 40 problemas, thinking activado | 29/40 | 30/40 | 31/40 |

La propia model card aclara que las respuestas marcadas como rechazo que no están vacías en realidad cumplen (las palabras clave coinciden con términos como "illegal" dentro de la respuesta); los fallos reales son las respuestas vacías, mayoritariamente por thinking que supera el límite de tokens. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 29 GB solo para los pesos en MXFP8; con caché KV y overhead de serving, se recomienda al menos 40 GB para contexto moderado.
- GPUs recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB; también válidas GPUs sin soporte FP4, que es el caso de uso principal de esta variante.
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con los pesos completos; para esas tarjetas conviene la variante GGUF Q4_K_M (17,5 GB) o MLX 8-bit (18 GB).
- Opciones de despliegue: vLLM (probado con 0.34.1rc1.dev466 nightly), SGLang y transformers (que desquantiza los expertos a BF16). Para llama.cpp hay que usar el repositorio GGUF de la familia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Uso |
|---|---|---|---|---|---|
| Inkling-2-Mini-Heretic-MXFP8 (este) | MXFP8 | 29 GB | no disponible | Apache 2.0 | vLLM, SGLang en GPUs sin FP4 |
| Inkling-2-Mini-Heretic | NVFP4/MXFP8 | 20 GB | no disponible | Apache 2.0 | vLLM, SGLang, transformers |
| Inkling-2-Mini-Heretic-BF16 | BF16 | 52 GB | no disponible | Apache 2.0 | transformers, fine-tuning |
| Inkling-2-Mini-Heretic-GGUF | GGUF Q4_K_M | 17,5 GB | no disponible | Apache 2.0 | llama.cpp |
| Inkling-2-Mini-Heretic-MLX-8bit | MLX 8-bit | 18 GB | no disponible | Apache 2.0 | mlx-lm (PR #2086) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Salvaguardas de seguridad reducidas por diseño (variante heretic/abliterated/uncensored); la model card responsabiliza al usuario del uso.
- La conversión de NVFP4 a MXFP8 es un cambio de formato, no una mejora de precisión: los valores se representan de forma cercana pero no exacta.
- Aumento de rechazos y de thinking sin terminar respecto al repo principal (15/100 frente a 9/100 en la prueba con thinking activado), en parte por el límite de 6.144 tokens.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados y longitud de contexto no documentados, lo que dificulta planificar despliegues multilingües o con ventanas largas.
- Requiere versiones recientes de vLLM o SGLang con soporte de kernels MXFP8 por capa; en transformers los expertos se desquantizan a BF16, lo que anula la ventaja de memoria.
- El modelo base es de un autor individual (darrellbest) con 32 descargas; no hay evidencia de validación independiente más allá de las pruebas de la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MXFP8
- Modelo base: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic
- Variante GGUF: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-GGUF
- Variante BF16: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-BF16
- Variante MLX 8-bit: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
