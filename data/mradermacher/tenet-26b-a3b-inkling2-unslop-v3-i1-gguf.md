# mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3 es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 26.070.385.152 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica la nomenclatura A3B. Lo desarrolla mr-andrey-isachenko y esta afinado sobre un pipeline propio de la familia Tenet, con especial enfasis en uso agentico, tool calling y generacion de codigo. La ficha que nos ocupa es la cuantizacion GGUF realizada por mradermacher, publicada bajo licencia Apache 2.0.

El modelo se distribuye principalmente como pesos GGUF cuantizados con imatrix (metodo i1), lo que permite desplegarlo en hardware de consumo y en servidores con vLLM o llama.cpp. La model card menciona compatibilidad con endpoints, fp8 y OpenRouter, y lista los idiomas ingles, chino y ruso. El repositorio ocupa 311,6 GB e incluye un amplio abanico de cuantizaciones desde IQ1_S hasta Q5_K_M, ademas del fichero imatrix para generar cuantizaciones propias.

La relevancia actual del modelo radica en su orientacion a flujos agenticos y de tool use, con entrenamiento que combina GRPO y datasets especificos de evaluacion de agentes (Tenet-Unslop-Arena-Bench) y de razonamiento SQL sobre incidentes (Tenet-Incident-SQL-RLVR). Es, por tanto, una opcion a considerar cuando se busca un modelo de ~26B totales con activacion reducida, licencia permisiva y soporte multimodal declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | Aproximadamente 3.000 millones (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S (y superiores en el repositorio estatico) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE con 26.070 millones de parametros totales y una activacion nominal de unos 3.000 millones por token, segun la convencion A3B del nombre. No se detallan en la model card el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo de enrutamiento. El modelo base emplea pesos en safetensors y la version aqui descrita es una cuantizacion GGUF con imatrix generada por mradermacher, que incluye un fichero imatrix especifico para producir cuantizaciones propias.

El entrenamiento combina varias etapas. Los tags indican uso de GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, junto con datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench (evaluacion de comportamiento agentico) y Tenet-Incident-SQL-RLVR (razonamiento SQL sobre incidentes). El sufijo Unslop sugiere un proceso de limpieza o correccion de respuestas genericas. La model card tambien menciona fp8, vllm y openrouter como parte del ecosistema de despliegue, y califica el modelo como vision model, aunque los ficheros mmproj, si existen, se alojan en el repositorio estatico y no en esta version i1.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento agentico y multi-step, con entrenamiento especifico en entornos de agente (tag agentic).
- Tool calling y function calling, con soporte declarado para uso en pipelines de agentes.
- Generacion y razonamiento de codigo, incluyendo consultas SQL y analisis de incidentes.
- Capacidad multimodal declarada (vision model), con ficheros mmproj en el repositorio estatico del mismo autor.
- Compatibilidad con endpoints y despliegue en vLLM, con soporte fp8 en el modelo base.
- Entrenamiento con GRPO orientado a mejorar la calidad de respuesta y reducir respuestas genericas (unslop).

## Casos de uso

- Agentes autonomos de resolucion de incidencias: el modelo puede interpretar logs, generar consultas SQL de diagnostico y razonar en varios pasos, apoyado por su entrenamiento en Tenet-Incident-SQL-RLVR.
- Asistente de soporte tecnico multi-turno: adecuado para conversaciones largas en ingles, chino o ruso, con tool calling para consultar sistemas internos.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de revision o generacion de parches, con function calling para invocar herramientas de build y test.
- Automatizacion de analisis de datos: traduccion de preguntas en lenguaje natural a SQL y explicacion de resultados, gracias al entrenamiento especifico en SQL.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (17,6 GB) o i1-Q4_K_S (16,2 GB) permiten ejecutarlo en GPUs de 24 GB con llama.cpp u Ollama.
- Servicio de inferencia en servidor con vLLM: la version base en safetensors y el soporte fp8 permiten servir el modelo con throughput alto en GPUs de datacenter.
- Prototipado de agentes con tool use en OpenRouter: el tag openrouter indica que el modelo esta pensado para exponerse como endpoint compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-IQ1_S ~8,7 GB; i1-IQ2_M ~10,8 GB; i1-IQ3_M ~13,0 GB; i1-IQ4_XS ~14,5 GB; i1-Q4_K_S ~16,2 GB; i1-Q4_K_M ~17,6 GB; i1-Q5_K_S ~18,7 GB.
- GPU de consumo: las cuantizaciones Q4 caben en GPUs de 24 GB (RTX 3090, RTX 4090) y las IQ2/IQ3 en GPUs de 12-16 GB, con posibles desbordamientos a RAM.
- GPU de datacenter: A100 40/80 GB y H100 permiten ejecutar el modelo base en safetensors o fp8 con contexto amplio.
- Despliegue: llama.cpp y Ollama para GGUF; vLLM para el modelo base en safetensors; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, el throughput por token deberia ser superior al de un denso de 26B, pero no hay cifras publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 (esta ficha) | 26,07B / ~3B | no disponible | Apache 2.0 | GGUF, safetensors | Enfoque agentico, tool use, SQL |
| Modelos MoE de ~20-30B con ~3B activos de otros autores | no disponible | no disponible | variable | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |
| Modelos densos de ~7-8B | ~7-8B | no disponible | variable | GGUF, safetensors | Menor coste de VRAM, sin ventaja MoE |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse en ingles, chino y ruso, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de SQL y agenticas donde una consulta incorrecta puede tener impacto real.
- No se especifica la longitud de contexto, lo que impide garantizar conversaciones o documentos largos.
- El modelo base se distribuye bajo Apache 2.0, pero conviene verificar los terminos de los datasets de entrenamiento antes de un uso comercial a gran escala.
- Las cuantizaciones muy agresivas (IQ1, Q2) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- La capacidad de vision depende de ficheros mmproj alojados en el repositorio estatico, no en esta version i1; sin ellos, el modelo funciona solo como texto.
- El repositorio ocupa 311,6 GB, por lo que la descarga selectiva de una sola cuantizacion es imprescindible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Pagina de descargas del autor de las cuantizaciones: https://hf.tst.eu/model#Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
