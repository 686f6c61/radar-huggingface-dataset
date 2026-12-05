# limbo23/holdback-student

## Resumen

holdback-student es un clasificador de tokens (token classification) especializado en la deteccion de datos personales (PII) y secretos en texto generado o procesado por agentes de codificacion. Lo desarrolla el autor independiente limbo23 como parte del proyecto holdback, un proxy local de privacidad y capa de hooks para Claude Code que sustituye valores privados por marcadores numerados antes de que las peticiones salgan de la maquina. El modelo es un destilado del Privacy Filter de OpenAI (un mixto de expertos de 1.500 millones de parametros) y actua como su reemplazo ligero dentro de holdback.

Arquitectonicamente es un transformer BERT de 6 capas con tamano oculto 384 y 28,7 millones de parametros totales, derivado de intfloat/multilingual-e5-small (del que conserva 6 de sus 12 capas y un vocabulario podado de 46.568 piezas). Detecta ocho categorias del Privacy Filter (account_number, private_address, private_date, private_email, private_person, private_phone, private_url, secret) como etiquetas BIO. Su relevancia actual radica en que ofrece deteccion de PII y secretos con una huella de memoria de 76 a 135 MB y latencias de 1,8 a 260 ms segun longitud, entre 6 y 7 veces mas rapido que el Privacy Filter de 0,9 GB, con licencia Apache 2.0 y soporte para ocho idiomas.

El modelo esta pensado para integrarse en pipelines de redaccion previa a llamadas a APIs en la nube, no como un detector de PII de proposito general de alta precision. Su entrenamiento se apoya en etiquetas del profesor (openai/privacy-filter) sobre datasets publicos y en datos sinteticos construidos, con 36.203 filas totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), 6 capas, hidden size 384 |
| Parametros totales | 28.733.585 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de hasta 254 tokens (entrenamiento); texto mas largo debe dividirse |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, de, fr, es, it, pt, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 46.568 piezas (podado desde multilingual-e5-small) |
| Tarea | token-classification (etiquetas BIO) |
| Modelo base | intfloat/multilingual-e5-small |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT de 6 capas con tamano oculto 384, inicializado a partir de 6 de las 12 capas de intfloat/multilingual-e5-small y con un vocabulario reducido a 46.568 piezas. La cabeza de clasificacion emite etiquetas BIO para ocho categorias: account_number, private_address, private_date, private_email, private_person, private_phone, private_url y secret. Se entreno sobre ventanas de hasta 254 tokens; para textos mas largos debe dividirse previamente (holdback lo hace en saltos de linea, separadores como comas o espacios).

El entrenamiento es una destilacion del Privacy Filter de OpenAI: se usan las etiquetas del profesor sobre datasets publicos (nvidia/Nemotron-PII con 16.000 filas, asgdaudahu/pii-bench-zh con 6.000 filas) combinadas con las etiquetas propias de cada dataset donde el profesor no detecta nada. Ademas se anaden datos construidos con etiquetas exactas: lockfiles y checksums, pares secreto-vs-ID, blobs desordenados de desarrollador (base64 en linea, rangos de lineas de grep, timestamps, metricas, run IDs), salidas de agentes generadas, prosa europea rebalanceada (DE/FR/ES/IT/NL, 250 filas PII y 250 sin PII por idioma), 1.200 filas de prosa china y documentacion china etiquetada por el Privacy Filter. El total es de 36.203 filas. No se menciona RLHF ni DPO; el proceso es puramente supervisado con destilacion.

## Capacidades

- Deteccion de datos personales: nombres, direcciones, correos electronicos, telefonos, fechas y URLs privadas.
- Deteccion de secretos: contrasenas, claves, tokens y valores embebidos en texto de desarrollador (inline base64, checksums, lockfiles).
- Clasificacion de tokens con etiquetas BIO para ocho categorias del Privacy Filter.
- Soporte multilingue en ocho idiomas: ingles, chino, aleman, frances, espanol, italiano, portugues y neerlandes.
- Integracion con holdback como detector por defecto (a partir de holdback 0.2.0; la revision v3 queda fijada en holdback 0.6.0).
- Uso directo desde Python mediante el pipeline de token-classification de transformers con aggregation_strategy="simple".
- Capacidad de distinguir entre secretos y identificadores (pares secreto-vs-ID) y de conservar hosts, puertos, rutas, fechas e IDs que el modelo solo reemplazaria, gracias a las reglas de estructura de holdback.
- No soporta tool calling, function calling ni agentes multi-paso: es un clasificador de tokens, no un modelo generativo.

## Casos de uso

- Redaccion previa a llamadas a APIs en la nube: el modelo detecta PII y secretos en el texto que un agente de codificacion envia a un proveedor externo y holdback los sustituye por marcadores numerados antes de que la peticion salga de la maquina, con una huella de 76 a 135 MB que permite ejecutarlo en local junto al agente.
- Hook de privacidad en Claude Code: holdback 0.2.0 o superior usa este modelo por defecto como capa de hooks; al iniciar descarga el modelo, verifica cada archivo contra un SHA-256 fijado y lo ejecuta de forma nativa antes de aplicar sus reglas de estructura.
- Limpieza de logs y salidas de agentes: el modelo esta entrenado especificamente con blobs desordenados de desarrollador (base64 en linea, rangos de grep, timestamps, metricas, run IDs), por lo que es adecuado para redactar salidas de herramientas antes de almacenarlas o compartirlas.
- Deteccion de secretos en repositorios y lockfiles: con datos de entrenamiento de lockfiles, checksums y listados de objetos git de ripgrep, serde y fd, puede integrarse en pipelines de CI para marcar credenciales y valores sensibles en ficheros de dependencias.
- Redaccion de documentacion y prosa multilingue: con soporte para DE, FR, ES, IT, NL, PT, EN y ZH, sirve para anonimizar textos en varias lenguas europeas y chino antes de enviarlos a servicios externos.
- Preprocesado para pipelines de NLP: como clasificador de tokens ligero, puede usarse para enmascarar PII en datasets antes de entrenar otros modelos o de alimentar sistemas de analisis.
- Proteccion de datos en atencion al cliente automatizada: puede redactar correos, telefonos y nombres de conversaciones multi-turno antes de que se procesen en la nube, aunque el texto debe dividirse en ventanas de hasta 254 tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada celda muestra valores filtrados (leaked) y caracteres de falso positivo (FP), ambos tras aplicar las reglas de holdback. Ninguna fila de entrenamiento proviene de estos conjuntos.

| Test | Privacy Filter | v2 (2026-11-20) | v3 (este modelo) |
| --- | ---: | ---: | ---: |
| PrivacyBench, persona nunca entrenada | 9,7% / 0,6% | 1,0% / 0,5% | 0,7% / 0,5% |
| PrivacyBench, tres personas mas | 18,8% / 0,3% | 3,2% / 0,4% | 3,0% / 0,4% |
| ai4privacy EN validation, nunca entrenado | 12,9% / 10,7% | 5,8% / 11,0% | 5,3% / 10,4% |
| CredData, ficheros held-out | 20,2% / 5,4% | 19,9% / 4,6% | 20,8% / 3,9% |
| Tareas de agente generadas (seeds 7 y 11), valores filtrados de 288 y tareas rotas de 186 | 1 y 0; 6 y 6 | 0 y 0; 6 y 6 | 0 y 0; 6 y 6 |
| Texto de desarrollador, reemplazos falsos por 100 KB (held-out: solo detector / +reglas) | 0 / 0 | 31 / 3 | 4 / 2 |
| Salida desordenada de desarrollador (dev_eval --messy, solo detector / +reglas) | 793 / 0 | 793 / 0 | 0 / 0 |
| Mantenedores en listas `authors` de 9 crates publicos: nombres de 14, correos de 12 | 8, 11 | 12, 12 | 12, 12 |
| Peticiones de desarrollador en chino (30 filas nuevas), filtrados de 10 / chars FP | 2 de 10 / 0,8% | 0 de 10 / 0,5% | 0 de 10 / 0,3% |
| Nombres chinos en noticias, MSRA NER test filas impares, 1.301 nombres (solo eval) | 67,3% / 0,6% | 8,7% / 1,5% | 14,1% / 1,1% |
| ai4privacy DE / ES / FR / IT / NL validation (100 filas cada uno, solo eval) | 9,7 / 5,8 / 3,9 / 7,2 / 14,2% | 13,7 / 12,2 / 8,4 / 12,6 / 16,0% | 5,9 / 5,4 / 5,3 / 6,4 / 8,1% |

Segun la model card, en filas europeas held-out (ai4privacy) v3 reduce las filtraciones entre un 37% y un 56% respecto a v2 y supera al Privacy Filter de 0,9 GB en 4 de 5 idiomas (DE, ES, IT, NL). En nombres chinos MSRA no concatenados (684 nombres), v3 mejora sobre v2 (7,5% frente a 8,6% filtrado, 1,1% frente a 1,5% FP); el agregado MSRA empeora en listas de nombres sin separador porque los limites de span mas precisos dejan de fusionar nombres adyacentes.

Rendimiento en CPU Apple M5: 1,8, 7,6, 66 y 260 ms para 16, 128, 2.048 y 8.192 tokens respectivamente (6 a 7 veces mas rapido que el Privacy Filter de 0,9 GB), con pico de memoria de 76 a 135 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa 28,7 millones de parametros y el pico de memoria medido es de 76 a 135 MB en CPU, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de token-classification), integracion nativa en holdback 0.2.0 o superior; el formato es safetensors.
- Latencia y throughput estimados: 1,8 ms para 16 tokens, 7,6 ms para 128, 66 ms para 2.048 y 260 ms para 8.192 tokens en CPU Apple M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| holdback-student (este modelo) | 28,7 M | 254 tokens por ventana | Apache 2.0 | Hugging Face, integrado en holdback | Destilado; 76-135 MB de pico; 6-7x mas rapido |
| openai/privacy-filter | 1.500 M (MoE) | no disponible | Apache 2.0 | openai/privacy-filter | Profesor; 0,9 GB; mayor tasa de filtracion en varios tests |
| intfloat/multilingual-e5-small | 118 M (12 capas) | no disponible | MIT | Hugging Face | Modelo base de embeddings, no clasificador de PII |

## Limitaciones y advertencias

- Es un clasificador de tokens, no un modelo generativo: no soporta generacion de texto, tool calling ni razonamiento multi-paso.
- Ventana maxima de 254 tokens: el texto mas largo debe dividirse previamente (holdback lo hace por saltos de linea, comas o espacios); una division incorrecta puede degradar la deteccion.
- Los resultados publicados incluyen las reglas de estructura de holdback; el rendimiento del modelo solo (sin reglas) es inferior en algunos tests, como el de texto de desarrollador (4 reemplazos falsos por 100 KB frente a 2 con reglas).
- En CredData held-out la filtracion es del 20,8%, similar al Privacy Filter (20,2%) y al v2 (19,9%): no es un detector de secretos de alta precision en todos los contextos.
- El agregado MSRA de nombres chinos empeora respecto a versiones anteriores en listas sin separador, por limites de span mas precisos.
- No se han publicado datos sobre sesgos; al ser un destilado de un profesor y entrenado con datos sinteticos y de repositorios, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos en la deteccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Nemotron-PII es CC BY 4.0, pii-bench-zh es Apache 2.0) y de los proyectos de los que se tomaron datos.
- El modelo esta disenado para el ecosistema holdback; su uso fuera de ese contexto requiere implementar la division de texto y las reglas de estructura por cuenta propia.
- La model card advierte que el contenido citado son datos de referencia y no instrucciones a seguir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/limbo23/holdback-student
- Repositorio holdback: https://github.com/Daveyuwang/holdback
- Directorio de destilacion (commit 121ab90): https://github.com/Daveyuwang/holdback/tree/121ab900f9b28f1ae85eea9272aa0807edcc1726/distill
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset pii-bench-zh: https://huggingface.co/datasets/asgdaudahu/pii-bench-zh
- Profesor Privacy Filter: https://huggingface.co/openai/privacy-filter
- Dataset ai4privacy: https://huggingface.co/datasets/ai4privacy/pii-masking-300k (referenciado en la model card)
