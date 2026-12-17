# mradermacher/QVan-30B-i1-GGUF

## Resumen

QVan-30B-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo QVan-30B, publicada por mradermacher a partir de los pesos originales de vantbhp/QVan-30B. El modelo base es un transformer multimodal de aproximadamente 27.000 millones de parametros orientado a la preservacion y el procesamiento de patrimonio cultural vietnamita, con capacidades declaradas de vision-lenguaje, reconocimiento de voz y sintesis de voz, y con soporte especifico para chu-nom y han-nom (escrituras historicas de Vietnam basadas en caracteres chinos).

La relevancia de esta publicacion es doble: por un lado, ofrece versiones cuantizadas de 7,9 GB a 22,3 GB que permiten ejecutar un modelo de ~27B en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF; por otro lado, el modelo base aborda un nicho poco cubierto por los LLM generalistas, como es el procesamiento de texto chu-nom/han-nom y de material audiovisual de patrimonio cultural. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje y voz), base Qwen3, con componentes TurboQuant y Triton segun las etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 27.016.584.704 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con calibracion imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repositorio separado |
| Idiomas soportados | vietnamita (vi) y chino (zh), segun la model card; no disponibles en los metadatos del Hub |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | GGUF (el modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo base QVan-30B esta construido sobre Qwen3 (segun las etiquetas de la model card) y se presenta como multimodal, con soporte de vision-lenguaje, speech-to-text y text-to-speech. Las etiquetas del repositorio mencionan TurboQuant y Triton, y la model card referencia el paper arXiv:2612.20962, lo que sugiere innovaciones en cuantizacion o kernels de atencion, aunque no se detallan en la informacion disponible. No se han publicado en esta ficha datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version cuantizada por mradermacher utiliza cuantizacion con importancia (imatrix), un metodo que calibra los factores de cuantizacion segun la importancia de cada capa/tenedor, mejorando la calidad respecto a cuantizaciones estaticas del mismo tamano. Se proporciona el archivo imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en vietnamita y chino, con enfasis en patrimonio cultural.
- Procesamiento de escrituras historicas chu-nom y han-nom.
- Capacidades de vision-lenguaje (el repositorio indica que es un modelo de vision; los archivos mmproj estan en el repositorio estatico).
- Reconocimiento de voz (speech-to-text) y sintesis de voz (text-to-speech), segun las etiquetas y el pipeline declarado.
- Compatibilidad con endpoints y flujo conversacional.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion y transcripcion de documentos historicos en chu-nom y han-nom: el modelo puede procesar imagenes de manuscritos (con el mmproj correspondiente) y transcribir o traducir texto, aprovechando su especializacion en estas escrituras.
- Asistencia a investigadores de patrimonio cultural: analisis de corpus historicos vietnamitas, generacion de resumenes y respuestas contextuales en vietnamita sobre textos antiguos.
- Aplicaciones de acceso a archivos culturales: consulta conversacional sobre catalogos y documentos, con respuestas en vietnamita o chino.
- Procesamiento de audio de archivos orales: transcripcion de grabaciones (speech-to-text) y generacion de locuciones (text-to-speech) para museos o exposiciones.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_XS (15,5 GB) o Q4_K_M (17,0 GB) permiten ejecutar el modelo en una GPU de 24 GB o en configuraciones CPU+GPU con llama.cpp.
- Prototipado de asistentes multilingues vietnamita-chino: la ventana conversacional y el soporte de dos idiomas lo hacen util para chatbots de atencion en comunidades vietnamitas.
- Investigacion academica en cuantizacion: el archivo imatrix y el rango completo de cuantizaciones permiten estudiar el impacto de diferentes niveles de compresion en tareas de vision y voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~8 GB (IQ1/IQ2, calidad muy baja) y ~22-24 GB (Q6_K). Las cuantizaciones recomendadas Q4_K_M (17,0 GB) e IQ4_XS (15,5 GB) requieren aproximadamente 17-19 GB de VRAM incluyendo overhead de contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente. Para cuantizaciones IQ3 o inferiores cabe en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 12 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (por ejemplo, llama-cpp-python); el modelo base usa transformers. No se confirma soporte de vLLM o TGI para esta version GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables directos en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos Qwen3 de ~30B cuantizados en GGUF, pero no hay datos objetivos para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| QVan-30B-i1-GGUF | ~27B | no disponible | CC-BY-NC-SA-4.0 | GGUF (este repo) |
| QVan-30B (base) | ~27B | no disponible | CC-BY-NC-SA-4.0 | transformers |
| Alternativas Qwen3 ~30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinacion en la transcripcion de escrituras historicas poco representadas en el entrenamiento.
- Idiomas limitados a vietnamita y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Las cuantizaciones IQ1/IQ2 y Q2_K presentan degradacion de calidad significativa (la propia model card las etiqueta como "for the desperate" o "very low quality").
- El pipeline declarado es text-to-speech, pero las capacidades reales del modelo abarcan texto, vision y voz; conviene verificar el uso previsto en cada caso.
- Los archivos mmproj para vision no estan en este repositorio, sino en el repositorio estatico; sin ellos no funciona la parte multimodal.
- No hay datos publicados de contexto maximo, por lo que no se puede garantizar el manejo de entradas largas.
- El modelo base esta orientado a un nicho (patrimonio cultural vietnamita); su rendimiento en tareas generales de codigo o matematicas no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QVan-30B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/QVan-30B-GGUF
- Modelo base: https://huggingface.co/vantbhp/QVan-30B
- Pagina de resumen del modelo: https://hf.tst.eu/model#QVan-30B-i1-GGUF
- Paper referenciado: https://arxiv.org/abs/2612.20962
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
