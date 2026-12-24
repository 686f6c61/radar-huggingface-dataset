# ExclusiveMoviesOfficial/Mistral-Large-4-1T-A52B

## Resumen
Mistral Large 4 (apodado "Le Chonk" en el repositorio de pesos) es el modelo más grande desarrollado hasta la fecha por Mistral AI: un MoE nativamente multimodal de aproximadamente 1 billón de parámetros totales y unos 52 000 millones activos por token (49 000 millones sin contar embeddings y capas de salida). Unifica seguimiento de instrucciones, razonamiento, código y flujos agénticos en un único conjunto de pesos, con entrada de texto e imagen y salida de texto.

Se entrenó desde cero en 3800 GPU NVIDIA Grace Blackwell en centros de datos propios de Mistral en Europa. La ventana de contexto alcanza 1 millón de tokens y el modelo declara fluidez nativa en más de 160 idiomas, incluidos todos los oficiales de la Unión Europea. Es relevante ahora porque compite con modelos cerrados de frontera en tareas de grounding visual y ciberseguridad, e incluye una cabeza de decodificación especulativa DSpark embebida en el checkpoint para reducir coste de inferencia.

La licencia es la Mistral Ecosystem Open-Weight License, una variante de MIT que permite uso comercial y no comercial, pero exige licencia comercial separada para operar un servicio Model-as-a-Service. El repositorio publicado bajo el identificador `ExclusiveMoviesOfficial/Mistral-Large-4-1T-A52B` ocupa 1060,6 GB y no está asociado al espacio oficial de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal, con 128 expertos enrutados (4 activos por token) y 1 experto compartido; codificador de visión estilo Pixtral |
| Parametros totales | ~1 billón (1T) |
| Parametros activos | ~52 000 millones incluyendo embeddings y capas de salida; ~49 000 millones en cómputo de expertos |
| Longitud de contexto | 1 000 000 tokens (1M) |
| Tipos de cuantizacion | FP8 (tag del repositorio); NVFP4 en checkpoint oficial separado para GPU Blackwell |
| Idiomas soportados | 160+ idiomas según model card; 39 en la lista de metadatos (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl) |
| Licencia | mistral-ecosystem-open-weight-license (variante de MIT; requiere licencia comercial para Model-as-a-Service) |
| Formato de pesos | Safetensors (librería transformers); tags de compatibilidad con vLLM, SGLang y llama.cpp |

## Arquitectura y entrenamiento
El modelo es un transformer sparsely-activated de tipo Mixture-of-Experts con granularidad fina: 128 expertos enrutados de los que se activan 4 por token, más un experto compartido. La modalidad visual se añade mediante un codificador de visión al estilo Pixtral, entrenado para manejar tamaños y proporciones de imagen variables, y devuelve únicamente texto. El checkpoint incorpora además una cabeza drafteadora de decodificación especulativa DSpark, embebida en los propios pesos, para acelerar la generación sin requerir un modelo auxiliar externo.

El entrenamiento se realizó desde cero sobre 3800 GPU NVIDIA Grace Blackwell en centros de datos de Mistral en Europa. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset ni si se usaron fases de RLHF o DPO; tampoco se describe la técnica de atención empleada para sostener el contexto de 1M tokens. El modelo expone un parámetro `reasoning_effort` con tres niveles (`low`, `medium`, `high`, siendo `high` el valor por defecto) para ajustar cuánto razonamiento se gasta por petición.

## Capacidades
- Generación de texto conversacional e instrucciones con adherencia fuerte a system prompts.
- Razonamiento ajustable por petición mediante `reasoning_effort` en tres niveles (`low`, `medium`, `high`).
- Generación y edición de código, incluidos flujos de agente de programación multi-paso.
- Matemáticas y razonamiento simbólico como parte del bloque de razonamiento general.
- Visión: análisis de imágenes, gráficos, dibujos técnicos y documentos, con grounding visual destacado entre los modelos de pesos abiertos.
- Multilingüismo nativo en 160+ idiomas, con cobertura de todos los idiomas oficiales de la Unión Europea.
- Tool calling / function calling nativo.
- Salida JSON y cumplimiento estricto de JSON schema.
- Flujos agénticos multi-paso con uso de herramientas.
- Ámbito de ciberseguridad y cumplimiento normativo: rendimiento alto declarado en seguridad, finanzas y derecho, con rechazo de solicitudes maliciosas.

## Casos de uso
- Atención al cliente multi-turno: la ventana de 1M tokens permite mantener historiales de conversación y documentación de producto extensos sin recuperación externa; el nivel `reasoning_effort="low"` reduce coste en respuestas simples.
- Agentes de programación en CI/CD: con tool calling nativo y salida JSON estricta, el modelo puede encadenar lectura de repositorio, ejecución de pruebas y propuesta de parche; el checkpoint DSpark reduce tokens por tarea y por tanto el coste de ejecución.
- Análisis documental con visión: extracción de datos de facturas, contratos, gráficos y planos técnicos combinando el codificador de visión con contexto largo para procesar documentos completos.
- Automatización financiera y legal: clasificación, resumen y extracción estructurada de contratos o informes, con JSON schema para integrar los resultados en bases de datos y sistemas de ERP.
- Asistencia en ciberseguridad: revisión de código en busca de vulnerabilidades, triaje de alertas y generación de informes; la model card declara rechazo explícito de peticiones maliciosas.
- Despliegue multilingüe en la UE: un único conjunto de pesos cubre los 24 idiomas oficiales de la UE, lo que simplifica la gestión de un asistente único frente a varios modelos por idioma.
- Demo y prototipado conversacional con imagen: la galería Le Chonk y la API de Mistral permiten probar el modelo con presupuesto gratuito compartido antes de desplegar infraestructura propia.
- Sistemas agénticos con muchas herramientas: el modelo recomienda limitar el número de herramientas y definirlas con claridad; encaja en orquestadores que expongan APIs como function calls y exijan JSON validado.

## Benchmarks y rendimiento

| Benchmark | Mistral Large 4 | Referencia comparada |
|---|---|---|
| Artificial Analysis Coding Agent Index | 48 % | GLM-5.3: empatado, con 47 % menos tokens por tarea para Mistral Large 4 |
| Artificial Analysis Intelligence Index v5 | 26 | El más alto entre modelos de pesos abiertos occidentales; modelos chinos líderes puntúan más alto en este índice agregado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La model card remite al blog y al informe técnico para datos adicionales de ciberseguridad, finanzas y derecho.

## Requisitos de hardware
- VRAM estimada en FP8 a 1 billón de parámetros: del orden de varios cientos de GB, en línea con el tamaño del repositorio (1060,6 GB). No hay cifra oficial desglosada por configuración.
- Checkpoint NVFP4 oficial alternativo, con menor huella de memoria y misma precisión declarada; dirigido a GPU Blackwell.
- GPU recomendadas: NVIDIA Grace Blackwell (la familia usada en entrenamiento) y Blackwell para NVFP4. No se especifican configuraciones mínimas para A100, H100 o RTX 4090.
- No cabe en GPU de consumo individual; requiere despliegue multi-GPU o multi-nodo.
- Opciones de despliegue: vLLM, SGLang, llama.cpp y transformers, según los tags del repositorio y la model card; también está servido en la Mistral API como `mistral-large-4`.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa DSpark está pensada para acelerar la generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Large 4 (1T-A52B) | ~1T totales / ~52B activos | 1M tokens | Coding Agent Index 48 %; Intelligence Index v5, 26 | Mistral Ecosystem Open-Weight License | Pesos en Hugging Face y servicio en Mistral API |
| GLM-5.3 | no disponible | no disponible | Empatado con Mistral Large 4 en Coding Agent Index; líder en el Intelligence Index v5 según la model card | no disponible en la información | Pesos abiertos |
| Modelos cerrados de frontera occidentales | no disponible | no disponible | Mistral Large 4 supera el rendimiento de frontier en grounding visual según el autor | propietaria | Solo API |
| Mistral Large 4 NVFP4 | ~1T totales / ~52B activos (cuantizado NVFP4) | 1M tokens | Igual rendimiento declarado que la versión FP8 | Mistral Ecosystem Open-Weight License | Checkpoint en el espacio oficial de Mistral |

## Limitaciones y advertencias
- El repositorio es una publicación de tercera parte (`ExclusiveMoviesOfficial`) y no corresponde al espacio oficial de Mistral; hay que verificar integridad antes de usar en producción.
- El checkpoint pesa 1060,6 GB y no tiene cifras oficiales de VRAM ni de rendimiento por hardware; la planificación de infraestructura debe validarse con pruebas propias.
- La licencia es la Mistral Ecosystem Open-Weight License, no MIT puro: ofrece uso comercial y no comercial, pero hacer negocio de Model-as-a-Service requiere licencia comercial separada con Mistral.
- El checkpoint es nativamente multimodal pero solo produce salida de texto; no genera imágenes ni audio.
- Riesgo de alucinación típico de modelos de gran tamaño; el contexto de 1M no exime de pérdida de fidelidad en ventanas extremas.
- Los metadatos enumeran 39 idiomas mientras la model card afirma 160+; la cobertura efectiva fuera de la lista debe probarse empíricamente.
- En el Intelligence Index v5, modelos chinos de pesos abiertos puntúan más alto que Mistral Large 4, aunque el modelo destaca en código y ciberseguridad.
- La model card no publica el número de tokens de entrenamiento, la composición del dataset ni la presencia de RLHF/DPO, lo que dificulta evaluar el sesgo de los datos.
- No hay datos públicos de latencia ni throughput; para serv'=> n1 necesita validación en vLLM, SGLang o llama.cpp.
- El uso de `reasoning_effort="high"` por defecto aumenta coste y latencia; conviene fijar `low` en tareas de chat simple.

## Enlaces
- https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Large-4-1T-A52B
- https://mistral.ai/news/mistral-large-4-oss/
- https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf
- https://docs.mistral.ai/models/mistral-large-4-0
- https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE
- https://mistralai-ml4-le-chonk-gallery.hf.space/
- https://github.com/mistralai/mistral-vibe
