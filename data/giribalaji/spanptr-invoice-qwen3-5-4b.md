# giribalaji/spanptr-invoice-qwen3.5-4b

## Resumen

Spanptr-invoice-qwen3.5-4b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario giribalaji, especializado en la extraccion extractiva de campos de facturas digitales. A diferencia de los enfoques generativos habituales, el modelo no produce texto nuevo: localiza en el documento los caracteres donde empieza y termina cada valor solicitado, de modo que la respuesta es siempre un fragmento literal del documento original o un valor vacio. Esta restriccion elimina por diseno el riesgo de alucinacion en los valores extraidos.

El modelo esta disenado para facturas indias con GST en ingles y cubre siete campos concretos: InvoiceNumber, InvoiceDate, TotalAmount, SupplierName, SupplierGSTIN, BuyerName y BuyerGSTIN. Su arquitectura combina el backbone de Qwen3.5-4B con un adaptador LoRA de rango 16 (112 MB) y tres cabezas ligeras (start, end y null) de 16 MB que suman 3,9 millones de pesos. Todo el proceso se resuelve en una unica pasada forward, con latencias declaradas de 50 a 100 ms por factura en una GPU.

La relevancia de este modelo reside en su enfoque: para automatizacion documental en produccion, donde la trazabilidad y la ausencia de invencion son criticos, un extractor de spans con confianza por campo y probabilidad explicita de ausencia resulta mas adecuado que un LLM generativo. El repositorio incluye el paquete `spanptr` con cargador, constructor de prompts, decodificador, conversion de PDF a texto y un servidor FastAPI con endpoint `/extract`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA rango 16 y tres cabezas de span pointer (start, end, null) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 112 MB; las cabezas suman 3,9 millones de pesos; el backbone Qwen3.5-4B no se detalla en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el limite de tokens se configura en `spanptr_config.json`, pero no se especifica su valor) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Ingles (facturas indias con GST) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA y `heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de extraccion extractiva con punteros de span. El prompt coloca primero los nombres de los campos, despues el texto completo del documento y, por ultimo, una linea marcador por campo (por ejemplo, `InvoiceNumber =>`). De este modo, cuando el modelo alcanza cada marcador ya ha procesado el documento entero. Una unica pasada forward por el backbone Qwen3.5-4B con el adaptador LoRA produce las representaciones finales, que alimentan tres cabezas: la cabeza de inicio puntua cada token del documento como posible comienzo de la respuesta; la cabeza de fin hace lo propio con el final y ademas consulta el vector del token siguiente, ya que un modelo de izquierda a derecha no puede saber que un valor ha terminado hasta ver que viene despues; y la cabeza de null estima la probabilidad de que el campo no exista en el documento. La decodificacion se realiza en codigo: se elige el mejor par inicio-fin (hasta 64 tokens) y se copia el texto, o se devuelve vacio si la probabilidad de null supera 0,5.

El entrenamiento se realizo sobre facturas digitales con capa de texto, en ingles, del dominio fiscal indio (GST). Las etiquetas de los conjuntos de evaluacion provienen de una votacion entre tres modelos etiquetadores y no fueron verificadas por una persona, lo que constituye una limitacion importante a la hora de interpretar las metricas. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo extractivo de este tipo). El texto de entrada debe generarse con `spanptr/invoice_text.py`: palabras de PyMuPDF agrupadas en filas visuales, leidas de izquierda a derecha, con huecos amplios representados como tres espacios y las paginas posteriores precedidas por una linea `[page N]`. Texto con otra disposicion, como OCR crudo con otro orden de lectura, no ha sido probado.

## Capacidades

- Extraccion extractiva de siete campos de facturas: InvoiceNumber, InvoiceDate, TotalAmount, SupplierName, SupplierGSTIN, BuyerName y BuyerGSTIN.
- Salida por campo con valor copiado literalmente del documento, posiciones de caracter (`start_char`, `end_char`), confianza y probabilidad de ausencia (`p_null`).
- Deteccion de campos ausentes: devuelve `null` cuando la cabeza de null supera el umbral de 0,5.
- Procesamiento en una sola pasada para los siete campos simultaneamente.
- Conversion de PDF a texto integrada mediante PyMuPDF (hasta cuatro paginas en el ejemplo).
- Limpieza y normalizacion de valores con la funcion `tidy` (fechas a dd-mm-yyyy, importes numericos).
- Servidor FastAPI incluido con endpoint `/extract` para despliegue como servicio.
- No es un modelo conversacional ni soporta tool calling, agentes ni razonamiento multi-paso; su unica funcion es la extraccion de spans.
- Sin capacidades de vision, audio ni modo thinking.

## Casos de uso

- Automatizacion de cuentas a pagar: procesar lotes de facturas de proveedores en PDF digital y extraer numero, fecha, importe total y datos del proveedor para registrarlos en el ERP, con la ventaja de que cada valor es un fragmento literal verificable del documento.
- Validacion fiscal de GSTIN: extraer SupplierGSTIN y BuyerGSTIN y comprobar su formato y correspondencia contra registros fiscales, aprovechando la salida con posiciones de caracter para auditar el origen de cada dato.
- Digitalizacion de archivos contables: ingesta masiva de facturas historicas con capa de texto, usando la probabilidad de ausencia para marcar documentos incompletos que requieran revision manual.
- Enrutamiento documental: usar la confianza por campo y `p_null` como senales para derivar facturas dudosas a un flujo de revision humana, reduciendo el coste de verificacion.
- Integracion en pipelines de RPA: desplegar el servidor FastAPI incluido detras de un orquestador que envie PDFs y reciba JSON estructurado, con latencias de 50 a 100 ms por factura que permiten procesamiento en linea.
- Extraccion con trazabilidad para auditoria: al devolver `start_char` y `end_char`, el sistema puede resaltar en el visor del documento exactamente de donde se obtuvo cada valor, requisito habitual en entornos financieros regulados.
- Normalizacion de datos maestros: consolidar nombres de proveedores y compradores con la funcion `tidy` y comparacion difusa para deduplicar entidades en la base de datos de terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de evaluacion | Valores presentes correctos (%) | Campos ausentes vacios (%) | Global (%) |
|---|---|---|---|
| Facturas digitales privadas, 4.971 documentos reservados | 99,0 | 99,6 | 99,1 |
| Facturas digitales privadas, test de 200 documentos | 99,3 | 97,6 | 99,2 |

Criterios de correccion aplicados por el autor: importes iguales como numeros (tolerancia 0,01), fechas iguales tras parseo, numeros de factura y GSTIN con las mismas letras y digitos, y nombres con puntuacion de coincidencia difusa igual o superior a 80 (rapidfuzz). Las etiquetas de referencia provienen de una votacion de tres modelos etiquetadores y no fueron revisadas por una persona. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el ejemplo usa bfloat16 sobre Qwen3.5-4B, lo que en la practica requiere una GPU con al menos 8-10 GB de VRAM para el backbone completo mas el adaptador y las cabezas.
- GPU recomendadas: el autor declara 50-100 ms por factura en una GPU sin especificar modelo; por el tamano del backbone, una RTX 4090, L4 o A10 son opciones razonables, aunque no se confirma en la informacion.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), aunque no esta confirmado por el autor.
- Opciones de despliegue: el repositorio incluye `serve.py` (FastAPI con `/extract`) y `example.py` para uso por linea de comandos; requiere el paquete `spanptr` incluido en el repo y las dependencias torch, transformers>=5.20, peft>=0.21, safetensors, huggingface_hub y pymupdf. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un pipeline estandar de Transformers es poco probable que funcionen sin adaptacion.
- Latencia y throughput: 50-100 ms por factura en una GPU, una peticion a la vez, con los siete campos en la misma pasada. No se publican cifras de throughput con batching.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con el modelo base y con el enfoque generativo:

| Modelo | Enfoque | Parametros | Contexto | Licencia | Extraccion de facturas |
|---|---|---|---|---|---|
| spanptr-invoice-qwen3.5-4b | Extractivo con span pointers sobre Qwen3.5-4B | Adaptador LoRA 112 MB + cabezas 3,9 M | No disponible | Apache 2.0 | Especializado, 7 campos GST |
| Qwen/Qwen3.5-4B | Generativo generalista | No disponible en la informacion | No disponible | No disponible en la informacion | No especializado; requiere prompting |
| LLM generativo con prompting | Generativo | Variable | Variable | Variable | Riesgo de alucinacion en valores |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo siete campos de facturas indias con GST en ingles; no cubre otros tipos de documento ni otros idiomas.
- Dependencia del formato de texto: el modelo fue entrenado y evaluado con el texto generado por `spanptr/invoice_text.py`; otras disposiciones, como OCR crudo con distinto orden de lectura, no han sido probadas y pueden degradar gravemente el rendimiento.
- Etiquetas no verificadas por humanos: las metricas de evaluacion se basan en votaciones de tres modelos etiquetadores, por lo que pueden contener errores sistematicos que inflen o distorsionen los resultados.
- Metricas no verificadas de forma independiente: los valores de la model card los declara el autor y no han sido reproducidos por terceros.
- No es un modelo conversacional: no soporta chat, tool calling, agentes ni razonamiento multi-paso; intentar usarlo fuera de su proposito extractivo no dara resultados utiles.
- Requiere codigo especifico: necesita el paquete `spanptr` del repositorio y no funciona como pipeline estandar de Transformers, lo que limita su integracion con herramientas habituales de serving.
- Riesgo de alucinacion bajo por diseno (la salida es siempre texto del documento o vacio), pero persisten errores de localizacion de spans y falsos negativos en la deteccion de campos ausentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la informacion disponible.
- Sin adopcion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion externa y de casos de uso en produccion documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/spanptr-invoice-qwen3.5-4b
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B

No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos adicionales.
