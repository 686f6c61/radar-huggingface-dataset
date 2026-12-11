# mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por mr-andrey-isachenko, afinado sobre una base de la familia Gemma 4. El nombre indica 26B parametros totales y aproximadamente 4B parametros activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia. El modelo esta orientado a tareas agenticas, uso de herramientas (tool calling) y generacion de codigo, y ha sido entrenado con tecnicas de refuerzo (GRPO) sobre datasets propios orientados a razonamiento multi-paso y SQL.

La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por mradermacher, un tercero especializado en publicar versiones cuantizadas (imatrix/weighted) de modelos populares. Esta version permite ejecutar el modelo en hardware de consumo mediante llama.cpp y otros motores compatibles con GGUF, manteniendo la licencia Apache 2.0 del modelo base. La relevancia actual radica en la disponibilidad de un modelo MoE de ~26B con perfil agentico en formato cuantizado listo para desplegar en local o en servidores modestos.

El modelo base declara soporte para ingles, chino y ruso, y su model card menciona compatibilidad con vLLM y OpenRouter. No obstante, la informacion disponible sobre arquitectura exacta, contexto y datos de entrenamiento es limitada y se detalla a continuacion con las salvedades oportunas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4 (detalles no disponibles) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (lista parcial; existen mas) |
| Idiomas soportados | Ingles, chino, ruso (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) derivada de Gemma 4, con aproximadamente 25,2B parametros totales y alrededor de 4B activos por token. La nomenclatura "A4B" confirma el regimen de activacion dispersa. No se dispone de informacion detallada sobre el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto en la informacion proporcionada.

El entrenamiento del modelo base incluye tecnicas de refuerzo (GRPO) y el uso de datasets propios publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Estos datasets sugieren un enfasis en razonamiento contrastivo, evaluacion tipo arena y tareas de SQL con RLVR (Reinforcement Learning with Verifiable Rewards). Los tags "unslop", "agentic", "tool-use" y "coding" indican un afinado orientado a reducir respuestas genericas y mejorar el comportamiento agentico. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del corpus. Esta version concreta es una cuantizacion GGUF con imatrix realizada por mradermacher, que no modifica el entrenamiento sino la precision numerica de los pesos.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento multi-paso y comportamiento agentico (tag "agentic").
- Uso de herramientas y function calling (tags "tool-use").
- Generacion de codigo (tag "coding").
- Tareas de SQL y razonamiento sobre bases de datos (dataset Tenet-Incident-SQL-RLVR).
- Capacidad de vision: la model card del cuantizador indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Compatibilidad con vLLM y OpenRouter segun los tags del modelo base.
- No se documenta explicitamente un modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes agenticos con tool calling: el modelo puede integrarse en pipelines que requieran invocar funciones externas (APIs, calculadoras, busquedas) gracias a su entrenamiento orientado a tool-use, encadenando llamadas en varios pasos.
- Generacion de codigo en produccion: su tag "coding" y su perfil MoE con ~4B activos permiten desplegarlo en estaciones de trabajo para autocompletado o generacion de parches con latencia contenida.
- Analisis y generacion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un afinado especifico para consultas SQL y resolucion de incidentes sobre bases de datos, util en herramientas de BI o soporte a datos.
- Atencion al cliente multilingue: con soporte para ingles, chino y ruso, puede gestionar conversaciones en esos idiomas; la longitud de contexto no esta documentada, por lo que la gestion de historiales largos debe validarse empiricamente.
- Procesamiento de documentos con vision: al tratarse de un modelo de vision (segun la model card del cuantizador), puede emplearse para extraccion de informacion de imagenes o capturas, siempre que se disponga del fichero mmproj correspondiente.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (~16,9 GB) e i1-Q4_K_S (~15,6 GB) permiten ejecucion en GPUs consumer de 24 GB o en configuraciones CPU/GPU mixtas mediante llama.cpp.
- Evaluacion comparativa y benchmarking interno: los datasets Tenet-Unslop-Arena-Bench y Tenet-Contrast-TriAnchor permiten reproducir evaluaciones de calidad y contraste en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~8,4 GB (i1-IQ1_S) hasta ~19,2 GB (i1-Q5_K_M) para las cuantizaciones listadas; la i1-Q4_K_M ocupa ~16,9 GB y la i1-Q4_K_S ~15,6 GB.
- GPU recomendadas: A100 o H100 para despliegue en fp8/vLLM con el modelo base; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4/Q5 en llama.cpp.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB con cuantizaciones Q4 o superiores; las cuantizaciones IQ1/IQ2 caben en GPUs de 8-12 GB con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), vLLM (para el modelo base en fp8), TGI no confirmado; el modelo base declara compatibilidad con vLLM y OpenRouter.
- Latencia y throughput: no disponibles. El regimen MoE con ~4B activos deberia ofrecer throughput superior a un modelo denso de 25B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 (esta ficha) | ~25,2B | ~4B | no disponible | Apache 2.0 | GGUF, safetensors |
| Modelos MoE de ~20-30B de la familia Gemma/Mixtral | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas densas de ~7-13B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificables de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- La informacion sobre arquitectura interna, contexto y datos de entrenamiento es escasa; no debe asumirse un contexto largo sin validacion.
- Solo se declaran ingles, chino y ruso; el rendimiento en castellano no esta garantizado y debe evaluarse.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas SQL y agenticas conviene validar las salidas con verificadores externos.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets asociados deben revisarse por posibles restricciones adicionales no documentadas aqui.
- El modelo es una cuantizacion de terceros (mradermacher); la responsabilidad sobre el comportamiento final recae en el modelo base de mr-andrey-isachenko.
- No se documentan sesgos especificos; al estar entrenado principalmente en ingles, chino y ruso, puede presentar sesgos culturales y linguisticos en esos idiomas.
- La capacidad de vision requiere ficheros mmproj del repositorio estatico; su disponibilidad no esta confirmada en esta ficha.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
