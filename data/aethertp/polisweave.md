# aethertp/PolisWeave

## Resumen

PolisWeave es una familia de transformadores pequenos especializados en la generacion de morfologia urbana vectorial. Lo desarrolla el autor independiente aethertp y se entrena desde cero sobre disposiciones urbanas de OpenStreetMap/Overture en 56 ciudades del mundo. No es un modelo de lenguaje: su dominio son coordenadas 2D cuantizadas que representan calles y edificios sobre una rejilla de 128x128, lo que lo convierte en una herramienta de investigacion sobre tokenizacion espacial vectorial y arquitecturas geometricas compactas.

La release principal, `polisweave-base-22m`, tiene 22.113.308 parametros en entrenamiento y 20.636.444 en inferencia tras descartar las cabezas auxiliares de Multi-Token Prediction. Se exporta a un ONNX INT8 de 20,73 MB que se ejecuta en navegador mediante ONNX Runtime Web, lo que permite generacion serverless en el cliente. El repositorio incluye ademas dos variantes de control entrenadas con los mismos datos: `polisweave-looped-10m` (capas recurrentes compartidas) y `polisweave-mdlm-20m` (difusion discreta enmascarada con muestreo ReMDM).

Su relevancia es doble: por un lado, documenta de forma transparente el compromiso entre generacion autorregresiva y difusion discreta sobre coordenadas; por otro, demuestra que un modelo de 20 MB puede producir layouts urbanos sinteticos coherentes en el navegador. El autor advierte explicitamente que no sirve para planificacion urbana real, ingenieria civil ni catastro, ya que las geometrias son abstracciones cuantizadas a unos 1,51 m de resolucion con colisiones de calles no nulas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con Prefix-LM, GQA 6:2, U-Net x0 skips, Value Embeddings, QK-Norm y softcap de logits FP32 (30) |
| Parametros totales | 22.113.308 en entrenamiento; 20.636.444 en inferencia (sin cabezas MTP) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencias de hasta 750 tokens generados en la demo) |
| Tipos de cuantizacion | INT8 (exportacion ONNX) |
| Idiomas soportados | en (vocabulario de 340 tokens sin lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); pesos originales no disponibles en el repo |

## Arquitectura y entrenamiento

El backbone de `polisweave-base-22m` tiene 16 capas, dimension de modelo 384, atencion GQA con 6 cabezas de consulta y 2 de clave/valor, y feed-forward de 1152 con activacion ReLU al cuadrado. Incorpora skips estilo U-Net desde la entrada, Value Embeddings, QK-Norm y un softcap de logits en FP32 fijado en 30. El objetivo de entrenamiento combina Prefix-LM (condicion bidireccional mas generacion causal) con Multi-Token Prediction de profundidad 3, cabezas que se eliminan en inferencia. La variante `looped-10m` sustituye el backbone por 2 capas de preludio, 4 capas compartidas repetidas 3 veces con embeddings de paso y 2 capas de coda (16 capas efectivas, 10.406.787 parametros de inferencia). La variante `mdlm-20m` reutiliza el backbone de 16 capas sin MTP y se entrena con difusion discreta enmascarada de tiempo continuo (SUBS, `1/(t+0.05)`) y muestreo ReMDM con 48 pasos y `remask=0.12`.

Los datos proceden de Overture Maps Release `2026-11-18.0`, con consultas espaciales STAC sobre 56 nucleos urbanos de entre 4,5 y 9,0 km, proyectados a UTM local y troceados en parches de 192x192 m con stride de 144 m. El filtrado exige al menos 2 trazados de calle, 5 edificios, longitud total de calle de 120 m o mas y un BCR entre 0,03 y 0,78. Las calles se fusionan topologicamente en cruces de grado 2 con angulos de giro de hasta 35 grados y se simplifican con Douglas-Peucker (epsilon 1,2 m); los edificios se simplifican con epsilon 0,8 m. El conjunto final son 80.162 parches y 314.475.790 tokens de entrenamiento. Para evitar fuga espacial se usa un macro-ajedrezado 2x2 en 51 ciudades (85/7,5/7,5 por ciento) y se reservan 5 ciudades completas como split zero-shot: bursa, lisbon, bologna, kyoto y chicago. Las secuencias se empaquetan con 8 simetrias diedrales D4 y 4 tareas interactivas: 30 por ciento incondicional, 25 por ciento transferencia de estilo con 2 referencias, 25 por ciento relleno urbano y 20 por ciento calles a edificios. El vocabulario de 340 tokens separa rangos de ID para X e Y, lo que habilita una mascara gramatical de estados finitos determinista durante la inferencia.

## Capacidades

- Generacion de layouts urbanos vectoriales: calles de 4 clases (arterial, calle, callejon, sendero) y edificios de 5 clases de altura/tipo.
- Generacion incondicional por ciudad: el token de ciudad condiciona el estilo morfologico.
- Transferencia de estilo en contexto con 2 parches de referencia.
- Relleno urbano (infilling) de regiones parciales del parche.
- Traduccion de calles a edificios como tarea condicionada.
- Generacion con mascara gramatical de estados finitos que garantiza la estructura de tokens X/Y.
- Inferencia con KV-cache en CPU mediante ONNX Runtime.
- Ejecucion en navegador con ONNX Runtime Web, sin servidor.
- No soporta tool calling, agentes, vision, audio ni razonamiento en lenguaje natural.

## Casos de uso

- Investigacion sobre tokenizacion espacial vectorial: comparar como distintos esquemas de cuantizacion de coordenadas afectan a la coherencia geometrica de los layouts generados.
- Estudio de compromisos arquitectonicos: el repositorio incluye tres variantes (autorregresiva, looped y difusion discreta) entrenadas con los mismos datos y pasos, lo que permite comparaciones controladas de parametros, calidad y colisiones.
- Demos interactivas en navegador: el ONNX INT8 de 20,73 MB se ejecuta en el cliente con ONNX Runtime Web, util para prototipos de visualizacion urbana sin infraestructura de servidor.
- Generacion de datos sinteticos para aumento de datasets: producir parches urbanos sinteticos etiquetados por clase de calle y edificio para preentrenar modelos de vision geoespacial.
- Docencia y divulgacion: ilustrar de forma tangible las diferencias entre decodificacion autorregresiva y difusion discreta sobre un dominio geometrico acotado.
- Pruebas de evaluacion zero-shot: el split de 5 ciudades retenidas permite medir generalizacion a morfologias no vistas.
- Benchmarking de eficiencia en el borde: medir latencia y throughput de un transformer de 20 MB en CPU y en navegador como referencia para despliegues edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no opera sobre tareas de lenguaje. La model card reporta unicamente salidas medidas de la demo ONNX INT8 en CPU con semilla 42, temperatura 0,75 y top-p 0,90, con 750 tokens generados por ciudad:

| Ciudad | Tokens generados | Trazos de calle | Edificios |
|---|---:|---:|---:|
| istanbul_historic | 750 | 47 | 39 |
| paris | 750 | 97 | 4 |
| manhattan | 750 | 20 | 50 |
| tokyo | 750 | 26 | 57 |

La model card indica ademas que la variante de difusion presenta colisiones de coordenadas en muestreo paralelo, sin cuantificar.

## Requisitos de hardware

- VRAM estimada: el modelo INT8 ocupa 20,73 MB en disco; la inferencia en CPU no requiere GPU.
- GPU recomendadas: no disponibles; el autor documenta ejecucion en CPU con `onnxruntime` y en navegador con ONNX Runtime Web.
- Cabe en cualquier GPU consumer e incluso en CPU y en el navegador; no se han publicado requisitos de VRAM para las variantes en FP32.
- Opciones de despliegue: ONNX Runtime (CPU), ONNX Runtime Web (navegador). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el numero de tokens generados (750) por muestra.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de morfologia urbana vectorial con parametros, contexto y licencia equiparables.

## Limitaciones y advertencias

- No apto para planificacion urbana real, arquitectura, ingenieria civil, navegacion ni levantamientos catastrales o de propiedad, segun el propio autor.
- Los layouts generados son abstracciones sinteticas cuantizadas a unos 1,51 m de resolucion, con colisiones de calles no nulas y geometrias simplificadas.
- La variante de difusion (`mdlm-20m`) presenta colisiones de coordenadas en el muestreo paralelo, reconocidas en la model card.
- Solo soporta ingles como idioma declarado y su vocabulario no contiene lenguaje natural; no hay capacidades multilingues ni de texto libre.
- Riesgo de sesgo geografico: el entrenamiento cubre 56 nucleos urbanos, con 5 ciudades retenidas para zero-shot; la morfologia de otras regiones puede quedar fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo de investigacion el autor no garantiza idoneidad para produccion.
- El repositorio es de 0,1 GB y no incluye pesos originales en FP32, solo la exportacion ONNX INT8.
- Descargas y likes nulos en el momento de la consulta; no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aethertp/PolisWeave
- Demo interactiva en navegador: https://aether-xml.github.io/PolisWeave/
- Codigo fuente: https://github.com/Aether-xml/PolisWeave
- Dataset: https://huggingface.co/datasets/aethertp/polisweave-data
