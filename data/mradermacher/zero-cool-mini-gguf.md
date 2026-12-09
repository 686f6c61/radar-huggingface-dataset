# mradermacher/Zero-Cool-Mini-GGUF

## Resumen

Zero-Cool-Mini es un modelo de lenguaje conversacional de aproximadamente 26.070 millones de parametros (26,07 B), desarrollado originalmente por kshitijthakkar y distribuido en formato GGUF por mradermacher. Se presenta como un modelo orientado a tareas de seguridad, red-team, programacion, MLOps y uso de herramientas, con etiquetas que apuntan a una arquitectura de tipo loop-transformer y tecnicas de decodificacion especulativa (speculative decoding) y multi-token prediction (MTP). El modelo base es kshitijthakkar/Zero-Cool-Mini y esta disponible unicamente en ingles.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta Q8_0, ademas de IQ4_XS y un complemento multimodal mmproj), lo que facilita el despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El tamano del repositorio (190,5 GB) refleja la suma de todas las variantes publicadas, no el peso de una sola.

No se dispone de informacion publica sobre la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada, por lo que estos datos se indican como no disponibles a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | loop-transformer (segun etiquetas del autor); detalles no disponibles |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | other (no se especifican terminos concretos) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en transformers |
| Tamano del repositorio | 190,5 GB (suma de todas las variantes) |
| Descargas | 2.406 |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se basa en una arquitectura de tipo loop-transformer, un diseno en el que el bloque transformer se aplica de forma iterativa sobre el estado latente para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Las etiquetas del autor mencionan tambien decodificacion especulativa (speculative-decoding) y prediccion multi-token (MTP), tecnicas que suelen emplearse para acelerar la generacion y mejorar el throughput en inferencia. No se detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el mecanismo exacto de bucle.

No se ha publicado en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones adicionales mas alla de las etiquetas citadas. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de lo indicado seria especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Razonamiento y asistencia en tareas de programacion (etiqueta "coding").
- Uso de herramientas y function calling (etiqueta "tool-use").
- Capacidades orientadas a seguridad y red-team (etiquetas "security", "red-team").
- Tareas de MLOps (etiqueta "mlops").
- Soporte multimodal a traves de los ficheros mmproj incluidos (Q8_0 y f16), lo que sugiere entrada de imagenes en el modelo base; no se detalla el alcance.
- Modo de razonamiento o "thinking": no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque la etiqueta "tool-use" sugiere cierta orientacion a flujos con herramientas.

## Casos de uso

- Analisis de seguridad y red-team: el modelo puede emplearse para generar y evaluar escenarios de prueba de penetracion, redaccion de informes de vulnerabilidades y simulacion de ataques controlados, dado su enfoque declarado en seguridad.
- Asistencia en programacion: generacion y revision de codigo en ingles, integrable en editores o pipelines de CI/CD mediante llamadas a una API local servida con llama.cpp.
- Automatizacion de tareas MLOps: redaccion de scripts de despliegue, configuraciones de contenedores y documentacion tecnica, aprovechando la etiqueta "mlops".
- Agentes con uso de herramientas: conexion a funciones externas (APIs, bases de datos) mediante function calling para automatizar flujos de trabajo multi-paso.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S y Q4_K_M (16,2 y 17,6 GB) permiten ejecutar el modelo en GPUs de gama alta para consumo, facilitando prototipado local sin infraestructura en la nube.
- Procesamiento de documentos con imagenes: el complemento mmproj habilita entrada multimodal en tareas de extraccion de informacion de capturas o diagramas, aunque el alcance no esta documentado.
- Educacion y prototipado conversacional: creacion de asistentes en ingles para entornos de desarrollo, con contexto limitado por la ventana no especificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~11 GB, Q3_K_S ~12,7 GB, Q4_K_S ~16,2 GB, Q4_K_M ~17,6 GB, Q5_K_M ~20 GB, Q6_K ~23,6 GB, Q8_0 ~27,9 GB. Estas cifras corresponden al tamano de los ficheros y no incluyen el overhead de contexto KV cache.
- GPU recomendadas: para Q4_K_M se recomienda una GPU con al menos 24 GB de VRAM (RTX 3090, RTX 4090, A10G, L4); para Q8_0 se requiere una A100 40 GB, H100 o similar.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas para cuantizaciones Q4 y Q5; las variantes Q2 y Q3 podrian caber en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. El modelo base en transformers puede servirse con vLLM o TGI, aunque no se documenta soporte especifico.
- Latencia y throughput: no disponibles. La presencia de decodificacion especulativa y MTP sugiere mejoras de velocidad, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, licencia concreta) que permitan una comparacion rigurosa con alternativas de la misma categoria. Se indica como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La licencia es "other" y no se detallan los terminos, por lo que el uso comercial requiere verificacion directa con el autor del modelo base.
- No se ha publicado informacion sobre sesgos, alineacion ni evaluaciones de seguridad, a pesar de las etiquetas orientadas a red-team.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de mitigacion.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con ventanas largas.
- El modelo esta marcado como "in-testing" en las etiquetas, lo que sugiere que puede no ser estable para produccion.
- El tamano del repositorio (190,5 GB) implica que la descarga completa es costosa; conviene seleccionar una unica cuantizacion.
- No se documenta el proceso de entrenamiento ni la composicion del dataset, lo que dificulta evaluar sesgos y calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zero-Cool-Mini-GGUF
- Modelo base: https://huggingface.co/kshitijthakkar/Zero-Cool-Mini
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Zero-Cool-Mini-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Zero-Cool-Mini-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
