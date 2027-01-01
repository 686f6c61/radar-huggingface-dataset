# cstr/heocr-fullypointed-v1.0-GGUF

## Resumen

`heocr-fullypointed-v1.0-GGUF` es la version en formato GGUF del modelo `HeOCR/heocr-reader-fullypointed` de v1.0, un reconocedor OCR especializado en hebreo completamente vocalizado, publicado por el usuario `cstr` para el motor `heocr_crnn` de CrispEmbed. Convierte el ONNX original (18,3 MB) en artefactos F16 y Q8_0 consumibles por el runtime `src/heocr_crnn_ocr.cpp` del proyecto CrispEmbed, con identificador de motor 32 (`--ocr-engine heocr-crnn`) y la variable `CRISPEMBED_HEOCR_CRNN_OCR=1`.

El modelo es una CRNN (red convolucional recurrente) con cabeza Transformer: seis convoluciones 3x3 sobre entrada en escala de grises de 48 px de altura, seguidas de ocho capas Transformer (FFN 1536, 8 cabezas, head_dim 48) y decodificacion CTC codiciosa sobre 162 clases (0 = blank). Cuenta con 15.277.090 parametros en los metadatos del Hub y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en ofrecer un OCR hebreo local y ligero (repo de 0,1 GB) con fidelidad casi exacta respecto al modelo de referencia: en la barrida de cuantizacion sobre 6 lineas de desarrollo, F16 y Q8_0 mantienen las 6 lineas decodificadas identicas con 0/953 cambios de argmax por frame y un coseno global de logits minimo de 0,9999958.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza Transformer (`heocr.crnn.line.v1`): 6 convoluciones 3x3 + 8 capas Transformer, salida CTC |
| Parametros totales | 15.277.090 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo OCR por linea, sin ventana de texto; entrada de imagen hasta 2048 px de ancho x 48 px de alto) |
| Tipos de cuantizacion | F16 y Q8_0 (distribuidos); la barrida de evaluacion cubrio tambien Q6_K, Q5_K, Q4_K, Q4_0, IQ4_NL y variantes con overrides de head/attention |
| Idiomas soportados | Hebreo (`he`), incluido hebreo completamente vocalizado (puntado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16: 32.465.344 bytes; Q8_0: 19.011.680 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `heocr.crnn.line.v1`. La entrada es una imagen en escala de grises de 48 px de altura normalizada como `1 - pixel/255`; el preprocesado consiste en un redimensionado con Pillow hasta `(clamp(ceil(w*48/h) redondeado hacia arriba a multiplo de 4, 4, 2048), 48)` con interpolacion bilineal. El cuerpo tiene seis convoluciones 3x3 que producen representaciones de 384 dimensiones, seguidas de ocho capas Transformer con FFN de 1536, 8 cabezas y head_dim 48, y una cabeza lineal CTC de logits crudos sobre 162 clases (indice 0 = blank). La decodificacion es CTC codiciosa con confianza softmax sobre frames no blank, `min_confidence` 0,8, y limpieza posterior de ida y vuelta de letras, samekh y bidireccionalidad, mas ordenacion canonica de marcas.

La model card menciona que la version puntada v2.0 incorpora una entrada `convention` (0 moderna, 1 biblica, 2 liturgica) y dos etapas de correccion post-cabeza almacenadas en metadatos GGUF, con un router visual de cantilacion que selecciona la convencion si no se fija manualmente; esta version v1.0 no incluye esas etapas. No se informan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la mencion al panel sintetico `HeOCR/pointed-synthetic-train` bajo CC0-1.0) ni si hubo RLHF o DPO. Tampoco se detalla una innovacion tecnica mas alla del propio pipeline de conversion y verificacion por etapas frente a ONNX Runtime (76 etapas, 0 fallos en F32 y F16, texto decodificado identico y 0 discrepancias de argmax por frame).

## Capacidades

- Reconocimiento optico de caracteres de lineas en hebreo completamente vocalizado (con nikud y marcas de cantilacion).
- Decodificacion CTC con confianza softmax por frame y umbral configurable (`min_confidence` 0,8 por defecto).
- Postproceso integrado: normalizacion de samekh, correccion de ida y vuelta de letras, manejo bidireccional y ordenacion canonica de marcas.
- Entrada de imagen en escala de grises con ancho variable hasta 2048 px y altura fija de 48 px.
- Conversion y ejecucion en el runtime CrispEmbed (`--ocr-engine heocr-crnn`, variable `CRISPEMBED_HEOCR_CRNN_OCR=1`) con seleccion de modelo por arquitectura GGUF.
- No soporta generacion de texto libre, razonamiento, codigo, tool calling, agentes, vision general ni audio: es un modelo OCR de proposito especifico.

## Casos de uso

- Digitalizacion de libros y documentos hebreos vocalizados: el modelo transcribe lineas con nikud y cantilacion, un caso que los OCR multilingues genericos cubren peor por la densidad de marcas diacriticas.
- Procesamiento de textos biblicos y liturgicos: las marcas de cantilacion y la vocalizacion completa son habituales en estos corpus, y la salida CTC con postproceso de ordenacion de marcas encaja con ese formato.
- Indexacion y busqueda full-text en archivos hebreos: el modelo alimenta un pipeline OCR que extrae texto legible para motores de busqueda sobre facsimiles o escaneos.
- Digitalizacion de prensa y correspondencia historica en hebreo: la licencia Apache-2.0 permite uso comercial y la huella de 0,1 GB reduce los costes de despliegue en flujos de digitalizacion masiva.
- Extraccion de datos en entornos con soberania del dato: al ejecutarse en local con el runtime CrispEmbed en CPU, evita enviar documentos sensibles a servicios OCR externos.
- Verificacion en pipelines de publicacion academica: permite comparar la transcripcion automatica con la version de referencia mediante las metricas de CER que reporta el autor.
- Validacion de calidad de escaneos: el umbral de confianza por frame permite marcar lineas con baja certeza (por debajo de 0,8) para revision humana.

## Benchmarks y rendimiento

El autor publica un panel acotado de CER sobre 100 lineas de `HeOCR/pointed-synthetic-train` (licencia CC0-1.0), ademas de las comprobaciones de cuantizacion:

| Metrica | Valor |
|---|---|
| CER normalizado micro | 0,0002 |
| CER normalizado macro | 0,0002 |
| CER crudo micro | 0,0017 |
| WER normalizado micro | 0,0010 |
| Latencia media | 1775 ms/linea (CPU local) |
| Fidelidad de cuantizacion Q8_0 vs F16 (6 lineas) | 6/6 lineas decodificadas identicas; 0/953 cambios de argmax por frame; coseno global de logits minimo 0,9999958 |
| Paridad por etapas frente a ONNX Runtime | 76 etapas, 0 fallos en F32 y F16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable en un modelo OCR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q8_0 ocupa 19,0 MB y el F16 32,5 MB, de modo que la huella en memoria es inferior a 100 MB incluyendo buffers de activacion para entradas de 2048x48 px.
- GPU recomendadas: no hay requisitos especificos; el autor documenta ejecucion en CPU local con 1775 ms/linea, y cualquier GPU consumer (incluidas GTX 1650 o iGPU) bajaría la latencia sin ser necesaria.
- Cabe en cualquier GPU consumer y en CPU: el modelo es completamente viable en equipos sin GPU dedicada.
- Opciones de despliegue: runtime `src/heocr_crnn_ocr.cpp` de CrispEmbed (`--ocr-engine heocr-crnn`, `CRISPEMBED_HEOCR_CRNN_OCR=1`). No se menciona soporte en llama.cpp, Ollama, vLLM ni TGI, ya que GGUF aqui se usa como contenedor de pesos para un runtime propio.
- Latencia y throughput estimados: 1775 ms por linea en CPU segun el autor; no se reportan cifras en GPU ni throughput agregado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables con datos verificables (por ejemplo, otros OCR hebreos bajo licencia permisiva o con soporte de vocalizacion). Se indica "no disponible".

## Limitaciones y advertencias

- Es un modelo de reconocimiento por linea: no procesa paginas completas ni reconstruye el orden de lectura de documento; el pipeline debe segmentar lineas y ordenarlas.
- Entrada en escala de grises con altura fija de 48 px y ancho limitado a 2048 px, y con redondeo a multiplos de 4: imagenes muy anchas pueden perder resolucion efectiva.
- Advertencia de la model card: las lecturas son responsabilidad del modelo, no de CrispEmbed; los detalles de datos y licencias de entrenamiento estan en `UPSTREAM.md` del repositorio de CrispEmbed.
- Riesgo de OCR erroneo en lineas con marcas de cantilacion o tipografia degradada; la confianza por frame y el umbral de 0,8 ayudan a detectarlo, pero no lo eliminan.
- La evaluacion de CER se hizo sobre un panel sintetico de 100 lineas, no sobre corpus reales, por lo que las cifras pueden no trasladarse a escaneos con ruido o tipografias historic​as.
- No incluye la entrada `convention` (moderna, biblica, liturgica) ni las etapas de correccion post-cabeza que si anuncia la version v2.0; los textos con rutas de cantilacion complejas quedan fuera del alcance de esta v1.0.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar `UPSTREAM.md` en CrispEmbed para confirmar las condiciones del modelo base.
- El modelo solo admite hebreo; no sirve para otros idiomas ni para texto mezclado con arabe o latin sin un pipeline adyacente.

## Enlaces

- Hub: https://huggingface.co/cstr/heocr-fullypointed-v1.0-GGUF
- Modelo base: https://huggingface.co/HeOCR/heocr-reader-fullypointed
- Revision del modelo base: `9a6ccc8a68ea2eb50dd2246618be300f48746ce4` (archivo `heocr-reader-fullypointed-v1.0.onnx`, SHA-256 `e9adb8295069d0f5f93480f4f0d2d1a79807d38c4f30f7da1e31009e6a7f86ed`)
- Repositorio CrispEmbed (contenido referenciado en la model card, sin URL directa): runtime `src/heocr_crnn_ocr.cpp`, conversor `models/convert-heocr-crnn-to-gguf.py`, evidencias `tests/results/heocr-crnn/20270101/`
- Advertencia: las busquedas web sobre "cstr" solo devuelven resultados sobre reactores CSTR y funciones `CStr` de Visual Basic, sin relacion con el modelo.
