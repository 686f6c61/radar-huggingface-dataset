# mradermacher/Favorite-Picks-26B-A4B-i1-GGUF

## Resumen

Favorite-Picks-26B-A4B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo Sorihon/Favorite-Picks-26B-A4B, un modelo resultante de un merge de modelos (mergekit) con aproximadamente 25.971 millones de parametros totales. El sufijo A4B del nombre sugiere una arquitectura de mezcla de expertos (MoE) con unos 4.000 millones de parametros activos, aunque el autor no publica detalles explicitos sobre la configuracion de expertos ni el numero exacto de parametros activos.

El modelo esta etiquetado como conversacional, con soporte de vision (la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico). Las cuantizaciones utilizadas son del tipo i1, es decir, generadas con un fichero imatrix propio para mejorar la calidad de las cuantizaciones de baja precision (1 a 6 bits). El repositorio ocupa 309 GB y ofrece 22 variantes de cuantizacion distintas, desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB).

Es relevante para desarrolladores que quieran ejecutar un modelo de ~26B parametros (con activacion reducida si es MoE) en hardware de consumo o servidores modestos usando llama.cpp, Ollama o cualquier runtime compatible con GGUF, manteniendo un equilibrio razonable entre tamano y calidad gracias al proceso imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente MoE segun el sufijo A4B; inferido, no confirmado) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero imatrix adicional) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Sorihon/Favorite-Picks-26B-A4B. Las etiquetas del repositorio indican que se trata de un merge realizado con mergekit, lo que implica que el modelo base es una combinacion de pesos de otros modelos, no un entrenamiento desde cero. El nombre A4B sugiere una arquitectura MoE con aproximadamente 4.000 millones de parametros activos, pero no hay confirmacion explicita en la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio proceso de merge y del proceso de cuantizacion con imatrix. El autor de las cuantizaciones (mradermacher) indica que las cuantizaciones i1 se generan con un fichero imatrix propio del modelo, lo que mejora la calidad de las cuantizaciones de baja precision en comparacion con cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en el repositorio).
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision, aunque los ficheros mmproj no estan en este repositorio sino en el repositorio estatico.
- Razonamiento y generacion de codigo: no disponible (no se documenta explicitamente).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Ejecucion local en equipos de consumo: las cuantizaciones i1-Q4_K_S (16,0 GB) e i1-Q4_K_M (17,3 GB) permiten ejecutar un modelo de ~26B parametros en GPUs con 16-24 GB de VRAM (RTX 4090, RTX 3090) o en configuraciones CPU+GPU con llama.cpp, manteniendo calidad razonable gracias al imatrix.
- Servidores con VRAM limitada: las cuantizaciones i1-IQ3_S (12,6 GB) e i1-IQ3_M (12,8 GB) permiten desplegar el modelo en GPUs de 12-16 GB con una perdida de calidad controlada, adecuadas para entornos de desarrollo y prototipado.
- Aplicaciones conversacionales en ingles: el modelo esta etiquetado como conversacional y soporta ingles, por lo que es adecuado para chatbots y asistentes en ese idioma desplegados con Ollama o llama.cpp.
- Procesamiento de imagenes: al ser un modelo de vision (con mmproj en el repositorio estatico), puede emplearse en tareas de descripcion de imagenes o analisis visual, siempre que se descargue el fichero mmproj correspondiente del repositorio estatico.
- Experimentacion con merges de modelos: investigadores interesados en el efecto de los merges (mergekit) pueden comparar el comportamiento de este modelo frente a sus componentes originales usando las distintas cuantizaciones disponibles.
- Despliegue en entornos con restricciones de memoria: las cuantizaciones IQ1/IQ2 (8,6-10,8 GB) permiten ejecutar el modelo en equipos con 8-12 GB de RAM/VRAM, aunque con calidad reducida, utiles para pruebas rapidas o entornos muy limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde ~8,6 GB (i1-IQ1_S) hasta ~23,3 GB (i1-Q6_K); la opcion recomendada i1-Q4_K_M ocupa 17,3 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; GPUs de 16 GB (RTX 4080, A4000) para Q4_K_S o IQ4_XS; GPUs de 12 GB para IQ3_S o IQ3_M; GPUs de 8 GB solo con cuantizaciones IQ1/IQ2 de baja calidad.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12-16 GB con cuantizaciones IQ3 o Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). No se menciona soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, el modelo es un merge de ~26B parametros con cuantizaciones GGUF de 1 a 6 bits, comparable en tamano a otros modelos de ~24-27B cuantizados en GGUF (por ejemplo, familias como Mistral Small o Gemma 2 27B en sus versiones GGUF), pero no hay datos en la informacion proporcionada para comparar parametros activos, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Favorite-Picks-26B-A4B-i1-GGUF | ~26B (activos no disponible) | no disponible | no disponible | Hugging Face (GGUF) |
| Alternativas de ~24-27B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Sorihon/Favorite-Picks-26B-A4B antes de usarlo en produccion.
- Idioma: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no hay datos de evaluacion; al ser un merge de modelos sin documentacion de entrenamiento, el riesgo de alucinacion no esta caracterizado.
- Cuantizaciones de baja precision (IQ1, IQ2): el propio autor las etiqueta como "for the desperate" o "very low quality"; no son adecuadas para produccion.
- Modelo de vision: los ficheros mmproj no estan en este repositorio; para usar la vision hay que descargarlos del repositorio estatico (mradermacher/Favorite-Picks-26B-A4B-GGUF).
- Arquitectura MoE no confirmada: el sufijo A4B sugiere MoE, pero no hay documentacion que confirme el numero de expertos ni los parametros activos; el rendimiento real puede variar respecto a las expectativas.
- Sin benchmarks publicados: no hay datos objetivos de calidad que permitan comparar con alternativas.
- Repositorio de 309 GB: descargar el repositorio completo no es practico; hay que descargar solo la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Favorite-Picks-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Favorite-Picks-26B-A4B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Favorite-Picks-26B-A4B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Favorite-Picks-26B-A4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
