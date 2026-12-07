# muthuishere/openjevx

## Resumen

OpenJevX v0.5.2 es un modelo de decisión de pequeno tamano, disenado para ejecutarse en CPU y responder preguntas cerradas sobre un estado de entrada: si/no (tipo `noul`), eleccion entre opciones (`choice`) y puntuacion en una escala 0-N (`score`). Lo desarrolla muthuishere y se distribuye bajo licencia Apache 2.0. No es un modelo generativo de proposito general: es un clasificador de decisiones que recibe un estado en JSON o texto y devuelve probabilidades y un nivel de confianza para cada pregunta formulada.

El modelo parte de `convaiinnovations/laya` y se publica principalmente como un artefacto ONNX de 8 bits solo en pesos (`openjevx.w8.onnx`, 598 MB), acompanado de un checkpoint entrenable en safetensors de 421 millones de parametros para ajuste fino posterior. La longitud de entrada esta limitada a 512 tokens (`max_len` en `config.json`), que es la longitud con la que fue entrenado.

Su relevancia practica esta en el despliegue: esta pensado para correr en un contenedor junto a los servicios propios del usuario, con latencias de decenas a cientos de milisegundos en CPU (22 ms para peticiones cortas, 85 ms para tipicas, 540 ms para largas en un Apple M5 Pro) y sin enviar datos fuera de la maquina. La model card es inusualmente transparente sobre sus fallos, incluyendo tasas de error confiado en triaje de logs reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `convaiinnovations/laya`; se distribuye como grafo ONNX) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_len` en `config.json`) |
| Tipos de cuantizacion | 8 bits solo en pesos (`w8`, 598 MB); activaciones en float |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`openjevx.w8.onnx`), safetensors (checkpoint entrenable), tokenizer.json |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer subyacente; el modelo se construye sobre `convaiinnovations/laya` y se exporta a ONNX Runtime. La innovacion operativa es la cuantizacion de 8 bits solo en pesos: las activaciones permanecen en float, de modo que la respuesta no depende de otras peticiones concurrentes ni del contenido del lote. El modelo se entrena sobre 791.889 decisiones (465.583 de ellas descritas como "r..." en la model card truncada), e incluye un `rl_agent_config.json` que sugiere componentes de aprendizaje por refuerzo en el pipeline de entrenamiento.

El modelo resuelve tres tipos de pregunta sobre un estado: `noul` (probabilidad de verdadero), `choice` (seleccion de una clave entre criterios) y `score` (nivel esperado en una escala). La calibracion de temperaturas es propia del modelo y viaja en `config.json`. El servidor Go y el puerto en Python comparten el mismo diseno de prompt, marcadores, longitud de entrada y softmax, con diferencias de probabilidad de aproximadamente 0,005 atribuibles a versiones de ONNX Runtime.

## Capacidades

- Clasificacion binaria si/no sobre estados en JSON o texto (`noul`), devolviendo P(true).
- Eleccion entre opciones con criterios descriptivos (`choice`), devolviendo la clave elegida.
- Puntuacion ordinal en escala 0-N (`score`), devolviendo el nivel esperado.
- Salida con `probabilities` y `confidence` por respuesta.
- Despliegue como servidor HTTP (`POST /v1/systemone`) con dashboard en `/` y recetas ejecutables en `/recipes`.
- Carga del modelo directamente desde S3 (`OPENJEVX_MODEL=s3://bucket/prefix/`).
- Uso desde Python mediante un unico fichero `openjevx.py`.
- No soporta generacion de texto libre, tool calling generativo ni razonamiento multi-paso; es un modelo de decision, no un LLM conversacional.

## Casos de uso

- Triaje de tickets de soporte: clasificar un ticket como facturacion o ingenieria y asignar severidad (baja, media, alta) mediante preguntas `choice` y `score`, con umbrales de confianza configurables.
- Validacion de reglas de negocio: comprobar si un estado cumple una condicion (por ejemplo, si un usuario es adulto) con `noul`; la model card reporta 100% de acierto en el conjunto de reglas basicas.
- Moderacion y filtros de contenido: decidir si un texto o estado cumple una politica antes de pasarlo a un modelo mayor, reduciendo coste y latencia.
- Enrutamiento de peticiones: elegir el servicio o cola adecuada segun el estado de la peticion, con latencias de 22-85 ms en CPU.
- Deteccion de defectos en codigo: clasificar fragmentos como defectuosos o no; la model card advierte de 64% de acierto y 4,3% de error confiado en deteccion de defectos, por lo que debe usarse como senal auxiliar.
- Analisis de logs de aplicacion: clasificar lineas de log de aplicacion, base de datos y frontend con 95,3% de acierto en distribucion, integrable en pipelines de observabilidad.
- Busqueda y relevancia: puntuar la relevancia de un documento para una consulta (94% de acierto en el conjunto de busqueda de codigo reportado).
- Despliegue en el borde: ejecutar en un portatil o contenedor sin GPU, con datos que no salen de la maquina, para decisiones de privacidad sensible.

## Benchmarks y rendimiento

Resultados publicados en la model card (servidor Go, CPU, umbrales por defecto de jevx; "acierto y confiado" = acierto y supera umbrales: si >= 0,8, no <= 0,2, choice/score >= 0,6):

| Conjunto | Tipo | n | Precision | Acierto y confiado | Confiado y erroneo |
|---|---|---|---|---|---|
| Everyday basics | interno | 463 | 99,1% | 98,7% | 0,9% |
| Rule-checking basics | interno | 300 | 100% | 100% | 0,0% |
| Held-out rule-checking | interno | 11.949 | 98,9% | 98,8% | 1,0% |
| Held-out software-work roles | interno | 9.159 | 98,5% | 97,8% | 1,0% |
| Logs gate | interno | 900 | 92,0% | 91,9% | 7,8% |
| Dan Luu public postmortems | externo, etiquetas reales | 102 | 68,6% | 62,7% | 20,6% |
| bigvul (CVE fixes) | externo, held out | 201 | 45,8% | 0,0% | 0,0% |
| Defect detection | externo, held out | 300 | 64,0% | 20,3% | 4,3% |
| Code search | externo, held out | 300 | 94,0% | 90,0% | 4,0% |
| ms_marco relevance | externo, held out | 300 | 72,3% | 32,0% | 6,7% |
| HDFS operator logs | externo, held out | 118 | 68,6% | 18,6% | 0,0% |
| BGL operator logs | externo, held out | 214 | 64,5% | 64,5% | 35,0% |
| Application/database/frontend logs | en distribucion | 1.224 | 95,3% | 95,3% | 4,5% |

Latencia (servidor v0.5.1, ONNX Runtime 1.29, solo CPU, Apple M5 Pro, p50 extremo a extremo): 22 ms para peticion corta (36 tokens), 85 ms para tipica (164 tokens), 540 ms para larga (912 tokens). Arranque en frio de aproximadamente 1 s por proceso.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX de 8 bits ocupa 598 MB y corre en CPU.
- GPU recomendadas: no aplica; el diseno es CPU-first.
- Cabe en cualquier portatil moderno (Apple Silicon, x86 con AVX2) sin GPU dedicada.
- Opciones de despliegue: contenedor Docker con `docker compose up -d --build` (servidor en `http://127.0.0.1:21118`), binarios nativos para macOS (Apple Silicon), Linux y Windows, o Python con `onnxruntime` y `tokenizers`.
- Latencia: 22-540 ms segun longitud de entrada; throughput no publicado.
- Requiere ONNX Runtime 1.29 o superior para mantener los pesos en 8 bits (`MatMulNBits`) y alcanzar las latencias indicadas.

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas con otros modelos de decision en la informacion proporcionada. Como referencia cualitativa, se trata de un clasificador de decisiones de 421 M parametros frente a alternativas genericas:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenJevX v0.5.2 | 421 M | 512 tokens | Clasificacion de decisiones (si/no, choice, score) | Apache 2.0 | Hugging Face, GitHub, Docker |
| LLM generativo pequeno (p. ej. clase 1-3 B) | 1-3 B | variable | Generacion de texto y razonamiento | variable | variable |
| Clasificadores BERT clasicos | 100-400 M | 512 tokens | Clasificacion supervisada de una etiqueta | variable | variable |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un razonador general: en conjuntos de codigo y recuperacion suele mostrarse inseguro, por lo que rara vez engana pero tambien rara vez ayuda.
- Error confiado del 7,8% en triaje de logs y del 20,6% en postmortems publicos reales (102 preguntas).
- En alertas de operador de supercomputador BGL (214 etiquetas reales) el error confiado alcanza el 35,0%; a menudo responde "no" a lineas `RAS KERNEL FATAL`. Para ese tipo de logs el autor recomienda la revision `v0.5.0` (21,0%).
- Precision del 45,8% en bigvul (correcciones CVE) y del 64,0% en deteccion de defectos: no apto como unico criterio en produccion.
- Ventana de entrada limitada a 512 tokens; entradas mas largas se truncan.
- Idiomas soportados no documentados.
- El checkpoint entrenable en safetensors y los ficheros `encoder/`, `tokenizer/` y `rl_agent_config.json` son para ajuste fino, no para inferencia directa.
- La model card esta parcialmente truncada en la seccion de datos de entrenamiento ("465.583 r...").
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `convaiinnovations/laya` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/muthuishere/openjevx
- Sitio del proyecto: https://muthuishere.github.io/openjevx/
- Repositorio GitHub (servidor, releases, Docker, recetas): https://github.com/muthuishere/openjevx
- CLI jevx: https://github.com/muthuishere/jevx
- Releases del servidor v0.5.2: https://github.com/muthuishere/openjevx/releases/latest
- Modelo base: https://huggingface.co/convaiinnovations/laya
