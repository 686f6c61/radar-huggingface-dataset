# mradermacher/Cyberdonia-24B-v15-i1-GGUF

## Resumen

Cyberdonia-24B-v15-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo Cyberdonia-24B-v15, publicada por mradermacher. El modelo original pertenece a 24B-Suite y tiene 23.572.403.200 parametros (unos 23,6 B), por lo que se trata de un modelo denso de gran tamano orientado a generacion de texto conversacional en ingles.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de ~24 B en hardware de consumo mediante cuantizacion de 1 a 6 bits, con 23 variantes de cuantizacion que abarcan desde 5,4 GB (IQ1_S) hasta 19,4 GB (Q6_K). Las cuantizaciones i1 emplean una matriz de importancia (imatrix) generada por el autor para reducir la perdida de calidad en niveles bajos de bits, lo que resulta especialmente util en modelos de este tamano donde Q4_K_M ocupa unos 14,4 GB.

La model card no documenta arquitectura interna, longitud de contexto, datos de entrenamiento, licencia ni benchmarks. Los metadatos del Hub solo indican `transformers`, `gguf`, idioma `en`, etiqueta `conversational` y modelo base `24B-Suite/Cyberdonia-24B-v15`. La fecha de creacion del repositorio es el 24 de diciembre de 2026 y acumula 5.108 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no confirmado en la model card; inferido del nombre 24B y el formato GGUF) |
| Parametros totales | 23.572.403.200 (~23,6 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K. Tambien se ofrece el fichero imatrix.gguf (0,1 GB) y cuantizaciones estaticas en el repo Cyberdonia-24B-v15-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en formato compatible con transformers |

## Arquitectura y entrenamiento

No se han publicado detalles en la informacion disponible sobre el numero de capas, dimension del modelo, mecanismo de atencion (completa, GQA, sliding window) ni funcion de activacion. El recuento de parametros (23,57 B) y la ausencia de etiqueta MoE apuntan a un transformer denso de aproximadamente 24 B de parametros. El pipeline declarado en el Hub es `text-generation` con etiqueta `conversational`, y la model card no contiene seccion de arquitectura ni de proceso de entrenamiento.

Respecto al proceso de cuantizacion, mradermacher indica en la model card las etiquetas internas `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que significa que las cuantizaciones se generaron a partir de los tensores en formato Hugging Face del modelo base y que se aplico cuantizacion por tensor de salida. Las variantes `i1` usan un fichero imatrix aportado en el repositorio para calibrar la cuantizacion de forma ponderada. No hay informacion sobre RLHF, DPO ni datos de entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline y la etiqueta `conversational` del Hub.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- Ejecucion en transformers tanto con los pesos GGUF como, presumiblemente, con el modelo base original.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso (campo `pipeline` no disponible en el repo cuantizado).
- No se documentan capacidades de codigo, matematicas, vision, audio ni modo de razonamiento explicito.
- Multilingue: no; unicamente ingles.
- Capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 24 GB: cargar la cuantizacion Q4_K_M (14,4 GB) o Q5_K_M (16,9 GB) en una RTX 4090 o RTX 3090 permite ejecutar un modelo de ~24 B completamente en VRAM. Es el caso de uso principal de esta publicacion, ya que el modelo base sin cuantizar requeriria aproximadamente 47 GB en fp16.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` y el formato GGUF permiten integrar el modelo en aplicaciones de chat mediante llama.cpp, Ollama o servidores compatibles con la API de OpenAI. La ausencia de informacion sobre contexto impide garantizar conversaciones de mas de unos miles de tokens.
- Experimentacion en portatiles con GPU de 8-12 GB: las cuantizaciones i1-Q3_M (10,8 GB) o i1-IQ3_S (10,5 GB) permiten ejecutar el modelo con calidad degradada de forma controlada gracias al calibrado imatrix, algo que las cuantizaciones estaticas Q2/Q3 consiguen con mayor perdida.
- Servidores de bajo presupuesto en CPU: con la variante i1-Q2_K (9,0 GB) o i1-IQ2_M (8,2 GB) y llama.cpp en CPU se puede servir el modelo en entornos sin GPU; el coste es una perdida de calidad significativa.
- Evaluacion comparativa de cuantizaciones: las 23 variantes del repo permiten medir en un mismo modelo la degradacion por nivel de bits y decidir el compromiso entre tamano en disco y calidad para cada aplicacion.
- Investigacion sobre cuantizacion: el fichero imatrix.gguf incluido permite a terceros generar cuantizaciones propias o reproducir las de mradermacher, util para estudiar el impacto del calibrado en modelos de ~24 B.
- Despliegue en entornos con GPU con memoria limitada frente a fp16: en una A100 de 40 GB caben las variantes Q6_K (19,4 GB) sobradamente, dejando espacio para batch grande y KV cache; en una H100 de 80 GB se puede tambien ejecutar el modelo base en bf16 si se desea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repo cuantizado ni los metadatos del Hub incluyen tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, mas KV cache y overhead): IQ1_S ~5,4 GB; IQ2_M ~8,2 GB; Q3_K_M ~11,6 GB; Q4_K_M ~14,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB. A estos valores hay que anadir entre 1 y 4 GB segun la longitud de contexto y el tamano de batch.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para todas las cuantizaciones con contexto amplio; RTX 4090 (24 GB) o RTX 3090 (24 GB) para hasta Q6_K; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M o IQ4_XS; RTX 3070/3060 de 8-12 GB solo con cuantizaciones IQ2 o Q3.
- Cabe en GPU de consumo: si en RTX 4090, 3090 y 4080; de forma justa en GPU de 16 GB con Q4_K_M y contexto moderado; en GPU de 12 GB solo con IQ2_XS/IQ2_S o i1-Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, cada framework que cargue GGUF (por ejemplo, servidores compatibles con API OpenAI segun la etiqueta `endpoints_compatible`), vLLM con soporte GGUF y TGI. El uso indicado por el autor en la model card es GGUF con llama.cpp.
- Latencia y throughput estimados: no disponible. Dependera de la GPU, la cuantizacion y la longitud de contexto; no hay mediciones publicadas.

## Comparativa con modelos similares

No se conoce con detalle la arquitectura del modelo base ni hay benchmarks publicados, por lo que no es posible comparar rendimiento. En cuanto a parametros, contexto y disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyberdonia-24B-v15-i1-GGUF | 23,6 B | no disponible | no disponible | GGUF en Hugging Face (mradermacher) |
| Cyberdonia-24B-v15 (base) | 23,6 B | no disponible | no disponible | Hugging Face (24B-Suite) |
| Cyberdonia-24B-v15-GGUF (estaticas) | 23,6 B | no disponible | no disponible | GGUF en Hugging Face (mradermacher) |
| Alternativas de ~24 B | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada dentro del ecosistema de este modelo es entre cuantizaciones i1 (calibradas con imatrix) y las estaticas del repo `Cyberdonia-24B-v15-GGUF`, donde la model card recomienda IQ-quants sobre no-IQ de tamano similar. No hay informacion sobre otros modelos de la misma categoria para comparar rendimiento o calidad.

## Limitaciones y advertencias

- Licencia no disponible: el uso comercial, la redistribucion y la modificacion no pueden verificarse con la informacion publicada. Es imprescindible consultar la licencia del modelo base `24B-Suite/Cyberdonia-24B-v15` antes de cualquier uso en produccion.
- Solo ingles: no se documenta soporte multilingue; el uso en castellano u otros idiomas producira calidad inferior o errores.
- Longitud de contexto no disponible: no se puede planificar aplicaciones que requieran ventanas largas sin verificar la configuracion del modelo base.
- Las cuantizaciones de menos de 4 bits (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S) degradan notablemente la calidad; el propio autor las califica como "for the desperate" o "mostly desperate". En produccion conviene usar Q4_K_M o superior.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni datos de evaluacion publicados, por lo que no es posible estimar la fiabilidad factual del modelo.
- Sesgos conocidos: no disponibles en la informacion publicada.
- La informacion sobre arquitectura, contexto y entrenamiento es escasa, lo que dificulta auditar el modelo para casos de uso regulados.
- El tamano total del repositorio es de 253,6 GB debido a las 23 variantes de cuantizacion; descargar solo el fichero GGUF necesario y no el repo completo.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Cyberdonia-24B-v15-i1-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v15
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Cyberdonia-24B-v15-GGUF
- Listado de ficheros del modelo: https://hf.tst.eu/model#Cyberdonia-24B-v15-i1-GGUF
- Preguntas frecuentes y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de calidades de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
