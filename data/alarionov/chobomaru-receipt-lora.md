# alarionov/chobomaru-receipt-lora

## Resumen

Chobomaru receipt-reading add-on es un adaptador LoRA (rank 16, alpha 32) publicado por alarionov sobre el modelo base google/gemma-4-E2B-it, distribuido como fichero GGUF de 48.345.056 bytes (f16, 410 tensores). Su funcion es convertir el texto OCR de un recibo de comercio japones en un registro estructurado con tienda, fecha, articulos, importes e impuestos, dentro de la aplicacion de contabilidad domestica offline Chobomaru Kakeibo (ちょうぼまる家計簿) para iPhone.

El adaptador se aplica en tiempo de ejecucion con llama.cpp (`--lora`) sobre una cuantizacion GGUF del modelo base, lo que permite ejecucion en dispositivo (on-device) sin depender de la nube. Es relevante porque muestra un patron de despliegue muy concreto: un adaptador pequeno, entrenado con datos generados por codigo y anotaciones derivadas de JaWildText, que se combina con una gramatica de salida y comprobaciones deterministas para evitar errores silenciosos en importes.

El modelo esta pensado exclusivamente para lectura de recibos japoneses (con algo de texto en ingles), no para conversacion general. La version publicada coincide byte a byte con el fichero `addon-v3b-clean-1` que distribuyen las versiones 1.0 y 1.0.1 de la app.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base google/gemma-4-E2B-it); adaptador de 410 tensores |
| Parametros totales | No disponible (el adaptador ocupa 48.345.056 bytes en f16; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en f16 GGUF; se aplica sobre bases GGUF Q4_K_M y "w5" (vocabulario reducido) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA f16, 410 tensores) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16, alpha 32 y dropout 0.05, almacenado como GGUF f16 con 410 tensores. Modifica las proyecciones query y output de la atencion en las 35 capas del modelo base, las proyecciones key y value de las capas 0 a 14 (las capas posteriores reutilizan su cache) y las proyecciones gate, up y down del feed-forward en todas las capas. Se entreno con PyTorch, transformers y PEFT sobre los pesos BF16 originales de google/gemma-4-E2B-it (revision `4adf15748de9e1a0097b6274cee9c15836c41c37`) y se convirtio despues a GGUF.

El entrenamiento uso como maximo una epoca con tasa de aprendizaje 1.5e-4 y parada temprana sobre un conjunto de desarrollo. El conjunto consta de 6.207 ejemplos: 5.953 recibos inventados generados por codigo (de 6.000 generados, 47 descartados por demasiado largos) con etiquetas tomadas del generador, y 254 recibos del split de desarrollo de JaWildText (llm-jp/JaWildText, Apache 2.0) cuyas etiquetas se derivaron por codigo a partir de las anotaciones del dataset. Ninguna etiqueta fue escrita por un modelo de lenguaje y no se uso hold-out para entrenar ni para elegir el adaptador. El adaptador no tiene tensores indexados por token, por lo que se aplica sin cambios al modelo de vocabulario reducido.

## Capacidades

- Extraccion de informacion estructurada: convierte texto OCR de recibos japoneses en un registro JSON con tienda, fecha, articulos, importes e impuestos.
- Generacion de texto condicionada por gramatica: la app restringe la salida a su formato JSON y luego valida con codigo que los importes cuadren y que los valores aparezcan en el texto del recibo.
- Procesamiento de texto en japones con presencia de texto en ingles.
- Ejecucion on-device en iPhone mediante llama.cpp con el adaptador aplicado en tiempo de ejecucion.
- No esta disenado para chat ni para generacion de texto abierta; la app lo usa solo para lectura de recibos.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso

- Contabilidad domestica en movil: la app Chobomaru Kakeibo captura la foto de un recibo, pasa el OCR (modelos PP-OCR ONNX del mismo autor) y usa este adaptador para obtener tienda, fecha, articulos e importes que se registran en el libro de gastos sin conexion.
- Digitalizacion masiva de recibos japoneses: en un pipeline por lotes con llama.cpp y `--lora` sobre la base Q4_K_M, el adaptador extrae registros estructurados de carpetas de recibos escaneados para conciliacion contable.
- Validacion de gastos en aplicaciones de finanzas personales: al estar pensado para salida JSON con gramatica, encaja en flujos donde el importe total debe cuadrar con la suma de lineas y con el texto del recibo.
- Pruebas de extraccion de informacion en dispositivo: sirve como referencia para medir cuanto puede hacer un modelo de ~2B con un LoRA especializado en un iPhone, sin enviar datos fiscales a la nube.
- Investigacion sobre adaptadores pequenos: el caso ilustra el uso de datos sinteticos generados por codigo combinados con un subconjunto etiquetado de JaWildText para una tarea de extraccion muy acotada.
- Integracion en pipelines de OCR + LLM: como etapa posterior al OCR, el adaptador normaliza la salida de texto libre a un esquema fijo que otras herramientas pueden consumir.

## Benchmarks y rendimiento

Evaluacion sobre el hold-out de recibos de JaWildText (349 recibos, una sola ejecucion, procesador de PC, generacion libre sin la gramatica de la app). Se mide el numero de recibos que superan todas las comprobaciones de la app y los errores silenciosos de dinero (aceptados con un total incorrecto):

| Modelo base | Comprobaciones superadas | Errores silenciosos de dinero |
|---|---|---|
| Q4_K_M (app 1.0) + este adaptador | 222 / 349 | 0 |
| w5 (app 1.0.1) + este adaptador | 226 / 349 | 0 |

No se publican resultados en telefono ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 48.345.056 bytes (unos 46 MiB) y se suma a la memoria del modelo base Gemma 4 E2B-it en la cuantizacion elegida (Q4_K_M o w5).
- GPU recomendadas: no se indican; el caso de uso principal es ejecucion en iPhone (on-device) con llama.cpp.
- Cabe en GPU de consumo: si, siempre que la base cuantizada quepa; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp tag b13132 con `--lora`; bases GGUF publicadas por el mismo autor (Q4_K_M de Unsloth y w5 con vocabulario reducido).
- Latencia y throughput: no disponibles; solo se menciona que las pruebas se hicieron en un procesador de PC, sin cifras.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el adaptador se apoya en google/gemma-4-E2B-it (Apache 2.0) y se distribuye junto a dos cuantizaciones GGUF del mismo autor:

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chobomaru-receipt-lora | LoRA f16 GGUF sobre Gemma 4 E2B-it | No disponible | Apache 2.0 | Hugging Face |
| chobomaru-gemma-4-e2b-it-q4km-gguf | Base GGUF Q4_K_M (app 1.0) | No disponible | Apache 2.0 | Hugging Face |
| chobomaru-gemma-4-e2b-it-w5-gguf | Base GGUF con vocabulario reducido (app 1.0.1) | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La salida no debe confiarse sin comprobaciones por codigo como las de la app: el propio autor lo advierte.
- Entrenado con recibos inventados y un conjunto pequeno de recibos publicos; recibos reales con otros disenos pueden leerse mal.
- Uso previsto restringido a lectura de recibos japoneses (con algo de texto en ingles) dentro de la app; no es un modelo de chat.
- No debe usarse para identificar personas o tiendas ni para elaborar perfiles, usos fuera de alcance senalados por la tarjeta de JaWildText.
- Los campos de metadatos del GGUF contienen una ruta de compilacion local y deben ignorarse; el modelo base real es google/gemma-4-E2B-it.
- Los datos de entrenamiento no se publican.
- Las imagenes de JaWildText muestran tiendas reales; su licencia no concede derechos de marca ni implica respaldo.
- Google no ha creado, revisado ni respaldado este adaptador.
- No se reportan resultados en telefono; las cifras de rendimiento son de PC.

## Enlaces

- Hugging Face: https://huggingface.co/alarionov/chobomaru-receipt-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base GGUF Q4_K_M: https://huggingface.co/alarionov/chobomaru-gemma-4-e2b-it-q4km-gguf
- Base GGUF w5: https://huggingface.co/alarionov/chobomaru-gemma-4-e2b-it-w5-gguf
- Modelos OCR: https://huggingface.co/alarionov/chobomaru-ppocr-onnx
- Aplicacion: https://chobomaru.kmgn.ai
- Codigo fuente: https://github.com/alarionov/chobomaru
- Dataset JaWildText: llm-jp/JaWildText (Apache 2.0)
- Paper JaWildText: arXiv:2603.27942 (ICDAR 2026)
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
