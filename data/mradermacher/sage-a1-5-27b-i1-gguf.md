# mradermacher/Sage-A1.5-27B-i1-GGUF

## Resumen

Sage-A1.5-27B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas con la tecnica de imatrix (importance matrix) por el usuario mradermacher a partir del modelo base InternScience/Sage-A1.5-27B, un modelo de lenguaje multimodal (VLM) de 27.320.697.856 parametros orientado a tareas de vision, agentes, codigo y uso de herramientas. La relevancia de esta publicacion radica en que permite ejecutar un VLM de 27B en hardware de consumo mediante cuantizacion agresiva, con 26 variantes de cuantizacion que van desde 7,9 GB (IQ1_S) hasta 22,6 GB (Q6_K).

El modelo esta etiquetado para ingles (language: en), soporta el pipeline conversational y esta marcado como compatible con endpoints de Hugging Face. La licencia declarada tanto en el modelo base como en la cuantizacion es Apache 2.0, lo que facilita su uso comercial y su integracion en produccion.

Con 4417 descargas y 3 likes desde su creacion el 24 de diciembre de 2026, se trata de una publicacion reciente centrada en facilitar el despliegue en local de una arquitectura multimodal de gran tamano, ofreciendo archivos imatrix y cuantizaciones optimizadas siguiendo la metodologia habitual de mradermacher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal VLM con backbone transformer; detalles concretos no publicados en la informacion disponible) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF imatrix i1 (tipo quantize_version 2, output_tensor_quantised 1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, ademas de imatrix y versión estatica en repositorio separado |
| Idiomas soportados | Ingles (language: en en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos completos via transformers en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un VLM (vision-language model), lo que implica un componente de procesamiento visual acoplado a un modelo de lenguaje de tipo transformer. El modelo base es InternScience/Sage-A1.5-27B, con 27.320.697.856 parametros. No se dispone de informacion sobre el numero de capas, dimension de embeddings, mecanismos de atencion ni sobre si se emplea decodificacion especulativa o atencion lineal.

Los detalles de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion) no estan publicados en la informacion proporcionada. La cuantizacion aqui presentada utiliza la tecnica de importance matrix (imatrix) con longitud de cuantizacion tipo i1 y convert_type hf, orientada a preservar la calidad mediante pesos ponderados, segun la metodologia documentada en el repositorio de mradermacher.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Comprension de imagenes y vision (etiqueta vision / vlm); los archivos mmproj para proyeccion visual se encuentran en el repositorio estatico Sage-A1.5-27B-GGUF.
- Generacion y comprension de codigo (etiqueta code).
- Uso de herramientas y function calling (etiquetas tool-use).
- Comportamiento agentico y razonamiento multi-paso (etiqueta agentic).
- Compatibilidad con endpoints de Hugging Face (endpoints_compatible).
- Capacidad multilingue de ingles (no se declaran otros idiomas).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno respaldadas por su naturaleza conversational y, en los escenarios que lo requieran, analizar imagenes adjuntas del cliente (capturas, capturas de errores) gracias a su capacidad VLM y su siguiente llamada a herramientas.
- Agentes de automatizacion con herramientas: su etiqueta tool-use y agentic permite orquestar flujos en los que el modelo decide que herramienta llamar, interpreta resultados y continua el razonamiento multi-paso.
- Generacion de codigo asistida: integracion en IDE o en pipelines de revision para autocompletar, explicar y generar codigo, aprovechando la etiqueta code y el soporte de tool calling para invocar ejecuciones o validadores.
- Procesamiento de documentos con imagenes: extraccion e interpretacion de informacion a partir de capturas, digitos escaneados o diagramas mediante el componente visual (usando las variantes GGUF con mmproj del repositorio estatico).
- Asistentes de investigacion sobre imagenes tecnicas: analisis de planos, esquemas o graficas en entornos de ingenieria, con la ventaja de poder ejecutar el modelo en local por la disponibilidad de cuantizaciones de 8-22 GB.
- Despliegue edge y en estacion de trabajo: ejecucion en local con llama.cpp u Ollama usando cuantizaciones Q4_K_M (17,1 GB) o IQ4_XS (15,7 GB) para prototipos sin dependencia de servicios en la nube.
- Cherry-picking de precision y latencia: uso de variantes ligeras (IQ2_XS de 9,8 GB o IQ3_S de 12,9 GB) para entornos con VRAM limitada donde hay que priorizar el encaje en memoria sobre la fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, y solo aporta comparativas cualitativas de calidad relativa entre tipos de cuantizacion (por ejemplo, IQ3_S "beats Q3_K*" o Q2_K_S "very low quality").

## Requisitos de hardware

- VRAM estimada para inferencia (dependiendo de la cuantizacion y del contexto): entre ~8-9 GB para IQ1_S/IQ1_M (calidad muy baja) y ~23 GB para Q6_K (22,6 GB de archivo). Referencia practica: IQ4_XS ~15,7 GB, Q4_K_M ~17,1 GB, Q5_K_M ~19,8 GB, Q6_K ~22,6 GB. Hay que sumar la VRAM del contexto y de los tensores de proyeccion visual (mmproj) si se usa la capacidad VLM.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB, RTX 4090 (24 GB) para cuantizaciones Q4_K_M o Q5_K_M con contexto moderado; L40S o A6000 (48 GB) para cuantizaciones altas con contexto largo.
- Cabe en GPU de consumo: si para cuantizaciones hasta ~13-16 GB con contexto moderado en RTX 4090 (24 GB); variantes Q4_K_M (17,1 GB) e IQ4_XS (15,7 GB) caben con margen estrecho en RTX 4090/3090 (24 GB) segun longitud de contexto. En GPUs de 8-12 GB (RTX 3060/4060 Ti) solo caben las cuantizaciones de 8-12 GB con calidad comprometida o via descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y bindings de GGUF; el modelo base admite transformers para pesos completos. vLLM y TGI no estan confirmados en la informacion disponible para esta cuantizacion GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sage-A1.5-27B-i1-GGUF (este) | 27,3B | No disponible | Apache 2.0 | GGUF imatrix desde 7,9 GB | VLM con tool-use, agentic y code; solo ingles declarado |
| Sage-A1.5-27B (base) | 27,3B | No disponible | Apache 2.0 | Pesos completos HF via transformers | Modelo original sin cuantizar |
| Sage-A1.5-27B-GGUF (estatico) | 27,3B | No disponible | Apache 2.0 | GGUF estatico | Variante estatica, incluye mmproj para vision |
| Alternativas de 27B VLM | No disponible | No disponible | No disponible | No disponible | No se identifican modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion propio de modelos generativos; no hay evaluaciones publicadas que cuantifiquen el rendimiento en tareas factuales.
- Las cuantizaciones de baja precision (IQ1_*, IQ2_*, Q2_K_S) degradan notablemente la calidad; la propia model card las marca como "for the desperate" o "very low quality" y recomienda IQ3_S o superiores.
- El modelo declara unicamente ingles (`language: en`); el multilingue no esta garantizado ni evaluado.
- La etiqueta `base_model` apunta a InternScience/Sage-A1.5-27B; si el modelo base cambia o se retira, las referencias pueden quedar obsoletas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones que InternScience aplique en la model card original (no disponible en esta informacion).
- La capacidad de vision depende de los archivos mmproj alojados en el repositorio estatico; no estan empaquetados en estos GGUF imatrix.
- El repositorio ocupa 311,1 GB en total; si se descarga el conjunto completo hay que planificar el almacenamiento.
- No hay datos publicados sobre longitud de contexto efectiva, sesgos ni evaluaciones de seguridad.

## Enlaces

- Repositorio principal de la cuantizacion: https://huggingface.co/mradermacher/Sage-A1.5-27B-i1-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Sage-A1.5-27B-GGUF
- Resumen y lista de descargas de la cuantizacion: https://hf.tst.eu/model#Sage-A1.5-27B-i1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de archivos GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
