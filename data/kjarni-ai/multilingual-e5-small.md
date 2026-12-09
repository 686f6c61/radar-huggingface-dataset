# kjarni-ai/multilingual-e5-small

## Resumen

multilingual-e5-small es un modelo de embeddings de texto desarrollado originalmente por Microsoft (intfloat) y redistribuido por kjarni-ai para su uso dentro de la libreria Kjarni. Se trata de un modelo BERT de 117,6 millones de parametros que proyecta texto a vectores densos de 384 dimensiones, con una ventana de hasta 512 tokens y cobertura de aproximadamente 100 idiomas. Su funcion principal es la similitud semantica y la busqueda semantica multilingue: permite que una consulta en un idioma recupere pasajes relevantes escritos en otro.

La relevancia de esta publicacion concreta no reside en cambios del modelo, sino en el empaquetado. Los pesos safetensors, la configuracion y el tokenizer son identicos byte a byte a los del modelo original en la revision `614241f622f53c4eeff9890bdc4f31cfecc418b3`. La diferencia es que se omiten las copias en PyTorch, ONNX y OpenVINO, y se ofrece un runtime nativo (Rust con bindings a Python, C#, C++, Go y CLI) que elimina la dependencia de Python, PyTorch u ONNX Runtime en produccion.

Es util para equipos que necesitan embeddings multilingues en entornos con restricciones de dependencias, despliegues offline o integraciones en lenguajes compilados, donde cargar un stack de Python resulta costoso o inviable. El modelo pesa unos 470 MB y se descarga en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder) |
| Parametros totales | 117.654.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aproximadamente 100 idiomas (segun model card original) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 |
| Modelo base | intfloat/multilingual-e5-small |
| Libreria de despliegue | kjarni |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de estilo BERT con 117,6 millones de parametros, que produce una representacion densa de 384 dimensiones por texto de entrada, con un maximo de 512 tokens. No es un modelo generativo: no decodifica texto, solo genera embeddings normalizados aptos para indexacion y calculo de similitud coseno.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se documentan en esta publicacion; la model card remite explicitamente a la model card original de intfloat/multilingual-e5-small para datos de entrenamiento, benchmarks y uso previsto. La innovacion practica de esta version es el empaquetado: pesos sin modificar y un runtime nativo que evita Python, PyTorch y ONNX Runtime. El prefijo `query: ` o `passage: ` forma parte del protocolo de uso del modelo E5 y debe respetarse para obtener similitudes correctas.

## Capacidades

- Generacion de embeddings de texto de 384 dimensiones, normalizados, para indexacion vectorial.
- Similitud semantica multilingue: recuperacion de pasajes relevantes en un idioma a partir de consultas en otro.
- Busqueda semantica, busqueda por palabras clave y busqueda hibrida mediante los componentes `Indexer` y `Searcher` de Kjarni.
- Procesamiento por lotes de documentos para construir indices desde una carpeta de ficheros.
- Soporte de multiples lenguajes de integracion: CLI, Python, Rust, C#, C++23 y Go.
- Ejecucion totalmente offline y local, sin servidor ni runtime de Python.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Busqueda semantica multilingue en documentacion tecnica: indexar manuales en varios idiomas y permitir que una consulta en castellano recupere fragmentos en ingles o aleman, aprovechando la alineacion cross-lingue del modelo E5.
- Atencion al cliente con base de conocimiento: comparar la pregunta del usuario con articulos de ayuda previamente embebidos y devolver los mas similares, con latencia baja gracias al tamano reducido del modelo.
- Deduplicacion y agrupacion de tickets de soporte: generar embeddings de cada ticket y agrupar por similitud coseno para detectar incidencias recurrentes.
- Clasificacion semantica de contenidos: usar los vectores como features de entrada en un clasificador ligero para categorizar noticias, resenas o correos.
- Deteccion de parafrasis y plagio: comparar pares de textos y umbralizar la similitud coseno para identificar duplicados o reformulaciones.
- Integracion en servicios compilados: desplegar el modelo dentro de un servicio en Rust, Go o C# sin arrastrar un entorno Python, util en contenedores minimos o entornos edge.
- Motor de recomendacion de articulos: embeber el catalogo y el historial de lectura del usuario para sugerir contenidos semanticamente proximos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta publicacion no incluye metricas propias y remite a la model card original de intfloat/multilingual-e5-small para los resultados de evaluacion. Los unicos datos numericos aportados son ejemplos de similitud coseno: 0,904 entre una consulta en ingles y su par en aleman, 0,901 con el par en castellano y 0,752 con un texto no relacionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en precision completa (fp32), dado el tamano del modelo (~470 MB); menor en fp16 o cuantizado, aunque no se documentan variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el modelo es lo bastante pequeno para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: runtime nativo de Kjarni (CLI, Python, Rust, C#, C++, Go); los formatos PyTorch, ONNX y OpenVINO no se incluyen en este repositorio, aunque pueden obtenerse del modelo original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| kjarni-ai/multilingual-e5-small | 117,6 M | 384 | 512 | ~100 | MIT |
| intfloat/multilingual-e5-small (original) | 117,6 M | 384 | 512 | ~100 | MIT |
| intfloat/multilingual-e5-base (original) | no disponible en esta ficha | no disponible | no disponible | ~100 | MIT |

La comparacion mas directa es con el modelo original de intfloat: pesos identicos, misma licencia y mismas capacidades; la diferencia esta en el empaquetado y el runtime. Frente a variantes de mayor tamano de la familia E5, esta version prioriza velocidad y huella de memoria a costa de capacidad de representacion. No se dispone de datos de benchmarks en la informacion proporcionada para comparar rendimiento numerico entre alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo embeddings.
- Ventana limitada a 512 tokens; textos mas largos deben truncarse o dividirse en fragmentos, lo que puede perder contexto.
- Requiere el prefijo `query: ` o `passage: ` para funcionar correctamente; omitirlo degrada la calidad de las similitudes.
- Riesgo de sesgos heredados del corpus de entrenamiento original, no documentados en esta publicacion.
- Riesgo de falsos positivos en similitud coseno con textos lexicamente parecidos pero semanticamente distintos; conviene calibrar umbrales por caso de uso.
- La licencia MIT permite uso comercial, pero la model card aclara que Kjarni y este hosting no estan afiliados ni respaldados por Microsoft (intfloat).
- Dependencia del runtime propietario de Kjarni para el empaquetado nativo; para otros stacks hay que recurrir al modelo original.
- No se documentan tipos de cuantizacion ni metricas de latencia, lo que dificulta planificar capacidad en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/multilingual-e5-small
- Modelo original: https://huggingface.co/intfloat/multilingual-e5-small
- Revision de pesos referenciada: `614241f622f53c4eeff9890bdc4f31cfecc418b3` en intfloat/multilingual-e5-small
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
