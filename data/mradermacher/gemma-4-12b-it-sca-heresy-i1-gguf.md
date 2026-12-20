# mradermacher/gemma-4-12B-it-SCA-heresy-i1-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-SCA-heresy-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato imatrix del modelo `MuXodious/gemma-4-12B-it-SCA-heresy`, una variante "abliterated" o "decensored" de Gemma 4 12B instruct. El autor de las cuantizaciones es mradermacher, un conocido generador de cuantizaciones GGUF para el ecosistema llama.cpp y Ollama. El modelo subyacente tiene 11.907.350.576 parametros (aproximadamente 11,9 mil millones), lo que lo situa en la gama de 12B.

El modelo resuelve el problema de ejecutar un LLM de 12B en hardware de consumo mediante cuantizaciones de 1 a 6 bits, con tamanos que van desde 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K). La variante "heresy" aplica tecnicas de abliteration para eliminar los mecanismos de rechazo del modelo original, orientandose a casos de uso donde se requiere menos censura en las respuestas. El modelo base es un modelo de vision segun la model card, con ficheros mmproj disponibles en el repositorio estatico.

La relevancia actual radica en que permite desplegar un modelo de 12B con capacidades conversacionales y de vision en GPUs consumer (RTX 3090, 4090) o incluso en CPU con cuantizaciones bajas, manteniendo un formato compatible con llama.cpp, Ollama y servidores compatibles con endpoints de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; el modelo base es Gemma 4) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (segun la model card del modelo base) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en transformers/safetensors |
| Tamano del repo | 140,4 GB (incluye todas las cuantizaciones) |
| Metodo de cuantizacion | weighted/imatrix (i1) |
| Modelo base | MuXodious/gemma-4-12B-it-SCA-heresy |
| Vision | Si (modelo de vision; ficheros mmproj en el repo estatico) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer de la familia Gemma 4 en su variante instruct de 12B. El modelo base ha sido modificado mediante tecnicas de abliteration (denominadas "heresy" en el nombre), que consisten en identificar y neutralizar las direcciones de activacion responsables de los comportamientos de rechazo, produciendo un modelo "uncensored" o "decensored". No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica principal de este repositorio es el uso de cuantizacion imatrix (i1) con pesos calibrados mediante un fichero imatrix, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas. El autor proporciona tanto cuantizaciones imatrix (este repo) como cuantizaciones estaticas en un repositorio hermano. La model card indica que se trata de un modelo de vision, por lo que los ficheros mmproj necesarios para el procesamiento de imagenes se encuentran en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional en ingles (idioma declarado: en).
- Capacidades de vision: el modelo base es un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico para procesamiento de imagenes.
- Comportamiento "uncensored" / "decensored": la abliteration reduce los rechazos del modelo original ante solicitudes sensibles.
- Conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante APIs compatibles con OpenAI.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU consumer: con cuantizaciones Q4_K_M (7,5 GB) o Q5_K_M (8,6 GB) el modelo cabe en GPUs de 12 GB o 16 GB de VRAM, permitiendo inferencia local sin depender de APIs en la nube.
- Investigacion sobre abliteration y seguridad: el modelo permite estudiar el efecto de la eliminacion de mecanismos de rechazo en el comportamiento del modelo, comparando respuestas frente al Gemma 4 original.
- Generacion de texto creativo sin restricciones: para casos donde se requiere contenido que el modelo original rechazaria, como ficcion con temas sensibles o roleplay.
- Procesamiento de imagenes en local: gracias a los ficheros mmproj, puede usarse para tareas de vision por computador conversacionales (descripcion de imagenes, VQA) en hardware local.
- Servidor de inferencia compatible con OpenAI: el tag `endpoints_compatible` permite integrarlo en pipelines existentes que consumen APIs de tipo OpenAI mediante llama.cpp server u Ollama.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 cuantizaciones distintas, lo que permite medir el impacto de la precision en la calidad de las respuestas para un modelo de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~3,1 GB (i1-IQ1_S) hasta ~9,9 GB (i1-Q6_K), mas overhead de contexto KV cache.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_S (7,1 GB, "optimal size/speed/quality") e i1-Q4_K_M (7,5 GB, "fast, recommended").
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q5/Q6 con contexto amplio; RTX 4070/4080 (12-16 GB) para Q4_K_M; GPUs de 8 GB solo con cuantizaciones IQ2/IQ3.
- Cabe en GPU consumer: si, desde GPUs de 8 GB con cuantizaciones bajas hasta 24 GB con cuantizaciones altas.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints de OpenAI (el tag `endpoints_compatible` lo confirma). No se menciona vLLM ni TGI para el formato GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-SCA-heresy-i1-GGUF (este) | ~11,9B | no disponible | apache-2.0 | GGUF (24 cuantizaciones) | Variante abliterated con vision |
| Gemma 4 12B instruct (original) | ~12B | no disponible | licencia Gemma 4 | safetensors/GGUF | Modelo base con censura activa |
| gemma-4-12B-it-SCA-heresy-GGUF (estatico) | ~11,9B | no disponible | apache-2.0 | GGUF estatico | Mismo modelo, cuantizaciones estaticas y ficheros mmproj |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- La abliteration puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas incoherentes o daninas; no se han publicado evaluaciones de calidad.
- Riesgo de alucinacion: no se han publicado datos de evaluacion; los modelos abliterated suelen mostrar mayor tendencia a generar contenido no verificado.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: aunque el tag indica apache-2.0, la model card enlaza a la licencia de Gemma 4 de Google, que puede imponer restricciones adicionales de uso comercial; es necesario revisar ambas.
- El modelo esta orientado a contenido sin censura, lo que puede implicar riesgos legales o de cumplimiento en entornos de produccion.
- El tamano del repositorio (140,4 GB) requiere descargar solo la cuantizacion deseada, no el repositorio completo.
- Los ficheros mmproj para vision estan en el repositorio estatico, no en este.
- No hay informacion sobre la longitud de contexto soportada ni sobre el rendimiento en tareas de codigo o matematicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/gemma-4-12B-it-SCA-heresy
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/gemma-4-12B-it-SCA-heresy-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-12B-it-SCA-heresy-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
