# mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF

## Resumen

Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF es la conversion a formato GGUF realizada por mradermacher del modelo SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16, un modelo de tipo Mixture of Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros en la nomenclatura del nombre ("35B-A3B", es decir, aproximadamente 35B totales y 3B activos por token) y 56.376.690.560 parametros totales segun los metadatos del Hub. El modelo base incorpora las etiquetas "mako-pro", "swift", "merge" y "delta-transplant", lo que sugiere que se trata de un modelo fusionado mediante transplante de deltas sobre una base Qwen4 MoE, orientado a tareas de programacion y con capacidades multimodales declaradas por el autor.

Este repositorio es exclusivamente una distribucion de cuantizaciones estaticas en GGUF (de Q2_K a Q8_0, mas dos ficheros mmproj para el componente multimodal), por lo que su relevancia practica radica en que permite ejecutar el modelo original en BF16 en equipos con recursos de memoria limitados mediante llama.cpp u otros runtimes compatibles con GGUF. El repositorio original pesa 413,0 GB; las cuantizaciones aqui disponibles van de 25,7 GB (Q2_K) a 60,4 GB (Q8_0), lo que cambia radicalmente el requisito de hardware.

La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales declaradas. El modelo se publico el 24 de diciembre de 2026 y acumula 5.480 descargas en el momento de la consulta, sin ningun "like" registrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4 (etiquetas "qwen4", "qwen4_moe", "moe"); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); 35B segun la nomenclatura del nombre del modelo |
| Parametros activos | 3B segun la nomenclatura "A3B" del nombre; no confirmado en documentacion adicional |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas variantes ponderadas/imatrix en el repositorio -i1-GGUF; componente multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles ("en" en la model card y en las etiquetas); no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion estatica); el modelo base esta en BF16 en formato Hugging Face (safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer disperso de tipo Mixture of Experts de la familia Qwen4, segun las etiquetas "qwen4", "qwen4_moe" y "moe" de la model card. La nomenclatura 35B-A3B indica aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, mientras que los metadatos del Hub reportan 56.376.690.560 parametros en peso, una discrepancia que no se explica en la documentacion disponible. El autor tambien etiqueta el modelo como "multimodal", y la presencia de ficheros mmproj en la distribucion GGUF confirma que existe un componente de codificacion de imagen.

Respecto al entrenamiento, la model card solo aporta el rastro de construccion: la etiqueta "merge" y "delta-transplant" indican que el modelo se obtuvo mediante fusion de pesos con transplante de deltas, pero no se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni los modelos exactos de origen de la fusion. La etiqueta "swift" sugiere el uso de la libreria Swift de ModelScope en el proceso, aunque no se detalla. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y "endpoints_compatible".
- Programacion (coding): etiqueta "coding" presente en la model card; capacidad concreta y rendimiento en benchmarks no disponibles.
- Capacidades multimodales: etiqueta "multimodal" y presencia de ficheros mmproj-Q8_0 y mmproj-f16 para el proyector de vision en llama.cpp.
- Razonamiento en modo thinking: la model card no documenta modos de razonamiento, etiquetas think ni nada equivalente.
- Tool calling / function calling: no disponible en la informacion.
- Uso como agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo se declara ingles; cualquier otra lengua queda sin garantia.
- Capacidad de mezcla de expertos: al ser MoE, activa unicamente el subconjunto de parametros relevantes por token (aproximadamente 3B en la nomenclatura del nombre).

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en estaciones de trabajo con GPU de 48-80 GB usando cuantizaciones Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB), permitiendo autocompletado y generacion de codigo sin depender de APIs externas.
- Servicio conversacional en bucle interno: gracias a la licencia Apache-2.0 y a un desarrollo en formato GGUF compatible con vLLM (via GGUF) o llama.cpp, se puede integrar como endpoint de chat en entornos donde no se desea enviar datos a terceros.
- Procesamiento de codigo con acompanamiento visual: el componente mmproj permite pasar capturas de interfaz o diagramas junto con el texto, util para depuracion de errores a partir de imagenes de pantalla.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF con tamanos de 25,7 a 60,4 GB, lo que permite medir la degradacion de perplejidad frente a calidad de salida para elegir la cuantizacion optima en un pipeline concreto.
- Despliegue en estaciones de trabajo con un solo equipo: con Q2_K (25,7 GB) o Q3_K_L (31,0 GB) se puede ejecutar en GPUs de 24-32 GB (RTX 4090, L40S, A6000), sirviendo como modelo de apoyo para tareas de reescritura, resumen y asistencia en codigo.
- Entorno de investigacion sobre modelos MoE fusionados: al estar etiquetado como "merge" y "delta-transplant", el modelo sirve como objeto de estudio para analizar como se comportan los expertos tras una fusion en Qwen4, midiendo la calidad frente al modelo base.
- Precarga para fine-tuning o cuantizacion propia: los ficheros GGUF no son ideales para continuar el entrenamiento, pero el repositorio base en BF16 permite convertir posteriormente a formatos adecuados para SFT o DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,7 GB (Q2_K), 27,9 GB (Q3_K_S), 29,6 GB (Q3_K_M), 31,0 GB (Q3_K_L), 31,8 GB (IQ4_XS), 35,3 GB (Q4_K_S), 36,7 GB (Q4_K_M), 40,8 GB (Q5_K_S), 41,6 GB (Q5_K_M), 51,8 GB (Q6_K), 60,4 GB (Q8_0). A esto hay que sumar la KV cache segun la longitud de contexto (no disponible) y el fichero mmproj (0,7 o 1,0 GB) si se usa la parte multimodal.
- GPU recomendadas: para Q8_0 y Q6_K se requiere un equipo con 80 GB o multiples GPUs (H100, A100 80 GB, H200). Para Q5_K_M y Q4_K_M, GPUs de 48-80 GB (A100 48 GB, L40S 48 GB, RTX A6000, H100). Para Q3 y Q2, GPUs de 32 GB (RTX A6000 48 GB, L40S 48 GB) o incluso 24 GB con Q2_K si se reduce la KV cache.
- Cabida en GPU consumer: RTX 4090 (24 GB) solo puede albergar Q2_K (25,7 GB) recurriendo a offload parcial o a modelos cuantizados por capas con memoria compartida, lo que penaliza el rendimiento. En RTX 5090 (32 GB) cabe Q3_K_L (31,0 GB) ajustado. No cabe en GPUs de 16 GB ni en 8-12 GB en ninguna cuantizacion del repositorio.
- Opciones de despliegue: llama.cpp, Ollama (via GGUF), koboldcpp, text-generation-webui y LM Studio entre los runtimes habituales; vLLM con soporte experimental de GGUF; no es compatible con TGI (que espera safetensors). El proyecto se etiqueta como "endpoints_compatible".
- Latencia y throughput: no disponible. Un MoE con ~3B activos suele ser mucho mas rapido por token que un modelo denso de 35B, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF (este) | 56.376.690.560 en metadatos; ~35B-A3B nominal | no disponible | no disponible | Apache-2.0 | GGUF en el Hub; base en SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16 |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16 (base sin cuantizar) | 56.376.690.560 | no disponible | no disponible | Apache-2.0 | BF16 en el Hub, 413 GB |
| Repositorio -i1-GGUF (cuantizaciones ponderadas de mradermacher) | mismos parametros | no disponible | no disponible | Apache-2.0 | GGUF ponderado/imatrix |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo frente a otros MoE de la familia Qwen o de modelos fusionados similares.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado analisis de sesgos; el entrenamiento es en ingles por lo que los sesgos de esa lengua son esperables.
- Riesgo de alucinacion: no se ha publicado evaluacion de tasas de alucinacion; al ser un modelo fusionado por transplante de deltas, la fiabilidad puede diferir del modelo base Qwen4 original.
- Discrepancia de parametros: los metadatos del Hub indican 56.376.690.560 parametros frente a los "35B" de la nomenclatura y los 3B activos indicados; conviene verificar la configuracion real antes de planificar recursos.
- Idioma: solo se declara ingles; no hay garantias de calidad en castellano ni en otras lenguas.
- Contexto: no disponible; no se debe asumir una ventana superior a la del modelo base sin confirmar la configuracion.
- Licencia: Apache-2.0 permite uso comercial, pero no cubre los derechos sobre los datos de entrenamiento, que no se detallan.
- Formato GGUF: las cuantizaciones bajas (Q2_K, Q3_K) introducen perdida de calidad evidente; el propio autor recomienda Q4_K_S y Q4_K_M como equilibrio "fast, recommended".
- Carencia de model card tecnica: no hay datos de entrenamiento, benchmarks, contexto ni idiomas verificados; el uso en produccion requiere evaluacion propia antes de adoptarlo.
- El repositorio pesa 413 GB; descargar todas las variantes no es practico en la mayoria de entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16
- Variante ponderada / imatrix: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Pagina de vista rapida del autor: https://hf.tst.eu/model#Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF de TheBloke (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
