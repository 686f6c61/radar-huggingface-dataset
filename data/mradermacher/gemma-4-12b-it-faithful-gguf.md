# mradermacher/gemma-4-12B-it-faithful-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-faithful-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `abacusai/gemma-4-12B-it-faithful`, un modelo de la familia Gemma 4 de 12B parametros ajustado para tareas de sumarizacion con enfasis en fidelidad y reduccion de alucinaciones (etiquetas `summarization`, `faithfulness`, `hallucination`, `dial`). Lo publica el usuario mradermacher, conocido por generar y distribuir versiones cuantizadas de modelos abiertos en formato GGUF para su uso con llama.cpp y derivados.

El interes practico de este repositorio es que permite ejecutar un modelo de ~11,9 mil millones de parametros en hardware de consumo mediante cuantizaciones que van desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), manteniendo el pipeline de `summarization` y las capacidades conversacionales del modelo base. Ademas incluye los ficheros `mmproj` (multi-modal supplement), lo que sugiere soporte de entrada multimodal en el modelo original.

La licencia declarada es Apache 2.0 y el modelo esta pensado principalmente para ingles (`language: en`), aunque la model card del cuantizador no detalla el conjunto completo de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles concretos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | Ingles (`en` en la model card); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers/safetensors |
| Tamano del repositorio | 83,7 GB (incluye todas las cuantizaciones y ficheros mmproj) |
| Libreria | transformers (metadatos), GGUF (pesos) |
| Pipeline | summarization |
| Modelo base | abacusai/gemma-4-12B-it-faithful |

## Arquitectura y entrenamiento

El repositorio es una derivacion cuantizada del modelo `abacusai/gemma-4-12B-it-faithful`, que a su vez pertenece a la familia Gemma 4 (arquitectura transformer decoder-only con ~11,9B parametros). La model card del cuantizador no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste del modelo base.

La innovacion destacable de este repositorio es el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizada por mradermacher, que ofrece un rango amplio de niveles de compresion. Se indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (`mradermacher/gemma-4-12B-it-faithful-i1-GGUF`), lo que sugiere que este repositorio contiene cuantizaciones estaticas "clasicas". La presencia de ficheros `mmproj` indica que el modelo base soporta entradas multimodales (probablemente vision), aunque la model card no lo detalla.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Sumarizacion con enfasis en fidelidad al texto fuente (`summarization`, `faithfulness`).
- Reduccion de alucinaciones, orientado a tareas de resumen verificable (`hallucination`).
- Capacidad multimodal probable: el repositorio incluye ficheros `mmproj` (multi-modal supplement) en f16 y Q8_0.
- Soporte de cuantizacion para despliegue en CPU/GPU via llama.cpp y ecosistema GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de razonamiento, codigo o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Resumen fiel de documentos largos: el modelo esta ajustado especificamente para summarization con faithfulness, por lo que es adecuado para generar resumenes de informes, articulos o actas donde la fidelidad al original es critica y las alucinaciones representan un riesgo inaceptable.
- Verificacion de contenido en flujos editoriales: puede usarse para resumir borradores o noticias y comprobar que el resumen no introduce afirmaciones ausentes en el texto fuente, aprovechando su entrenamiento orientado a reducir alucinaciones.
- Procesamiento de documentacion tecnica en local: con cuantizaciones Q4_K_M (7,5 GB) o Q5_K_M (8,6 GB) puede ejecutarse en una GPU de consumo (por ejemplo, RTX 4090 con 24 GB) para resumir documentacion interna sin enviar datos a la nube.
- Asistente conversacional de resumen en aplicaciones de escritorio: el tag `conversational` y el pipeline de summarization permiten integrarlo en herramientas de escritorio que resumen correos, hilos o notas, usando llama.cpp u Ollama.
- Analisis de documentos con imagenes: si se confirma el soporte multimodal mediante los ficheros `mmproj`, podria resumir documentos escaneados o capturas con texto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite a investigadores medir el impacto de la compresion en la fidelidad de los resumenes (por ejemplo, comparando Q2_K frente a Q8_0 sobre un corpus de referencia).
- Despliegue en entornos con recursos limitados: las versiones Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecutar el modelo en equipos con 8 GB de VRAM o incluso en CPU, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion, aproximando ~1 GB adicional para contexto y overhead):
  - Q2_K (4,9 GB): ~6 GB de VRAM.
  - Q3_K_S / Q3_K_M / Q3_K_L (5,6-6,7 GB): ~7-8 GB de VRAM.
  - IQ4_XS (6,8 GB): ~8 GB de VRAM.
  - Q4_K_S / Q4_K_M (7,1-7,5 GB): ~8-9 GB de VRAM.
  - Q5_K_S / Q5_K_M (8,4-8,6 GB): ~9-10 GB de VRAM.
  - Q6_K (9,9 GB): ~11 GB de VRAM.
  - Q8_0 (12,8 GB): ~14 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) ejecuta comodamente Q8_0; RTX 4080/4070 Ti (16 GB) ejecutan Q6_K o Q8_0 con contexto moderado; RTX 4060 Ti (16 GB) y RTX 4070 (12 GB) ejecutan Q4_K_M o Q5_K_M; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) pueden ejecutar Q2_K a Q4_K_S con contexto reducido.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 segun la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers/safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `abacusai/gemma-4-12B-it-faithful` (formato transformers, sin cuantizar) es la alternativa directa para entornos con GPU de mayor capacidad o servidores de inferencia, mientras que este repositorio GGUF es la opcion para despliegue local y cuantizado.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-faithful-GGUF | ~11,9B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| abacusai/gemma-4-12B-it-faithful | ~11,9B | no disponible | Apache 2.0 | transformers/safetensors | Hugging Face |
| mradermacher/gemma-4-12B-it-faithful-i1-GGUF | ~11,9B | no disponible | Apache 2.0 | GGUF (imatrix) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al tratarse de un modelo derivado de Gemma 4, cabe esperar los sesgos habituales de los modelos entrenados con datos web, pero no hay datos especificos.
- Riesgo de alucinacion: el modelo esta ajustado precisamente para reducir alucinaciones en tareas de sumarizacion, pero no se han publicado metricas de fidelidad que cuantifiquen el riesgo residual.
- Limitaciones de idioma: la model card declara unicamente ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Limitaciones de contexto: la longitud de contexto no se indica en la informacion proporcionada, por lo que no se puede garantizar el manejo de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft significativas; deben cumplirse las condiciones de la licencia (incluir aviso de copyright y licencia).
- Caveats de produccion: las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad respecto a Q4_K_M o superiores; para tareas de fidelidad en resumenes se recomienda Q4_K_M o superior. Los ficheros `mmproj` son necesarios para las capacidades multimodales y deben descargarse por separado.
- El repositorio ocupa 83,7 GB en total; descargar solo la cuantizacion deseada, no el repositorio completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-GGUF
- Modelo base: https://huggingface.co/abacusai/gemma-4-12B-it-faithful
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#gemma-4-12B-it-faithful-GGUF
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
