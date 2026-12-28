# mradermacher/Wicked-Irrlicht-Untied-26B-A4B-GGUF

## Resumen

Wicked-Irrlicht-Untied-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Wicked-Irrlicht-Untied-26B-A4B, un merge de modelos de la familia Gemma 4 realizado con mergekit y publicado por el usuario armstrong64. Las cuantizaciones han sido generadas por mradermacher, conocido por distribuir versiones GGUF de modelos abiertos para su uso en herramientas de inferencia local como llama.cpp u Ollama. El modelo esta etiquetado para escritura creativa (creative-writing) y conversacion, y emplea una cabeza de salida no atada (untied-head), una tecnica que separa los pesos de embedding de entrada y de salida para mejorar la expresividad del modelo.

El modelo cuenta con aproximadamente 25.971 millones de parametros totales segun los metadatos del Hub, si bien la nomenclatura "26B-A4B" sugiere una arquitectura de mezcla de expertos (MoE) con alrededor de 4B de parametros activos por token, algo coherente con el espacio de nombres "gemma4" presente en las etiquetas. El repositorio ocupa 187,7 GB e incluye 11 variantes de cuantizacion que van desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB), lo que permite desplegar el modelo en un rango amplio de hardware.

La relevancia de esta ficha radica en que se trata de un modelo reciente (creado el 25 de diciembre de 2026) orientado a generacion creativa en ingles, con mas de 1.600 descargas acumuladas. Sin embargo, la informacion disponible es limitada: no se publican detalles sobre la longitud de contexto, la licencia, los idiomas soportados ni resultados de benchmarks, por lo que la evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (inferido por la nomenclatura "A4B" y la etiqueta "gemma4"); detalles no disponibles |
| Parametros totales | 25.971.339.550 (aprox. 26B) |
| Parametros activos | Aprox. 4B (inferido de la nomenclatura "A4B"); no confirmado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien existen variantes ponderadas/imatrix en el repo i1-GGUF) |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit a partir de modelos de la familia Gemma 4, segun las etiquetas de la model card. La nomenclatura "Untied-26B-A4B" indica dos caracteristicas tecnicas: por un lado, el uso de una cabeza de salida no atada (untied head), es decir, los pesos de la capa de embedding de entrada y de la proyeccion de salida no se comparten, lo que suele mejorar la calidad en tareas generativas; por otro, la estructura "26B-A4B" sugiere una arquitectura de mezcla de expertos con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, aunque esto no se confirma explicitamente en la documentacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla del proceso de merge. La model card tan solo indica que se trata de cuantizaciones estaticas del modelo base armstrong64/Wicked-Irrlicht-Untied-26B-A4B, y que existen variantes ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa y conversacion, segun las etiquetas de la model card.
- Razonamiento y generacion de codigo: no se documentan de forma explicita, por lo que no se puede confirmar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se indica ingles.
- Capacidades especiales: la model card menciona "untied-head" y "creative-writing", pero no detalla modos de pensamiento, vision ni audio.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Escritura creativa asistida: el modelo esta etiquetado explicitamente para creative-writing, por lo que es adecuado para generar relatos, dialogos y borradores narrativos en ingles con un estilo mas expresivo gracias a la cabeza de salida no atada.
- Chat conversacional en local: al disponer de cuantizaciones GGUF desde 10,9 GB, puede desplegarse en equipos de escritorio para mantener conversaciones multi-turno en ingles sin depender de la nube.
- Prototipado rapido de aplicaciones de texto: las variantes Q4_K_S y Q4_K_M (16,0 y 17,3 GB) estan marcadas como "fast, recommended", lo que las hace adecuadas para pruebas de integracion en pipelines de generacion de texto.
- Generacion de contenido editorial en ingles: para equipos que necesitan producir textos de ficcion o marketing con un modelo de ~26B ejecutado en servidores propios.
- Fine-tuning o evaluacion comparativa: el repositorio i1-GGUF con cuantizaciones ponderadas permite analizar el impacto de la cuantizacion en la calidad, util para investigacion sobre tecnicas de compresion.
- Despliegue en entornos con VRAM limitada: las variantes Q2_K y Q3_K permiten ejecutar el modelo en GPU de consumo con 12-16 GB de VRAM, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11 y 14 GB para Q2_K/Q3_K, 16-20 GB para Q4_K/Q5_K, y 23-28 GB para Q6_K/Q8_0.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4_K_M o Q5_K_M; A100 40 GB o H100 para Q6_K/Q8_0 con contexto largo; GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) para Q2_K/Q3_K.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas para cuantizaciones medias, y en 12 GB para las mas agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con transformers/vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wicked-Irrlicht-Untied-26B-A4B-GGUF | ~26B totales (aprox. 4B activos, inferido) | No disponible | No disponible | Hugging Face (mradermacher) |
| Modelo base Wicked-Irrlicht-Untied-26B-A4B | ~26B totales | No disponible | No disponible | Hugging Face (armstrong64) |
| Variantes i1-GGUF (imatrix) | ~26B totales | No disponible | No disponible | Hugging Face (mradermacher) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (por ejemplo, otros merges de Gemma 4 o modelos MoE de tamano similar) con cifras verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un merge y estar orientado a escritura creativa, puede heredar sesgos de los modelos base de Gemma 4.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; en tareas de generacion creativa el riesgo de contenido inventado es alto.
- Limitaciones de contexto o idioma: la model card solo indica ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar si permite uso comercial; se recomienda verificar antes de desplegar en produccion.
- Caveats para produccion: el modelo es un merge experimental sin benchmarks publicados; el repositorio ocupa 187,7 GB y contiene muchas cuantizaciones, lo que puede complicar la gestion de versiones. Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad de forma notable.
- La etiqueta "endpoints_compatible" sugiere compatibilidad con infraestructura de endpoints, pero no se detalla el procedimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Wicked-Irrlicht-Untied-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Wicked-Irrlicht-Untied-26B-A4B
- Variantes imatrix: https://huggingface.co/mradermacher/Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Wicked-Irrlicht-Untied-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH (agradecimientos): https://www.nethype.de/
