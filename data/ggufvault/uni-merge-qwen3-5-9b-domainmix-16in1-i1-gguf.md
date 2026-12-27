# ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF es la cuantización en formato GGUF (perfil iMatrix `IQ4_XS`) del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicada por el usuario ggufvault. El modelo base es un merge de tipo "dominio mixto" (16 en 1) construido sobre la línea Qwen/Qwen3.5-9B, con arquitectura Qwen3_5ForConditionalGeneration y unos 9.197 millones de parámetros según los metadatos del Hub (9,65B según la model card). El pipeline declarado es image-text-to-text, por lo que el paquete incluye además el proyector multimodal (`mmproj`) necesario para el procesamiento de visión en llama.cpp.

El objetivo de esta publicación es ofrecer una variante lista para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, calibrada específicamente con un corpus orientado a visión, OCR, gráficos e interfaces (VLM OCR/GUI/Chart Probes + Bartowski v5 + teknium/OpenHermes-2.5). Se distribuye con licencia Apache 2.0 y plantilla de chat ChatML compatible con la plantilla Jinja original y con el modo *thinking* de la familia Qwen.

Su relevancia ahora radica en que empaqueta en un único repositorio de 6,2 GB un modelo multimodal de rango 9B con mejoras significativas declaradas frente a la base en tareas de razonamiento matemático y código (MATH-500 +29,80; GSM8K +25,63; LiveCodeBench +11,43) y en visión general (MMStar +3,00; MMMU +2,55), todo ello ejecutable sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, entrada image-text-to-text, con proyector mmproj) |
| Parametros totales | 9.197.093.888 (metadatos del Hub); 9,65B segun la model card del cuantizador |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se mencionan evaluaciones en 16K thinking y HR-Bench-4K, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | IQ4_XS con calibracion iMatrix (esta publicacion); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision), ejecutable en llama.cpp |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 (arquitectura Qwen3_5ForConditionalGeneration), de tipo transformer multimodal con codificador visual y proyector. Sobre él, inclusionAI ha aplicado un merge de 16 dominios (*DomainMix-16in1*), técnica que combina pesos de especializaciones distintas para conservar capacidades generales y reforzar áreas verticales. La model card del cuantizador no documenta el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO.

La parte específica de este repositorio es la cuantización: pesos cuantizados a IQ4_XS con una matriz de importancia iMatrix generada con llama.cpp sobre el corpus `vlm_multimodal`, que mezcla sondas de OCR, GUI y gráficos con Bartowski v5 y OpenHermes-2.5. El perfil declarado es `vlm_mmproj_sota`, orientado a preservar la precisión del proyector multimodal y del razonamiento visual. La plantilla de chat es ChatML (compatible con Qwen y con etiquetas think) incrustada en el GGUF como `tokenizer.chat_template` (7.756 caracteres, lista para `--jinja`), con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto, razonamiento y matemáticas (MATH-500 y GSM8K con mejoras notables frente a la base).
- Generación de código, con LiveCodeBench como referencia y modo *thinking* de hasta 16K tokens de razonamiento.
- Comprensión de imágenes: OCR de documentos y layouts, análisis de gráficos, *grounding* de coordenadas y comprensión de interfaces de usuario (OCR/GUI/Chart).
- Conversación multimodal multi-turno mediante `mmproj`.
- Soporte de *tool calling* / *function calling* mediante la plantilla indicada (`<tool_call>`, `<tools>`).
- Capacidades multilingües: inglés, chino y multilingüismo general; evaluación adicional en FLORES-200 y AfriMMLU.
- Plantilla de chat ChatML con compatibilidad con el modo *thinking* (etiquetas think), apagable o gestionable mediante la plantilla.

## Casos de uso

- Digitalización de documentos: extracción de texto y estructura de facturas, informes o formularios mediante el componente `mmproj` y la calibración específica en OCR (`olmOCR-Bench`), ejecutándose en local sobre llama.cpp o Ollama.
- Automatización de tareas de escritorio: agentes capaces de localizar elementos de interfaz (coordenadas) y decidir acciones, gracias a la calibración en GUI y a los resultados declarados en ScreenSpot-Pro y ZoomBench.
- Análisis de gráficos y dashboards: interpretar gráficos y responder preguntas sobre ellos en flujos internos, gracias a la gestión declarada en HR-Bench-4K y en el corpus de calibración de chart probes.
- Asistente de código en local: generación y razonamiento sobre código con revisión en modo *thinking* a 16K (LiveCodeBench) integrado en editores mediante llama.cpp o LM Studio.
- Tutor matemático y resolución razonada de problemas: utilizable en entornos educativos o de consulta con chain-of-thought extendido (MATH-500, GSM8K).
- Atención al cliente multimodal multilingüe: conversaciones en inglés/chino con capturas de pantalla o imágenes adjuntas, aprovechando la plantilla ChatML con tool calling.
- Análisis de dominios verticales: evaluaciones declaradas en embriología/espacial (EmbSpatial), patología (PathVQA), comercio electrónico chino (Chinese-EcomQA) y lenguas africanas (AfriMMLU), útiles en proyectos sectoriales.

## Benchmarks y rendimiento

Datos de la model card del cuantizador, copiados de inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (referencia pre-cuantización):

| Benchmark | Base (Qwen3.5-9B) | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,53 | +3,00 |
| MMMU | 57,78 | 60,33 | +2,55 |
| BBH | 52,44 | 53,78 | +1,34 |
| MMBench-EN | 89,90 | 90,60 | +0,70 |
| C-Eval | 77,27 | 77,86 | +0,59 |
| GSM8K | 69,75 | 95,38 | +25,63 |
| MMLU | 67,23 | 84,63 | +17,40 |
| AfriMMLU | 41,80 | 50,00 | +8,20 |
| FLORES-200 | 60,55 | 62,13 | +1,58 |
| Jev-Decisions | 55,40 | 66,50 | +11,10 |
| HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| ZoomBench | 48,70 | 51,66 | +2,96 |
| olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| EmbSpatial | 70,40 | 81,60 | +11,20 |
| Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| PathVQA | 36,90 | 37,30 | +0,40 |
| MATH-500 | 51,20 | 81,00 | +29,80 |
| LiveCodeBench | 26,86 | 38,29 | +11,43 |

Medias declaradas: "Common-8 Improved Avg (5 benchmarks)" pasa de 68,98 a 70,62 (+1,64) y "Specialist Improved Avg (14 benchmarks)" pasa de 54,81 a 64,42 (+9,61). No se publican resultados medidos sobre la versión IQ4_XS cuantizada, solo la referencia del modelo base pre-cuantización.

## Requisitos de hardware

- VRAM estimada (IQ4_XS): en torno a 5,5–6 GB de pesos para el modelo de texto más el proyector multimodal; con KV cache y contexto moderado, aproximadamente 7–9 GB totales. El repositorio completo pesa 6,2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 o superiores en consumo; A100 y H100 para servicio concurrente de alto throughput.
- Cabe en GPU de consumo: sí, con fiabilidad en tarjetas de 8–12 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4080/4090) utilizando IQ4_XS.
- Opciones de despliegue: llama.cpp (con `--jinja` y mmproj para visión), Ollama, LM Studio, Jan, Open WebUI; vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles; dependen de GPU, cuantización y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (i1-GGUF) | ~9,2–9,65B | no disponible | Sí (image-text-to-text) | Apache 2.0 | GGUF IQ4_XS | Este modelo |
| Qwen/Qwen3.5-9B | 9B (referencia) | no disponible | no disponible en la informacion | no disponible | safetensors | Base sobre la que se hace el merge; puntuaciones base en la tabla de benchmarks |
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF | ~9,2B | no disponible | Sí | Apache 2.0 | GGUF K-quants (Q8_0–Q4_K_M) | Variante estática sin iMatrix; alternativa si se prefiere K-quant clásico |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9,2B | no disponible | Sí | Apache 2.0 | safetensors | Modelo base sin cuantizar |

No se han encontrado otras comparativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos desconocidos: no hay documentación sobre sesgos en la model card; el entrenamiento en dominios verticales (e-commerce chino, lenguas africanas) puede sesgar las respuestas según el corpus.
- Riesgo de alucinación: inherente a modelos de 9B; el modo *thinking* prolongado puede aumentar la verbosidad y la confianza aparente en contenido incorrecto.
- Contexto no declarado: las evaluaciones usan configuraciones de 4K y 16K, pero no se especifica la longitud máxima soportada.
- Idiomas: soporte principal en inglés y chino; no se garantiza un rendimiento equivalente en castellano ni en otros idiomas aunque la etiqueta indique "multilingual".
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe revisar también las condiciones del modelo base y del modelo Qwen subyacente.
- Cuantización IQ4_XS: pérdida de precisión frente a pesos originales; los benchmarks mostrados son los del modelo base y no los de esta versión cuantizada.
- Dependencia del `mmproj`: la parte de visión requiere usar los archivos multimodales; llama.cpp debe ejecutarse con la plantilla `--jinja` para que el modo *thinking* y el tool calling funcionen correctamente.
- Repositorio recién publicado (0 descargas y 0 likes en la información disponible): no hay validación comunitaria de la calidad de la cuantización.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante K-quants estática: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Línea upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
