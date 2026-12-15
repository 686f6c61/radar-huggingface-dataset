# mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo base master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored, publicada por mradermacher. El modelo original es una variante "abliterated" y "uncensored" de la familia Gemma 4 de 26B con arquitectura MoE (Mixture of Experts), en la que se activan aproximadamente 4B parametros por token (de ahi el sufijo A4B). El modelo base ha sido sometido a un proceso de abliteration y post-entrenamiento orientado a eliminar rechazos (zero-refusal, dual-mode-uncensored), manteniendo capacidades de codigo, tool calling y multimodalidad.

Esta ficha describe la version cuantizada con metodos i1 (imatrix) generada por mradermacher, que ofrece un amplio rango de cuantizaciones desde IQ1_S (8,4 GB) hasta Q6_K, permitiendo ejecutar un modelo MoE de ~25,2B parametros totales en hardware de consumo. El repositorio ocupa 301 GB e incluye tanto cuantizaciones dinamicas i1 como archivos imatrix para generar cuantizaciones propias. La licencia declarada es Apache 2.0.

La relevancia actual radica en que combina un modelo MoE de ultima generacion con capacidades multimodales y de tool calling, en una version sin restricciones de rechazo, lo que lo hace atractivo para investigadores que necesitan evaluar el comportamiento del modelo sin filtros de contenido y para desarrolladores que quieren desplegarlo en local con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, familia Gemma 4 |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en, zh (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE (Mixture of Experts) de la familia Gemma 4, con 25,2B parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El modelo ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y post-entrenamiento orientado a un comportamiento "zero-refusal" y "dual-mode-uncensored". La model card menciona capacidades de coding, tool-calling y multimodalidad, lo que sugiere que el modelo base conserva la torre de vision de la familia Gemma 4.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La cuantizacion i1 de mradermacher utiliza un archivo imatrix (matriz de importancia) para ponderar la cuantizacion de cada tensor, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye un archivo imatrix.gguf (0,2 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas, con modo dual (dual-mode-uncensored).
- Generacion de codigo (etiqueta "coding" en la model card).
- Tool calling / function calling (etiqueta "tool-calling").
- Capacidades multimodales: el modelo es un modelo de vision; los archivos mmproj estan en el repositorio estatico (mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF).
- Multilingue: ingles y chino (en, zh).
- Comportamiento sin rechazos (zero-refusal, abliterated): el modelo no aplica filtros de contenido en sus respuestas.
- Compatible con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo, comparando sus respuestas con las de la version original de Gemma 4 para evaluar el impacto de la abliteration en la calidad y la seguridad.
- Generacion de codigo en entornos locales: con cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M, el modelo puede ejecutarse en una GPU de consumo de 24 GB (RTX 4090) y usarse en pipelines de generacion de codigo con tool calling, sin depender de APIs externas.
- Asistentes conversacionales sin restricciones para dominios creativos: escritura de ficcion, guiones o contenido editorial donde los filtros de rechazo de modelos comerciales resultan limitantes, aprovechando el modo dual-uncensored.
- Analisis de imagenes en local: al ser un modelo de vision, puede procesar imagenes (con los archivos mmproj del repositorio estatico) para tareas de descripcion, OCR o extraccion de informacion, desplegado con llama.cpp.
- Agentes autonomos multi-paso: el soporte de tool calling y el tamano MoE (~4B activos) permiten ejecutar agentes con latencia reducida en hardware local, integrandolos en flujos de automatizacion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 20+ cuantizaciones i1 desde 8,4 GB hasta Q6_K, lo que permite a investigadores medir el impacto de la cuantizacion en calidad y velocidad para un modelo MoE de 25B.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (9,4-13,9 GB) permiten ejecutar el modelo en GPUs de 12-16 GB o incluso en CPU con llama.cpp, manteniendo capacidades de tool calling y multimodalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ1_S ~8,4 GB; IQ2_M ~10,5 GB; IQ3_S ~12,3 GB; IQ4_XS ~14,0 GB; Q4_K_M ~16,9 GB; Q5_K_M y Q6_K por encima de 18-20 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M con comodidad; RTX 3090 (24 GB) equivalente; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) para cuantizaciones IQ2/IQ3; A100/H100 para el modelo sin cuantizar o cuantizaciones altas con mayor contexto.
- Cabe en consumer GPU: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o superiores; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en transformers/vLLM/TGI para la version sin cuantizar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF | 25,2B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | GGUF | Version abliterated/uncensored, multimodal, tool calling |
| Gemma 4 26B A4B (original) | 25,2B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | safetensors/GGUF | Version oficial con filtros de seguridad |
| Modelos MoE de ~25B con cuantizacion GGUF (p. ej. Mixtral 8x7B) | ~47B totales / ~13B activos | 32K (tipico) | Apache 2.0 | GGUF | Mayor numero de parametros activos; sin multimodalidad nativa |
| Modelos densos de ~24B (p. ej. Qwen 2.5 32B) | 32B | 128K (tipico) | Apache 2.0 | GGUF | Denso, mayor coste de inferencia; sin abliteration |

La comparativa se basa en caracteristicas generales de categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration y el entrenamiento "zero-refusal" pueden degradar la calidad general del modelo y aumentar el riesgo de respuestas daninas o inexactas; no se recomienda su uso en produccion sin evaluacion exhaustiva.
- Riesgo de alucinacion: como todo LLM, puede generar informacion falsa; la ausencia de filtros de rechazo no reduce este riesgo.
- Sesgos conocidos: no se dispone de informacion sobre sesgos especificos; el modelo base Gemma 4 puede heredar sesgos de sus datos de entrenamiento.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion deben cumplir las condiciones de la licencia; verificar los terminos del modelo base master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored.
- Caveat para produccion: las cuantizaciones IQ1/IQ2 tienen calidad muy reducida (la propia model card las etiqueta como "for the desperate" o "very low quality"); usar Q4_K_M o superiores para aplicaciones reales.
- Los archivos mmproj para vision estan en el repositorio estatico, no en este repositorio i1; es necesario descargarlos por separado para usar la multimodalidad.
- El repositorio ocupa 301 GB; descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
