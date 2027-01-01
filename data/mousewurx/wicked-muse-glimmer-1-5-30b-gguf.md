# MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Wicked Muse Glimmer 1.5 30B GGUF es una familia de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario MouseWurX bajo la técnica propietaria WickTrim (mezcla de precisión mixta guiada por matrices de importancia). El modelo base es un transformer denso de 27.854.794.240 parámetros (etiquetado comercialmente como 30B), con capacidad de visión según la model card, y el trabajo de cuantización busca reducir el peso a entre 10,7 GB y 19,8 GB para permitir inferencia local en GPU de consumo.

La relevancia de esta publicación radica en que ofrece seis niveles de cuantización (desde IQ2_XXS hasta Q5_K_M) con métricas explícitas de fidelidad frente al modelo completo: la coincidencia del siguiente token con el modelo original va del 87,8 % en Wikipedia para el archivo de 10,7 GB hasta el 97,4 % para el de 19,8 GB, y en código C del 93,9 % al 98,5 %. Es un caso poco habitual de cuantización documentada con datos de divergencia medidos.

El repositorio acumula 42.125 descargas y fue creado el 22 de diciembre de 2026, cuatro días después del lanzamiento del modelo original por Meta. No es una publicación oficial de Meta, y la model card lo indica expresamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "dense" en la model card; no se indica si es decoder-only, MoE o híbrida) |
| Parámetros totales | 27.854.794.240 (≈27,85 B, según metadatos del Hub) |
| Parámetros activos | No disponible (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: IQ2_XXS (10,7 GB), IQ3_XXS (11,5 GB), Q3_K_M (14,1 GB), IQ4_XS (15,3 GB), Q4_K_M (16,9 GB), Q5_K_M (19,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

Notas adicionales: el tamaño del repositorio es de 221,3 GB (incluye todas las variantes). Existe un archivo adicional para habilitar capacidad de visión. El pipeline declarado es text-generation, con soporte conversacional y compatibilidad con endpoints.

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un transformer denso de 27,85 B de parámetros publicado por Meta el 18 de diciembre de 2026. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card del autor de la cuantización no aporta datos de entrenamiento del modelo original, solo describe el proceso de compresión.

La innovación técnica destacable es WickTrim, la metodología de cuantización desarrollada por MouseWurX, que combina matrices de importancia (imatrix), cuantización de precisión mixta y una asignación de bits guiada por la contribución de cada capa o tensor. La model card afirma que "recortar la mecha hace que arda más brillante con menos" y mide explícitamente la coincidencia de la siguiente palabra generada frente al modelo completo, usando Wikipedia (páginas de abril de 2026), C (tres proyectos) y Python, Rust y TypeScript (tres proyectos más) como conjuntos de evaluación. Existen también dos publicaciones asociadas, Lamplight y Lightwell, y referencias a un informe técnico con múltiples arXiv IDs (entre ellos 2611.26157, 2605.00649, 2505.22988, 2210.17323), lo que sugiere que WickTrim tiene artículos técnicos de respaldo.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, tag "conversational").
- Capacidad de visión con un archivo adicional ("pictures too with one extra file"), según la model card.
- Inferencia en CPU/GPU mediante llama.cpp (tag y flujo de trabajo declarado).
- Compatibilidad con endpoints compatibles (tag "endpoints_compatible").
- Cuantización de precisión mixta con matrices de importancia para conservar fidelidad frente al modelo completo.
- Capacidades de razonamiento, código y matemáticas: no documentadas explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados en los metadatos).

## Casos de uso

- Inferencia local en GPU de consumo: con los archivos de 10,7 GB o 11,5 GB, el modelo cabe en tarjetas de 12 GB de VRAM (si bien se debe dejar margen para el contexto), permitiendo ejecutar un modelo de ~28 B con calidad conversacional en un equipo doméstico. Es adecuado porque la model card indica explícitamente que "para una tarjeta de 12 GB, empieza por el archivo de 10,7 GB".
- Asistentes conversacionales autoalojados: el modelo está etiquetado como "conversational" y el repo se despliega vía llama.cpp; la variante Q4_K_M (16,9 GB) ofrece un equilibrio del 95,8 % de coincidencia con el original en Wikipedia y encaja en GPU de 24 GB.
- Generación de código asistida en local: la cuantización Q4_K_M mantiene el 97,5 % de coincidencia de siguiente token en código C y el 96,9 % en otros lenguajes (Python, Rust, TypeScript según la evaluación descrita), lo que la hace utilizable para autocompletado y generación de código en entornos sin conexión.
- Evaluación comparativa de métodos de cuantización: investigadores pueden reproducir las métricas de coincidencia de siguiente token de WickTrim descritas en la model card frente a cuantizaciones estándar de llama.cpp (IQ4_XS, Q4_K_M, etc.).
- Análisis y descripción de imágenes: el archivo adicional de visión permite tareas como subtitle generation o descripción de imágenes en entornos locales, siempre que se disponga del archivo de visión y del contexto suficiente.
- Despliegue en servidores con GPU de 24 GB o superior: los archivos Q4_K_M y Q5_K_M (16,9 y 19,8 GB) son adecuados para servicios de producción que requieren alta fidelidad (97,4 %–98,5 % de coincidencia), con serving vía vLLM o TGI (aunque no se documenta explícitamente).
- Experimentación con cuantización mixta en pipelines de CI: el repo incluye múltiples niveles para comparar calidad frente a tamaño, útil para decidir qué cuantización usar en un pipeline de generación de código o documentación.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad (% de coincidencia de siguiente palabra con el modelo completo) por archivo y por dominio:

| Archivo | Descarga | VRAM (solo modelo) | Wikipedia | Código C | Otros lenguajes |
|---|---|---|---|---|---|
| IQ2_XXS | 10,7 GB | 10,1 GB | 87,8 % | 93,9 % | 92,7 % |
| IQ3_XXS | 11,5 GB | 10,9 GB | 89,6 % | 94,6 % | 93,6 % |
| Q3_K_M | 14,1 GB | 13,3 GB | 93,3 % | 96,6 % | 95,7 % |
| IQ4_XS | 15,3 GB | 14,5 GB | 94,4 % | 96,5 % | 95,7 % |
| Q4_K_M | 16,9 GB | 16,2 GB | 95,8 % | 97,5 % | 96,9 % |
| Q5_K_M | 19,8 GB | 18,9 GB | 97,4 % | 98,5 % | 98,1 % |

La métrica "coincidencia de siguiente palabra" no es un benchmark estándar (MMLU, HumanEval, GSM8K); mide la proporción de veces que la cuantización elige el mismo siguiente token que el modelo de tamaño completo. No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,1 GB (IQ2_XXS) y 18,9 GB (Q5_K_M) solo para los pesos; los embeddings pueden residir en memoria RAM del sistema. La model card advierte que "todo excepto los embeddings debe caber en la tarjeta para correr a plena velocidad" porque, al ser un modelo denso, no hay expertos que mover a memoria convencional.
- GPU recomendadas: para 12 GB de VRAM, usar IQ2_XXS (10,7 GB); para 16 GB, Q3_K_M (14,1 GB); para 24 GB, Q4_K_M o Q5_K_M; para A100 40/80 GB o H100, el modelo completo en Q5_K_M o superior.
- Cabe en consumer GPU: sí, en RTX 3060 12 GB (IQ2_XXS), RTX 4080 16 GB (Q3_K_M), RTX 4090 24 GB (Q4_K_M/Q5_K_M) y GPUs con 24 GB en general. La model card aclara que el ajuste para 12 GB y 16 GB se ha estimado a partir de los tamaños y "no los hemos probado en esas tarjetas todavía".
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier serving compatible con GGUF; el tag "endpoints_compatible" sugiere disponibilidad para endpoints gestionados. No se mencionan vLLM ni TGI en la información disponible (aunque vLLM tiene soporte GGUF experimental).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Muse-Glimmer-1.5-30B-GGUF (este) | ~27,85 B (denso) | No disponible | 87,8 %–98,5 % de coincidencia de next-token con el base según cuantización | Apache-2.0 | HF (42.125 descargas) |
| Muse-Glimmer-1.5-30B (original de Meta) | ~27,85 B (denso) | No disponible | Referencia (100 % de coincidencia por definición) | Apache-2.0 (según tags del repo) | HF, oficial |
| Cuantizaciones de terceros (mencionadas en la model card) | ~27,85 B | No disponible | "En 14,1 y 15,3 GB otros archivos pueden resultarte mejores" (según el autor) | Apache-2.0 | No disponible |
| Lamplight / Lightwell | No disponible | No disponible | No disponible | No disponible | HF Spaces (referenciados) |

La comparativa se limita al propio modelo base y a cuantizaciones alternativas mencionadas de forma genérica en la model card; no hay datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como toda cuantización, introduce divergencia respecto al modelo completo; el modelo más agresivo (IQ2_XXS) solo coincide con el original el 87,8 % de las veces en Wikipedia, lo que puede degradar la calidad de forma apreciable.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas soportados; la ausencia de esta información impide validar el comportamiento multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card aclara que "Meta hizo el modelo original. Esta es nuestra propia versión, no una publicación oficial de Meta, y Meta no la respalda". Para producción conviene verificar la licencia y política de uso del modelo base.
- Caveat de producción: la model card indica que "todo excepto los embeddings debe caber en la tarjeta" para velocidad completa; esto limita el uso a GPUs con VRAM igual o superior al tamaño del archivo más margen de contexto. Para tarjetas de 12 y 16 GB el ajuste es estimado y no verificado experimentalmente por el autor.
- El repositorio (221,3 GB) incluye seis variantes; elegir la cuantización adecuada exige alinear el tamaño del archivo con la VRAM disponible.
- La métrica de coincidencia de siguiente token no equivale a calidad end-to-end; la model card advierte que "una palabra distinta no siempre es una palabra incorrecta".
- Correcciones: la model card indica que el 24 de diciembre de 2026 se sustituyeron los archivos iniciales de 10,7 y 11,5 GB por versiones mejoradas.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfil del autor en HF: https://huggingface.co/MouseWurX
- Paper técnico (WickTrim): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Repositorio GitHub WickTrim: https://github.com/MouseWurX/WickTrim
- Repositorio GitHub Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio GitHub Lightsmith: https://github.com/MouseWurX/Lightsmith
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Anuncio de Meta: https://x.com/AIatMeta/status/2134035004175028414
- Historial de subidas del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/commits/main
- Historial de subidas del cuantizado: https://huggingface.co/MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF/commits/main
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencias arXiv citadas en los tags: 2611.26157, 2605.00649, 2505.22988, 2210.17323, 2604.18556, 1609.07843, 2407.09141, 2606.19558, 2609.07664, 1804.06334, 2011.09161, 2411.00640 (https://arxiv.org/abs/2611.26157, etc.)
