# mradermacher/Cyberdonia-24B-v13-i1-GGUF

## Resumen

Cyberdonia-24B-v13-i1-GGUF es el repositorio de cuantizaciones GGUF del modelo Cyberdonia-24B-v13, un modelo conversacional en inglés de aproximadamente 24 B de parámetros. Lo publica mradermacher, un cuantizador conocido que genera versiones comprimidas de modelos abiertos para su ejecución en hardware de consumo con llama.cpp, Ollama y otros motores compatibles con GGUF. El modelo original, propiedad de 24B-Suite, se distribuye en formato transformers (safetensors) y este repositorio ofrece las conversiones con cuantización ponderada mediante matriz de importancia (imatrix), etiquetadas como "i1".

La relevancia de esta publicación reside en que permite ejecutar un modelo de 23,57 mil millones de parámetros en GPU de gama alta de consumo (24 GB de VRAM) con cuantizaciones de 4 bits (Q4_K_M de 14,4 GB) y en equipos con menos memoria usando IQ3 o IQ2, a una fracción del tamaño original. El repositorio ocupa 253,6 GB e incluye 26 variantes desde IQ1_S (5,4 GB) hasta Q6_K (19,4 GB), más el fichero imatrix para generar cuantizaciones propias.

No se dispone de información detallada sobre la arquitectura del modelo base, el contexto de entrenamiento ni la licencia en la información proporcionada, por lo que varios campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base conversacional de 23,57 B de parametros; tipo transformer presumible por la libreria transformers, no confirmado) |
| Parametros totales | 23.572.403.200 (23,57 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todos con cuantizacion imatrix i1) |
| Idiomas soportados | Ingles (segun la model card del autor) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors/transformers) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base Cyberdonia-24B-v13 en los datos disponibles. El repositorio consiste exclusivamente en un proceso de cuantización posterior del modelo original: mradermacher aplica cuantizaciones ponderadas con matriz de importancia (imatrix) a partir del repositorio transformable de 24B-Suite. Los metadatos indican 23.572.403.200 parámetros totales, coherentes con un modelo denso de aproximadamente 24 B.

El proceso de cuantización "i1" utiliza una matriz de importancia para minimizar la pérdida de calidad en los tensores más sensibles, ofreciendo cuantizaciones IQ de bajo bit a bit frente a las variantes estáticas (Q2_K a Q6_K) que se publican en el repositorio paralelo Cyberdonia-24B-v13-GGUF. No hay información disponible sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés con enfoque conversacional (etiqueta "conversational" en el Hub).
- Razonamiento y comprensión general de texto, presumiblemente en un modelo de 24 B, aunque no se detallan capacidades concretas en la información disponible.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la tarjeta del modelo.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Ejecución local en estación de trabajo con GPU de consumo: con la cuantización i1-Q4_K_M (14,4 GB) el modelo cabe en una RTX 4090 de 24 GB y deja margen para el contexto, permitiendo chat conversacional en inglés sin conexión a la nube.
- Despliegue en servidor con GPU de 16 GB: la variante i1-Q3_K_M (11,6 GB) o i1-IQ3_S (10,5 GB) permite servir el modelo en tarjetas como RTX 4080 o T4 de 16 GB, útil para prototipos internos y evaluación de calidad frente al modelo original.
- Investigación de derivas de calidad por cuantización: el repositorio incluye el fichero imatrix y 26 niveles de compresión, lo que permite comparar la degradación de la perplejidad entre Q6_K, Q4_K_M e IQ2 frente al modelo de referencia en estudios de cuantización.
- Integración en orquestadores compatibles con GGUF (Ollama, llama.cpp, LM Studio) para asistentes de chat en inglés en entornos con memoria limitada, aprovechando la compatibilidad de endpoints del Hub.
- Generación de texto de larga duración en segundo plano: las variantes IQ2 (6,6–8,2 GB) permiten cargar el modelo en equipos con 8–12 GB de VRAM o en CPU con memoria suficiente para tareas de baja criticidad donde prima el coste sobre la calidad.
- Evaluación comparativa de modelos de 24 B en inglés: al ser una versión cuantizada de un modelo base público, sirve para probar el comportamiento del modelo original antes de descargar los pesos completos de 253,6 GB de cuantizaciones o el repositorio de safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (tamaño de fichero GGUF, sin margen para contexto ni caché KV): 5,4 GB (IQ1_S) hasta 19,4 GB (Q6_K); Q4_K_M ocupa 14,4 GB y Q5_K_M 16,9 GB. Añadir entre 1 y 4 GB adicionales según longitud de contexto.
- GPU recomendadas: H100, A100 o L40S de 40–80 GB para las variantes Q5_K_M y Q6_K con contexto amplio; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con comodidad; RTX 4080, 4070 Ti (16 GB) para IQ4_XS y Q3_K_M; RTX 4060 Ti 16 GB o T4 para cuantizaciones IQ3.
- Cabe en GPU de consumo: sí, en RTX 4090 (Q4_K_M y superiores hasta Q5_K_M), RTX 4080/4070 Ti (Q3_K_M, IQ4_XS) y en tarjetas de 8–12 GB con IQ2_XXS/IQ2_M (6,6–8,2 GB), sacrificando calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y servidores compatibles con GGUF; el repositorio también declara compatibilidad de endpoints en el Hub. Para vLLM o TGI sería necesario usar el modelo base en safetensors, no las cuantizaciones GGUF.
- Latencia y throughput: no disponibles; dependerán de la cuantización, la GPU y el backend, sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cyberdonia-24B-v13-i1-GGUF (este) | 23,57 B | No disponible | No disponible | GGUF (26 cuantizaciones i1) | Cuantizaciones imatrix del modelo base 24B-Suite |
| Cyberdonia-24B-v13-GGUF (mradermacher) | 24 B | No disponible | No disponible | GGUF (cuantizaciones estáticas) | Versión estática del mismo modelo base |
| 24B-Suite/Cyberdonia-24B-v13 (original) | 23,57 B | No disponible | No disponible | Transformers/safetensors | Pesos completos sin cuantizar |
| Alternativas de 24 B en GGUF | No disponible | No disponible | No disponible | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de modelos comparables evaluados en la información disponible; la única comparativa directa es con el modelo original y con la variante de cuantizaciones estáticas del propio cuantizador.

## Limitaciones y advertencias

- Calidad degradada en cuantizaciones bajas: las variantes IQ1 e IQ2 (5,4–8,4 GB) están marcadas en la propia tarjeta como "for the desperate" o "very low quality"; solo deberían usarse cuando no haya otra opción.
- Idiomas: el modelo está documentado únicamente para inglés; el uso en castellano puede producir resultados de menor calidad.
- Licencia no especificada: al no indicarse licencia en el repositorio ni en los metadatos, no puede confirmarse el uso comercial; habría que consultar el repositorio del modelo base 24B-Suite antes de cualquier despliegue en producción.
- Arquitectura y contexto desconocidos: al no publicarse longitud de contexto ni arquitectura, el dimensionamiento de la caché KV y los requisitos de memoria para contextos largos no pueden calcularse con precisión.
- Riesgo de alucinación no documentado: no hay benchmarks ni evaluaciones de fidelidad publicadas para este modelo.
- Origen y trazabilidad del modelo base: no se dispone de información sobre el dataset de entrenamiento, posibles sesgos o proceso de alineación del modelo Cyberdonia-24B-v13.
- Compatibilidad: las cuantizaciones GGUF no son directamente utilizables en vLLM o TGI; para esos motores se requiere el modelo en safetensors del repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cyberdonia-24B-v13-i1-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v13
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Cyberdonia-24B-v13-GGUF
- Página de descarga y resumen del cuantizador: https://hf.tst.eu/model#Cyberdonia-24B-v13-i1-GGUF
- Guía de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre calidad de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Perfil de nicoboss: https://huggingface.co/nicoboss
- Empresa nethype GmbH: https://www.nethype.de/
