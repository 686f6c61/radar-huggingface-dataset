# jeryjs/koharu-layout-highres-sumi-onnx

## Resumen

`jeryjs/koharu-layout-highres-sumi-onnx` es un conjunto de reexportaciones a ONNX del modelo `mayocream/koharu-layout-highres`, un detector de layout para paginas de manga basado en RF-DETR. Lo publica el autor `jeryjs` para su uso dentro de Sumi, un proyecto de traduccion ligera de manga. El modelo original trabaja con un lado de entrada fijo de 1920 px; estas exportaciones reducen ese lado a 792, 1032 o 1272 px para que el grafo quepa y sea lo bastante rapido en CPU y telefonos moviles.

La arquitectura es la misma del modelo base (RF-DETR, con cabeza de deteccion y cabeza de segmentacion), y no se ha reentrenado, cuantizado ni podado: solo cambia el tamano de entrada y se reescriben las operaciones de atencion a fp16 mediante `com.microsoft.MultiHeadAttention`. Se mantienen las mismas clases (`text`, `onomatopoeia`, `bubble`, `panel`, background), los mismos pesos y el mismo postprocesado.

Es relevante porque demuestra una ruta practica de despliegue de un detector de layout de alta resolucion en dispositivos con poca memoria: segun las mediciones del autor, la variante de 792 px ocupa 1,9 GB de pico en un Galaxy M52 (SD778G, 8 GB) y procesa una pagina completa en 16,4 s de mediana, mientras que los grafos de 1272 y 1920 px agotan la memoria en ese telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector transformer con cabeza de segmentacion), exportado a ONNX; atencion en fp16, resto en fp32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; lado de entrada fijo de 792, 1032 o 1272 px) |
| Tipos de cuantizacion | no se aplica cuantizacion; fp16 en nodos de atencion y en la cabeza de mascaras, fp32 en el resto |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las clases son independientes del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 23 + `com.microsoft` para el grafo principal; opset 17 para la cabeza de mascaras) |

Detalles de interfaz por variante:

| Lado | `pixel_values` | `spatial_features` | `mask_logits` |
|---|---|---|---|
| 792 | `[1, 3, 792, 792]` | `[1, 256, 66, 66]` | `[1, K, 198, 198]` |
| 1032 | `[1, 3, 1032, 1032]` | `[1, 256, 86, 86]` | `[1, K, 258, 258]` |
| 1272 | `[1, 3, 1272, 1272]` | `[1, 256, 106, 106]` | `[1, K, 318, 318]` |

Salidas del grafo principal: `pred_logits [1, 300, 5]`, `pred_boxes [1, 300, 4]`, `spatial_features` y `query_features [1, 300, 256]`. La cabeza de mascaras recibe `spatial_features` y `query_features [1, K, 256]`, donde K es el numero de queries que se conservan tras aplicar el umbral.

## Arquitectura y entrenamiento

El modelo base es RF-DETR, un detector de objetos del tipo DETR entrenado por Roboflow, adaptado aqui a la deteccion de layout de manga. La salida del grafo principal incluye logits sobre cinco clases (texto, onomatopeya, bocadillo, panel y fondo), cajas delimitadoras y caracteristicas espaciales y de consulta que alimentan una cabeza de segmentacion separada. El modelo original `mayocream/koharu-layout-highres` esta ajustado a partir de RF-DETR; los detalles concretos del dataset de ajuste, el numero de tokens o imagenes y la composicion no se recogen en la informacion disponible.

Esta ficha no modifica el entrenamiento: no hay reentrenamiento, cuantizacion ni poda. Los cambios son de exportacion. El grafo principal se exporta con lados de 792, 1032 o 1272 px (RF-DETR exige multiplos de 24) y la cabeza de mascaras se ajusta al tamano de caracteristicas correspondiente. Las operaciones `Attention` estandar de opset 23 se reescriben a `com.microsoft.MultiHeadAttention` en fp16, lo que reproduce el formato del export de 1920 px de `perennialtech`. La cabeza de segmentacion se separa en un grafo fp16 independiente, de modo que puede omitirse, ejecutarse sobre menos queries o cargarse por separado. Segun el autor, con el conjunto de herramientas fijado la exportacion es identica byte a byte entre maquinas, salvo los grafos principales de 1032 y 1272 px, que se generaron con una version anterior y cuyas salidas coinciden igualmente (max |diff| 0.0 en ONNX Runtime CPU).

## Capacidades

- Deteccion de objetos de layout en paginas de manga con cinco clases: texto, onomatopeya, bocadillo, panel y fondo.
- Prediccion de cajas delimitadoras (`pred_boxes`) y logits de clase (`pred_logits`) para hasta 300 queries.
- Segmentacion de instancias mediante la cabeza de mascaras separada, que devuelve `mask_logits` para las K queries seleccionadas por umbral.
- Inferencia en CPU y en telefonos moviles gracias a las entradas reducidas de 792, 1032 y 1272 px.
- Ejecucion en ONNX Runtime, con soporte de la extension `com.microsoft` para atencion en fp16.
- Separacion opcional de la cabeza de mascaras para ejecutarla solo sobre consultas relevantes o en otro dispositivo.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni capacidades multilingues en sentido estricto.

## Casos de uso

- Traduccion automatica de manga en movil: el modelo detecta bocadillos, textos y onomatopeyas con la variante de 792 px en un telefono de 8 GB, donde el grafo de 1920 px agota la memoria; Sumi usa esa variante como predeterminada del preset `mobile-8g`.
- Procesamiento por lotes en CPU de escritorio: la variante de 1272 px procesa una pagina completa en 12,3 s de mediana en CPU de escritorio, adecuada para digitalizar capitulos enteros en un servidor sin GPU.
- Pipeline de OCR de manga: las cajas y mascaras de texto alimentan la etapa de reconocimiento optico de caracteres, con una tasa de coincidencia exacta de OCR frente al modelo de 1920 px del 98 % en 792 px y del 99 % en 1272 px.
- Limpieza y reinpintado de paginas: las mascaras de texto y onomatopeyas permiten aplicar inpainting sobre las regiones detectadas antes de sobreimprimir la traduccion.
- Analisis estructural de paginas: las clases `panel`, `bubble` y `background` permiten reconstruir la lectura de la pagina por paneles y ordenar el contenido para edicion digital o archivo.
- Integracion en aplicaciones de escritorio ligeras: el grafo de 792 px ocupa unos 173 MB y la cabeza de mascaras unos 2,2 MB, de modo que el conjunto de dos ficheros cabe en un instalador pequeno y no requiere GPU.
- Evaluacion comparativa de calidad frente al modelo de alta resolucion: las cifras de recall frente al modelo de 1920 px (0,90 en 792, 0,93 en 1032 y 0,92 en 1272) permiten elegir el compromiso tamano-memoria adecuado para cada dispositivo.

## Benchmarks y rendimiento

Las cifras publicadas por el autor miden el pipeline completo de Sumi sobre un corpus de 15 paginas (Yotsuba&!, Toradora! y una pagina en chino) y comparan contra el mismo pipeline con el modelo de 1920 px. No son metricas AP oficiales; para AP hay que consultar la tarjeta del modelo original.

| Lado | Recall vs 1920 | OCR exact vs 1920 | Dispositivo | Tiempo por pagina (p50) | Memoria pico |
|---|---:|---:|---|---:|---:|
| 792 | 0,90 | 0,98 | Galaxy M52 (SD778G, 8 GB), 4 hilos | 16,4 s (p90 21,5 s) | 1,9 GB |
| 1032 | 0,93 | 0,96 | Galaxy M52, 4 hilos | 30,7 s (p90 36,9 s) | 2,8 GB |
| 1272 | 0,92 | 0,99 | CPU de escritorio solo | 12,3 s | 7,1 GB |

Los tiempos corresponden a la pagina completa de Sumi (deteccion, OCR, inpainting, traduccion y rotulado), no solo a este modelo. En GPU (RTX 5070 Ti) el autor mide unos 2,8 GB de VRAM a 1272 px y 1,9 GB a 1032 px. Los grafos de 1272 y 1920 px agotan la memoria en el Galaxy M52.

## Requisitos de hardware

- Memoria pico segun las mediciones del autor: 1,9 GB en la variante de 792 px y 2,8 GB en la de 1032 px sobre un telefono con 8 GB de RAM; 7,1 GB en la de 1272 px sobre CPU de escritorio.
- VRAM en GPU: aproximadamente 2,8 GB a 1272 px y 1,9 GB a 1032 px en una RTX 5070 Ti.
- Consumo de disco: el grafo de 792 px ocupa 172.919.398 bytes; los de 1032 y 1272 px, unos 175 MB cada uno; la cabeza de mascaras fp16, 2.159.005 bytes en las tres variantes. El repositorio completo pesa 0,5 GB.
- Cabe en telefonos moviles con 8 GB de RAM solo en la variante de 792 px y con 4 hilos; las variantes de 1032 y 1272 px agotan la memoria en el Galaxy M52 probado (aunque 1032 px se midio tambien en ese dispositivo con un pico de 2,8 GB).
- En tarjetas de consumo: no hay datos especificos por modelo, pero los picos de VRAM medidos (1,9-2,8 GB) entran en cualquier GPU de consumo moderna con al menos 4 GB.
- Opciones de despliegue: ONNX Runtime, con soporte de la extension `com.microsoft` para `MultiHeadAttention`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: los tiempos publicados son de pipeline completo, no por modelo aislado; no se han publicado cifras de throughput por segundo ni latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jeryjs/koharu-layout-highres-sumi-onnx` | no disponible | 792, 1032 o 1272 px fijos | no aplica | Apache 2.0 | ONNX en Hugging Face |
| `mayocream/koharu-layout-highres` | no disponible | 1920 px fijos | no aplica | Apache 2.0 | safetensors en Hugging Face |
| `perennialtech/koharu-layout-highres-onnx` | no disponible | 1920 px | no aplica | no disponible | ONNX en Hugging Face |

No se dispone de datos de parametros ni de benchmarks AP para las tres variantes en la informacion proporcionada; la comparacion disponible se limita a la resolucion de entrada, el formato y las mediciones de pipeline del propio autor frente al modelo de 1920 px.

## Limitaciones y advertencias

- Al reducir la entrada a 792 px se pierde recall: el autor observa que se omiten algunos bloques pequenos (una linea de precio, una insignia de capitulo, una interjeccion corta) y que en una ocasion el modelo confundio un codigo de barras dibujado a mano con texto.
- Las cifras de recall y coincidencia de OCR son relativas al propio pipeline con el modelo de 1920 px sobre un corpus de 15 paginas, no metricas estandar de Manga109; no deben compararse con AP publicados.
- No se han publicado datos sobre sesgos, sesgos idiomaticos ni comportamiento fuera del dominio de manga.
- Como detector, puede alucinar detecciones sobre elementos graficos que no son texto ni bocadillos, como muestra el caso del codigo de barras.
- Las variantes de 1272 y 1920 px agotan la memoria en el dispositivo movil probado; en produccion movil hay que elegir 792 o, con cuidado, 1032.
- La cabeza de mascaras debe cargarse como grafo separado y alimentarse solo con las queries que superen el umbral; omitir ese filtrado aumenta el coste de segmentacion.
- Los grafos principales de 1032 y 1272 px proceden de una version anterior del conjunto de herramientas; una reexportacion produce una estructura distinta aunque con salidas identicas.
- La licencia Apache 2.0 permite uso comercial con atribucion; hay que conservar `LICENSE` y `NOTICE`, con atribucion a Koharu Layout HighRes (© 2026 Mayo Takanashi) y a RF-DETR de Roboflow.
- El modelo no procesa lenguaje natural: no admite prompts, tool calling ni razonamiento multi-paso; cualquier funcionalidad de ese tipo debe implementarse en capas externas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jeryjs/koharu-layout-highres-sumi-onnx
- Modelo base: https://huggingface.co/mayocream/koharu-layout-highres
- Export ONNX de referencia a 1920 px: https://huggingface.co/perennialtech/koharu-layout-highres-onnx
- Proyecto Sumi: https://github.com/jeryjs/sumi_lightweight-manga-translation
- RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
