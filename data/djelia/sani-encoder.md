# djelia/sani-encoder

## Resumen

Sani Encoder es un modelo de codificacion de texto especializado en bambara (bamanankan) y frances, desarrollado por djelia y publicado en Hugging Face bajo la arquitectura `sani_encoder` (con codigo personalizado, no integrada en `transformers` de forma nativa). Se trata de un text encoder orientado a extraccion de caracteristicas: su salida son representaciones vectoriales (embeddings), no texto generado. Con aproximadamente 32,3 millones de parametros y un repositorio de unos 0,1 GB, es un modelo compacto pensado para servir como base de sistemas de recuperacion, clasificacion o busqueda semantica en un contexto linguistico poco cubierto por los modelos multilingues generalistas.

Su tesis tecnica es la invariancia ortografica a nivel de bytes: la ortografia del bambara no esta totalmente estandarizada (variantes con o sin diacriticos, distintas convenciones de transcripcion, mezcla con frances en la misma frase), de modo que un tokenizador y encoder convencionales penalizan formas superficialmente distintas de la misma palabra. Sani Encoder ataca ese problema codificando a nivel de byte y admitiendo cambios de codigo (code-switching) bambara-frances en la misma entrada.

Es relevante ahora porque los modelos de embeddings disponibles para lenguas africanas de bajos recursos son escasos y los modelos multilingues dominantes suelen degradarse con ortografias variables y con texto mixto. Sani Encoder publica 32 millones de parametros, licencia Apache 2.0 y acceso restringido (gated), lo que permite integrarlo en pipelines de tamano reducido sin incurrir en costes de inferencia propios de modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `sani_encoder` (transformer de codificacion con tokenizacion a nivel de byte y `custom_code` en `transformers`) |
| Parametros totales | 32.295.424 (aprox. 32,3 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como cuantizaciones prepublicadas; el modelo es compatible conceptualmente con INT8/FP16 al publicarse en safetensors, pero no hay variantes GGUF, GPTQ ni AWQ publicadas |
| Idiomas soportados | bambara (bm / bamanankan) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`, requiere cargar `custom_code` con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Sani Encoder es un encoder de texto con arquitectura declarada `sani_encoder`, implementada mediante codigo personalizado y no mediante una clase estandar de `transformers`. El diseno se apoya en dos decisiones tecnicas explicitas en las etiquetas del modelo: representacion a nivel de byte (`byte-level`) e invariancia ortografica (`orthography-invariant`). La primera evita el principal cuello de botella del bambara, que es un vocabulario subword que no cubre bien las variantes de escritura; la segunda implica que el modelo se entrena para que formas ortograficas distintas de la misma unidad lexica produzcan embeddings proximos, lo que reduce la deriva que produce un texto mal normalizado.

El modelo tambien esta declarado como `code-switching`, es decir, entrenado o adaptado para manejar enunciados que mezclan bambara y frances, una situacion habitual en contextos escolares, administrativos y digitales de Mali. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, ni sobre el uso de tecnicas de alineamiento de embeddings (contrastivas, DPO, RLHF u otras). El campo de extraccion de caracteristicas (`feature-extraction`) confirma que la salida son embeddings y no logits generativos, por lo que no hay fases de instruccion, alineamiento de preferencias ni modo de razonamiento.

## Capacidades

- Generacion de embeddings de texto para lenguas bambara y frances, con ponderacion sumida en inhibidores de normalizacion ortografica.
- Robustez frente a variaciones ortograficas del bambara (diacriticos opcionales, convenciones de transcripcion distintas).
- Procesamiento de texto mixto bambara-frances dentro de la misma entrada (code-switching).
- Representacion a nivel de byte, lo que teoricamente permite cubrir caracteres fuera del vocabulario entrenado.
- Aplicable a tareas de similitud semantica, recuperacion de informacion, agrupamiento y clasificacion mediante cabezales superpuestos.
- No dispone de generacion de texto, instruccion o conversacion: es un encoder, no un modelo causal.
- Soporte de tool calling / function calling: no disponible (no aplicable a un encoder de extraccion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplicable).
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Busqueda semantica en corpus bambara: indexar articulos, actas o textos educativos en bambara y recuperar documentos por similitud vectorial. Es adecuado porque el encoder trata de forma consistente variantes ortograficas que en un indice lexico clasico producirian falsos negativos.
- Deteccion de duplicados y normalizacion documental: agrupar documentos que contienen la misma noticia o el mismo parrafo escritos con distintas convenciones ortograficas, usando similitud de embeddings en lugar de coincidencia exacta de cadenas.
- Clasificacion de texto para ONG y administracion publica: entrenar un clasificador ligero (regresion logistica o MLP) sobre los embeddings para separar peticiones, quejas o informes por tematica, con coste de inferencia minimo al tratarse de un modelo de 32 M de parametros.
- Filtrado y moderacion de contenido en comunicacion digital: puntuar similitud frente a una lista de patrones problematicos en mensajes que mezclan frances y bambara, escenario comun en redes sociales y foros de la region.
- Sistemas de preguntas y respuestas por recuperacion (RAG ligero): usar el encoder como recuperador sobre una base documental en bambara y frances, reduciendo la brecha de idioma frente a embeddings multilingues generalistas.
- Investigacion en linguistica computacional de bajos recursos: generar representaciones para analizar proximidad lexica entre variantes ortograficas y validar de forma cuantitativa hipotesis de normalizacion, gracias a su caracter explicito de invariancia ortografica.
- Enrutamiento de idioma y cambio de codigo: clasificar si un mensaje es mayoritariamente frances, bambara o mixto para dirigirlo a la cola de procesamiento adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,13 GB en FP32 (32,3 M de parametros), aproximadamente 0,065 GB en FP16 y 0,03 GB en INT8, sin contar el overhead de activaciones, que depende de la longitud de contexto (no publicada).
- GPU recomendadas: cualquier GPU consumer es sobradamente suficiente; el modelo cabe incluso en CPU. No se requiere A100, H100 ni tarjetas de gama alta.
- Cabe en consumer GPU: si, en cualquier tarjeta con al menos 4 GB de VRAM, e incluso en iGPU y CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por el `custom_code`); despliegue como servicio de embeddings con FastAPI o `text-embeddings-inference` si el codigo personalizado es compatible; vLLM, llama.cpp, Ollama y TGI no estan soportados de forma documentada al no haber pesos GGUF ni una implementacion estandar.
- Latencia y throughput estimados: no disponibles en la documentacion; por tamano de modelo cabria esperar latencias de pocos milisegundos por lote en GPU consumer, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Acceso |
|---|---|---|---|---|---|
| djelia/sani-encoder | 32,3 M | no disponible | bambara, frances | Apache 2.0 | Gated |
| Modelos de embeddings multilingues de proposito general (p. ej. familias tipo MiniLM/E5) | 30-120 M | 512 o mas, segun variante | decenas de idiomas, bambara sin cobertura garantizada | MIT o Apache 2.0 segun variante | Abierto |
| Encoders especificos de lenguas africanas publicados en Hugging Face | no disponible | no disponible | variable | variable | variable |

La comparativa directa es limitada: no se dispone de datos de rendimiento publicados para Sani Encoder, por lo que solo puede compararse por parametros, licencia y cobertura idiomatica. Frente a un modelo multilingue generalista de tamano similar, Sani Encoder declara invariancia ortografica y code-switching explicito, rasgos que los modelos generalistas no garantizan para bambara.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; al tratarse de un modelo entrenado sobre un conjunto de datos no publicado, el sesgo demografico y regional es impredecible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero un encoder puede producir embeddings de baja calidad para entradas fuera de su dominio (por ejemplo, idiomas distintos de bambara y frances) sin avisar, lo que degrada tareas de recuperacion.
- Limitaciones de contexto e idioma: la longitud maxima de contexto no esta disponible, lo que impide planificar troceado de documentos sin validacion empirica; la cobertura se limita a las lenguas declaradas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero el acceso al repositorio es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Caveat tecnico importante: el modelo exige `trust_remote_code=True` al usar `custom_code`, lo que implica ejecutar codigo remoto no auditado en el entorno de produccion; conviene revisar el codigo antes de desplegarlo.
- No existe cuantizacion GGUF ni implementaciones estandar en vLLM, llama.cpp u Ollama, lo que limita las opciones de despliegue de baja latencia sin trabajo de integracion propio.
- No se ha publicado informacion sobre datos de entrenamiento ni sobre evaluacion, por lo que cualquier decision de produccion deberia ir precedida de una evaluacion propia de recuperacion y clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/djelia/sani-encoder
- Sitio del autor: https://huggingface.co/djelia (perfil de organizacion)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web disponible.
