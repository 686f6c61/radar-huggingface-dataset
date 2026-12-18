# mradermacher/Glistening-Citrus-31B-GGUF

## Resumen

Glistening-Citrus-31B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Glistening-Citrus-31B, publicada por el usuario mradermacher a partir del modelo base Vortex5/Glistening-Citrus-31B. El modelo esta orientado a generacion conversacional, roleplay y narrativa (storytelling), con contenido NSFW explicito segun las etiquetas de la model card. Los pesos completos declarados en los metadatos del Hub suman 30.697.345.596 parametros (aproximadamente 30,7 mil millones), lo que situa al modelo en la categoria de 31B.

La relevancia de esta publicacion es practica: mradermacher distribuye versiones cuantizadas en GGUF desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB), lo que permite ejecutar un modelo de 31B en hardware de consumo con llama.cpp y derivados, algo inviable con los pesos en precision completa. La licencia declarada es Apache 2.0, aunque el modelo base no aporta informacion adicional sobre su entrenamiento, arquitectura ni datos de evaluacion.

No hay informacion disponible sobre arquitectura interna, longitud de contexto, dataset de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Vortex5/Glistening-Citrus-31B: no se especifica si es un transformer denso, un MoE, un modelo hibrido ni detalles de atencion. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o fine-tuning supervisado.

La unica informacion tecnica disponible procede de la model card de la cuantizacion: se trata de cuantizaciones estaticas generadas con `quantize_version: 2` y `output_tensor_quantised: 1`, con conversion de tipo `hf`. Se ofrecen tambien cuantizaciones ponderadas/imatrix en un repositorio separado (Glistening-Citrus-31B-i1-GGUF). La presencia de ficheros `mmproj` (multi-modal supplement) sugiere que el modelo base podria tener capacidades multimodales, aunque no se documenta que modalidad ni como se usa.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y storytelling segun las etiquetas del autor.
- Contenido NSFW explicito (etiqueta `nsfw` y `not-for-all-audiences`).
- Posible soporte multimodal, inferido de la existencia de ficheros `mmproj-Q8_0` y `mmproj-f16` en el repositorio; la modalidad concreta no esta documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo usando cuantizaciones Q4_K_M (18,8 GB) o Q3_K_M (15,4 GB), lo que permite mantener conversaciones de personaje sin depender de APIs externas.
- Generacion de narrativa y ficcion interactiva: con una cuantizacion Q5_K_M (21,9 GB) se obtiene mayor fidelidad de estilo para escribir relatos largos, aunque la longitud de contexto no esta documentada y debe verificarse antes de disenar flujos de historia multi-capitulo.
- Prototipado de chatbots de personaje para investigacion: util para estudiar dinamicas de conversacion, sesgos y seguridad en modelos de roleplay antes de desplegar variantes mas controladas.
- Evaluacion de cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones (de Q2_K a Q8_0) que permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion sobre un mismo modelo base.
- Despliegue en entornos sin conexion: al ser GGUF y Apache 2.0, puede integrarse en aplicaciones de escritorio o servidores locales con llama.cpp, sin requisitos de red ni de licencias adicionales.
- Experimentacion con modelos multimodales en local: si los ficheros mmproj son funcionales, podria usarse para probar pipelines de vision-lenguaje con llama.cpp, aunque la falta de documentacion obliga a validar la modalidad manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~12,0 GB; Q3_K_S ~13,9 GB; Q3_K_M ~15,4 GB; Q3_K_L ~16,7 GB; IQ4_XS ~17,0 GB; Q4_K_S ~17,9 GB; Q4_K_M ~18,8 GB; Q5_K_S ~21,4 GB; Q5_K_M ~21,9 GB; Q6_K ~25,3 GB; Q8_0 ~32,7 GB. A estas cifras hay que sumar la cache KV, que depende del contexto y no esta documentada.
- GPU recomendadas: para Q8_0 o Q6_K, GPU de 32-40 GB o superiores (A100 40 GB, A6000, RTX 4090 24 GB no alcanza para Q8_0 completo). Para Q4_K_M (18,8 GB), una RTX 4090 de 24 GB o una RTX 3090 de 24 GB es suficiente con margen para contexto moderado. Para Q3_K_M (15,4 GB), caben en GPU de 16-24 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con Q3_K_M o Q3_K_S; en GPUs de 12 GB solo con Q2_K y contexto muy limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. No se menciona soporte para vLLM ni TGI en la documentacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay informacion suficiente para establecer una comparativa fiable: no se conocen benchmarks, contexto ni arquitectura del modelo base, y no se identifican modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-GGUF | 30,7B | no disponible | Apache 2.0 | GGUF | Roleplay/storytelling, NSFW, solo ingles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido NSFW explicito: el modelo esta etiquetado como `not-for-all-audiences` y `nsfw`; no es adecuado para aplicaciones orientadas a publico general sin filtros adicionales.
- Solo ingles: la model card declara unicamente el idioma `en`; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion: no hay evaluaciones publicadas; en modelos de roleplay sin datos de entrenamiento documentados el riesgo de deriva factual es relevante.
- Sesgos conocidos: no disponibles, pero al no documentarse el dataset de entrenamiento no puede descartarse la presencia de sesgos de genero, violencia u otros contenidos propios de datasets de roleplay sin filtrar.
- Longitud de contexto desconocida: impide planificar aplicaciones que requieran ventanas largas (documentos, conversaciones extensas) sin pruebas previas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base no documenta la procedencia de los datos de entrenamiento, lo que puede introducir riesgos legales no evaluados.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S): la propia model card advierte de menor calidad en Q3_K_M; en Q2_K la degradacion es previsiblemente mayor.
- Ficheros mmproj sin documentacion: si se usan para multimodalidad, la modalidad y el procedimiento no estan descritos y deben validarse experimentalmente.
- Repositorio de 213,9 GB: incluye todas las cuantizaciones; descargar el repositorio completo no es necesario y conviene seleccionar un unico fichero.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Glistening-Citrus-31B-GGUF
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Glistening-Citrus-31B-i1-GGUF
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#Glistening-Citrus-31B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
