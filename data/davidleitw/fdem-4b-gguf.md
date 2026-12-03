# davidleitw/fdem-4b-GGUF

## Resumen

fdem-4b-GGUF es la distribucion cuantizada en formato GGUF del modelo fdem-4b, desarrollado por davidleitw. El modelo resuelve una tarea muy concreta: extraer un conjunto de campos tipados (nombres, numeros, fechas, horas, duraciones, listas y tablas) a partir de un documento, ya sea texto plano, una imagen de pagina o una pagina de PDF. Devuelve un valor por campo y esta entrenado para responder null cuando el documento no declara el dato, acompanando la respuesta con el motivo. Se distribuye con el paquete Python fdem, que construye el prompt de entrenamiento y valida y convierte las respuestas.

Tecnicamente es un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) con capacidad de vision (pipeline image-text-to-text), construido sobre una base Qwen3.5 segun las etiquetas del repositorio. Esta pensado para ejecutarse localmente mediante llama.cpp, Ollama o LM Studio, con el proyector de vision en BF16 separado del cuerpo cuantizado. El repositorio incluye dos cuantizaciones, Q8_0 (4,5 GB) y Q4_K_M (2,7 GB), mas el proyector mmproj en BF16 (0,68 GB) y un Modelfile de Ollama.

Su relevancia actual reside en que ocupa un nicho poco cubierto: extraccion estructurada con abstenccion calibrada y trazabilidad (spans, null_reasons y confidence) en lugar de generacion libre. La licencia Apache 2.0 y el soporte de ingles, chino y japones lo hacen apto para despliegues en produccion sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 segun etiquetas; no se detalla la arquitectura interna en la model card |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de referencia de llama-server |
| Tipos de cuantizacion | Q8_0, Q4_K_M; proyector de vision en BF16 |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base bf16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal con entrada de texto e imagen y que la base es Qwen3.5 (etiqueta del repositorio). El modelo incorpora un proyector de vision independiente (mmproj) que se distribuye en BF16 y es necesario para procesar imagenes de pagina. La plantilla de chat va embebida en los ficheros GGUF, generados con llama.cpp b11146 a partir de los pesos bf16.

El entrenamiento esta orientado a una tarea unica: rellenar una lista de campos a partir de un documento con un valor tipado por campo, con abstenccion explicita (null mas motivo) cuando el dato no aparece. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El modelo se evalua contra el benchmark propio fdem-benchmark, con conjuntos en ingles, chino (DRCD) y japones (JaWildText) y un conjunto de uso real.

## Capacidades

- Extraccion de campos tipados desde texto, imagen de pagina o pagina de PDF: nombres, numeros, fechas, horas, duraciones, listas y tablas.
- Abstenccion calibrada: devuelve null con motivo (null_reasons) cuando el documento no declara el campo.
- Trazabilidad de la respuesta: spans y confidence por campo, con umbral configurable min_confidence.
- Procesamiento de imagenes de pagina mediante el proyector de vision BF16.
- Multilinguee en ingles, chino y japones.
- Integracion con runtimes con API compatible con OpenAI (llama-server, Ollama, LM Studio).
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, modo thinking ni audio.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo rellena campos como importe, fecha, emisor y numero de factura, y devuelve null con motivo cuando un campo no aparece, lo que evita inventar valores en contabilidad automatizada.
- Procesamiento de formularios y solicitudes: con las 16.384 posiciones de contexto configuradas puede procesar formularios completos y devolver un valor tipado por campo, listo para validacion con el paquete fdem.
- Analisis de contratos y escrituras: extrae partes, fechas, plazos y duraciones; los spans permiten al revisor localizar el fragmento exacto en el documento.
- Digitalizacion de extractos y estados de cuenta: la extraccion de tablas y listas encaja con la salida estructurada del modelo, y la confianza por campo senala las filas que requieren revision manual.
- Captura desde paginas web y avisos: el modelo acepta texto o imagen de pagina, de modo que puede alimentarse con capturas o HTML renderizado sin pipeline OCR separado.
- Despliegue local en estaciones de trabajo: con Q4_K_M (2,7 GB) mas el proyector (0,68 GB) cabe en GPU de consumo y permite procesar documentos sin enviar datos a terceros, relevante para documentos sensibles.
- Enrutado de documentos con abstenccion: usar min_confidence para rechazar automaticamente los campos dudosos y derivarlos a revision humana, reduciendo el coste de validacion.

## Benchmarks y rendimiento

Resultados medidos sobre esta variante con el cliente fdem sobre fdem-benchmark. "Misma respuesta que bf16" es la proporcion de campos en que la respuesta coincide con el modelo bf16.

Q8_0:

| Conjunto | Correctos | Incorrectos | En blanco | Relleno campos vacios | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Reservado, ingles (2.957 declarados / 218 vacios) | 2.886 | 36 | 35 | 7 / 218 | 98,7% |
| Reservado, chino DRCD (948) | 889 | 32 | 27 | - | 99,1% |
| Reservado, japones JaWildText (1.077 / 156) | 1.048 | 23 | 6 | 8 / 156 | 99,8% |
| Uso real (1.757 / 389) | 1.572 | 119 | 66 | 20 / 389 | 98,7% |

Q4_K_M:

| Conjunto | Correctos | Incorrectos | En blanco | Relleno campos vacios | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Reservado, ingles (2.957 declarados / 218 vacios) | 2.899 | 33 | 25 | 10 / 218 | 97,9% |
| Reservado, chino DRCD (948) | 888 | 41 | 19 | - | 91,1% |
| Reservado, japones JaWildText (1.077 / 156) | 1.039 | 33 | 5 | 16 / 156 | 97,1% |
| Uso real (1.757 / 389) | 1.555 | 143 | 59 | 23 / 389 | 93,3% |

Velocidad y memoria, medidas en una RTX 5090 con llama-server (8 slots de 16.384 tokens, todas las capas en GPU) sobre 50 documentos del benchmark enviados como texto:

| Variante | Latencia mediana por documento | Throughput a 8 peticiones en vuelo | Memoria GPU en pico |
|---|---|---|---|
| Q8_0 | 0,728 s | 2,0 documentos/s | 10,2 GiB |
| Q4_K_M | 0,655 s | 2,0 documentos/s | 8,5 GiB |

Prueba de humo con Ollama 0.40.18 y Q4_K_M sobre 50 filas reservadas: respondio las 25 filas de imagen de pagina y 43 de las 50 filas dieron exactamente las mismas respuestas que con llama-server.

## Requisitos de hardware

- VRAM estimada: 8,5 GiB en pico con Q4_K_M y 10,2 GiB con Q8_0, medidos en RTX 5090 con llama-server y 8 slots de 16.384 tokens; con menos slots o contexto menor el consumo baja.
- GPU recomendadas: RTX 5090 como referencia medida; por memoria, cualquier GPU con 10-12 GB o mas (RTX 4080, RTX 4090, A100, H100) puede alojar Q8_0 con holgura.
- GPU de consumo: Q4_K_M (2,7 GB) mas el proyector BF16 (0,68 GB) cabe en tarjetas de 8 GB; Q8_0 requiere aproximadamente 4,5 GB mas 0,68 GB.
- Opciones de despliegue: llama.cpp (llama-server con --mmproj y --jinja), Ollama (Modelfile incluido), LM Studio; el cliente fdem se ejecuta por delante del runtime y expone su propia API en el puerto 8000.
- Latencia y throughput: 0,655-0,728 s por documento en peticion unica y 2,0 documentos/s con 8 peticiones en vuelo sobre RTX 5090.
- Nota: la confianza por campo requiere log-probabilidades por token del runtime; en LM Studio no estan disponibles y todas las confidencias quedan en null, lo que con min_confidence rechaza todos los valores.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos alternativos de extraccion estructurada. Como referencia de categoria, fdem-4b-GGUF se situa en el segmento de modelos de aproximadamente 4.000 millones de parametros con vision y licencia permisiva, pero no se dispone de datos de rendimiento de terceros para una comparacion rigurosa.

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fdem-4b-GGUF | 4,2 B | 16.384 (config. de referencia) | Si | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea unica: no es un asistente general; llamarlo con un prompt propio omite el prompt entrenado y las comprobaciones de respuesta, y sus resultados no estan medidos.
- Dependencia del cliente fdem: requiere el tokenizer y fdem.json del repositorio bf16 (sin pesos) para construir el prompt y validar respuestas.
- Confianza no disponible en todos los runtimes: sin log-probabilidades por token (por ejemplo, LM Studio) todas las confidencias son null y min_confidence rechaza todos los valores.
- Prompt por defecto en llama.cpp y LM Studio: una peticion sin mensaje de sistema recibe una instruccion por defecto de la plantilla embebida, que no es el prompt entrenado; el Modelfile de Ollama no anade ese prompt.
- Idiomas limitados a ingles, chino y japones; no se declara soporte de castellano.
- Riesgo de alucinacion mitigado pero no eliminado: en uso real, 119 respuestas incorrectas y 20 campos vacios rellenados sobre 1.757 campos declarados y 389 vacios con Q8_0.
- La cuantizacion Q4_K_M degrada la coincidencia con bf16 en chino (91,1% frente a 99,1% en Q8_0); para documentos en chino conviene Q8_0.
- Fuera de alcance segun el autor: decisiones sobre personas sin revision humana (credito, seguros y ambitos similares).
- No se detallan sesgos conocidos ni composicion del dataset de entrenamiento en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/davidleitw/fdem-4b-GGUF
- Modelo base bf16: https://huggingface.co/davidleitw/fdem-4b
- Paquete Python fdem: https://github.com/davidleitw/fdem
- Referencia de la API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetas de uso: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados completos: https://github.com/davidleitw/fdem/blob/master/docs/results.md#compressed-variants
- Benchmark fdem: https://huggingface.co/datasets/davidleitw/fdem-benchmark
