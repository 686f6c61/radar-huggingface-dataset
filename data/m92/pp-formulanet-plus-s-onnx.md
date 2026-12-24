# m92/pp-formulanet-plus-s-onnx

## Resumen

`m92/pp-formulanet-plus-s-onnx` es una conversion a ONNX Runtime del reconocedor de formulas matematicas `PP-FormulaNet_plus-S` de PaddlePaddle/PaddleOCR, orientada a inferencia en CPU. El modelo recibe una imagen de una formula (recorte en escala de grises a 384x384) y devuelve la cadena LaTeX correspondiente. La conversion la firma el usuario `m92` como trabajo de terceros: los pesos subyacentes son de PaddlePaddle y se publican bajo Apache 2.0.

El export resolvio un problema practico: el grafo oficial de PaddleX envuelve todo el bucle de decodificacion en una operacion PIR `1.while` con `1.if` anidados, lo que hace fragil la exportacion directa con `paddle2onnx`. La solucion separa el modelo en dos grafos (`encoder.onnx` de 56,89 MB y `decoder.onnx` de 163,81 MB, 220,70 MB en total) con pesos FP32 sin cuantizar, fusion Conv+BN y decodificacion paralela de 3 tokens preservada.

Es relevante porque permite ejecutar el reconocedor con ONNX Runtime sin PaddlePaddle, sin PaddleOCR y sin PyTorch, en Python, Rust, C#, Go o Node.js. El autor reporta una ganancia media de 2,92x en CPU (hasta 7,87x) y un 100 % de coincidencia exacta en 21 recortes reales de formulas frente a la implementacion nativa de PaddleOCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CNN `PPHGNetV2_B4` + decoder Transformer estilo MBart de 2 capas |
| Parametros totales | No disponible de forma explicita (pesos ONNX de 220,70 MB en FP32; `inference.pdiparams` original de 256.845.006 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 341 pasos de decodificacion con MTP-3, equivalente a hasta 1.023 tokens de salida |
| Tipos de cuantizacion | No disponible (solo se publica FP32; sin cuantizacion ni calibracion) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Opset 17, IR v9), con `encoder.onnx` y `decoder.onnx` separados |

## Arquitectura y entrenamiento

El encoder es un `PPHGNetV2_B4` con fusion Conv+BN que toma una imagen en escala de grises de 384x384, produce una salida de 144x2048 y la proyecta a 384 dimensiones. Las claves y valores de cross-attention (`cross_k`, `cross_v`) se precalculan en el grafo del encoder, de modo que el decoder no las recalcula. El decoder es un Transformer estilo MBart de 2 capas con `embed_dim=384`, `num_heads=16`, `head_dim=24`, `ff_dim=1536`, activacion GELU, `vocab_size=50000` y `pos_offset=2`.

La innovacion principal conservada en el export es la decodificacion paralela MTP-3: el prompt inicial es `[BOS, BOS, BOS]` y cada pasada del decoder genera 3 tokens con atencion bidireccional dentro del bloque (sin mascara causal), con un maximo de `max_steps=341`. El decoder usa KV-cache y acepta `past_len=0` en el paso 0, lo que evita duplicar los pesos de embedding y LM-head (unos 153,6 MB). Los tokens especiales son `bos=0` (`<s>`), `pad=1` (`<pad>`), `eos=2` (`</s>`) y `unk=3` (`<unk>`).

No se documentan en la informacion disponible los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO). La conversion se realizo directamente desde PaddlePaddle 3.x PIR con PaddlePaddle 3.3.1, ONNX 1.24.0, ONNX Runtime 1.32.0, NumPy 2.3.5 y Python 3.13.14.

## Capacidades

- Reconocimiento de formulas matematicas en imagen y conversion a LaTeX como tarea `image-to-text`.
- Decodificacion paralela de 3 tokens por paso (MTP-3) con atencion bidireccional intrabloque.
- Inferencia en CPU con ONNX Runtime (`CPUExecutionProvider`) sin dependencias de Paddle ni de PyTorch.
- Soporte de decodificacion con KV-cache para generaciones largas (hasta 1.023 tokens).
- Salida alineada casi exactamente con la implementacion nativa: diferencia maxima de logits en el paso 0 del decoder de 1,14e-5 y de `encoder_hidden` de 1,50e-5.
- Soporte de los idiomas en y zh en la cabecera del repositorio, aunque la tarea principal es simbolica (LaTeX) y no textual natural.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de articulos cientificos: el modelo convierte recortes de formulas de PDFs en LaTeX listo para introducir en un editor o repositorio; la ventana de salida de hasta 1.023 tokens cubre formulas complejas, como demuestra el recorte mas largo del informe de paridad (2.607 ms en ONNX).
- Pipeline de parseo de documentos con PaddleOCR: al mantener formato ONNX y compatibilidad de entrada con los recortes generados por `PP-DocLayout-M` (cajas `formula` sin `formula_number`, `padding` de 2 px), puede sustituir al reconocedor nativo en entornos sin PaddlePaddle.
- Despliegue en servidores sin GPU: con 220,70 MB en FP32 y ejecucion en CPU con ONNX Runtime, encaja en contenedores ligeros o entornos empresariales donde no se pueden instalar frameworks pesados.
- Integracion en servicios escritos en Rust, C#, Go o Node.js: al ser un modelo ONNX puro, se puede invocar desde cualquier runtime con soporte de ONNX Runtime, sin reescribir la logica de inferencia en Python.
- Procesamiento por lotes de repositorios de tesis o libros escaneados: el rendimiento medio de 649,8 ms por formula en CPU con 4 hilos permite procesar cientos de formulas por hora en una maquina convencional.
- Extraccion de formulas para busqueda y recuperacion: al generar LaTeX exacto (100 % de coincidencia en los 21 recortes evaluados), las formulas pueden indexarse y compararse simbolicamente en lugar de como imagenes.

## Benchmarks y rendimiento

Los unicos datos publicados son los del informe de paridad del autor frente a PaddleOCR nativo, sobre 21 recortes reales de formulas extraidos de la pagina 4 de `arxiv.org/pdf/2308.11272v1` (renderizado a 200 DPI, deteccion con `PP-DocLayout-M`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Recortes evaluados | 21 |
| Coincidencia exacta | 100,0 % (21/21) |
| Similitud media | 1,000000 |
| Tiempo medio PaddleOCR | 1.896,7 ms |
| Tiempo medio ONNX | 649,8 ms |
| Aceleracion media | 2,92x |
| Aceleracion maxima | 7,87x (recorte `f20_formula`) |
| Diferencia maxima `encoder_hidden` | 1,50e-5 |
| Diferencia maxima de logits (paso 0) | 1,14e-5 |
| Autoconsistencia del KV-cache | 6,68e-6 |

Ambos modelos se ejecutaron en Windows x86_64 con `enable_mkldnn=False` y `cpu_threads=4` para PaddleOCR, y `CPUExecutionProvider` para la version ONNX.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal del modelo. Con 220,70 MB de pesos FP32, la VRAM/RAM necesaria se situa en el orden de unos pocos cientos de MB, aunque el repositorio no publica una cifra explicita de consumo.
- GPU recomendadas: no disponible; el export esta orientado a CPU y no se documentan pruebas en GPU.
- GPU de consumo: no se documenta compatibilidad con RTX 4090, RTX 3090 u otras tarjetas; ONNX Runtime puede ejecutar el grafo en CUDA con el proveedor adecuado, pero el autor no aporta medidas.
- Despliegue: ONNX Runtime (Python, Rust, C#, Go, Node.js). No hay versiones GGUF para llama.cpp ni soporte documentado de vLLM, TGI u Ollama, al tratarse de un modelo de vision-lenguaje tipo encoder-decoder y no de un LLM autoregresivo estandar.
- Latencia y throughput: 649,8 ms de media por formula en CPU con 4 hilos (Windows x86_64); el rango por recorte va de 209,1 ms a 2.606,8 ms segun la longitud de la formula.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `m92/pp-formulanet-plus-s-onnx` | 220,70 MB ONNX FP32 | Hasta 1.023 tokens de salida (341 pasos MTP-3) | 100 % de coincidencia exacta en 21 recortes; 649,8 ms de media en CPU | Apache 2.0 | Hugging Face, repositorio ONNX |
| `PaddlePaddle/PP-FormulaNet_plus-S` | `inference.pdiparams` de 256,85 MB (decimal) | Hasta 1.023 tokens de salida (mismo esquema MTP-3) | 1.896,7 ms de media en la misma prueba en CPU | Apache 2.0 | Hugging Face, PaddleOCR / PaddleX |
| Otros reconocedores de formulas (por ejemplo, variantes de LaTeX-OCR) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa solo es posible con el modelo original de PaddlePaddle, ya que no se han proporcionado datos de otros reconocedores de formulas en la informacion disponible.

## Limitaciones y advertencias

- Es una conversion de terceros, no pesos oficiales de PaddlePaddle; el autor lo advierte explicitamente en la model card. Para produccion conviene fijar la version del repositorio por hash.
- El rendimiento solo se ha validado sobre 21 recortes de una unica pagina de un articulo de arXiv; no hay evaluacion a gran escala ni sobre dominios distintos (tablas, formulas manuscritas, escaneos de baja calidad).
- La entrada es una imagen en escala de grises de 384x384, por lo que las formulas muy extensas o con tipografia poco comun pueden degradarse aunque el limite nominal sea de 1.023 tokens.
- La evaluacion de paridad se hizo en Windows x86_64 con ONNX Runtime 1.32.0; no hay datos de paridad en otras plataformas ni en GPU.
- La licencia Apache 2.0 permite uso comercial, pero cualquier redistribucion debe conservar la atribucion a PaddlePaddle y las notas de licencia.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones multilingues; la tarea es simbolica y el riesgo principal es convertir incorrectamente un simbolo matematico, no generar texto libre.
- No dispone de las etiquetas think ni de modo de razonamiento al no tratarse de un modelo conversacional.
- Al no haber resultados de benchmarks estandar, cualquier comparacion con otros modelos de OCR matematico debe hacerse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/pp-formulanet-plus-s-onnx
- Modelo base: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S
- Articulo de evaluacion: https://arxiv.org/pdf/2308.11272v1
- Articulo de referencia etiquetado en el repositorio: https://arxiv.org/abs/2308.11272
- Licencia referenciada: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S (seccion de licencia)
