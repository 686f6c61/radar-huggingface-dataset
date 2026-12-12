# litert-community/LFM2.5-Encoder-350M-Spellchecker

## Resumen

LFM2.5-Encoder-350M-Spellchecker es un modelo de correccion gramatical y ortografica (GEC, *grammatical error correction*) desarrollado originalmente por LiquidAI y convertido a formato LiteRT (`.tflite`) por la comunidad litert-community para inferencia en dispositivo (*on-device*). Se trata de un encoder de 350 millones de parametros con arquitectura de tipo GECToR, un esquema de etiquetado token a token con dos cabezas que corrige errores aplicando ediciones locales (`$KEEP`, `$DELETE`, `$REPLACE_<pieza>`, `$APPEND_<pieza>`) sobre la secuencia de entrada.

El modelo resuelve un problema muy concreto y acotado: la deteccion y correccion de errores ortograficos y gramaticales en texto, sin generacion autoregresiva. Funciona completamente offline, con una unica firma de inferencia (`gec_128`) que procesa secuencias de hasta 128 tokens y devuelve logits de etiqueta y un *gate* de deteccion de error. Su relevancia actual reside en que permite integrar correccion de texto en aplicaciones moviles y de escritorio sin conexion, con un consumo de memoria y latencia compatibles con telefonos de gama alta.

La version publicada en este repositorio es una cuantizacion y empaquetado para LiteRT del modelo base `LiquidAI/LFM2.5-Encoder-350M-Spellchecker`, distribuida bajo licencia LFM 1.0. Incluye dos variantes de pesos (int8 dynamic-range de 429 MB y fp16 de 847 MB) y un tokenizer BPE de 64 400 piezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer estilo GECToR con dos cabezas (etiquetado de edicion + deteccion de error) |
| Parametros totales | 350 M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (firma `gec_128`, batch 1, padding a la derecha) |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`, 429 MB) y fp16 (847 MB) |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (identificador `lfm1.0`, etiqueta `other`) |
| Formato de pesos | TFLite (`.tflite`), unico archivo por variante; tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 350 M de parametros que sigue el paradigma GECToR: en lugar de generar la frase corregida de forma autoregresiva, predice para cada token de entrada una etiqueta de edicion perteneciente a un espacio de 128 802 etiquetas. Ese espacio se compone de `$KEEP` (0), `$DELETE` (1), `$REPLACE_<pieza>` (desde 2 hasta 2+V) y `$APPEND_<pieza>` (a continuacion), con V = 64 400 piezas BPE. Adicionalmente, una segunda cabeza (`detect_logits`, dos clases) estima la probabilidad de que cada token forme parte de un error, actuando como puerta que filtra las ediciones.

La decodificacion replica el algoritmo del repositorio base: se toma el argmax de las etiquetas, se filtran aquellas cuyo `softmax(detect)[1]` queda por debajo de `min_error_prob`, se aplican las ediciones de derecha a izquierda y se repite el proceso hasta que el texto deja de cambiar, con un maximo de 3 pasadas. El modelo base incluye opcionalmente un *reranker* en PyTorch para su punto de operacion de maxima precision, que en esta version permanece en el host (no se ha convertido a LiteRT). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Correccion ortografica y gramatical token a token mediante etiquetado de ediciones.
- Deteccion de errores por token mediante la cabeza `detect_logits` (probabilidad de error).
- Aplicacion iterativa de correcciones (hasta 3 pasadas) hasta convergencia del texto.
- Funcionamiento completamente offline, sin llamadas de red.
- Inferencia en dispositivo en movil y escritorio mediante LiteRT.
- Soporte de ejecucion en NPU Snapdragon (Hexagon) con la variante fp16 compilada AOT.
- Integracion con el tokenizer estandar de Hugging Face (`tokenizer.json`).
- No soporta generacion de texto libre, tool calling, agentes ni vision: es un modelo discriminativo de etiquetado.

## Casos de uso

- Correccion en teclados moviles: integrar la firma `gec_128` en un teclado Android o iOS para corregir la frase antes de enviarla, aprovechando los 64 ms por pasada medidos en iPhone 17 Pro y el tamano de 429 MB del archivo int8.
- Procesamiento de texto offline en escritorio: corregir borradores o notas en aplicaciones de escritorio sin conexion, con 49,8 ms por pasada en Apple M4 Max usando el archivo int8.
- Preprocesado de datos para pipelines de NLP: normalizar texto de entrada (tuits, resenas, formularios) antes de alimentar modelos downstream, reduciendo ruido ortografico de forma determinista y repetible.
- Revision de contenido en editores: marcar tokens con alta probabilidad de error usando `detect_logits` y sugerir correcciones locales sin reescribir la frase completa.
- Asistentes de escritura en aplicaciones web progresivas: ejecutar el modelo en el navegador o en el dispositivo del usuario mediante LiteRT, evitando enviar texto sensible a servidores.
- Correccion en dispositivos con NPU: desplegar la variante fp16 compilada AOT en la NPU Hexagon de Snapdragon para liberar CPU en telefonos de gama alta.
- Filtrado de calidad en corpus: aplicar el modelo como paso de limpieza en la construccion de datasets, usando el *gate* de deteccion para identificar oraciones con errores y descartarlas o corregirlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son de latencia de inferencia:

| Dispositivo | Hilos | Una pasada `gec_128` (int8) |
|---|---|---|
| Apple M4 Max (macOS) | 8 | 49,8 ms |
| iPhone 17 Pro | 6 | 64 ms |

Las cifras de Mac corresponden a la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 y XNNPACK. La cifra de iPhone proviene de la comprobacion en dispositivo con la API C de TFLite, SignatureRunner y XNNPACK.

## Requisitos de hardware

- VRAM/memoria: el archivo int8 ocupa 429 MB y el fp16 847 MB; la memoria de trabajo adicional depende del runtime LiteRT y de XNNPACK.
- GPU recomendadas: no aplica de forma directa; el modelo esta pensado para CPU y NPU. En escritorio puede ejecutarse en CPU Apple Silicon (M4 Max medido) y en CPU x86 con XNNPACK.
- Consumer GPU: no se documenta soporte de GPU de consumo; el objetivo son CPU moviles y de escritorio y NPU Hexagon.
- Cabe en movil: si, con el archivo int8 (429 MB); el fp16 excede los limites de memoria de CPU en telefono segun la model card y se reserva para NPU o escritorio.
- Opciones de despliegue: runtime LiteRT (`ai-edge-litert` en Python, API C de TFLite, SignatureRunner en Android/iOS), con XNNPACK como backend de CPU; compilacion AOT para NPU Hexagon de Snapdragon.
- Latencia: 49,8 ms por pasada en Apple M4 Max (8 hilos) y 64 ms en iPhone 17 Pro (6 hilos) con int8; hasta 3 pasadas por correccion.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo base sin cuantizar es `LiquidAI/LFM2.5-Encoder-350M-Spellchecker`, del que esta version es una conversion a LiteRT; no se han facilitado alternativas de la misma categoria (correccion gramatical on-device) con las que comparar parametros, contexto o licencia.

## Limitaciones y advertencias

- Ventana de contexto fija de 128 tokens: el script de ejemplo aborta si la entrada excede ese limite; no hay truncado automatico documentado.
- Modelo discriminativo: no genera texto libre ni mantiene conversaciones; solo aplica ediciones locales sobre la secuencia de entrada.
- El *reranker* opcional del modelo base (punto de operacion de maxima precision) no esta incluido en esta conversion y debe ejecutarse en el host.
- La variante fp16 puede superar los limites de memoria de CPU en telefonos; en movil se recomienda el archivo int8 o la NPU.
- No se documentan sesgos conocidos, cobertura idiomatica ni tasas de alucinacion en la informacion disponible; al ser un corrector, el riesgo principal es introducir correcciones erroneas en texto ya correcto, mitigable elevando `min_error_prob`.
- Licencia LFM 1.0: es necesario revisar los terminos del archivo `LICENSE` del repositorio antes de un uso comercial, ya que la licencia se etiqueta como `other`.
- El modelo es una conversion de la comunidad (`litert-community`), no una publicacion oficial de LiquidAI; la calidad de la cuantizacion int8 dynamic-range no esta validada con benchmarks en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Spellchecker
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Spellchecker
- Demo Space: https://huggingface.co/spaces/LiquidAI/spellchecker
