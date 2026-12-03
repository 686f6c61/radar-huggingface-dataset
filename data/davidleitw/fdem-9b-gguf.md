# davidleitw/fdem-9b-GGUF

## Resumen

fdem-9b-GGUF es la distribucion cuantizada en formato GGUF del modelo fdem-9b, desarrollado por davidleitw. Se trata de un modelo multimodal (image-text-to-text) especializado en extraccion estructurada de campos a partir de documentos: texto, imagenes de pagina o una pagina de PDF. El modelo devuelve un valor tipado por cada campo solicitado y esta entrenado para responder null cuando el documento no declara el dato, acompanando la respuesta con el motivo.

El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B) y deriva de la familia Qwen3.5, segun los tags del repositorio. Esta orientado a tareas de document understanding en entornos de produccion: facturas, recibos, formularios, contratos, extractos, escritos y paginas web. Su propuesta de valor es la fiabilidad en la extraccion: prefiere dejar un campo vacio antes que inventar un valor, algo critico en pipelines documentales automatizados.

Esta variante GGUF esta pensada para ejecutarse en llama.cpp, Ollama y LM Studio, con dos niveles de cuantizacion (Q8_0 y Q4_K_M) y un proyector de vision en BF16 necesario para procesar imagenes de pagina. Se distribuye bajo licencia Apache 2.0 y soporta ingles, chino y japones. El modelo se usa a traves del paquete Python fdem, que construye el prompt de entrenamiento y valida y convierte las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de referencia en llama-server) |
| Tipos de cuantizacion | Q8_0 (9,5 GB), Q4_K_M (5,6 GB); proyector de vision en BF16 (0,92 GB) |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo base pertenece a la familia Qwen3.5 y de que es un modelo multimodal capaz de procesar texto e imagenes de pagina. La conversion a GGUF se realizo con llama.cpp b11146 a partir de los pesos bf16, con la plantilla de chat embebida. El proyector de vision se mantiene en BF16 porque es necesario para el procesamiento de imagenes de pagina.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta entrenado especificamente para una tarea: rellenar una lista de campos a partir de un documento, devolviendo un valor tipado por campo (nombres, numeros, fechas, horas, duraciones, listas y tablas) y null cuando el documento no declara el dato. El paquete fdem construye el prompt exacto con el que fue entrenado el modelo, lo que constituye una parte esencial del diseno: usar prompts propios no reproduce las condiciones de entrenamiento y los resultados no estan medidos.

## Capacidades

- Extraccion estructurada de campos tipados desde documentos en texto, imagen de pagina o pagina de PDF.
- Deteccion de campos ausentes: devuelve null con un motivo (null_reasons) cuando el documento no declara el valor.
- Respuesta con spans y confidence por campo, util para revision humana selectiva.
- Procesamiento de imagenes de pagina mediante el proyector de vision en BF16.
- Soporte de documentos con tablas y listas.
- Capacidades multilingues en ingles, chino y japones.
- Integracion con runtimes OpenAI-compatibles: llama.cpp, Ollama y LM Studio.
- No se menciona soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe la pagina y una lista de campos (numero de factura, fecha, importe total, NIF del emisor) y devuelve un valor tipado por campo, con null cuando el dato no aparece. Es adecuado por su entrenamiento especifico en documentos financieros y su politica de no inventar valores.
- Procesamiento de recibos y tickets: extraccion de totales, impuestos y fechas desde imagenes de pagina, usando el proyector de vision. La validacion de spans y confidence permite marcar los tickets dudosos para revision.
- Digitalizacion de formularios y contratos: rellenado de campos definidos por el usuario a partir de documentos largos, aprovechando la ventana de contexto de 16.384 tokens para contratos de varias paginas.
- Enriquecimiento de base documental: ejecucion de fdem como cliente delante de un runtime local (llama.cpp u Ollama) para poblar bases de datos con campos extraidos de forma masiva y determinista.
- Extraccion desde paginas web: captura de contenido de paginas y extraccion de campos estructurados (precios, fechas, nombres) en pipelines de scraping.
- Cumplimiento y revision documental: uso de null_reasons y confidence para localizar los campos que requieren revision humana, reduciendo el coste de validacion manual en flujos de KYC o auditoria.
- Despliegue en local con Ollama o LM Studio: ejecucion en estaciones de trabajo sin GPU de datacenter, gracias a la cuantizacion Q4_K_M (5,6 GB) y al proyector de vision de 0,92 GB.

## Benchmarks y rendimiento

Resultados medidos sobre esta misma variante con el benchmark fdem y fdem como cliente. "Misma respuesta que bf16" es la proporcion de campos en los que la respuesta coincide con la del modelo bf16.

Q8_0:

| Conjunto | Correctas | Incorrectas | En blanco | Campos vacios rellenados | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Retenido, ingles (2.957 declarados / 218 vacios) | 2.909 | 17 | 31 | 8 / 218 | 99,3% |
| Retenido, chino DRCD (948) | 917 | 21 | 10 | - | 98,7% |
| Retenido, japones JaWildText (1.077 / 156) | 1.027 | 48 | 2 | 6 / 156 | 99,8% |
| Uso real (1.757 / 389) | 1.601 | 111 | 45 | 20 / 389 | 98,5% |

Q4_K_M:

| Conjunto | Correctas | Incorrectas | En blanco | Campos vacios rellenados | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Retenido, ingles (2.957 declarados / 218 vacios) | 2.905 | 19 | 33 | 10 / 218 | 98,7% |
| Retenido, chino DRCD (948) | 919 | 20 | 9 | - | 95,5% |
| Retenido, japones JaWildText (1.077 / 156) | 1.026 | 49 | 2 | 4 / 156 | 97,6% |
| Uso real (1.757 / 389) | 1.586 | 125 | 46 | 21 / 389 | 93,9% |

Velocidad y memoria pico medidas en una RTX 5090 con llama-server (8 slots de 16.384 tokens, todas las capas en GPU) sobre 50 documentos del benchmark enviados como texto:

| Variante | Latencia mediana por documento | Throughput con 8 peticiones en vuelo | Memoria GPU pico |
|---|---|---|---|
| Q8_0 | 0,812 s | 2,2 documentos/s | 14,1 GiB |
| Q4_K_M | 0,827 s | 2,2 documentos/s | 11,0 GiB |

En la prueba de humo de la release con Ollama 0.40.18 y Q4_K_M sobre 50 filas retenidas, el modelo respondio las 25 filas con imagen de pagina y 44 de las 50 filas obtuvieron exactamente las mismas respuestas que con llama-server.

## Requisitos de hardware

- VRAM estimada: 14,1 GiB en GPU con Q8_0 y 11,0 GiB con Q4_K_M (medido en RTX 5090 con llama-server, 8 slots de 16.384 tokens y todas las capas en GPU).
- GPU recomendadas: RTX 5090 (medida de referencia); por memoria, Q4_K_M cabe en GPUs de 12 GB o mas y Q8_0 en GPUs de 16 GB o mas, aunque no se han publicado medidas en otros modelos de GPU.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 12 GB o mas y con Q8_0 en tarjetas de 16 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server con --mmproj), Ollama (mediante el Modelfile incluido), LM Studio, y fdem-serve como cliente delante del runtime con API en el puerto 8000.
- Latencia y throughput: mediana de 0,812 s por documento con Q8_0 y 0,827 s con Q4_K_M en RTX 5090; 2,2 documentos por segundo con 8 peticiones en vuelo en ambas variantes.
- Nota: la confianza por campo requiere log-probabilidades por token del runtime; en LM Studio no estan disponibles y todos los valores de confidence quedan en null.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de extraccion documental, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, esta variante se compara con su propio modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fdem-9b-GGUF (Q8_0) | 8,95B | 16.384 | GGUF | Apache 2.0 | 99,3% de coincidencia con bf16 en ingles retenido |
| fdem-9b-GGUF (Q4_K_M) | 8,95B | 16.384 | GGUF | Apache 2.0 | 98,7% de coincidencia con bf16 en ingles retenido; 11,0 GiB de VRAM |
| fdem-9b (bf16) | 8,95B | no disponible | safetensors | Apache 2.0 | Referencia de calidad; requiere mas memoria |

## Limitaciones y advertencias

- Los resultados publicados corresponden a esta variante concreta y con fdem como cliente; no deben extrapolarse a los resultados del modelo bf16.
- Llamar a Ollama o llama.cpp directamente con un prompt propio omite el prompt entrenado y las comprobaciones de respuesta; esos resultados no estan medidos.
- A traves de llama.cpp o LM Studio, una peticion sin mensaje de sistema recibe un prompt por defecto de la plantilla de chat embebida, que tampoco es el prompt entrenado de fdem.
- La confianza por campo depende de las log-probabilidades por token; sin ellas (por ejemplo, en LM Studio) todos los valores de confidence son null y un umbral min_confidence rechaza todos los valores rellenados.
- El modelo esta entrenado para tres idiomas (ingles, chino y japones); el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion mitigado por diseno (devuelve null con motivo), pero persisten errores: en uso real, 111 respuestas incorrectas y 20 campos vacios rellenados con Q8_0 sobre 1.757 campos declarados y 389 vacios.
- Uso fuera de alcance segun el autor: decisiones sobre personas sin revision humana (credito, contratacion y ambitos similares).
- La cuantizacion Q4_K_M reduce la coincidencia con bf16 hasta el 93,9% en el conjunto de uso real, frente al 98,5% de Q8_0.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/davidleitw/fdem-9b-GGUF
- Modelo base: https://huggingface.co/davidleitw/fdem-9b
- Repositorio GitHub del paquete fdem: https://github.com/davidleitw/fdem
- Referencia de la API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetas de uso: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados completos: https://github.com/davidleitw/fdem/blob/master/docs/results.md#compressed-variants
- Benchmark fdem: https://huggingface.co/datasets/davidleitw/fdem-benchmark
