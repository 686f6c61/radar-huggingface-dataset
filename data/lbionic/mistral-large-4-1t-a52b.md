# Lbionic/Mistral-Large-4-1T-A52B

## Resumen

Mistral Large 4 (apodado "Le Chonk") es un modelo de lenguaje nativamente multimodal de tipo Mixture-of-Experts (MoE) con aproximadamente 1 billón de parámetros totales y 52.000 millones activos por token (49.000 millones en los expertos más los embeddings y las capas de salida). Lo desarrolla Mistral AI y se entrenó desde cero en 3.800 GPUs NVIDIA Grace Blackwell en los centros de datos propios de la compañía en Europa. Unifica en un único conjunto de pesos el seguimiento de instrucciones, el razonamiento, la generación de código y los flujos agénticos.

El modelo acepta texto e imágenes como entrada y produce texto como salida, con una ventana de contexto de 1 millón de tokens. Destaca especialmente en ciberseguridad, finanzas y derecho, y según la model card supera a modelos cerrados de frontera en tareas de visual grounding. Es nativamente fluido en más de 160 idiomas, incluidos todos los idiomas oficiales de la Unión Europea.

Su relevancia actual radica en que es el mayor modelo abierto de Mistral hasta la fecha, con licencia permisiva para uso comercial (con condiciones para servicios gestionados) y soporte declarado en vLLM, SGLang, transformers y llama.cpp. Se sirve también como `mistral-large-4` en la API de Mistral y dispone de un checkpoint cuantizado NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal |
| Parametros totales | ~1 billon (1T) |
| Parametros activos | ~49B en expertos; ~52B incluyendo embeddings y capa de salida |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 (tags del repo), NVFP4 (checkpoint separado para GPUs Blackwell) |
| Idiomas soportados | 160+ idiomas, incluidos los 37 oficiales de la UE (la model card lista 37 en el campo `language`, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl) |
| Licencia | Mistral Ecosystem Open-Weight License (version modificada de MIT; uso comercial permitido, MaaS requiere licencia separada) |
| Formato de pesos | No disponible de forma explicita en la informacion proporcionada (libreria transformers; el tamaño del repo es de 1.060,6 GB) |

## Arquitectura y entrenamiento

Mistral Large 4 es un MoE granular con 128 expertos enrutados, de los cuales se activan 4 por token, más 1 experto compartido. La entrada es multimodal: incorpora un codificador de visión al estilo Pixtral entrenado para manejar tamaños de imagen y relaciones de aspecto variables. El modelo suma 1 millón de tokens de contexto y un modo de razonamiento configurable por petición (`low`, `medium`, `high`, con `high` por defecto).

El entrenamiento se realizó desde cero en 3.800 GPUs NVIDIA Grace Blackwell en infraestructura propia de Mistral en Europa. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; estos datos figuran en el informe técnico enlazado. El checkpoint incorpora una cabeza borrador embebida de decodificación especulativa (DSpark) para acelerar la inferencia.

## Capacidades

- Generación de texto, razonamiento con esfuerzo configurable (`low`, `medium`, `high`) y generación de código.
- Comprensión de imágenes: análisis de gráficos, dibujos técnicos y documentos, con visual grounding de última generación entre pesos abiertos.
- Llamada a funciones (function calling) nativa, salida JSON y cumplimiento estricto de esquemas JSON.
- Uso agéntico con razonamiento multi-paso y adherencia fuerte a system prompts.
- Multilingüismo nativo en 160+ idiomas, incluidos todos los oficiales de la UE.
- Ciberseguridad: rendimiento de última generación entre modelos abiertos, con rechazo de peticiones maliciosas.
- Ventana de contexto de 1 millón de tokens para cargas de trabajo de contexto largo.
- Decodificación especulativa integrada mediante cabeza borrador DSpark.

## Casos de uso

- Agentes de programación en producción: el modelo soporta function calling nativo y salida JSON estricta, y en el índice de agentes de codificación de Artificial Analysis iguala al mejor modelo abierto con un 47% menos de tokens por tarea, lo que abarata su ejecución a escala.
- Atención al cliente automatizada: con 1 millón de tokens de contexto puede gestionar conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar.
- Análisis de documentos técnicos e imágenes: su codificador de visión con grounding permite extraer datos de gráficas, planos y documentos escaneados manteniendo la referencia a la región de la imagen.
- Revisión y asesoramiento jurídico: el modelo está optimizado para derecho y mantiene system prompts estrictos, útil en flujos con citas y esquemas de salida verificables.
- Análisis financiero: soporta datos tabulares y documentos largos con salida estructurada en JSON, adecuado para pipelines de extracción y reporting.
- Operaciones de ciberseguridad: destaca entre los modelos abiertos en tareas de seguridad, utilizable para triaje de alertas y análisis de incidentes con registro auditable vía JSON.
- Servicios multilingües europeos: cubre los 37 idiomas oficiales de la UE de forma nativa, por lo que sirve para despliegues conjuntos sin modelos auxiliares por idioma.
- Automatización con herramientas internas: el cumplimiento de esquemas JSON permite integrar el modelo en pipelines de CI/CD y orquestadores agénticos con herramientas acotadas.

## Benchmarks y rendimiento

| Benchmark | Mistral Large 4 (ML4) | Referencia |
|---|---|---|
| Artificial Analysis Coding Agent Index | 48% | GLM-5.3 (efectivamente empatados; ML4 usa un 47% menos de tokens por tarea) |
| Artificial Analysis Intelligence Index v5 | 26 | El más alto entre modelos abiertos occidentales; los modelos abiertos chinos puntúan más alto en este índice agregado |

La model card no publica resultados de MMLU, HumanEval, GSM8K ni de benchmarks específicos de ciberseguridad, finanzas o derecho; remite a su blog para más datos.

## Requisitos de hardware

- VRAM estimada: el repo FP8 ocupa 1.060,6 GB, por lo que la inferencia FP8 requiere del orden de 1 TB de VRAM distribuida; el checkpoint NVFP4 reduce la huella y acelera la inferencia con el mismo rendimiento, pero dirigido a GPUs Blackwell.
- GPUs recomendadas: NVIDIA Grace Blackwell (usadas en el entrenamiento); el checkpoint NVFP4 requiere GPUs Blackwell. Para FP8 se necesita un cluster de GPUs de gran memoria.
- GPU de consumo: no cabe en GPU de consumo por el tamaño del modelo (1T parámetros); no disponible información sobre ejecución en consumer GPU.
- Opciones de despliegue: vLLM, SGLang, transformers y llama.cpp. El checkpoint NVFP4 soporta vLLM y SGLang.
- Latencia y throughput: no disponibles; la decodificación especulativa DSpark está integrada para reducir el tiempo por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Large 4 (1T-A52B) | ~1T totales, ~52B activos | 1M | Coding Agent Index 48%; Intelligence Index v5: 26 | Mistral Ecosystem Open-Weight License (comercial permitida; MaaS con licencia separada) | Pesos abiertos, API Mistral, vLLM, SGLang, llama.cpp |
| GLM-5.3 | No disponible | No disponible | Efectivamente empatado en Coding Agent Index (~48%) | No disponible | Pesos abiertos |
| Modelos abiertos chinos de frontera (agregado) | No disponible | No disponible | Puntúan más alto en Intelligence Index v5 que ML4 | No disponible | Pesos abiertos |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; corresponde al desplegador evaluar sesgos por idioma y dominio.
- Riesgo de alucinación: no se publican métricas de fidelidad factual; el modo de razonamiento no elimina el riesgo.
- La ejecución en producción exige infraestructura de ~1 TB de VRAM en FP8 o GPUs Blackwell con NVFP4, lo que limita su uso fuera de clusters.
- La licencia permite uso comercial, pero operar un negocio de Model-as-a-Service requiere licencia comercial separada con Mistral.
- El contexto de 1M tokens no implica que el modelo use de forma fiable toda la ventana; no hay datos publicados sobre degradación con la longitud.
- El informe técnico y los benchmarks de seguridad, finanzas y derecho están fuera de la model card; conviene revisarlos antes de decisiones de despliegue.
- Aunque la model card menciona el modo de razonamiento con esfuerzo configurable, ni el autor ni la información disponible recomiendan 등을 reducir esfuerzo en tareas de seguridad o agénticas complejas.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Lbionic/Mistral-Large-4-1T-A52B
- Modelo original en Hugging Face: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B
- Checkpoint NVFP4: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- Blog del lanzamiento: https://mistral.ai/news/mistral-large-4-oss/
- Informe técnico (PDF): https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf
- Licencia: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE
- API de Mistral: https://docs.mistral.ai/models/mistral-large-4-0
- Galería de demos: https://mistralai-ml4-le-chonk-gallery.hf.space/
- Mistral Vibe (agente de programación): https://github.com/mistralai/mistral-vibe
