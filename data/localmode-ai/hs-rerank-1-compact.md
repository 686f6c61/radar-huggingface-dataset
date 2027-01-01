# LocalMode-AI/hs-rerank-1-compact

## Resumen

hs-rerank-1-compact es un modelo de reranking (cross-encoder de clasificacion de pares consulta-documento) desarrollado por LocalMode-AI, publicado como version cuantizada y compacta de hindsight-ai/hs-rerank-1. Su funcion es la segunda etapa de un pipeline de busqueda: un recuperador rapido selecciona unos 20 candidatos y este modelo puntua cada par consulta-pasaje para reordenarlos por relevancia. Esta pensado para ejecutarse en el navegador mediante Transformers.js, WebGPU o WebAssembly, con un tamano de descarga de unos 60 MB (el ONNX del modelo original ronda los 195 MB con tokenizador).

El modelo tiene 83,6 millones de parametros, se apoya en la arquitectura ModernBERT y cubre ocho idiomas: ingles, espanol, frances, aleman, portugues, japones, coreano y chino. Su ventana de contexto es de 512 tokens para la consulta y el pasaje combinados. Se distribuye con licencia MIT y pesos en safetensors y ONNX, lo que facilita su integracion tanto en entornos Python (Sentence Transformers) como en aplicaciones web cliente.

Su relevancia actual radica en que permite incorporar reranking de calidad a aplicaciones RAG y buscadores semanticos ejecutados en el navegador, sin servidor, aunque el propio autor advierte de que no mejora todas las busquedas y de que el rendimiento en Firefox es demasiado bajo para la mayoria de casos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), configurado como cross-encoder para clasificacion de pares consulta-pasaje |
| Parametros totales | 83.642.497 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en total para consulta y pasaje combinados |
| Tipos de cuantizacion | 8 bits (archivos ONNX cuantizados para navegador); safetensors en precision completa (335 MB) |
| Idiomas soportados | Ingles, espanol, frances, aleman, portugues, japones, coreano y chino |
| Licencia | MIT |
| Formato de pesos | Safetensors (precision completa) y ONNX (cuantizado) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT: un encoder transformer que procesa conjuntamente la consulta y el pasaje como una secuencia, y emite un logit por par que se convierte en puntuacion de relevancia (por ejemplo, mediante sigmoide). No es un modelo generativo ni utiliza una arquitectura MoE o hibrida; su pipeline en el Hub es `text-ranking` y se integra con Sentence Transformers como `CrossEncoder`.

Es una version derivada y cuantizada de hindsight-ai/hs-rerank-1, y la model card explicita que busca acercarse al original en calidad: segun sus pruebas, la perdida media fue como maximo de 0,2 puntos sobre 100, y la mayor diferencia en un idioma concreto fue de 0,5 puntos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card advierte de que las consultas de evaluacion presentadas no se usaron durante la construccion del modelo.

## Capacidades

- Reranking de pares consulta-documento: puntua cada candidato y permite reordenarlos por relevancia.
- Busqueda semantica y pipelines RAG en dos etapas (recuperador rapido + reranker).
- Ejecucion cliente en navegador mediante Transformers.js con WebGPU o WebAssembly.
- Integracion en Python con Sentence Transformers (`CrossEncoder.rank`).
- Multilingue: ocho idiomas (en, es, fr, de, pt, ja, ko, zh).
- Compatible con endpoints de Text Embeddings Inference y con la libreria LocalMode (`@localmode/core` y `@localmode/transformers`).
- Entrada en texto plano, sin prefijos `query:` ni `passage:`.
- No dispone de modo de razonamiento, generacion de texto, vision ni tool calling: es exclusivamente un modelo de puntuacion.

## Casos de uso

- RAG en el navegador: una aplicacion web puede recuperar 20 fragmentos con un modelo de embeddings compacto y reordenarlos localmente con hs-rerank-1-compact, evitando enviar el contenido a un servidor y manteniendo la latencia de red en cero para la etapa de reranking.
- Atencion al cliente basada en FAQ web: el modelo mejora significativamente el orden en FAQ en frances (+3,1 nDCG@10) y portugues (+3,6), por lo que es adecuado para portales con preguntas frecuentes de esos idiomas; conviene validar antes su aporte en espanol y aleman, donde la mejora no fue concluyente.
- Busqueda de preguntas en Wikipedia (MIRACL): en ingles y japones ofrece ganancias destacadas (+10,5 y +5,9 nDCG@10 con respecto a la busqueda inicial), lo que lo hace util en asistentes de consulta documental y fact-checking.
- Verificacion de datos y fact-checking: el autor indica que el modelo ayuda mas en verificacion de hechos y en preguntas que requieren combinar dos articulos, un escenario habitual en herramientas de analisis documental.
- Extensiones de navegador y aplicaciones offline: al ejecutarse en WebGPU/WebAssembly, puede incorporarse a extensiones que permitan buscar en documentacion local o paginas ya cargadas sin backend.
- Prototipado y pruebas de concepto de buscadores semanticos: con licencia MIT y pesos safetensors/ONNX, sirve para validar la arquitectura de dos fases (retrieval + rerank) antes de invertir en el modelo original o en infraestructura de servidor.
- Integracion en pipelines de Text Embeddings Inference: si ya se usa TEI en servidor, el modelo es compatible con endpoints de ese ecosistema para despliegues estandarizados.

## Benchmarks y rendimiento

Metrica: nDCG@10 (rango 0 a 100, mayor es mejor). Recuperador inicial: multilingual-e5-small-compact (primeros 20 resultados). La columna de ganancia incluye el intervalo de confianza al 95 %. Los archivos de 8 bits se ejecutaron en Python con la aritmetica menos precisa de los navegadores.

| Benchmark | Idioma | Consultas | Busqueda inicial sola | Ganancia con este modelo | Ganancia con el original |
|---|---|---|---|---|---|
| GermanQuAD (Wikipedia) | Aleman | 2.203 | 91,3 | +3,4 (+2,7 a +4,1) | +3,4 |
| WebFAQ | Ingles | 2.000 | 93,6 | +2,5 (+1,8 a +3,2) | +2,5 |
| WebFAQ | Espanol | 2.000 | 91,4 | +0,5 (-0,3 a +1,3), no claro | +0,5 |
| WebFAQ | Frances | 2.000 | 85,6 | +3,1 (+2,2 a +4,0) | +3,2 |
| WebFAQ | Aleman | 2.000 | 90,6 | -0,5 (-1,3 a +0,4), no claro | -0,2 |
| WebFAQ | Portugues | 2.000 | 86,5 | +3,6 (+2,7 a +4,5) | +3,6 |
| WebFAQ | Japones | 2.000 | 86,8 | +2,4 (+1,5 a +3,3) | +2,3 |
| WebFAQ | Coreano | 2.000 | 91,0 | +1,2 (+0,4 a +2,0) | +1,2 |
| WebFAQ | Chino | 2.000 | 93,1 | +2,2 (+1,5 a +2,9) | +2,2 |
| MIRACL (Wikipedia) | Ingles | 505 | 63,6 | +10,5 (+8,2 a +12,5) | +10,7 |
| MIRACL (Wikipedia) | Japones | 501 | 70,3 | +5,9 (+3,7 a +8,0) | +6,0 |
| MIRACL (Wikipedia) | Espanol | 346 | 68,6 | +2,7 (+0,1 a +5,2) | +2,8 |
| MIRACL (Wikipedia) | Chino | 70 | 63,7 | +5,3 (intervalo parcial: +1,3 a ...) | no disponible |

El autor tambien senala que el modelo empeoro la busqueda de preguntas duplicadas y no ayudo claramente en FAQ web en aleman y espanol.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 83,6 millones de parametros, la precision completa (335 MB) y las versiones ONNX de 8 bits (repo de 0,4 GB) deberian caber holgadamente en GPU de consumo, pero no se han publicado cifras de VRAM.
- GPU recomendadas: el enfoque del modelo es navegador (WebGPU/WebAssembly) y CPU; no se han publicado recomendaciones de GPU de datacenter.
- GPU de consumo: cabe por tamano en cualquier GPU de consumo moderna; sin embargo, no hay mediciones de rendimiento en RTX 4090 u otras tarjetas.
- Opciones de despliegue: Transformers.js (WebGPU/WebAssembly), LocalMode (`@localmode/core`, `@localmode/transformers`), Sentence Transformers en Python, y Text Embeddings Inference (endpoints compatibles).
- Latencia y throughput: el autor indica que en Firefox el modelo tarda entre 7 y 10 segundos por 20 pasajes incluso con hilos, lo que lo descarta para la mayoria de busquedas en ese navegador. No se publican cifras de latencia en Chrome, WebGPU o servidor.
- Detalle practico: en WebAssembly, procesar un texto por llamada fue mas rapido que procesar varios textos con padding y dio puntuaciones mas cercanas a las de Python. En LocalMode es obligatorio `quantized: true`, porque no existe archivo de precision completa para navegador.

## Comparativa con modelos similares

| Aspecto | hs-rerank-1-compact | hindsight-ai/hs-rerank-1 (original) | Modelos alternativos |
|---|---|---|---|
| Parametros | 83,6 M | No disponible | No disponible |
| Contexto | 512 tokens | Mayor que el compacto (lectura de textos mas largos segun el autor) | No disponible |
| Calidad (nDCG@10) | Practicamente identica al original (diferencia maxima de 0,5 puntos en un idioma) | Referencia de comparacion | No disponible |
| Licencia | MIT | No disponible | No disponible |
| Formato | Safetensors + ONNX cuantizado | Incluye ONNX de 195 MB con tokenizador; soporte de textos mas largos | No disponible |
| Caso de uso | Navegador / cliente, donde el tamano importa | Servidor, donde el tamano de descarga no importa | No disponible |

No se dispone en la informacion proporcionada de comparativas con otros cross-encoders de terceros; las unicas cifras disponibles son frente al recuperador multilingual-e5-small-compact y frente al modelo original de hindsight-ai.

## Limitaciones y advertencias

- Idiomas no soportados: el autor advierte explicitamente de que en ruso, arabe o hindi empeora mucho el orden de resultados. No usar en esos idiomas. El italiano se probo y no aporto mejora; el resto de idiomas no se ha evaluado.
- Mejora no garantizada: no mejora todas las busquedas. Ayuda mas en verificacion de hechos y preguntas que requieren dos articulos; empeora la deteccion de preguntas duplicadas y no ayuda claramente en FAQ web en aleman y espanol.
- Firefox: 7 a 10 segundos por 20 pasajes incluso con hilos, lo que lo hace inviable para la mayoria de busquedas en ese navegador.
- Puntuaciones sin umbral: no se ha medido una puntuacion que separe resultados buenos de malos. Los scores deben usarse solo para ordenar candidatos dentro de una misma busqueda. En el ejemplo de la model card la respuesta correcta obtiene solo entre 0,11 y 0,16 segun la version.
- Longitud de contexto limitada: 512 tokens combinados de consulta y pasaje, inferior al modelo original, que lee textos mas largos.
- Cuantizacion: no hay archivo de precision completa para navegador; en LocalMode es obligatorio `quantized: true`. La precision reducida de la aritmetica de navegador puede alejar ligeramente las puntuaciones respecto a Python.
- Sesgos: no se han publicado analisis de sesgo.
- Licencia MIT: permite uso comercial, pero se recomienda validar el modelo con los textos propios del caso de uso antes de desplegarlo, como indica el autor.
- El modelo es solo de puntuacion: no genera texto, por lo que cualquier interaccion generativa debera gestionarse con un segundo modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LocalMode-AI/hs-rerank-1-compact
- Modelo original: https://huggingface.co/hindsight-ai/hs-rerank-1
- Plataforma LocalMode: https://localmode.dev
- Recuperador usado en la evaluacion: https://huggingface.co/LocalMode-AI/multilingual-e5-small-compact
- Articulo en arXiv (tag del Hub): https://arxiv.org/abs/2509.06888
