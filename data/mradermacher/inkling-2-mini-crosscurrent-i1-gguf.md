# mradermacher/Inkling-2-Mini-crosscurrent-i1-GGUF

## Resumen

Inkling-2-Mini-crosscurrent-i1-GGUF es una cuantizacion GGUF del modelo Lambent/Inkling-2-Mini-crosscurrent, publicada por mradermacher, un conocido mantenedor de cuantizaciones para llama.cpp. Se trata de un modelo de aproximadamente 26.070 millones de parametros (26B) en precision completa, distribuido en una amplia gama de cuantizaciones con imatrix (IQ1_S hasta Q6_K), pensadas para ejecucion local en hardware de consumo y en servidores con llama.cpp y derivados.

El modelo base es de tipo conversacional y vision (la model card indica explicitamente que es un modelo de vision, con archivos mmproj en el repositorio estatico), con licencia Apache 2.0 y etiqueta "not-for-all-audiences", lo que sugiere que el modelo base fue afinado sin los filtros de alineamiento habituales. Esta cuantizacion concreta resuelve el problema de desplegar un modelo de 26B en equipos con VRAM limitada, ofreciendo desde variantes de ~8,7 GB hasta ~23,6 GB.

La relevancia de esta ficha radica en que permite evaluar rapidamente si el modelo encaja en un pipeline local: el rango de cuantizaciones, el uso de imatrix (que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano) y la disponibilidad de archivos mmproj para vision lo convierten en una opcion practica para experimentacion. No obstante, la informacion publicada por el autor es muy escasa: no hay datos de arquitectura, contexto, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones ponderadas con imatrix) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); pesos originales en safetensors en el modelo base |
| Tamano del repositorio | 311,6 GB |
| Modelo base | Lambent/Inkling-2-Mini-crosscurrent |
| Vision | si (archivos mmproj en el repositorio estatico) |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura del modelo base: la model card de la cuantizacion no detalla si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni describe la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. El unico dato estructural fiable es el recuento de parametros de los safetensors del modelo base: 26.070.385.152 parametros.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: mradermacher genera cuantizaciones ponderadas con un archivo imatrix (incluido en el repositorio, de 0,2 GB) que permite crear cuantizaciones propias, y ofrece tanto variantes IQ como K-quants. Segun las notas del autor, las variantes IQ suelen ser preferibles a las no-IQ de tamano similar; por ejemplo, IQ3_S (12,7 GB) "supera a Q3_K*" y Q4_K_S (16,2 GB) se marca como el punto optimo de tamano/velocidad/calidad. El modelo base incluye capacidades de vision, cuyos archivos mmproj se alojan en el repositorio estatico hermano.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y orientado a dialogos multi-turno.
- Vision: la model card lo identifica como modelo de vision, con archivos mmproj disponibles en el repositorio estatico (https://huggingface.co/mradermacher/Inkling-2-Mini-crosscurrent-GGUF).
- Contenido sin filtros: la etiqueta "not-for-all-audiences" indica que el modelo base fue afinado sin los filtros de alineamiento habituales, por lo que puede generar contenido sensible.
- Idiomas: la model card declara unicamente ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con la cuantizacion Q4_K_M (17,6 GB) el modelo cabe en GPUs de 24 GB como la RTX 4090 o la RTX 3090, permitiendo conversacion local sin depender de la nube.
- Experimentacion con vision en local: usando los archivos mmproj del repositorio estatico y llama.cpp, se puede construir un asistente que describa imagenes o responda preguntas sobre capturas de pantalla y documentos escaneados.
- Servidores de inferencia con llama.cpp: la variante Q5_K_M (20,0 GB) o Q6_K (23,6 GB) permite servir el modelo en una unica GPU de 24 GB o en A100/H100 con mayor margen de contexto.
- Prototipado de chatbots conversacionales en ingles: el modelo esta etiquetado como conversacional y su licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de uso.
- Investigacion sobre alineamiento y seguridad: al ser un modelo sin filtros, resulta util para estudiar comportamientos no alineados y tecnicas de mitigacion, siempre en entornos controlados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 23 variantes con imatrix, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad para un modelo de 26B, replicando la grafica de ikawrakow incluida en la model card.
- Fine-tuning ligero sobre el modelo base: los pesos originales en safetensors (Apache 2.0) permiten ajustes con LoRA/QLoRA y posterior cuantizacion a GGUF con el imatrix proporcionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos; solo ofrece una grafica externa de perplejidad por tipo de cuantizacion (https://www.nethype.de/huggingface_embed/quantpplgraph.png) y una discusion general sobre calidad de cuantizaciones (https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9).

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de cada cuantizacion mas overhead de contexto y KV cache):
  - IQ1_S: ~8,7 GB
  - IQ2_M: ~10,8 GB
  - IQ3_S: ~12,7 GB
  - IQ4_XS: ~14,5 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q6_K con contexto largo o para servir varias peticiones concurrentes.
- Cabe en GPU de consumo: si. Las cuantizaciones IQ1 a IQ4 caben en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4060 Ti 16 GB); las de 8 GB requeririan offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para vision, usar los mmproj del repositorio estatico. vLLM y TGI no soportan GGUF de forma nativa para este caso, por lo que requeririan los pesos safetensors originales.
- Latencia y throughput: no disponibles. Como referencia cualitativa, el autor marca Q4_K_M como "fast, recommended" y Q4_0 como "fast, low quality".

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base, por lo que la comparativa se limita a parametros y licencia. Se comparan alternativas de tamano similar (26-32B) con cuantizaciones GGUF disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-crosscurrent (esta ficha) | ~26B | no disponible | Apache 2.0 | si (i1 con imatrix y estaticas) | Vision, sin filtros, solo ingles |
| Qwen3-30B-A3B | 30B totales (3B activos, MoE) | no disponible en esta busqueda | Apache 2.0 | si (mradermacher publica variantes abliterated) | MoE, mas eficiente en inferencia |
| Modelos densos de ~27-32B de la familia Qwen/Llama | ~27-32B | 32K-128K segun version | Apache 2.0 / licencia Llama | si | Ecosistema amplio y benchmarks publicados |

La comparacion de rendimiento no esta disponible: no hay benchmarks del modelo base que permitan situarlo frente a Qwen3-30B-A3B u otras alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se publican arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad frente a alternativas.
- Etiqueta "not-for-all-audiences": el modelo base carece de los filtros de alineamiento habituales; puede generar contenido ofensivo, explicito o inseguro. No es apto para aplicaciones orientadas al publico general sin una capa de moderacion.
- Riesgo de alucinacion: no cuantificado por el autor; como en cualquier LLM, debe validarse la salida en produccion.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta verificado y probablemente sea limitado.
- Contexto: desconocido; no se debe asumir una ventana larga sin pruebas empiricas.
- Licencia: Apache 2.0 permite uso comercial, pero la etiqueta de contenido sin filtros traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Cuantizaciones de muy baja calidad: el propio autor advierte que IQ1_S es "for the desperate" y Q2_K_S tiene "very low quality"; para produccion se recomienda Q4_K_M o superior.
- Vision: los archivos mmproj no estan en este repositorio, sino en el estatico; hay que descargarlos por separado.
- Repositorio de 311,6 GB: requiere planificar el almacenamiento si se descargan varias cuantizaciones.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/mradermacher/Inkling-2-Mini-crosscurrent-i1-GGUF
- Modelo base: https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Inkling-2-Mini-crosscurrent-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Inkling-2-Mini-crosscurrent-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del autor en GitHub: https://github.com/mradermacher
