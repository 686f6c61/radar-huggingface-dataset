# FamilyOrang/Ling-3.3-flash

## Resumen

Ling-3.3-flash es un modelo de mezcla de expertos (MoE) multimodal nativo desarrollado por inclusiónAI (Ant Group), distribuido en Hugging Face bajo el identificador FamilyOrang/Ling-3.3-flash. Combina 560B parámetros totales con 25B parámetros activos por token y acepta entradas de texto, imagen y vídeo en una ventana de contexto de 1M tokens.

El modelo está diseñado para cargas de trabajo de razonamiento complejo, automatización de flujos multi-paso, comprensión de documentos profesionales y fiabilidad factual. En la evaluación Artificial Analysis Intelligence Index v5.1.1 obtiene 41 puntos, frente a 30 de Ling-3.2-flash, y reduce la tasa de alucinación de AA-Omniscience del 34,7% al 20,8%.

Su relevancia inmediata radica en la combinación de contexto extremadamente largo (1M tokens), arquitectura híbrida linear-attention MoE con 512 expertos enrutados y soporte nativo de imagen y vídeo, lo que lo sitúa en la categoría de modelos frontera open source para agentes autónomos y pipelines documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida linear (Hybrid-linear MoE); 72 capas transformer, 63 KDA + 9 CSA (ratio 7:1), 4 capas densas |
| Parametros totales | 560B (564.465.283.888 según metadatos del Hub) |
| Parametros activos | 25B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | fp8 (tag del Hub); no se detallan otras cuantizaciones |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Expertos enrutados | 512 |
| Expertos compartidos | 1 |
| Expertos activados por token | 8 |
| Cabezas de atención | 64 |
| Cabezas del indexador | 32 |
| Ratio de compresión del indexador | 4 |
| Top-k del indexador | 2048 |
| Hidden size | 4096 |
| Tamaño intermedio de experto | 1280 |
| Tamaño intermedio denso | 10240 |
| Vocabulario | 157184 |
| Tamaño del repositorio | 566,7 GB |

## Arquitectura y entrenamiento

Ling-3.3-flash emplea una arquitectura Hybrid-linear MoE con 72 capas transformer organizadas como 63 capas KDA y 9 capas CSA en proporción 7:1, más 4 capas densas. El bloque MoE cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, con un tamaño intermedio de experto de 1280 y un hidden size de 4096. El mecanismo de atención incorpora un indexador con 32 cabezas, ratio de compresión 4 y top-k 2048, orientado a mantener eficiencia computacional en contextos de hasta 1M tokens.

El modelo es multimodal nativo (image-text-to-text) y acepta texto, imagen y vídeo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se utilizaron técnicas de RLHF o DPO. Sí se documenta la disponibilidad de decodificación especulativa DSpark y de HiCache L2/L3 en el recetario de SGLang, así como soporte de PD disaggregation para despliegue a gran escala.

## Capacidades

- Generación de texto multimodal: acepta texto, imagen y vídeo como entrada en una ventana de 1M tokens.
- Razonamiento científico y resolución de problemas complejos: Terminal-Bench-Science 0.1 pasa del 19,1% al 39,0% y HLE Diamond de 18,5 a 37,1 respecto a Ling-3.2-flash.
- Automatización de flujos multi-paso: AutomationBench-AA sube de 64,4 a 78,7.
- Comprensión de documentos profesionales: en GDP.pdf cumple todos los requisitos en el 38,0% de las tareas (24,8% en la versión anterior).
- Fiabilidad factual: AA-Omniscience reduce la alucinación del 34,7% al 20,8% y mejora la precisión del 31,8% al 34,0%.
- Soporte de tool calling y function calling, con parser automático en SGLang (--tool-call-parser auto).
- Modo de razonamiento con parser automático (--reasoning-parser auto); la model card menciona etiquetas think.
- Generación y edición de código evaluada en FrontierCode-AA 2.0, ProgramBench, SWE-Marathon v1.2 y FrontierSWE v2.
- Navegación web y búsqueda agéntica evaluada en BrowseComp con gestión de contexto (umbral de compresión de 200k tokens).
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con 1M tokens de contexto permiten mantener el historial completo de un cliente, incluidas capturas o documentos adjuntos, sin truncar información.
- Análisis de documentos legales y financieros: el modelo procesa corpus PDF completos renderizados como imágenes, adecuado para revisión de contratos o informes anuales donde se requiere citar secciones concretas.
- Agentes de automatización de flujos: con AutomationBench-AA de 78,7 y soporte de tool calling, puede orquestar tareas multi-paso sobre APIs y sistemas internos.
- Generación y mantenimiento de código en producción: los resultados en SWE-Marathon y FrontierSWE v2 lo hacen apto para agentes que resuelven issues y ejecutan parches en pipelines de CI/CD.
- Asistentes de investigación científica: Terminal-Bench-Science 0.1 al 39,0% y HLE Diamond al 37,1 lo sitúan como apoyo en tareas de razonamiento científico y análisis de datos experimentales.
- Procesamiento de vídeo para moderación o indexación: la entrada nativa de vídeo permite clasificar, resumir o etiquetar contenido audiovisual sin modelos auxiliares.
- Búsqueda y síntesis web con agentes: BrowseComp evalúa un agente único con gestión de contexto de 200k tokens, aplicable a research assistants que navegan y sintetizan fuentes.
- Análisis de gráficos y tablas: Chartography_with_tools evalúa la interpretación de gráficos con herramientas, útil en informes técnicos y dashboards.

## Benchmarks y rendimiento

| Benchmark | Ling-3.3-flash | Ling-3.2-flash |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1.1 | 41 | 30 |
| Terminal-Bench-Science 0.1 | 39,0% | 19,1% |
| HLE Diamond | 37,1 | 18,5 |
| AutomationBench-AA | 78,7 | 64,4 |
| GDP.pdf (tareas con todos los requisitos cumplidos) | 38,0% | 24,8% |
| AA-Omniscience (tasa de alucinación) | 20,8% | 34,7% |
| AA-Omniscience (precisión) | 34,0% | 31,8% |

La model card menciona evaluaciones adicionales de las que no se proporcionan cifras numéricas: FrontierCode-AA 2.0, ProgramBench v1.2.5 (200 tareas, pass@1 con Claude Code), SWE-Marathon v1.2, FrontierSWE v2, SkillsBench (87 tareas) y Toolathlon (108 tareas). No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 560B parámetros en fp8 (aproximadamente 1 byte por parámetro), se requieren alrededor de 560 GB solo para los pesos, más overhead de activaciones y caché KV. No es viable en una única GPU convencional.
- GPU recomendadas según la model card: configuraciones verificadas de 8× B200 o H200 con TP8 para contexto nativo de 1M, y 4× GB300 con TP4.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, 5090, etc.) ni en estaciones de trabajo de 80-141 GB individuales.
- Opciones de despliegue: SGLang es la opción documentada, con imagen Docker lmsysorg/sglang:ling-3.3-flash. Se mencionan también DSpark speculative decoding, HiCache L2/L3 y PD disaggregation. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. La model card no publica cifras de throughput ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Ling-3.3-flash | 560B / 25B | 1M | AA Intelligence Index 41 | MIT |
| Ling-3.2-flash | 560B / 25B (misma escala) | no disponible | AA Intelligence Index 30 | no disponible en la información |
| Otras alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa documentada es con Ling-3.2-flash, de la que Ling-3.3-flash mejora 11 puntos en el índice de inteligencia de Artificial Analysis y reduce la alucinación un 40%. No se proporcionan datos de comparación con modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Idiomas: cobertura oficial limitada a inglés y chino; el rendimiento en otros idiomas, incluido el español, no está documentado ni garantizado.
- Alucinación: aunque la tasa baja al 20,8% en AA-Omniscience, sigue siendo un riesgo relevante en producción y exige verificación factual.
- Repositorio de 566,7 GB: el despliegue requiere infraestructura de almacenamiento y ancho de banda considerables.
- Requiere trust_remote_code y custom_code: la arquitectura bailing_moe_v3_vl no está integrada en transformes estándar, lo que implica revisión del código remoto antes de ejecutarlo en entornos sensibles.
- Sin datos de entrenamiento: no se detalla la composición del dataset ni el proceso de alineación, lo que dificulta auditar sesgos o procedencia de los datos.
- Rendimiento en benchmarks de código y agentes publicado con Claude Code como arnés de evaluación: los resultados pueden variar con otros arneses o pipelines.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las licencias de los pesos, de dependencias de custom_code y de los componentes de tokenización y vision encoder.
- Sin soporte documentado de cuantizaciones de baja precisión: solo se referencia fp8, lo que limita el despliegue en hardware de menor capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/FamilyOrang/Ling-3.3-flash
- Modelo de referencia anterior: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Hugging Face de inclusionAI: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Recetario de SGLang para Ling-3.3-flash: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash
