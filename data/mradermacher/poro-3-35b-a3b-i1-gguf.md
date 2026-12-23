# mradermacher/Poro-3-35B-A3B-i1-GGUF

## Resumen

Poro-3-35B-A3B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Poro-3-35B-A3B, publicada por el usuario mradermacher en Hugging Face. El modelo base, alojado en el repositorio LumiOpen/Poro-3-35B-A3B, es un modelo de lenguaje de tipo Mixture of Experts (MoE) con aproximadamente 34.660 millones de parametros totales y un sufijo A3B que indica unos 3.000 millones de parametros activos por token, segun la nomenclatura habitual de este tipo de arquitecturas.

Se trata de una conversion a formatos GGUF generada con cuantizacion por imatrix (importance matrix), pensada para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados como Ollama o LM Studio. El repositorio ocupa 13,4 GB e incluye un amplio conjunto de niveles de cuantizacion, desde IQ1_S e IQ2_XXS hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y huella de memoria.

Su relevancia radica en que facilita el despliegue local de un modelo MoE de gran tamano con una huella de memoria reducida gracias a los parametros activos. No obstante, la informacion disponible sobre el modelo base es muy limitada: no se especifican licencia, idiomas, contexto ni datos de entrenamiento en la model card del repositorio GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun la nomenclatura A3B del nombre; detalles de la arquitectura base no disponibles |
| Parametros totales | 34.660.610.688 (aproximadamente 34,66 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); modelo base en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo base Poro-3-35B-A3B emplea una arquitectura de tipo Mixture of Experts, con 34,66 mil millones de parametros totales y aproximadamente 3 mil millones activos por token segun el sufijo A3B. Esta configuracion permite que cada inferencia solo active una fraccion de los parametros, reduciendo el coste computacional frente a un modelo denso del mismo tamano.

Los detalles concretos de la arquitectura (numero de capas, dimensiones, numero de expertos, mecanismo de enrutamiento) no estan disponibles en la informacion proporcionada. Tampoco se dispone de datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas.

El repositorio de mradermacher aplica cuantizacion con importance matrix (imatrix) sobre los pesos del modelo base, un metodo que pondera la cuantizacion segun la relevancia de cada peso para reducir la perdida de calidad en niveles bajos de precision.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo MoE de 34,66 mil millones de parametros en una GPU de consumo con 24 GB de VRAM, activando solo unos 3 mil millones de parametros por token.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" sugiere uso en dialogos multi-turno, aunque el contexto maximo no esta documentado y debe verificarse antes de fijar ventanas largas.
- Inferencia en CPU con llama.cpp: los formatos GGUF con cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo en equipos sin GPU dedicada, a costa de una mayor degradacion de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de 20 niveles de cuantizacion, lo que permite medir el impacto de la precision en tareas concretas antes de elegir un nivel para produccion.
- Integracion en pipelines de generacion de texto con Ollama o LM Studio: al ser GGUF, el modelo se importa directamente en estas herramientas sin conversion adicional.
- Experimentacion en investigacion: util para estudiar el comportamiento de arquitecturas MoE cuantizadas en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las variantes IQ1_S e IQ2_XXS pueden ocupar del orden de 8 a 12 GB; Q4_K_M se situa aproximadamente entre 19 y 21 GB; Q6_K supera los 25 GB. Estas cifras son estimaciones basadas en el tamano de parametros y no estan confirmadas en la informacion disponible.
- GPU recomendadas: para Q4_K_M o superiores, GPU con 24 GB de VRAM como RTX 4090, RTX 3090 o A6000; para cuantizaciones IQ2/IQ3, GPU de 12 a 16 GB como RTX 4070 Ti o RTX 4080. En entornos de servidor, A100 o H100 con holgura.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion elegida; las variantes de baja precision caben en GPU de 12 GB o menos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Poro-3-35B-A3B (este) | 34,66 mil millones | Aproximadamente 3 mil millones | no disponible | no disponible | GGUF (cuantizado) |
| Modelos MoE comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma familia o categoria para establecer una comparativa rigurosa. El modelo base pertenece al ecosistema LumiOpen, pero no se han proporcionado datos de rendimiento ni especificaciones detalladas de alternativas.

## Limitaciones y advertencias

- La model card del repositorio GGUF no incluye informacion sobre licencia, idiomas, contexto ni datos de entrenamiento; es imprescindible consultar el repositorio base LumiOpen/Poro-3-35B-A3B antes de cualquier uso en produccion.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan la calidad de forma significativa; no se recomienda su uso en tareas sensibles a la precision.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia para uso comercial: desconocidas; no usar comercialmente sin verificar la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La cuantizacion con imatrix requiere verificar que el archivo GGUF concreto elegido sea compatible con la version de llama.cpp utilizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Poro-3-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/LumiOpen/Poro-3-35B-A3B
