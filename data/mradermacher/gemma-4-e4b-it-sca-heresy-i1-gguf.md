# mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF

## Resumen

`mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo `MuXodious/gemma-4-E4B-it-SCA-heresy`, una variante "abliterated"/"decensored" de Gemma 4 E4B en su version instruct. El trabajo de cuantizacion lo firma mradermacher, autor habitual de repositorios GGUF en Hugging Face, y utiliza cuantizacion con matriz de importancia (imatrix) generada con el metodo i1, lo que permite obtener pesos de baja precision con menor perdida de perplejidad que las cuantizaciones estaticas equivalentes.

El modelo base pesa 7.463.013.674 parametros segun los metadatos del Hub, lo que situa al modelo alrededor de los 7.500 millones de parametros, aunque la nomenclatura "E4B" del nombre sugiere una arquitectura con parametros efectivos reducidos. El repositorio ocupa 111,0 GB e incluye 27 variantes GGUF desde IQ1_S (3,4 GB) hasta Q6_K (6,3 GB), ademas del fichero imatrix. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google, lo que introduce una discrepancia relevante para uso comercial.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo tipo Gemma 4 en hardware de consumo mediante llama.cpp u Ollama; por otro, al tratarse de una variante "uncensored"/"abliterated", interesa a quienes necesitan reducir los rechazos del modelo en tareas de red teaming, generacion creativa sin filtros o investigacion sobre alineacion. Es, ademas, un modelo de vision segun la model card, con ficheros mmproj alojados en el repositorio estatico hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4; detalles de arquitectura no especificados en la informacion) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, ademas de fichero imatrix |
| Idiomas soportados | en (solo ingles, segun la model card) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizado); repositorio estatico hermano con mmproj para vision |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre "gemma-4-E4B-it" indica que deriva de la familia Gemma 4 de Google en variante instruct y con nomenclatura "E4B", pero no se especifican numero de capas, dimensiones de atencion, tipo de atencion (global/local, sliding window) ni si emplea mezcla de expertos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta ficha no esta en el entrenamiento sino en el postprocesado: el modelo base ha sido sometido a una tecnica de "abliteration" (eliminacion o supresion de direcciones de rechazo en el espacio de activaciones) que da lugar a la variante "heresy" y a las etiquetas "uncensored", "decensored" y "abliterated". Sobre ese modelo, mradermacher aplica cuantizacion GGUF con imatrix (metodo i1), que calibra la importancia de cada tensor con un corpus de calibracion para asignar bits de forma no uniforme. Esto explica que las variantes IQ de baja precision (por ejemplo IQ3_S, 4,7 GB) superen en calidad a cuantizaciones K clasicas de tamano similar, segun las notas del propio autor.

## Capacidades

- Generacion de texto conversacional en ingles, con formato instruct (etiquetas de chat de la familia Gemma).
- Razonamiento y respuesta multi-turno, orientado a casos de uso conversacionales.
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico hermano.
- Comportamiento "uncensored"/"abliterated": menor tendencia a rechazar peticiones que el modelo Gemma original, lo que amplia el rango de respuestas generadas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema transformers/GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Inferencia local en equipos de consumo: con las variantes Q4_K_M (5,4 GB) o Q4_K_S (5,3 GB) el modelo cabe en GPUs de 8 GB de VRAM, lo que permite ejecutar un modelo de ~7.500 millones de parametros en un portatil con RTX 4060 o similar mediante llama.cpp u Ollama.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar como cambia la tasa de rechazo y la calidad de respuesta al eliminar direcciones de rechazo, comparando contra el Gemma 4 original en el mismo prompt set.
- Red teaming y evaluacion de robustez: util para generar respuestas sin filtros en pruebas controladas de seguridad de LLM, midiendo la eficacia de los clasificadores de contenido propios frente a un modelo menos restrictivo.
- Generacion creativa sin censura editorial: escritura de ficcion, guiones o dialogos donde el modelo original tiende a rechazar contenido sensible, con la advertencia de que la salida requiere revision humana.
- Prototipado de asistentes conversacionales en ingles: el formato instruct y la ventana de contexto (no disponible) permiten construir chatbots de soporte o tutoria en un unico equipo sin depender de API externas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en GGUF, los datos no salen del equipo, lo que encaja en escenarios de analisis de documentos o conversaciones internas en ingles.
- Vision por computador asistida: si se descarga el mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto para tareas de descripcion o extraccion de informacion, siempre que el backend GGUF soporte multimodalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,4 GB (IQ1_S) y 6,3 GB (Q6_K) solo para pesos; anadir 1-2 GB para la cache KV y overhead del runtime, por lo que el rango practico va de ~4,5 GB a ~8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para las cuantizaciones Q4/Q5; A100 o H100 no son necesarias para este tamano y solo tendrian sentido en despliegues con muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_M o Q4_K_S; en tarjetas de 6 GB con IQ3_S o Q3_K_M; en 4 GB solo con IQ2/IQ1, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y cualquier runtime que consuma GGUF; tambien es posible usar los ficheros GGUF con backends compatibles con endpoints. El modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del backend, la cuantizacion y la GPU. Como referencia cualitativa, las variantes Q4_K_M y Q4_0 se marcan como "fast" en la tabla del autor, mientras que las IQ1/IQ2 son de baja calidad y no recomendadas para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF | 7.463.013.674 | no disponible | apache-2.0 (con license_link a Gemma 4) | GGUF i1 (27 variantes) | Variante abliterated/uncensored con imatrix; solo ingles |
| mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF | mismos pesos base | no disponible | apache-2.0 | GGUF estatico | Repositorio hermano con cuantizaciones estaticas y mmproj para vision |
| MuXodious/gemma-4-E4B-it-SCA-heresy | 7.463.013.674 | no disponible | apache-2.0 | safetensors/transformers | Modelo base sin cuantizar del que derivan ambas colecciones GGUF |
| Gemma 4 E4B-it original (familia Gemma 4) | ~7.500 millones (segun nomenclatura) | no disponible | licencia Gemma 4 de Google | safetensors, GGUF | Version oficial con filtros de seguridad activos; no abliterated |

## Limitaciones y advertencias

- La variante "abliterated"/"uncensored" reduce los rechazos del modelo, lo que implica mayor probabilidad de generar contenido sensible, sesgado o potencialmente danino; no es apta para despliegues orientados al publico sin una capa de moderacion propia.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado y probablemente sea inferior al de modelos multilingues.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; esta discrepancia debe resolverse antes de un uso comercial, ya que la licencia de Gemma impone condiciones adicionales (uso prohibido, atribucion, politicas de uso aceptable).
- Riesgo de alucinacion inherente a un modelo de ~7.500 millones de parametros; no se han publicado benchmarks que permitan acotarlo.
- Las cuantizaciones IQ1 e IQ2 (3,4-3,9 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate" y no son recomendables para produccion.
- El repositorio ocupa 111,0 GB por incluir 27 variantes; conviene descargar solo la cuantizacion necesaria.
- No se dispone de informacion sobre tool calling, soporte de agentes ni contexto maximo, por lo que no deben asumirse estas capacidades sin validacion previa.
- El modelo es de vision, pero los ficheros mmproj no estan en este repositorio sino en el estatico hermano; sin ellos, el pipeline multimodal no funciona.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/gemma-4-E4B-it-SCA-heresy
- Repositorio estatico hermano (cuantizaciones estaticas y mmproj): https://huggingface.co/mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#gemma-4-E4B-it-SCA-heresy-i1-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
