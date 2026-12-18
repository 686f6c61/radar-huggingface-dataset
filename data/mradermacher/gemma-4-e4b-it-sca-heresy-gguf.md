# mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF

## Resumen

`mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF` es una coleccion de cuantizaciones en formato GGUF de un modelo derivado de la familia Gemma 4, concretamente la variante "E4B-it" que ha sido modificada mediante tecnicas de "abliteration" o "decensoring" (etiquetada como heretic, uncensored, decensored y abliterated) por el usuario MuXodious. El repositorio lo publica mradermacher, conocido por generar cuantizaciones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo base cuenta con aproximadamente 7.463 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de ~7B con capacidad conversacional (etiqueta `it` de instruction-tuned) y soporte multimodal, a juzgar por la presencia de ficheros `mmproj` en el repositorio. La relevancia de esta publicacion radica en que ofrece variantes cuantizadas (desde Q2_K hasta f16, pasando por Q4_K_M, Q5_K_M, Q6_K y Q8_0) que permiten ejecutar el modelo en hardware de consumo, ademas de eliminar las restricciones de rechazo tipicas del modelo original.

Es importante senalar que se trata de un derivado no oficial: no es un lanzamiento de Google, sino una modificacion de la comunidad con fines de investigacion y uso sin filtros de contenido. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia oficial de Gemma 4, lo que introduce una ambiguedad que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Gemma 4, transformer) |
| Parametros totales | 7.463.013.674 (~7,46B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a licencia Gemma 4) |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Por la nomenclatura ("gemma-4-E4B-it") y el tamano de ~7,46B parametros, se trata de un transformer decoder-only de la familia Gemma 4 en su variante instruction-tuned. La presencia de ficheros `mmproj` (multi-modal projection) indica que el modelo soporta entrada multimodal, presumiblemente vision, aunque no se detalla el tipo de modalidad ni el codificador visual asociado.

El proceso de entrenamiento original del modelo Gemma 4 no se describe en la model card. Lo que si se documenta es que el modelo ha pasado por un proceso de "abliteration" o "decensoring" (etiquetas `heretic`, `uncensored`, `decensored`, `abliterated`) realizado por MuXodious, que consiste en modificar los pesos para reducir los comportamientos de rechazo del modelo original. No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base. Tampoco se documenta ninguna innovacion tecnica especifica como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con comportamiento instruction-tuned (etiqueta `it`).
- Capacidad multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica soporte de proyeccion multimodal, presumiblemente vision.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir rechazos, lo que permite generar contenido que el modelo original filtraria.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: limitado a ingles segun la etiqueta `language: en`.
- No se documenta modo de razonamiento (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion sobre el comportamiento de rechazo en modelos de ~7B, comparando respuestas con el Gemma 4 original en conjuntos de prompts sensibles.
- Generacion de texto creativo sin filtros: para escritura de ficcion, guiones o contenido narrativo donde el modelo original aplicaria rechazos, el modelo puede generar texto sin las restricciones habituales.
- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M (5,4 GB) y Q5_K_M (5,8 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM mediante llama.cpp u Ollama, ideal para prototipado rapido en portatiles con GPU.
- Analisis de imagenes en local: el fichero `mmproj` habilita el uso multimodal en entornos locales con llama.cpp, permitiendo describir o analizar imagenes sin depender de APIs externas.
- Evaluacion de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (desde Q2_K de 4,5 GB hasta f16 de 15 GB) que permite a investigadores medir el impacto de la cuantizacion en la calidad de un modelo de ~7B.
- Chat conversacional en ingles para entornos de desarrollo: el modelo puede integrarse en pipelines de generacion de texto en ingles mediante la libreria transformers o llama.cpp, con la ventaja de no requerir conexion a servicios en la nube.
- Base para fine-tuning posterior: al estar en formato GGUF y safetensors (el base), puede servir como punto de partida para ajustes especificos en ingles, aunque la licencia y el origen modificado deben revisarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (4,5 GB): ~5 GB de VRAM.
  - Q3_K_M (4,9 GB): ~5,5 GB de VRAM.
  - Q4_K_M (5,4 GB): ~6 GB de VRAM.
  - Q5_K_M (5,8 GB): ~6,5 GB de VRAM.
  - Q6_K (6,3 GB): ~7 GB de VRAM.
  - Q8_0 (8,1 GB): ~9 GB de VRAM.
  - f16 (15,0 GB): ~16 GB de VRAM.
  - Anadir ~0,7-1,1 GB adicionales si se usa el fichero `mmproj` para multimodalidad.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y superiores; en 6 GB solo con cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF | ~7,46B | no disponible | apache-2.0 | GGUF | Derivado uncensored de Gemma 4, multimodal (mmproj) |
| MuXodious/gemma-4-E4B-it-SCA-heresy | ~7,46B | no disponible | apache-2.0 | safetensors | Modelo base del que deriva esta cuantizacion |
| Gemma 4 E4B-it (original) | ~7,46B (presumible) | no disponible | Gemma 4 License | safetensors | Modelo oficial de Google, con filtros de seguridad |
| mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF | ~7,46B | no disponible | apache-2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix |

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo derivado de Gemma 4 con abliteracion, puede presentar sesgos del modelo original ademas de los introducidos por el proceso de decensoring, no documentados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; el proceso de abliteracion puede degradar la coherencia y aumentar la generacion de contenido factualmente incorrecto.
- Limitaciones de contexto o idioma: solo ingles segun la etiqueta del Hub; la longitud de contexto no esta documentada.
- Restricciones de licencia: la model card declara Apache 2.0 pero enlaza a la licencia oficial de Gemma 4, lo que crea ambiguedad legal para uso comercial. Conviene verificar la licencia aplicable antes de desplegar en produccion.
- El modelo ha sido modificado para eliminar filtros de seguridad ("uncensored", "abliterated"), lo que implica que puede generar contenido danino, ofensivo o ilegal; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Es un derivado no oficial de la comunidad, sin garantias de soporte, mantenimiento ni calidad por parte de Google.
- La cuantizacion Q3_K_M se marca explicitamente como "lower quality" en la model card; las cuantizaciones Q2 y Q3 pueden degradar notablemente el rendimiento.
- No se documenta el proceso de abliteracion ni sus efectos medidos, por lo que no hay garantia de que el modelo mantenga las capacidades del original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/gemma-4-E4B-it-SCA-heresy
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#gemma-4-E4B-it-SCA-heresy-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
