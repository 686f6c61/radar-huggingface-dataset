# inclusionAI/Ling-3.3-flash

## Resumen
Ling-3.3-flash es un modelo multimodal nativo de tipo mixtura de expertos (MoE) desarrollado por inclusionAI (Ant Group). Combina 560.000 millones de parámetros totales con 25.000 millones activos por token, y acepta entradas de texto, imagen y vídeo en una ventana de contexto de 1 millón de tokens. Su arquitectura es un MoE híbrido lineal de 72 capas con 512 expertos enrutados más 1 experto compartido, activando 8 expertos por token.

El modelo se posiciona como una evolución de Ling-3.2-flash orientada al razonamiento científico, la automatización de flujos multi-paso y la fiabilidad factual en documentos profesionales. En el índice Artificial Analysis Intelligence Index v5.1.1 obtiene 41 puntos (11 más que la versión anterior), reduce la tasa de alucinación en AA-Omniscience del 34,7 % al 20,8 % y multiplica por dos sus resultados en Terminal-Bench-Science y HLE Diamond.

Es relevante ahora porque la ficha pública incorpora recetas de despliegue verificadas para SGLang con 8 GPUs de clase 141 GB (H200, B200) y soporte para decodificación especulativa DSpark, PD disaggregation y caché jerárquica de KV, lo que lo convierte en una opción práctica para cargas de trabajo agénticas de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido lineal (63 KDA + 9 CSA, proporción 7:1), 72 capas, 4 capas densas |
| Parametros totales | 560.000 millones (564.465.283.888 según metadatos del Hub) |
| Parametros activos | 25.000 millones por token |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | FP8 (tag del Hub); no se detallan otras |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (566,7 GB de repositorio), código de modelo personalizado (bailing_moe_v3_vl) |
| Pipeline | image-text-to-text |
| Vocabulario | 157.184 tokens |
| Cabezas de atención | 64 |
| Dimensión oculta | 4096 |
| Tamaño intermedio de experto | 1280 |
| Tamaño intermedio denso | 10240 |
| Expertos enrutados | 512 (+1 compartido, 8 activados por token) |
| Cabezas de indexador | 32 (ratio de compresión 4, top-k 2048) |

## Arquitectura y entrenamiento
Ling-3.3-flash emplea una arquitectura MoE híbrida con atención lineal de dos tipos: 63 capas con KDA y 9 capas con CSA en proporción 7:1, más 4 capas densas iniciales. El bloque MoE dispone de 512 expertos enrutados, un experto compartido y 8 expertos activados por token, con tamaño intermedio de experto 1280 y capas densas de 10240. Incluye un indexador de 32 cabezas, ratio de compresión 4 y top-k de 2048, lo que permite gestionar el coste de atención para el millón de tokens de contexto.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF/DPO. Sí se documenta el uso de decodificación especulativa DSpark en la receta de SGLang y soporte nativo para multmodalidad imagen/vídeo-texto, junto con parsers automáticos de razonamiento y de tool calling.

## Capacidades
- Generación de texto, razonamiento científico y matemático de nivel alto (39,0 % en Terminal-Bench-Science 0.1, 37,1 en HLE Diamond).
- Comprensión de imagen y vídeo para tareas de entorno profesional y documentos complejos (pipeline image-text-to-text).
- Razonamiento agéntico multi-paso y automatización de flujos (78,7 en AutomationBench-AA).
- Soporte de tool calling y function calling, con `--tool-call-parser auto` en SGLang.
- Modo de razonamiento explícito expuesto mediante el parser automático; la model card no describe etiquetas think concretas.
- Ventana de contexto de 1M tokens, adecuada para corpus documentales extensos y conversaciones multi-turno largas.
- Reducción documentada de alucinaciones (20,8 % frente a 34,7 % en la versión previa según AA-Omniscience).
- Idiomas: inglés y chino.

## Casos de uso
- Atención al cliente multi-turno: la ventana de 1M tokens permite conservar el histórico completo de conversaciones largas y documentos adjuntos sin recortes agresivos.
- Automatización de operaciones (RPA agéntico): su puntuación de 78,7 en AutomationBench-AA indica fiabilidad para flujos de varios pasos con llamadas a herramientas.
- Análisis de PDF profesionales: en GDP.pdf alcanza el 38,0 % de tareas completas cumpliendo todos los requisitos, útil para extracción y verificación de datos en informes financieros o legales.
- Investigación científica asistida por ordenador: Terminal-Bench-Science de 39,0 % la hacer adecuada para tareas de análisis de código científico con agente.
- Generación y revisión de código en producción: los benchmarks ProgramBench y SWE-Marathon (evaluados con Claude Code) indican soporte para reparación de código y ejecución de tests automáticos.
- Comprensión de vídeo en entornos industriales: al aceptar input de vídeo, es aplicable a inspección visual de procesos o grabaciones de vigilancia con salida textual.
- Razonamiento sobre tablas y gráficos: la disponibilidad de evaluación Chartography_with_tools indica manejo de datos tabulares y visuales en interacción con herramientas.

## Benchmarks y rendimiento

| Benchmark | Ling-3.3-flash | Ling-3.2-flash |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1.1 | 41 | 30 |
| Terminal-Bench-Science 0.1 | 39,0 % | 19,1 % |
| HLE Diamond | 37,1 | 18,5 |
| AutomationBench-AA | 78,7 | 64,4 |
| GDP.pdf (tareas completas) | 38,0 % | 24,8 % |
| AA-Omniscience (tasa de alucinación) | 20,8 % | 34,7 % |
| AA-Omniscience (precisión) | 34,0 % | 31,8 % |

Los resultados de FrontierCode-AA 2.0, ProgramBench, SWE-Marathon v1.2, FrontierSWE v2, SkillsBench, Toolathlon, BrowseComp, OfficeQAPro v2 y Chartography_with_tools se publican solo en la figura de la model card; no se han proporcionado sus valores numéricos en el texto extraído.

## Requisitos de hardware
- Inferencia estándar en FP8 con contexto nativo de 1M: 8 GPUs de clase 141 GB (H200 o B200) con tensor parallelism 8, según la receta de SGLang.
- Configuración alternativa documentada: 4× GB300 con TP4.
- No cabe en GPU de consumo (el repositorio pesa 566,7 GB en safetensors y los parámetros totales son ~560B); se requiere hardware de centro de datos.
- Opciones de despliegue documentadas: SGLang mediante la imagen Docker `lmsysorg/sglang:ling-3.3-flash`, con soporte de decodificación especulativa DSpark, HiCache L2/L3 y PD disaggregation.
- No se documentan vías llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.3-flash | 560B totales / 25B activos | 1M | MIT | Hugging Face y ModelScope | 41 puntos en AA Intelligence Index v5.1.1 |
| Ling-3.2-flash | 560B totales / 25B activos | no disponible | no disponible | Hugging Face (referenciado) | 30 puntos en AA Intelligence Index v5.1.1 |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias
- Idiomas limitados a inglés y chino; no se documenta soporte explícito para castellano ni otros idiomas.
- Tasa de alucinación del 20,8 % en AA-Omniscience: sigue siendo apreciable y requiere verificación en dominios sensibles.
- Precisión de 34,0 % en el mismo benchmark, es decir, alta tasa de respuestas incompletas o incorrectas incluso cuando no alucina.
- Licencia MIT: permite uso comercial y modificación, pero debe revisarse la atribución de copyright del autor.
- Requiere código remoto de confianza (`--trust-remote-code`) por el modelo personalizado bailing_moe_v3_vl.
- Despliegue restringido a infraestructura de centro de datos (8×H200/B200 o 4×GB300); no apto para entornos con hardware de consumo.
- No se han publicado cifras de tokens de entrenamiento, composición del dataset ni método de alineación, por lo que no se puede auditar el procedimiento de entrenamiento.
- Los benchmarks con sufijo AA o nombres específicos (ProgramBench, SWE-Marathon, SkillsBench, Toolathlon, etc.) tienen instancias ajustadas por el autor del informe; esto puede introducir sesgos metodológicos que conviene considerar antes de extrapolar.

## Enlaces
- Hugging Face: https://huggingface.co/inclusionAI/Ling-3.3-flash
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Perfil de inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Cookbook de SGLang para Ling-3.3-flash: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash
- Ling-3.2-flash en Hugging Face: https://huggingface.co/inclusionAI/Ling-3.2-flash
