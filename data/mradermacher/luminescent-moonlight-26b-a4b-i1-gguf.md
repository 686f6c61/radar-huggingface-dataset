# mradermacher/Luminescent-Moonlight-26B-A4B-i1-GGUF

## Resumen

Luminescent-Moonlight-26B-A4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Luminescent-Moonlight-26B-A4B, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 25.971.339.550 parametros totales y aproximadamente 4.000 millones de parametros activos por token (segun la nomenclatura A4B del nombre). El modelo base fue creado por Sorihon mediante tecnicas de fusion (mergekit) y esta version ha sido cuantizada por mradermacher usando cuantizacion con matriz de importancia (imatrix).

El modelo esta disenado para inferencia local y despliegue en entornos con recursos limitados, ofreciendo una amplia gama de niveles de cuantizacion que van desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB). Es relevante porque permite ejecutar un modelo de ~26.000 millones de parametros en hardware de consumo, manteniendo un rendimiento razonable gracias a la arquitectura MoE que solo activa una fraccion de los parametros en cada paso de generacion.

La model card indica que se trata de un modelo con capacidades de vision (se mencionan archivos mmproj), aunque no se proporcionan detalles sobre la arquitectura exacta, los datos de entrenamiento ni los idiomas soportados mas alla del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformador (detalles no disponibles) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (segun nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizacion imatrix) |
| Tamano del repositorio | 309,0 GB |

## Arquitectura y entrenamiento

El modelo base Luminescent-Moonlight-26B-A4B fue creado mediante mergekit, una herramienta de fusion de modelos, por el autor Sorihon. La arquitectura es de tipo mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y alrededor de 4.000 millones de parametros activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion ha sido realizada por mradermacher utilizando el metodo i1 (imatrix), que emplea una matriz de importancia para preservar mejor la calidad de los pesos durante la compresion. Se ofrecen tanto cuantizaciones estaticas (en el repositorio Luminescent-Moonlight-26B-A4B-GGUF) como cuantizaciones ponderadas con imatrix (en este repositorio). La model card menciona que el modelo tiene capacidades de vision, con archivos mmproj disponibles en el repositorio estatico.

## Capacidades

- Generacion de texto en ingles.
- Capacidades de vision (se mencionan archivos mmproj, aunque no se detallan las tareas especificas).
- Razonamiento y generacion de codigo (no se proporcionan detalles especificos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: el modelo puede ejecutarse en GPUs como la RTX 4090 (24 GB de VRAM) utilizando cuantizaciones como Q4_K_M (17,3 GB) o Q5_K_M (19,7 GB), lo que permite generar texto y procesar imagenes sin necesidad de infraestructura en la nube.
- Prototipado rapido de aplicaciones de vision por computador: gracias a las capacidades de vision y a la disponibilidad de archivos mmproj, el modelo puede utilizarse para tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos de desarrollo.
- Despliegue en servidores con recursos moderados: la arquitectura MoE con ~4B parametros activos reduce el coste computacional por token, lo que permite servir el modelo en instancias con una sola GPU A100 o H100 para aplicaciones de generacion de texto en ingles.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece 23 niveles de cuantizacion diferentes, lo que permite a investigadores y desarrolladores medir el impacto de la compresion en la calidad de las respuestas para un modelo MoE de ~26B.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG): el modelo puede utilizarse como generador en sistemas RAG para responder preguntas basadas en documentos en ingles, aprovechando su capacidad de procesamiento de contexto (longitud no especificada).
- Experimentacion con modelos fusionados: al estar basado en un merge de modelos, puede servir como punto de partida para estudiar el comportamiento de modelos fusionados y su robustez tras la cuantizacion.
- Uso educativo y de investigacion: el modelo permite a estudiantes e investigadores experimentar con arquitecturas MoE de gran tamano en hardware asequible, sin necesidad de acceso a clusters de computacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. Desde 8,6 GB (i1-IQ1_S) hasta 23,3 GB (i1-Q6_K). La cuantizacion recomendada i1-Q4_K_M ocupa 17,3 GB.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar cuantizaciones hasta Q5_K_M o Q6_K; A100 (40/80 GB) y H100 (80 GB) permiten ejecutar cualquier cuantizacion con margen para contexto adicional.
- Compatibilidad con GPU de consumo: si, en GPUs con al menos 12 GB de VRAM para cuantizaciones bajas (IQ3_S, Q3_K_M) y 24 GB para cuantizaciones de mayor calidad (Q5_K_M, Q6_K).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. No se menciona soporte para vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Luminescent-Moonlight-26B-A4B-i1-GGUF | ~26B (MoE, ~4B activos) | No disponible | No disponible | GGUF | Hugging Face |
| Alternativas de ~26B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos en la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como modelo de lenguaje, existe riesgo de generar informacion incorrecta.
- Limitaciones de contexto o idioma: el modelo esta entrenado principalmente en ingles; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: la licencia no esta disponible, lo que impide determinar si se permite el uso comercial. Se recomienda consultar con el autor del modelo base antes de utilizarlo en produccion.
- Caveats para produccion: las cuantizaciones de baja calidad (IQ1, IQ2, Q2_K) pueden degradar significativamente el rendimiento; se recomienda usar cuantizaciones Q4_K_M o superiores para aplicaciones en produccion. La ausencia de datos de benchmarks y de informacion sobre tool calling o agentes limita la evaluacion de su idoneidad para tareas complejas.
- El modelo es una fusion (merge) de otros modelos, lo que puede introducir comportamientos impredecibles o inconsistencias no documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Luminescent-Moonlight-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Luminescent-Moonlight-26B-A4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Luminescent-Moonlight-26B-A4B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Luminescent-Moonlight-26B-A4B-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
