# mlboydaisuke/clairic-flash-LiteRT

## Resumen

Clairic Flash LiteRT es un port independiente del modelo Cloudflare/clairic-flash a LiteRT, publicado por el usuario mlboydaisuke. El modelo original convierte un estado (texto o JSON, con imagenes opcionales) y un esquema de campos tipados en respuestas estructuradas, donde cada campo extraido incluye una puntuacion de confianza. Este port sustituye la carga de pesos y las dos llamadas al backbone de 9B por ejecucion en LiteRT, manteniendo el runtime Python original del modelo.

La relevancia de este port radica en que permite ejecutar el backbone de 9B sin descargar ni cargar los shards safetensors originales, reduciendo la dependencia de PyTorch para el backbone (aunque PyTorch sigue siendo necesario para la cabeza de campos tipados). Es un paquete de 15,1 GB en disco que ocupa unos 25 GB con cache, verificado unicamente en CPU Linux x86.

El modelo esta orientado a extraccion de informacion estructurada con salida tipada y confianza por campo, un nicho concreto dentro del pipeline image-text-to-text. La licencia es Apache 2.0 y el modelo base es Cloudflare/clairic-flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer de 9B (Clairic Flash) ejecutado en LiteRT; runtime Python original con cabeza de campos tipados en PyTorch |
| Parametros totales | 9B (backbone) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en total (prompt + respuesta); cada imagen ocupa 768 tokens |
| Tipos de cuantizacion | no disponible (formato LiteRT/TFLite; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT/TFLite (directorio `litert/`); no es un archivo `.litertlm` |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic-flash emplea un backbone de 9B parametros que procesa un estado de entrada (texto o JSON, con imagenes opcionales) junto con un esquema de campos tipados, y produce respuestas estructuradas donde cada campo extraido lleva asociada una confianza. El port a LiteRT reemplaza la carga de los shards safetensors y las dos llamadas al backbone por ejecucion en LiteRT, y redimensiona las imagenes al tamano que espera el encoder de vision (768x1024, ancho x alto).

El runtime conserva la cabeza de campos tipados en PyTorch y requiere transformers, xgrammar y PyTorch. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del entrenamiento original en la informacion proporcionada.

## Capacidades

- Extraccion de informacion estructurada a partir de texto o JSON y esquemas de campos tipados.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), con redimensionado a 768x1024 antes del encoder de vision.
- Salida con confianza por campo extraido, util para filtrar o priorizar resultados.
- Soporte de salida estructurada mediante xgrammar en el runtime.
- Entrada multimodal: acepta imagenes (el runtime original admite hasta cuatro; este port se probo con una por peticion).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas: el modelo toma el texto o la imagen de una factura y un esquema de campos (importe, fecha, emisor) y devuelve cada valor con su confianza, permitiendo automatizar la contabilidad con umbrales de confianza.
- Procesamiento de tickets de compra: a partir de la imagen de un recibo, extrae campos como impuesto, comercio y total; el ejemplo incluido (`receipt.json` con `receipt.png`) demuestra este flujo con nombres ficticios.
- Lectura de etiquetas de producto: el ejemplo `label.json` con `label.png` muestra la extraccion de campos tipados desde una imagen de etiqueta, adecuado para catalogacion automatizada.
- Validacion de documentos con confianza: al recibir una confianza por campo, un pipeline puede aceptar automaticamente los campos con confianza alta y derivar a revision humana los que queden por debajo de un umbral.
- Extraccion desde JSON de estado: el ejemplo `invoice.json` (ejemplo de texto de la model card original) muestra el uso sin imagen, util para integrar en pipelines donde el estado ya llega como JSON estructurado.
- Prototipado en CPU Linux x86: al ejecutarse en CPU con LiteRT y sin necesidad de los shards safetensors, sirve para validar flujos de extraccion estructurada en entornos sin GPU, siempre que se acepten tiempos de ejecucion largos (hasta 600 s por peticion por defecto).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente comprobaciones de equivalencia con el runtime original:

| Comprobacion | Resultado |
|---|---|
| Campos de texto extraidos coincidentes | 18 de 18 |
| Campos de imagen extraidos coincidentes | 11 de 11 |
| Diferencia maxima de confianza y probabilidad nula (texto) | 0,014 |
| Diferencia de confianza en imagen (impuesto del recibo) | 0,92 en este port frente a 0,80 en el original |
| Diferencia de confianza en imagen (numero de seguimiento del paquete) | 0,68 en este port frente a 0,99 en el original |
| Memoria pico en ejecucion | 21,5 GiB |
| Peticion JSON corta de recibo (34 llamadas de generacion) | 669 s en CPU Xeon E5-2620 v3 (16 hilos) |
| Llamada mas larga medida | 982 tokens (una imagen y 214 tokens de texto) |

## Requisitos de hardware

- VRAM/RAM estimada: 21,5 GiB de memoria pico en ejecucion segun la model card; el directorio `litert/` ocupa 15 GB en disco antes de la primera carga y unos 25 GB con cache.
- GPU recomendadas: no disponible; el port solo se ha comprobado en CPU Linux x86 (Intel Xeon E5-2620 v3, 24 CPUs logicos, 16 hilos usados).
- Cabe en GPU consumer: no disponible; no se ha probado en GPU ni en telefono ni en Mac.
- Opciones de despliegue: ejecucion mediante el runtime Python original con LiteRT (`clairic_litert.install`), no es un archivo `.litertlm`, por lo que LiteRT-LM y aplicaciones de telefono no pueden cargarlo.
- Latencia y throughput: una peticion JSON corta de recibo (34 llamadas de generacion) tardo 669 s en la CPU comprobada con el limite de tiempo elevado; con el limite por defecto de 600 s fallo con `ClairInferenceError`. La primera instalacion y carga tardo 62 s; las dos siguientes, con cache XNNPACK presente (unos 9,8 GB), tardaron 37,6 s y 36,6 s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia es el modelo original Cloudflare/clairic-flash, del que este port deriva:

| Aspecto | Clairic Flash (original) | Clairic Flash LiteRT (este port) |
|---|---|---|
| Backbone | PyTorch con shards safetensors | LiteRT/TFLite sin shards safetensors |
| Tamano en disco | no disponible | 15 GB (unos 25 GB con cache) |
| Redimensionado de imagen | limite de 1,6 M pixeles | fijo a 768x1024 (estira imagenes horizontales) |
| Limite de peticion | 600 s | 600 s por defecto, configurable |
| Equivalencia de extraccion | referencia | 18/18 campos de texto y 11/11 de imagen |
| Licencia | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Solo se ha comprobado en CPU Linux x86; no se ha ejecutado en telefono ni en Mac.
- No es un archivo `.litertlm`: requiere el runtime Python original con transformers, xgrammar y PyTorch (PyTorch ejecuta la cabeza de campos tipados).
- Todas las imagenes se redimensionan a 768x1024 (ancho x alto) antes del encoder de vision, incluidas las derivadas por el runtime; las imagenes horizontales se estiran. El runtime original limita a 1,6 M pixeles, no a un tamano fijo.
- El decoder admite 4096 tokens en total (prompt con tokens de imagen mas respuesta); cada imagen consume 768 tokens. El paquete no comprueba la longitud y no se ha ejecutado ninguna peticion de mas de 4096 tokens, por lo que el comportamiento en ese caso es desconocido.
- Las dos peticiones con imagen probadas tenian una sola imagen; no se probaron varias imagenes (el original acepta cuatro) ni documentos PDF.
- El limite de tiempo por defecto de 600 s puede hacer fallar peticiones largas (una peticion de recibo de 34 llamadas tardo 669 s); hay que elevarlo como quinto argumento de `example.py` o mediante los atributos del backend.
- En imagenes, dos confianzas difieren notablemente del runtime original con la misma imagen redimensionada: el impuesto del recibo (0,92 aqui frente a 0,80 alli) y el numero de seguimiento del paquete (0,68 aqui frente a 0,99 alli).
- El redimensionado por si solo, en el runtime original, movio confianzas hasta 0,18 (impuesto del recibo de 0,62 a 0,80; comercio de 0,64 a 0,76).
- La cache XNNPACK se guarda en `litert/xnnpack_cache/` salvo que `CLAIRIC_LITERT_CACHE` indique otra carpeta; la model card menciona un comportamiento anomalo de XNNPACK si se proporciona una carpeta donde se esperaba el archivo de cache.
- Es un port independiente, no una publicacion de Cloudflare.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/clairic-flash-LiteRT
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Requisitos: https://huggingface.co/mlboydaisuke/clairic-flash-LiteRT/resolve/main/requirements.txt
