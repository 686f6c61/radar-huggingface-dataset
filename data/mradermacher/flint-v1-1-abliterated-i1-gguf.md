# mradermacher/Flint-v1.1-abliterated-i1-GGUF

## Resumen

Flint-v1.1-abliterated-i1-GGUF es la version cuantizada en formato GGUF del modelo orcarouter/Flint-v1.1-abliterated, una variante "abliterated" (con las capas de rechazo eliminadas) del modelo Flint v1.1. La cuantizacion la realiza mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad de inferencia local, usando el metodo i1 (imatrix) que emplea un fichero de matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 39.785.287.456 parametros totales (aproximadamente 39,8 mil millones), orientado a razonamiento, generacion de codigo, uso agentico y conversacion. Esta disenado para ingles y chino, y se distribuye bajo licencia Apache 2.0. La variante "abliterated" implica que se han modificado los pesos para reducir los comportamientos de rechazo, lo que lo hace relevante para casos de red-teaming y evaluacion de seguridad, pero tambien conlleva riesgos de uso.

La relevancia de esta ficha radica en que ofrece un conjunto amplio de cuantizaciones (desde IQ1_S de 8,3 GB hasta Q6_K de 32,8 GB) que permiten ejecutar un modelo MoE de casi 40 mil millones de parametros en hardware de consumo, algo imposible con los pesos en precision completa. El repositorio ocupa 421,4 GB e incluye todas las variantes de cuantizacion generadas con imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 39.785.287.456 (aproximadamente 39,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Flint-v1.1-abliterated es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas de la model card. El numero total de parametros es de 39.785.287.456, aunque no se especifica en la informacion disponible cuantos parametros se activan por token ni cuantos expertos contiene la red. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion concreta es la cuantizacion con imatrix (i1), que utiliza un fichero de matriz de importancia generado a partir de datos de calibracion para ponderar mejor los pesos durante la cuantizacion. Segun la model card, este metodo produce cuantizaciones de mayor calidad que las estaticas equivalentes, especialmente en rangos bajos (IQ2, IQ3). El autor incluye una tabla comparativa de tamanos y notas de calidad para cada variante, y advierte de que las cuantizaciones por debajo de Q2_K son de calidad muy baja y solo recomendables en situaciones de extrema limitacion de memoria. La variante "abliterated" del modelo base implica una modificacion de los pesos orientada a eliminar las respuestas de rechazo, un proceso habitual en la comunidad de red-teaming.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento (etiquetado como "reasoning" en la model card).
- Generacion de codigo (etiquetado como "coding").
- Uso agentico y razonamiento multi-paso (etiquetado como "agentic").
- Capacidades de red-teaming y evaluacion de seguridad, gracias a la variante abliterated que reduce los rechazos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y red-teaming: la variante abliterated permite a los equipos de seguridad probar la robustez de filtros y salvaguardas externas, ya que el modelo no incorpora rechazos internos y expone comportamientos que otros modelos ocultan.
- Generacion de codigo en local: con cuantizaciones Q4_K_M (24,3 GB) o Q5_K_M (28,4 GB) se puede integrar en entornos de desarrollo sin conexion, usando llama.cpp u Ollama, para autocompletado y generacion de funciones en ingles.
- Asistente conversacional en ingles y chino: el soporte bilingue permite desplegar un chatbot para atencion al cliente en mercados angloparlantes y sinofonos, con cuantizaciones IQ4_XS (21,4 GB) que caben en GPUs de 24 GB.
- Razonamiento multi-paso y flujos agenticos: la etiqueta "agentic" sugiere uso en pipelines que requieren planificacion y ejecucion de pasos encadenados, aunque la ausencia de datos sobre tool calling obliga a validar esta capacidad empiricamente.
- Investigacion sobre alineacion y sesgos: al carecer de capas de rechazo, el modelo sirve para estudiar como se distribuyen los sesgos y comportamientos no filtrados en modelos MoE de gran tamano.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_M (13,2 GB) o Q3_K_M (19,2 GB) permiten ejecutar el modelo en GPUs de 16-24 GB, algo inviable con los pesos completos, para tareas de generacion de texto y experimentacion.
- Fine-tuning y destilacion: las cuantizaciones de mayor calidad (Q6_K, 32,8 GB) pueden servir como referencia para comparar el impacto de la cuantizacion en tareas especificas antes de decidir una variante para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, mas overhead de contexto y cache KV): IQ1_S 8,3 GB; IQ2_M 13,2 GB; IQ3_M 17,6 GB; IQ4_XS 21,4 GB; Q4_K_M 24,3 GB; Q5_K_M 28,4 GB; Q6_K 32,8 GB.
- GPU recomendadas: para Q4_K_M o superiores, GPUs de 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100). Para IQ2_M o IQ3_M, GPUs de 16-24 GB (RTX 4080, RTX 4090, A10G).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q4_K_M; en GPUs de 16 GB con IQ2_M o IQ3_XXS, con posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, pero esta publicacion es exclusivamente GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-i1-GGUF (este) | 39,8 mil millones (MoE) | no disponible | Apache 2.0 | GGUF (i1) | Variante abliterated, cuantizaciones desde 8,3 GB |
| Flint-v1.1-abliterated (base) | 39,8 mil millones (MoE) | no disponible | Apache 2.0 | safetensors | Pesos completos, sin cuantizar |
| Flint-v1.1-abliterated-GGUF (estatico) | 39,8 mil millones (MoE) | no disponible | Apache 2.0 | GGUF (estatico) | Mismo modelo con cuantizaciones estaticas, menor calidad en rangos bajos |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina los rechazos internos, por lo que el modelo puede generar contenido danino, ofensivo o inseguro sin filtros propios; es imprescindible anadir salvaguardas externas en produccion.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones de baja precision (IQ1, IQ2, Q2_K), que la propia model card califica de "calidad muy baja" o "para desesperados".
- Soporte limitado a ingles y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated puede incumplir politicas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.
- No se dispone de informacion sobre la longitud de contexto, los parametros activos ni el proceso de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- El repositorio ocupa 421,4 GB; la descarga de todas las variantes no es practica y conviene seleccionar solo la cuantizacion necesaria.
- No hay datos de benchmarks que permitan comparar su calidad con modelos similares; la evaluacion debe hacerse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Flint-v1.1-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/orcarouter/Flint-v1.1-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Flint-v1.1-abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Flint-v1.1-abliterated-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
