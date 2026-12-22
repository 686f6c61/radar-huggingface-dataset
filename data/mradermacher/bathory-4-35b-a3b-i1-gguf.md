# mradermacher/Bathory-4-35B-A3B-i1-GGUF

## Resumen

Bathory-4-35B-A3B-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix generada por mradermacher a partir del modelo base Nabbers1999/Bathory-4-35B-A3B, un modelo de lenguaje de tipo MoE (mixture of experts) con capacidad vision-language y etiquetas de "uncensored" y "abliterated". El modelo base deriva de la familia Qwen4-35B-A3B, segun la licencia referenciada en la model card, y esta orientado a conversacion en ingles.

El repositorio empaqueta 26 variantes GGUF en un rango de 20,1 GB (i1-IQ1_S) a 51,8 GB (i1-Q6_K), lo que permite desplegar un modelo de aproximadamente 56.400 millones de parametros totales en hardware de consumo mediante cuantizacion agresiva. La arquitectura MoE con ~3.000 millones de parametros activos (indicado por el sufijo A3B) reduce el coste computacional por token, y los ficheros imatrix mejoran la calidad de las cuantizaciones de baja precision.

Es relevante para desarrolladores que necesitan ejecutar un modelo grande con capacidades multimodales y sin filtros de seguridad en entornos locales, usando llama.cpp u Ollama, aunque con las advertencias propias de un modelo abliterated y de cuantizaciones por debajo de Q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, vision-language (segundo los tags del repositorio) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | ~3.000 millones (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas con prefijo i1, calibradas con imatrix) |
| Idiomas soportados | ingles (segun campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 56.400 millones de parametros totales y unos 3.000 millones activos por token, lo que explica el sufijo "35B-A3B" del nombre. Los tags del repositorio indican que es un modelo vision-language, es decir, acepta entradas de imagen ademas de texto; los ficheros mmproj necesarios para la parte visual se distribuyen en el repositorio estatico de cuantizaciones (mradermacher/Bathory-4-35B-A3B-GGUF), no en este repositorio i1.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineamiento en el modelo base. Los tags "uncensored" y "abliterated" sugieren que se aplico una tecnica de abliteration (eliminacion de direcciones de rechazo en los pesos) sobre un modelo Qwen4-35B-A3B, pero la model card no detalla el procedimiento. Las cuantizaciones i1 de mradermacher usan un fichero imatrix generado con datos de calibracion para reducir la perdida de calidad en precisiones bajas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales de vision-language (requiere fichero mmproj del repositorio estatico).
- Razonamiento y generacion de codigo: no confirmado explicitamente, pero esperable en la familia Qwen4.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Comportamiento sin filtros de rechazo ("uncensored" / "abliterated"): el modelo no aplica las negativas tipicas de modelos alineados, lo que puede ser util en investigacion y problematico en produccion.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar dialogos multi-turno en ingles con una arquitectura MoE que reduce el coste por token, adecuado para entornos donde se requiere control total del modelo y no se desea moderacion por defecto.
- Investigacion sobre abliteration y seguridad: util para estudiar el efecto de eliminar direcciones de rechazo en modelos MoE, comparando comportamiento con el modelo base Qwen4-35B-A3B.
- Analisis de imagenes en local: gracias a la capacidad vision-language y a las cuantizaciones Q4_K_M (36,7 GB) o inferiores, se puede desplegar en una estacion con una o dos GPUs consumer para tareas de descripcion de imagenes o extraccion de informacion visual.
- Prototipado rapido con llama.cpp: las variantes IQ2/IQ3 (22-31 GB) permiten probar el modelo en una RTX 4090 (24 GB) o en un Mac con memoria unificada, aunque con perdida de calidad notable.
- Generacion de texto creativo sin censura: para escritura de ficcion o contenido que otros modelos alineados rechazan, en aplicaciones donde el operador asume la responsabilidad del contenido.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 26 variantes con distintos tamanos, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de forma empirica.
- Despliegue en servidores con endpoints compatibles: el tag endpoints_compatible indica que puede servirse a traves de APIs compatibles con OpenAI mediante llama.cpp server u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20 GB (i1-IQ1_S) y 52 GB (i1-Q6_K) solo para los pesos; hay que anadir overhead de contexto KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: A100 80 GB o H100 para las variantes Q5/Q6; A100 40 GB o dos RTX 4090 para Q4_K_M; RTX 4090 24 GB solo para IQ2/IQ3 con contexto corto.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con cuantizaciones IQ2/IQ3 (22-31 GB, algunas ligeramente por encima de 24 GB y requeririan offload parcial). En GPUs de 16 GB no cabe ninguna variante completa.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj para vision estan en el repositorio estatico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bathory-4-35B-A3B-i1-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (i1) | Abliterated, vision-language, solo ingles |
| Nabbers1999/Bathory-4-35B-A3B | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base del que derivan estas cuantizaciones |
| mradermacher/Bathory-4-35B-A3B-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (estaticas) | Cuantizaciones estaticas y ficheros mmproj |
| Qwen/Qwen4-35B-A3B | ~35B (referencia de licencia) | no disponible | Apache 2.0 | safetensors | Modelo de referencia citado en la licencia |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica rechazos de seguridad, lo que puede generar contenido inapropiado o danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones; los modelos abliterated suelen degradar ligeramente su calidad general respecto al modelo original.
- Idiomas: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Cuantizaciones de baja precision (IQ1, IQ2, Q2_K): la propia model card advierte de calidad baja o "for the desperate"; no recomendadas para produccion.
- Vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; hay que descargarlos por separado.
- Licencia: Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad del contenido generado por un modelo sin filtros.
- Repositorio de 687,6 GB: descargar el conjunto completo es inviable en la mayoria de entornos; conviene seleccionar una sola variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Bathory-4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B
- Cuantizaciones estaticas y mmproj: https://huggingface.co/mradermacher/Bathory-4-35B-A3B-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Bathory-4-35B-A3B-i1-GGUF
- Licencia de referencia (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
