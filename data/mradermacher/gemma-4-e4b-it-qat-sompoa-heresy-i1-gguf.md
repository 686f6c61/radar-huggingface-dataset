# mradermacher/gemma-4-E4B-it-QAT-SOMPOA-heresy-i1-GGUF

## Resumen

`mradermacher/gemma-4-E4B-it-QAT-SOMPOA-heresy-i1-GGUF` es una coleccion de cuantizaciones GGUF con calibracion imatrix (esquema i1) del modelo `MuXodious/gemma-4-E4B-it-QAT-SOMPOA-heresy`, una variante derivada de la familia Gemma 4 en tamano E4B (4B efectivos) con ajuste por cuantizacion (QAT) y modificada para eliminar los mecanismos de rechazo del modelo original (etiquetada como *heretic*, *uncensored*, *decensored* y *abliterated*). El trabajo de cuantizacion lo publica mradermacher, un autor habitual en el ecosistema GGUF, y el repositorio acumula 8.827 descargas.

El interes practico es doble: por un lado ofrece un modelo de ~7,46 mil millones de parametros en pesos completos comprimido hasta rangos de 3,4 GB (IQ1_S) y 5,4 GB (Q4_K_M), lo que permite ejecutarlo en GPU de consumo; por otro, la variante *abliterated* elimina filtros de seguridad, algo relevante para investigacion sobre alineacion y para casos de uso donde los rechazos del modelo base resultan un obstaculo. La model card indica que el modelo es multimodal (vision), con los ficheros `mmproj` alojados en el repositorio estatico hermano.

Se trata de un modelo derivado no oficial: no lo publica Google, sino un tercero que parte de una base Gemma 4 modificada. La licencia declarada en el Hub es Apache 2.0, aunque el enlace de licencia apunta a los terminos de Gemma 4 de Google, lo que introduce una ambiguedad que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de la familia Gemma 4, tamano E4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M y superiores; ademas fichero imatrix para generar cuantizaciones propias |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con `license_link` a los terminos de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Los metadatos indican que deriva de `MuXodious/gemma-4-E4B-it-QAT-SOMPOA-heresy`, que a su vez procede de la familia Gemma 4 en variante E4B con QAT (quantization-aware training), es decir, entrenamiento consciente de la cuantizacion para reducir la perdida de calidad al comprimir. El sufijo *SOMPOA* y el prefijo *heresy* no se explican en la model card.

El proceso de publicacion de este repositorio consiste en cuantizacion GGUF con calibracion imatrix (esquema i1) sobre los pesos del modelo base, generando 24 variantes de cuantizacion mas el fichero imatrix. La model card no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de ajuste (RLHF, DPO) ni innovaciones como decodificacion especulativa o atencion lineal. Tampoco se detalla el metodo concreto de *abliteration* empleado para eliminar los rechazos.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (`it` en el nombre indica instruction-tuned).
- Capacidad multimodal (vision): la model card indica explicitamente que es un modelo de vision, con ficheros `mmproj` en el repositorio estatico hermano.
- Comportamiento sin filtros de rechazo (*uncensored*, *decensored*, *abliterated*), orientado a investigacion sobre alineacion y a tareas donde el modelo original rechaza peticiones.
- Cuantizaciones con calibracion imatrix que preservan mejor la perplejidad en rangos bajos (IQ2, IQ3, IQ4).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta una variante sin filtros frente a la version original, midiendo tasas de rechazo, toxicidad y utilidad en tareas sensibles.
- Evaluacion de cuantizacion extrema: las variantes IQ1_S (3,4 GB) e IQ2_XXS (3,6 GB) permiten medir la degradacion de calidad en rangos muy bajos, util para decidir el compromiso tamano/calidad en despliegues con memoria limitada.
- Despliegue local en GPU de consumo: la variante Q4_K_M (5,4 GB) cabe en tarjetas de 8 GB de VRAM y ofrece un equilibrio razonable entre velocidad y calidad para chat en ingles.
- Procesamiento de imagenes en local: al ser un modelo de vision con `mmproj`, puede usarse para descripcion de imagenes, extraccion de texto en capturas o clasificacion visual en entornos sin conexion.
- Generacion de texto en pipelines de investigacion: integrable via llama.cpp o servidores compatibles con la API de OpenAI para experimentos reproducibles con pesos fijos.
- Prototipado de asistentes conversacionales en ingles: el formato instruction-tuned y la ventana de contexto (no disponible) permiten conversaciones multi-turno, aunque la falta de documentacion sobre contexto limita su uso en tareas de contexto largo.
- Analisis de sesgos: al estar *abliterated*, sirve como caso de estudio de como la eliminacion de filtros afecta a la generacion de contenido sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): 3,4 GB (IQ1_S), 3,6 GB (IQ2_XXS), 4,8 GB (IQ3_M), 5,4 GB (Q4_K_M), 5,7 GB (Q5_K_S); las variantes Q6_K y superiores no aparecen en el listado proporcionado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB para las cuantizaciones Q4/Q5 con contexto amplio; A100/H100 solo si se necesita alto throughput por lotes.
- Cabe en GPU de consumo: si, desde 6-8 GB de VRAM con cuantizaciones IQ3/IQ4; las variantes IQ1/IQ2 caben en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repositorio incluye fichero imatrix para generar cuantizaciones propias. No se menciona soporte de vLLM ni TGI para GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-E4B-it-QAT-SOMPOA-heresy-i1-GGUF | 7,46B (pesos completos) | no disponible | apache-2.0 (enlace a Gemma 4) | GGUF i1 | Variante abliterated, vision, solo ingles |
| mradermacher/gemma-4-E4B-it-QAT-SOMPOA-heresy-GGUF | 7,46B | no disponible | apache-2.0 | GGUF estatico | Mismo modelo base, cuantizaciones estaticas sin imatrix |
| MuXodious/gemma-4-E4B-it-QAT-SOMPOA-heresy | 7,46B | no disponible | apache-2.0 | transformers | Modelo base del que derivan las cuantizaciones |
| Gemma 4 E4B original (Google) | no disponible | no disponible | terminos Gemma | safetensors/GGUF | Version oficial con filtros de seguridad; no se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo *abliterated*: los filtros de seguridad han sido eliminados deliberadamente, por lo que puede generar contenido danino, ilegal o sensible sin rechazo. No es apto para despliegues de cara al publico sin moderacion adicional.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Ambiguedad de licencia: el Hub declara Apache 2.0 pero el enlace apunta a los terminos de Gemma 4 de Google, que imponen restricciones adicionales; conviene verificar antes de uso comercial.
- Modelo derivado no oficial: no hay garantia de que el proceso de *abliteration* o la cuantizacion QAT preserven las capacidades del modelo original.
- Longitud de contexto no documentada: limita el diseno de aplicaciones que dependan de ventanas largas.
- El repositorio ocupa 111 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.
- Los ficheros `mmproj` para vision estan en el repositorio estatico hermano, no en este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E4B-it-QAT-SOMPOA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/gemma-4-E4B-it-QAT-SOMPOA-heresy
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/gemma-4-E4B-it-QAT-SOMPOA-heresy-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#gemma-4-E4B-it-QAT-SOMPOA-heresy-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
