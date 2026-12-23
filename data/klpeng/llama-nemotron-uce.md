# klpeng/llama-nemotron-uce

## Resumen

Llama Nemotron UCE es un codificador de conceptos universales (Universal Concept Encoder, UCE) derivado de `nvidia/llama-embed-nemotron-8b`, publicado por el usuario klpeng en Hugging Face. Su funcion no es generar texto, sino proyectar cada documento en un vector binario disperso sobre un vocabulario cerrado de 64.735 conceptos con etiquetas en lenguaje natural (por ejemplo, "Healthcare and medical topics" o "Graph coloring and chromatic properties"). El resultado es una matriz CSR de SciPy con una fila por texto y como maximo 128 entradas no nulas por fila.

El modelo resuelve un problema concreto de analisis de datos no estructurados: convertir corpus de texto libre en conjuntos de datos estructurados y anotados con conceptos reutilizables, sin necesidad de definir taxonomias ad hoc ni de entrenar clasificadores por tarea. Es relevante porque combina un backbone de embeddings de 8.000 millones de parametros con una cabeza de conceptos fija, lo que permite hacer analisis de prevalencia, recuperacion de ejemplos por concepto y segmentacion semantica de corpus a escala.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos del repositorio; varios datos tecnicos (idiomas, benchmarks, cuantizaciones) no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer de embeddings (derivado de nvidia/llama-embed-nemotron-8b) con cabeza de proyeccion a 64.735 conceptos y salida binaria dispersa |
| Parametros totales | 8B en el backbone (float16 en la configuracion de referencia); parametros de la cabeza no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo describe ejecucion en float16 y en CPU) |
| Idiomas soportados | no disponible |
| Licencia | customized-nscl-v1 (licencia personalizada, enlazada como LICENSE en el repo) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Dimension de salida | 64.735 columnas, maximo 128 entradas no nulas por fila |
| Umbral de activacion | sigmoide estrictamente mayor que 0,91293 |
| Modelo base | nvidia/llama-embed-nemotron-8b |
| Dependencias de referencia | Linux, Python 3.10, CUDA 11.8, torch 2.7.1, huggingface-hub 0.36.0, pandas, pyarrow |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de embeddings `nvidia/llama-embed-nemotron-8b` y anade una cabeza que proyecta la representacion del texto sobre un diccionario de 64.735 conceptos etiquetados en lenguaje natural, organizados en categorias (la model card distingue, por ejemplo, la categoria "semantic" frente a otras). La inferencia aplica una sigmoide sobre los logits de concepto, retiene los 128 logits mas altos y marca como activo todo concepto cuya puntuacion supere estrictamente el umbral 0,91293. La salida es una matriz CSR de SciPy con una fila por documento.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion de decodificacion especulativa ni atencion lineal. La innovacion principal del enfoque UCE es la propia formulacion: en lugar de generar embeddings densos que requieren comparacion por similitud coseno, el modelo produce etiquetas de concepto interpretables y directamente agregables, lo que permite calcular prevalencias por concepto sobre un corpus completo.

## Capacidades

- Proyeccion de texto a un vector binario disperso sobre 64.735 conceptos con etiquetas en lenguaje natural.
- Anotacion automatica de corpus no estructurados para convertirlos en datasets estructurados.
- Calculo de prevalencia de conceptos: fraccion de documentos cuyo score supera el umbral de corte.
- Recuperacion de los ejemplos con mayor puntuacion para un concepto dado (ranking por score).
- Filtrado por categoria de concepto (por ejemplo, restringir el analisis a la categoria "semantic").
- Salida en dos modos: `encode(texts, binary=False)` devuelve scores continuos y `encode(texts)` devuelve decisiones binarias.
- Procesamiento por lotes de listas de documentos, con ejecucion en GPU CUDA o en CPU.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Analisis de opinion publica en redes sociales: codificar un corpus de tuits (la model card usa 1.000 tuits de PoliticalTweets) y calcular la prevalencia de conceptos como "Government and public-policy discourse" (34,2%) o "Healthcare and medical topics" (7,1%) para medir la agenda tematica sin anotacion manual.
- Monitorizacion de tendencias legislativas: agrupar documentos parlamentarios o notas de prensa por conceptos como "Legislation and laws" o "Senates and their roles" y detectar cambios de prevalencia a lo largo del tiempo.
- Construccion de datasets etiquetados para entrenar clasificadores supervisados: usar la salida binaria del UCE como etiquetado debil sobre grandes volumenes de texto y reducir el coste de anotacion humana.
- Recuperacion de evidencia por concepto: dado un concepto de interes (por ejemplo, ID 14948, "Recommendations for improving systems or addressing policy gaps"), recuperar los documentos con score mas alto para revision humana.
- Segmentacion de corpus documentales en dominios: clasificar articulos, informes o tickets por categorias semanticas antes de enrutarlos a equipos o pipelines especificos.
- Analisis de discurso en investigacion social: cuantificar la presencia de marcos tematicos (salud, defensa, politica exterior) en corpus historicos o comparativos entre fuentes.
- Filtrado previo en pipelines de datos: descartar o priorizar documentos segun su pertenencia a un conjunto de conceptos relevantes antes de pasarlos a un modelo generativo, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de prevalencias sobre una muestra de 1.000 tuits (por ejemplo, "Twitter and its use" con 550 tuits y 55,0% de prevalencia; "Government and public-policy discourse" con 342 tuits y 34,2%), pero se trata de una demostracion cualitativa del uso del modelo, no de una evaluacion comparativa frente a otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que hay que reservar memoria para un backbone de 8B en float16, la cabeza y los tensores intermedios; no se da una cifra exacta de VRAM. Como referencia, un backbone de 8B en float16 ocupa aproximadamente 16 GB solo en pesos, por lo que se recomienda una GPU con al menos 24 GB para dejar margen a la cabeza y a los tensores intermedios.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo de referencia usa CUDA. Por tamano, encajan A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB, con margen ajustado).
- Ejecucion en CPU: la model card indica que solo los pesos del backbone en CPU requieren aproximadamente 32 GB de memoria, y que para CPU hay que sustituir `cu118` por `cpu` en la URL de instalacion de PyTorch y usar `device="cpu"`.
- Opciones de despliegue: el paquete `uce_nemotron` con la clase `UCENemotron.from_pretrained(".", device=...)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama Nemotron UCE (klpeng) | 8B (backbone) | no disponible | Vector binario disperso sobre 64.735 conceptos | customized-nscl-v1 | Hugging Face, 49 descargas, 3 likes |
| nvidia/llama-embed-nemotron-8b | 8B | no disponible | Embedding denso | no disponible en esta ficha | Modelo base en Hugging Face |
| Codificadores de conceptos alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros codificadores de conceptos comparables con datos verificables. La diferencia clave frente al modelo base es la salida: densa y continua en `llama-embed-nemotron-8b`, binaria y dispersa sobre un vocabulario fijo de conceptos en el UCE.

## Limitaciones y advertencias

- Los scores son no calibrados y pueden variar cerca del umbral de corte (0,91293); la model card lo advierte explicitamente, por lo que decisiones binarias en la frontera deben tratarse con cautela.
- Solo se retienen los 128 logits mas altos por documento; conceptos con puntuacion relevante fuera de ese top-128 no apareceran en la salida.
- La salida es un vector binario sobre un vocabulario cerrado de 64.735 conceptos: no cubre conceptos fuera de ese diccionario y no permite anadir categorias nuevas sin reentrenar la cabeza.
- No es un modelo generativo: no sirve para generacion de texto, razonamiento, codigo ni agentes.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin evaluacion.
- Licencia personalizada `customized-nscl-v1`: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones no se detallan en la model card.
- El modelo deriva de `nvidia/llama-embed-nemotron-8b`, por lo que pueden aplicar restricciones adicionales heredadas del modelo base.
- Repositorio con muy poca traccion (49 descargas, 3 likes) y sin pipeline declarado en Hugging Face: no hay evidencia publica de validacion en produccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klpeng/llama-nemotron-uce
- Modelo base: https://huggingface.co/nvidia/llama-embed-nemotron-8b
- Pagina del proyecto UCE: https://kennypeng.me/uce
- Dataset de ejemplo (PoliticalTweets): https://huggingface.co/datasets/Jacobvs/PoliticalTweets
- Licencia: archivo LICENSE dentro del repositorio del modelo
