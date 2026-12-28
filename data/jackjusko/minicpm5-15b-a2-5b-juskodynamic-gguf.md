# jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF

## Resumen

JuskoDynamic MiniCPM5-15B-A2.5B es una coleccion de seis cuantizaciones GGUF dinamicas por tensor del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicadas por el usuario jackjusko. El modelo base es un Mixture-of-Experts disperso con 15.002.556.640 parametros totales, unos 2,5 mil millones activos por token, 28 capas y un vocabulario de 130.560 tokens, con soporte de contexto de hasta 524.288 tokens. La innovacion de esta publicacion no esta en el modelo, sino en el proceso de cuantizacion: cada fichero emplea una asignacion de precision distinta por tensor, seleccionada a partir de una frontera calidad-tamano medida, en lugar de aplicar un preset uniforme de llama.cpp.

El autor calibro la importance matrix (imatrix) especificamente para cargas de trabajo agenticas en ingles, combinando texto general con prompts de matematicas, codigo y uso de herramientas. Los seis ficheros cubren desde 5,128 GB (etiqueta Q2_K) hasta 16,809 GB (etiqueta Q8_0), y las etiquetas Q* son solo aproximaciones a las etiquetas estandar de llama.cpp calculadas a partir del BPW real de cada fichero. La evaluacion KLD se realizo sobre diez porciones de datos held-out incluidas en el repositorio, lo que permite reproducir las mediciones, aunque la comparacion con cuantizaciones publicas de terceros no comparte corpus ni arnes.

Es relevante ahora porque permite ejecutar un MoE de 15B parametros con 2,5B activos en hardware de consumo, manteniendo la licencia Apache 2.0 del modelo original y ofreciendo trazabilidad completa de los recipes de cuantizacion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano total de 60,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso (MiniCPM5), transformer con capas expertas enrutadas y compartidas |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2,5B (segun el nombre del modelo y la model card) |
| Longitud de contexto | Hasta 524.288 tokens |
| Tipos de cuantizacion | GGUF dinamico por tensor: etiquetas Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0 (mezclas dinamicas, no presets uniformes) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en BF16 |
| Capas | 28 |
| Vocabulario | 130.560 tokens |
| Tamano de los ficheros | 5,128 GB / 6,300 GB / 9,033 GB / 11,044 GB / 12,157 GB / 16,809 GB |
| Tamano del repositorio | 60,5 GB |
| Libreria | llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B emplea una arquitectura Mixture-of-Experts dispersa con 28 capas, 15.002.556.640 parametros totales y aproximadamente 2,5 mil millones de parametros activos por token, con capas expertas enrutadas y compartidas. El vocabulario tiene 130.560 tokens y la ventana de contexto llega a 524.288 tokens. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni la presencia de RLHF o DPO en la documentacion consultada.

Los datasets asociados en los metadatos del Hub son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605, openbmb/UltraData-SFT-Agent-2609 y openbmb/UltraData-RL-2609, lo que sugiere fases de preentrenamiento con texto web y dominios especializados, seguido de SFT y una etapa de RL. Los detalles de esas etapas no estan disponibles en la informacion proporcionada.

La cuantizacion JuskoDynamic se realizo desde los pesos BF16 originales de OpenBMB (SHA-256 del GGUF BF16 de referencia: 46fafffe4cfa5349e07837399509bcf513628f97df231a13f6815ed9ffceb018), sin ser un fine-tune ni una recuantizacion de otro quant publico. El pipeline combina estadisticas de tensores y activaciones, datos de respuesta de cuantizadores por tipo GGUF, mediciones KLD de next-token sobre datos held-out y una busqueda de tipos por tensor compatible con cada forma. La imatrix se construyo con `combined_en_micro` del mix `eaddario/imatrix-calibration`, orientado a matematicas, codigo, uso de herramientas e ingles general. El codigo de puntuacion interno, los pesos de calibracion y la implementacion de la busqueda no son publicos; los recipes por tensor y los resultados si estan en el repositorio.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub) en ingles y chino.
- Razonamiento y resolucion de problemas, con entrenamiento que incluye datos de matematicas (UltraData-Math).
- Generacion y comprension de codigo (UltraData-Code).
- Uso de herramientas y function calling, con datos especificos de agentes (UltraData-SFT-Agent-2609).
- Razonamiento multi-paso y flujos agenticos, reforzado por la imatrix calibrada en tool-use.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en llama.cpp.
- Modelo solo de texto; no se mencionan capacidades de vision ni audio.

## Casos de uso

- Agente de codigo en local: el modelo puede ejecutar tareas de edicion y generacion de codigo con tool calling en un equipo de consumo, usando la cuantizacion Q5_K_M (11 GB) o Q4_K_M (9 GB) con 2,5B parametros activos para mantener latencia baja.
- Asistente de atencion al cliente multi-turno: con una ventana de hasta 524.288 tokens, puede mantener historiales largos y documentacion de producto en contexto sin truncar la conversacion.
- Automatizacion de analisis de documentos largos: procesar informes, contratos o manuales extensos y responder preguntas sobre ellos aprovechando el contexto de 524.288 tokens con las cuantizaciones Q6_K o Q8_0 para mayor fidelidad.
- Orquestacion de herramientas en pipelines internos: el modelo puede encadenar llamadas a APIs mediante function calling para tareas de extraccion de datos, consulta a bases de conocimiento o ejecucion de scripts.
- Despliegue en entornos con GPU de gama media: las cuantizaciones Q2_K (5,1 GB) y Q3_K_M (6,3 GB) permiten ejecutar el modelo en GPUs de 8-12 GB, util para prototipos y entornos de desarrollo sin acceso a cluster.
- Generacion asistida de pruebas y revisiones de codigo: dado el soporte de codigo y agentes, puede integrarse en hooks de pre-commit o en tareas de CI para sugerencias de parches y tests, siempre con revision humana.
- Investigacion sobre cuantizacion dinamica: el repositorio incluye los diez slices de evaluacion, los recipes y los resultados, lo que permite reproducir las mediciones KLD y comparar estrategias de asignacion de precision por tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica unicamente curvas de KLD (divergencia KL de next-token) comparando las seis cuantizaciones JuskoDynamic con cuantizaciones comunitarias de MiniCPM5-15B-A2.5B: Maternion (WikiText-2, contexto 512), Bitlamas (WikiText-2, contexto 2.048) y AtomicChat (neutro, contexto 2.048). El propio autor advierte que esas series usan corpus, longitudes de contexto e implementaciones distintas, por lo que la comparacion debe interpretarse como contexto y no como ranking en el mismo arnes.

| Serie | Corpus | Contexto | Tipo de medicion |
|---|---|---|---|
| JuskoDynamic (este repo) | 10 slices held-out balanceados, calibrados para ingles agentico | no disponible | KLD next-token medido por el autor |
| Maternion | WikiText-2 | 512 | KLD reportado por el publicador |
| Bitlamas | WikiText-2 | 2.048 | KLD reportado por el publicador |
| AtomicChat | Neutro | 2.048 | KLD reportado por el publicador |

Los valores numericos exactos de las curvas KLD no estan disponibles como tabla en la informacion proporcionada; la grafica `comparison.png` del repositorio recoge las series.

## Requisitos de hardware

- VRAM estimada para inferencia segun fichero: Q2_K aproximadamente 5,1 GB de pesos; Q3_K_M 6,3 GB; Q4_K_M 9,0 GB; Q5_K_M 11,0 GB; Q6_K 12,2 GB; Q8_0 16,8 GB. A sumar KV cache segun longitud de contexto, que con 28 capas y vocabulario de 130.560 puede crecer de forma significativa en contextos muy largos.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto moderado; RTX 4080/4070 Ti (16 GB) para Q4_K_M y Q5_K_M; GPUs de 8-12 GB para Q2_K y Q3_K_M; A100 40/80 GB o H100 para contextos maximos y batching alto.
- Cabe en GPU de consumo: si, desde Q2_K (5,1 GB) hasta Q8_0 (16,8 GB), con margen para KV cache reducido en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (llama.cpp CLI, servidor llama.cpp, bindings como llama-cpp-python); Ollama puede importar GGUFs personalizados mediante Modelfile. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan los pesos BF16 originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 2,5B parametros activos, el rendimiento en decodificacion depende principalmente del ancho de banda de memoria y del tamano del fichero cuantizado elegido.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| JuskoDynamic MiniCPM5-15B-A2.5B (este repo) | 15,0B / ~2,5B | Hasta 524.288 | Apache 2.0 | GGUF en Hugging Face | Solo KLD frente a quants comunitarios |
| MiniCPM5-15B-A2.5B original (OpenBMB) | 15,0B / ~2,5B | Hasta 524.288 | Apache 2.0 | BF16 y GGUF oficial | Benchmarks del original no disponibles aqui |
| Cuants comunitarios MiniCPM5-15B-A2.5B (Maternion, Bitlamas, AtomicChat) | 15,0B / ~2,5B | no disponible | Apache 2.0 (heredada) | GGUF en Hugging Face | KLD en WikiText-2 o corpus neutro |
| Otros MoE de 15B en llama.cpp | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia entre este repositorio y las cuantizaciones comunitarias es la metodologia: JuskoDynamic usa asignacion dinamica por tensor y calibracion orientada a agentes en ingles, mientras que las otras series reportan KLD sobre WikiText-2 o corpus neutros. La comparacion directa no es homogenea.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El proceso de cuantizacion, los pesos de calibracion y el codigo de busqueda no son publicos, lo que limita la auditoria y reproducibilidad completa del metodo.
- Las etiquetas Q* son aproximaciones al BPW real; dos ficheros con la misma etiqueta que otros quants publicos pueden tener distribuciones de precision muy distintas por tensor.
- La imatrix esta sesgada hacia cargas agenticas en ingles; el rendimiento en otros dominios o idiomas puede degradarse mas que en una cuantizacion generalista.
- Las cifras KLD contra series comunitarias se midieron con corpus, contextos e implementaciones distintos, por lo que no constituyen un ranking valido.
- Riesgo de alucinacion inherente a modelos de lenguaje de 15B; no hay datos publicados de tasa de alucinacion.
- El contexto nominal de 524.288 tokens puede requerir VRAM muy superior a la de los pesos en configuraciones de GPU de consumo.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K), por lo que la calidad absoluta del modelo base y de las cuantizaciones no esta cuantificada en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de los datasets de entrenamiento de OpenBMB.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF BF16 original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Datos de evaluacion: https://huggingface.co/jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF/blob/main/eval/README.md
- Manifiesto de evaluacion: https://huggingface.co/jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF/blob/main/eval/manifest.json
- Atribucion de evaluacion: https://huggingface.co/jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF/blob/main/eval/ATTRIBUTION.md
- Recetas de cuantizacion: https://huggingface.co/jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF/tree/main/recipes
- Resultados: https://huggingface.co/jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF/tree/main/results
- Grafica comparativa KLD: https://huggingface.co/jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF/blob/main/comparison.png
- Mix de calibracion imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
