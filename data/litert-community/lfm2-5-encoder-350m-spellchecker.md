# litert-community/LFM2.5-Encoder-350M-Spellchecker

## Resumen

LFM2.5-Encoder-350M-Spellchecker es un modelo encoder de LiquidAI especializado en corrección gramatical y ortográfica (GEC, *grammatical error correction*) mediante etiquetado a nivel de token. La versión aquí descrita es la conversión a LiteRT (`.tflite`) realizada por la comunidad litert-community para inferencia en dispositivo (*on-device*), sin conexión a red.

Se trata de un etiquetador de dos cabezas al estilo GECToR: una cabeza de etiquetas de edición (`$KEEP`, `$DELETE`, `$REPLACE_<pieza>`, `$APPEND_<pieza>`) sobre un espacio de 128.802 etiquetas y una cabeza de detección que estima la probabilidad de que cada token pertenezca a un error. El modelo base tiene 350 millones de parámetros y la conversión se distribuye en dos ficheros: uno int8 dinámico de 429 MB y otro fp16 de 847 MB.

Su relevancia radica en que permite corrección de texto completamente offline en móvil y escritorio con latencias de decenas de milisegundos por pasada, con soporte de NPU Hexagon de Snapdragon mediante compilación AOT del fichero fp16. El repositorio acumula 273 descargas y fue actualizado por última vez el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (modelo base LiquidAI LFM2.5-Encoder-350M), cabecera de etiquetado dual GECToR-style |
| Parametros totales | 350M (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (firma única `gec_128`, batch 1, padding a la derecha) |
| Tipos de cuantizacion | int8 dynamic-range (linears, embedding y cabeceras de vocabulario; convoluciones en float) y fp16 con cómputo float |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el ejemplo es en inglés) |
| Licencia | lfm1.0 (`license: other`, enlace a LICENSE en el repo) |
| Formato de pesos | `.tflite` (LiteRT) en dos variantes: `wi8fc` (429 MB) y `fp16` (847 MB); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El artefacto es una conversión a LiteRT del modelo `LiquidAI/LFM2.5-Encoder-350M-Spellchecker`. La arquitectura subyacente es un encoder de la familia LFM2.5 de 350M parámetros, sobre el que se ha añadido una cabecera de etiquetado de dos salidas: `label_logits` con forma `[1, 128, 128802]` para la etiqueta de edición por token y `detect_logits` con forma `[1, 128, 2]` para la compuerta de detección de error. El espacio de etiquetas se compone de `0 = $KEEP`, `1 = $DELETE`, el rango `2 … 2+V` para `$REPLACE_<pieza>` y el resto para `$APPEND_<pieza>`, con V = 64.400 piezas BPE.

El procedimiento de decodificación replica el del repositorio base: se toma el argmax de las etiquetas, se filtran mediante `softmax(detect)[1] >= min_error_prob`, se aplican las ediciones supervivientes y se repite el proceso hasta un máximo de 3 pasadas o hasta que el texto deja de cambiar. El tokenizador antepone la etiqueta de inicio de texto como ancla de frase. El repositorio base incluye además un reranker opcional en PyTorch para su punto de operación de máxima precisión, que permanece en el host en escritorio y no forma parte de esta conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del esquema GECToR de etiquetado y la decodificación iterativa con compuerta de detección.

## Capacidades

- Corrección ortográfica y gramatical token a token mediante etiquetas de edición (mantener, borrar, reemplazar, añadir).
- Detección de tokens erróneos mediante compuerta de probabilidad configurable (`min_error_prob`).
- Decodificación iterativa de hasta 3 pasadas para correcciones compuestas.
- Inferencia 100 % offline en dispositivo (móvil, escritorio, NPU Hexagon de Snapdragon).
- Integración con `ai-edge-litert`, XNNPACK y APIs SignatureRunner en Android e iOS.
- Tokenizador estándar de Hugging Face (`tokenizer.json`).
- No soporta generación libre de texto, tool calling, agentes, visión ni audio: es un etiquetador de tokens especializado.

## Casos de uso

- Teclado o corrector en aplicaciones de mensajería móvil: el modelo procesa una frase de hasta 128 tokens en 64 ms en iPhone 17 Pro (6 hilos), lo que permite corregir en tiempo real al pulsar espacio o al enviar un mensaje, sin enviar datos a la nube.
- Corrección de borradores en aplicaciones de escritorio: con el fichero `wi8fc` y 8 hilos en Apple M4 Max se obtiene una pasada en 49,8 ms, adecuado para revisar párrafos cortos de forma interactiva en editores de texto.
- Procesamiento por lotes de formularios o reseñas en servidores de escritorio con CPU: el tamaño de 429 MB y el formato `.tflite` permiten desplegar el corrector en entornos sin GPU para limpiar campos de texto antes de almacenarlos.
- Filtrado de textos introducidos por usuarios en aplicaciones de accesibilidad: corrección de entradas con errores tipográficos frecuentes antes de pasarlas a un TTS o a un sistema de búsqueda, manteniendo la privacidad al ejecutarse en el dispositivo.
- Preprocesado en pipelines de anotación o etiquetado de datos: normalización ortográfica y gramatical de frases cortas (hasta 128 tokens) antes de alimentar modelos mayores, reduciendo ruido en los datasets.
- Integración en aplicaciones Android o iOS mediante SignatureRunner con la firma `gec_128`: el mismo contrato de entrada (`input_ids`, `attention_mask` int32 `[1, 128]`) y salida (`output_0`, `output_1`) facilita el despliegue multiplataforma.
- Corrección en dispositivos con NPU Hexagon de Snapdragon: el fichero fp16 se compila AOT para dicha NPU, lo que permite ejecutar la corrección sin consumo intensivo de CPU en móviles de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni métricas GEC como F0.5/BLEU/CORRECTA). Los únicos datos de rendimiento proporcionados son latencias de inferencia:

| Dispositivo | Hilos | Pasada `gec_128` (int8 `wi8fc`) |
|---|---|---|
| Apple M4 Max (macOS) | 8 | 49,8 ms |
| iPhone 17 Pro | 6 | 64 ms |

La cifra de Mac corresponde a la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 y XNNPACK; la de iPhone proviene de la prueba en dispositivo con la API C de TFLite, SignatureRunner y XNNPACK.

## Requisitos de hardware

- VRAM/RAM de inferencia: 429 MB en disco y en memoria para el fichero int8 `wi8fc`; 847 MB para el fichero fp16.
- El fichero fp16 está indicado para CPU de escritorio y para la NPU Hexagon de Snapdragon (compilación AOT); en CPU de teléfono puede exceder los límites de memoria por el desempaquetado fp32 por firma de XNNPACK.
- No requiere GPU: la inferencia mostrada se ejecuta solo en CPU con XNNPACK.
- Despliegue mediante LiteRT (`ai-edge-litert` en Python, API C de TFLite + SignatureRunner en Android/iOS); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia medida: 49,8 ms por pasada en Apple M4 Max (8 hilos) y 64 ms en iPhone 17 Pro (6 hilos). No se proporciona throughput por lotes; la firma es de batch 1.
- El ejemplo de Python depende de `ai-edge-litert`, `numpy`, `tokenizers<1` y `huggingface_hub`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia dentro de la familia es el modelo base `LiquidAI/LFM2.5-Encoder-350M-Spellchecker`, del que esta conversión hereda arquitectura y algoritmo de decodificación, con la diferencia de formato (PyTorch frente a `.tflite`) y de orientación (entrenamiento/investigación frente a inferencia en dispositivo). No se conocen alternativas GECToR-style de tamaño y licencia comparables en los datos disponibles.

## Limitaciones y advertencias

- Ventana de contexto fija de 128 tokens: las frases más largas deben dividirse o truncarse; el script de ejemplo lanza un error si se supera.
- No se declara la lista de idiomas soportados; el único ejemplo de la model card está en inglés, por lo que el rendimiento en castellano no está verificado.
- La corrección se limita a las cuatro operaciones de edición por token y a un máximo de 3 pasadas; errores que requieran reordenaciones o reescrituras largas quedan fuera de su alcance.
- El punto de máxima precisión del modelo base depende de un reranker PyTorch opcional que no está incluido en esta conversión; esta solo cubre el etiquetador.
- Riesgo de sobrecorrección o de cambios no deseados según el umbral `min_error_prob` (0,5 por defecto); no hay datos publicados de precisión/recall para calibrar.
- Licencia `lfm1.0` (etiquetada como `other`): es necesario revisar el archivo LICENSE del repositorio antes de usar el modelo en productos comerciales.
- El fichero fp16 puede superar límites de memoria en CPU de teléfono; en móviles conviene usar el int8 o la ruta de NPU.
- No se han publicado sesgos conocidos ni evaluaciones de robustez en la información disponible.

## Enlaces

- Repositorio Hugging Face (conversión LiteRT): https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Spellchecker
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Spellchecker
- Demo Space del corrector: https://huggingface.co/spaces/LiquidAI/spellchecker
