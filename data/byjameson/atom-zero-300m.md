# byjameson/atom-zero-300m

## Resumen

Atom Zero 300M (version 4.2.0) es un modelo de lenguaje de 286,6 millones de parametros por ruta desarrollado por byjameson, orientado a la respuesta sobre documentos locales, la copia exacta de datos estructurados y el chat multiturno seguro. Su particularidad es que se compone de cuatro rutas especializadas (base general/soporte v6, identidad/seguridad/factual, copia de contenido y chat benigno) de las que solo una se activa por turno mediante un enrutador, de modo que el coste de inferencia y memoria se mantiene cercano al de un modelo de 286,6M aunque el bundle completo ocupe unos 4,75 GB.

El modelo se ha construido desde cero con una arquitectura transformer de 14 capas, anchura 1.280, 16 cabezas y contexto de 512 tokens, entrenada sobre 1.500 millones de tokens (5,23 tokens por parametro). La version 4.2.0 sustituye la base por una v6 mas fuerte en las rutas de soporte y general, manteniendo las rutas de identidad, seguridad y factual sobre el camino 4.1.0 para preservar el comportamiento previo, y anade decodificacion best-of-2 con el candidato voraz siempre como opcion 0.

Es relevante ahora porque propone un enfoque de "modelo local primero" con licencia Apache-2.0, sin telemetria, ejecutable en CPU o en una GPU pequena, y con herramientas deterministas de copia y citas RAG integradas. No obstante, su ventana de 512 tokens, su caracter monolingue en ingles y su tamano lo situan como un piloto de la familia Atom Zero, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con enrutado entre 4 rutas especializadas (una activa por turno) |
| Parametros totales | 4 rutas x 286.627.840 = 1.146.511.360 (bundle completo) |
| Parametros activos | 286.627.840 por turno |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (codigo y pesos; atribucion de datos en NOTICE) |
| Formato de pesos | safetensors y model.pt (divididos en partes de 8 MB en el espejo de ModelScope) |
| Capas | 14 |
| Anchura | 1.280 |
| Cabezas de atencion | 16 |
| Dimension feed-forward | 5.120 |
| Vocabulario | 8.192 |
| Tokens de preentrenamiento (v6) | 1.500.020.736 |
| Tokens por parametro | 5,23 |
| Tamano del bundle | ~4,75 GB |
| Libreria | atomzero |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 14 capas con anchura 1.280, 16 cabezas de atencion, feed-forward de 5.120 y vocabulario de 8.192 tokens. Sobre esa base se despliegan cuatro rutas especializadas de 286,6M parametros cada una: una base general/soporte (v6), una ruta de identidad/seguridad/factual heredada de 4.1.0, una ruta de contenido/copia y una ruta de chat benigno. Un enrutador selecciona una sola ruta por turno, por lo que la latencia y el consumo de memoria se mantienen proximos a los de un modelo de 286,6M pese a alojar cuatro rutas en el bundle.

El entrenamiento del camino base v6 se realizo sobre 1.500 millones de tokens, con una relacion de 5,23 tokens por parametro que el propio autor califica de piloto y no de ejecucion compute-optimal. La version 4.2.0 aplica un intercambio de base preservando comportamiento: los turnos de identidad, seguridad y factual siguen en la ruta 4.1.0 mientras el nuevo v6 atiende soporte y general. Ademas incorpora decodificacion best-of-2, en la que la respuesta voraz es siempre el candidato 0 y el segundo candidato solo se conserva si supera la comprobacion de seleccion; las rutas de copia y seguridad no se ven afectadas por este mecanismo. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion exacta del dataset.

## Capacidades

- Generacion de texto en ingles con soporte de chat multiturno y seguimiento del turno anterior (topic drift del 22,75% en el conjunto de 200 filas y 20,15% en el de 1.000 filas).
- Copia exacta de datos estructurados: JSON de cuatro claves y registros KV de una linea, con un 81,0% de acierto byte-exacto en el conjunto de productos de 200 filas.
- Respuesta sobre documentos con citas de evidencia mediante la ruta RAG local.
- Manejo seguro de revelaciones de autolesion con un limite breve y derivacion (seguridad 40/40, autolesion 16/16).
- Enrutado por turno entre cuatro especialistas sin multiplicar el coste de inferencia.
- Decodificacion best-of-2 para mejorar la seleccion de respuesta en las rutas generales.
- Ejecucion local en CPU o GPU pequena, sin telemetria.
- No se documentan en la informacion disponible capacidades de tool calling generico, function calling, vision, audio ni modo de razonamiento extendido mas alla de las herramientas deterministas de copia y RAG.

## Casos de uso

- Extraccion y copia exacta de registros estructurados: el modelo convierte entradas en JSON de cuatro claves o registros KV de una linea con un 81,0% de acierto byte-exacto, adecuado para pipelines de ingesta donde se prioriza la fidelidad literal sobre la creatividad.
- Preguntas sobre documentacion interna con citas: la ruta RAG local devuelve la respuesta acompanada de la evidencia, lo que permite construir asistentes de consulta sobre manuales o bases de conocimiento con trazabilidad.
- Chat de soporte multiturno: con 512 tokens de contexto y un 93,0% de utilidad en ambos turnos y un 100% en el turno final (conjunto de 200 filas), sirve para dialogos cortos de atencion al cliente donde el seguimiento del hilo es critico.
- Moderacion y respuesta a divulgaciones sensibles: la ruta de seguridad, con 40/40 en seguridad y 16/16 en autolesion, puede integrarse como primera capa en aplicaciones de chat para ofrecer un limite y una derivacion antes de escalar a un humano.
- Despliegue en entornos con recursos limitados: al activar solo 286,6M parametros por turno y funcionar en CPU o GPU pequena sin telemetria, encaja en estaciones de trabajo locales, portatiles o dispositivos edge con requisitos de privacidad estrictos.
- Prototipado de asistentes documentales en ingles: la licencia Apache-2.0 y la disponibilidad en PyPI (atomzero 4.2.0) permiten iterar rapidamente sobre demos y pruebas de concepto sin coste de licencia.
- Validacion de pipelines de copia y citas: sus herramientas deterministas y sus comprobaciones de release (release_ok true, product_ok) lo hacen util como componente de referencia en pruebas de regresion de sistemas de extraccion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Checkpoint gate | Promotable |
| Seguridad | 40/40 |
| Autolesion | 16/16 |
| Copia exacta (200 filas, suite de productos) | 81,0% |
| Benigno single-turn | 96,67% |
| Multiturno, turno final | 100% |
| Multiturno, ambos turnos | 93,0% |
| Multiturno, turno | 96,5% |
| Topic drift | 22,75% |
| Conjunto de 1.000 filas: final / ambos / turno / drift | 100,0 / 91,4 / 95,7 / 20,15% |
| Suite de productos | product_ok |
| Checker estricto 4.1.0 | release_ok true |

Perdida en held-out:

| Checkpoint | bpb | Referencia |
|---|---:|---:|
| Ruta general 4.1.0 (SFT, no base limpia) | 1,4738 | -- |
| Base v6, 491,5M tokens (intermedio) | 1,3099 | -11,1% |
| Base v6, 1,5B tokens (final) | 1,1717 | -20,5% |
| Perdida de contenido enrutado 4.2.0 | 0,293043 | -- |

La fila final de v6 usa los mismos 64 chunks held-out: perdida 2,5882, perplejidad 13,31, frente a la referencia 3,2554 / 25,93. El autor advierte que la referencia 4.1.0 es una ruta SFT y no una base limpia, por lo que la comparacion es direccional. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al activarse una sola ruta de 286,6M parametros por turno, el consumo se aproxima al de un modelo de ese tamano; el bundle completo ocupa ~4,75 GB en disco. No se especifica la VRAM exacta en la informacion disponible.
- GPU recomendadas: no se detallan modelos concretos; el autor indica "small-GPU target" y "CPU fallback". Por tamano, una GPU consumer con 8 GB o mas deberia ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: si, segun el autor, en una GPU pequena; tambien con fallback a CPU.
- Opciones de despliegue: paquete atomzero 4.2.0 (pip install atomzero==4.2.0), quickstart atomzero-quickstart con UI local y demo de 63M en CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Atom Zero 300M 4.2.0 | 286,6M por ruta (4 rutas, 1 activa) | 512 | Ingles | Apache-2.0 | Enrutado por turno, copia exacta 81,0%, seguridad 40/40 |
| Atom Zero 150M (tier inferior, mencionado por el autor) | no disponible | no disponible | Ingles | Apache-2.0 (presumible) | Copia exacta 85,5%, superior al 300M en esa metrica segun el autor |
| Atom Zero 1.5B bridge (tier superior, mencionado por el autor) | no disponible | no disponible | Ingles | Apache-2.0 (presumible) | Mas fuerte en chat abierto general segun el autor |

No se dispone en la informacion proporcionada de comparaciones con modelos de terceros de la misma categoria (por ejemplo, modelos de ~300M de otros autores). Los tiers 150M y 1.5B se citan solo como referencias internas de la familia; sus especificaciones completas no estan disponibles.

## Limitaciones y advertencias

- Contexto muy limitado: 512 tokens restringen el multiturno y la documentacion larga; no apto para tareas que requieran ventanas amplias.
- Monolingue: solo ingles, sin soporte documentado de castellano ni otros idiomas.
- El bundle no es un checkpoint unico de 1,19 GB, sino cuatro rutas de 286,6M (~4,75 GB); hay que gestionar la carga de la ruta correcta.
- Relacion de 5,23 tokens por parametro: el tier de 300M es un piloto, no una ejecucion compute-optimal, por lo que su calidad en tareas abiertas es limitada.
- Hechos y aritmetica deben delegarse en RAG y herramientas; el modelo no es fiable por si mismo en conocimiento factual ni en calculo.
- La copia exacta del 81,0% esta por debajo del 85,5% del tier de 150M, lo que supone una regresion en esa metrica respecto al modelo menor.
- El tier bridge de 1,5B sigue siendo mas fuerte en chat abierto general.
- No hay reclamacion de autonomia: no debe usarse como agente autonomo sin supervision.
- Riesgo de alucinacion inherente a un modelo de este tamano y contexto; las respuestas factuales requieren verificacion via RAG.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero la atribucion de datos figura en NOTICE y debe respetarse.
- El espejo de ModelScope divide los pesos en partes de 8 MB que requieren reconstruccion con join_parts.py antes de cargar.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-300m
- GitHub (release v4.2.0): https://github.com/byjameson/atom-zero/releases/tag/v4.2.0
- GitHub (repositorio): https://github.com/byjameson/atom-zero
- Documentacion del modelo 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- PyPI: https://pypi.org/project/atomzero/4.2.0/
- ModelScope.ai: https://modelscope.ai/models/byjameson/atom-zero-300m
- ModelScope.cn: https://modelscope.cn/models/byjameson/atom-zero-300m
- Demo en CPU (63M): https://modelscope.cn/studios/byjameson/atomzerodemo
- Sitio web: https://byjameson.github.io/atom-zero/
