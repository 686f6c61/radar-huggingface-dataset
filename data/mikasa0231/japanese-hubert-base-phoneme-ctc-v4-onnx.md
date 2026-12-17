# mikasa0231/japanese-hubert-base-phoneme-ctc-v4-onnx

## Resumen

`mikasa0231/japanese-hubert-base-phoneme-ctc-v4-onnx` es una exportación a ONNX del modelo `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4`, un Hubert base entrenado para reconocimiento fonético del japonés mediante clasificación temporal conexionista (CTC). El modelo original se ha convertido a ONNX (opset 17) con entradas y salidas de longitud variable, y se ha aplicado cuantización dinámica int8 exclusivamente a las operaciones MatMul, manteniendo el resto de operaciones en fp32. El resultado es un artefacto de 0,1 GB pensado para inferencia en CPU.

El modelo no está orientado a transcripción de texto libre, sino a puntuar la probabilidad acústica de lecturas fonéticas candidatas. Su caso de uso declarado es el componente de desambiguación de lecturas (ruby) de YNC Neo (Yukari Net Connector NEO): dado un texto ya reconocido y segmentado con MeCab, se generan lecturas candidatas (por ejemplo, 明日 como "ashita" o "asu") y el modelo elige la que mejor encaja con el audio mediante la verosimilitud CTC. En la evaluación del autor sobre 195 palabras sintéticas, la selección por audio eleva los aciertos de 106 (solo MeCab) a 175.

La relevancia de esta ficha es acotada: es una exportación de inferencia reproducible (SHA-256 verificables) de un modelo base japonés de Hubert, con licencia Apache 2.0, publicada en diciembre de 2026 y sin descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hubert (transformer encoder auto-supervisado) con cabeza CTC |
| Parámetros totales | no disponible (modelo base Hubert base; cifra exacta no publicada en la información disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de longitud variable; 16 kHz mono, frames variables) |
| Tipos de cuantización | int8 dinámico en operaciones MatMul; resto en fp32 (existe variante all-int8 en el script de exportación) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`phoneme_ctc.onnx`), más `vocab.json` con el mapeo de 48 salidas |

## Arquitectura y entrenamiento

El modelo base es un Hubert (`HubertForCTC` de `transformers`) adaptado al japonés y entrenado con objetivo CTC sobre etiquetas fonéticas en notación de pyopenjtalk. La exportación a ONNX se realizó con `torch.onnx.export` (opset 17) incluyendo la operación `log_softmax(-1)` dentro del grafo, de modo que la salida `log_probs` ya está normalizada como log-probabilidades. Las dimensiones de entrada (`samples`) y de salida (`frames`) son variables.

La cuantización se aplicó con `onnxruntime.quantization.quantize_dynamic` usando `weight_type=QInt8` y `op_types_to_quantize=["MatMul"]`. El autor documenta que cuantizar todas las operaciones a int8 degradaba la tarea de selección de lectura (de 108 a 97 aciertos sobre 112 palabras sintéticas), mientras que limitar la cuantización a MatMul preservaba el resultado fp32 (108). No se realizó entrenamiento adicional durante la exportación; el modelo es idéntico en comportamiento al original. La exportación es reproducible: el script `conversion/export.py` regenera ficheros con los mismos SHA-256 publicados.

## Capacidades

- Cálculo de log-probabilidades CTC por frame sobre 48 clases fonéticas en notación pyopenjtalk.
- Puntuación acústica de lecturas candidatas generadas externamente (por ejemplo, tras segmentación con MeCab).
- Entrada de audio de 16 kHz mono en rango -1 a 1, con longitud variable.
- Salida `log_probs` de forma [1, frames, 48] ya log-softmax, directamente consumible por el algoritmo CTC forward.
- Los frames de silencio y ruido tienden a la clase `PAD` (índice 0), que actúa como blank de CTC.
- No incluye reconocimiento de texto, generación de lenguaje, tool calling, agentes ni capacidades multimodales más allá del audio de entrada.
- No es un modelo multilingüe: está especializado en japonés.

## Casos de uso

- Desambiguación de lecturas (ruby) en síntesis de voz japonesa: integrar el modelo en un pipeline tipo YNC Neo donde, tras el reconocimiento, se segmenta con MeCab, se generan lecturas candidatas y se elige la de mayor verosimilitud CTC frente al audio original. El modelo es adecuado porque su salida log-probs está pensada exactamente para este scoring.
- Corrección de transcripciones fonéticas en asistentes de voz en japonés: usar la puntuación CTC para reordenar o filtrar hipótesis de un ASR de texto y reducir errores en palabras homógrafas.
- Evaluación de calidad de pronunciación: comparar la verosimilitud CTC de una locución contra una secuencia fonética de referencia para detectar desviaciones en aplicaciones de aprendizaje de idiomas.
- Investigación en ASR japonés: servir como extractor de características fonéticas o como modelo auxiliar para alineamiento forzado (forced alignment) en corpus japoneses.
- Despliegue en CPU de bajo coste: al estar en ONNX con cuantización int8 en MatMul y ~0,1 GB de tamaño, es viable en servidores sin GPU o en dispositivos embebidos para tareas de scoring acústico en tiempo casi real (el autor reporta ~0,1 s por emisión en CPU).
- Pipeline de verificación reproducible en CI: regenerar el ONNX con `conversion/export.py` y comprobar los SHA-256 publicados para validar integridad de artefactos en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre corpus públicos) en la información disponible. El autor sí reporta métricas internas de la tarea de selección de lectura:

| Evaluación | Resultado |
|---|---|
| Selección de lectura con MeCab (195 palabras sintéticas) | 106 aciertos |
| Selección de lectura con audio + modelo (195 palabras sintéticas) | 175 aciertos |
| Comparativa de cuantización (112 palabras sintéticas) | fp32: 108; MatMul int8: 108; all-int8: 97 |
| Latencia en CPU | ~0,1 s por emisión |

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier equipo moderno.
- Inferencia en CPU viable: el autor reporta ~0,1 s por emisión en CPU con el modelo cuantizado.
- GPU no necesaria; si se usa, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) sirve, aunque no aporta ventajas claras para este tamaño.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Despliegue mediante ONNX Runtime (CPU o CUDA); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Entrada de audio: 16 kHz mono, float32 en rango -1 a 1.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mikasa0231/japanese-hubert-base-phoneme-ctc-v4-onnx` | Hubert + CTC, ONNX int8 MatMul | Japonés | Audio 16 kHz de longitud variable | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la consulta) |
| `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4` | Hubert + CTC, PyTorch | Japonés | Audio 16 kHz de longitud variable | Apache 2.0 | Hugging Face (modelo base del anterior) |
| wav2vec2 / Hubert base multilingüe (p. ej. `facebook/hubert-base-ls960`) | Hubert auto-supervisado | Inglés (principalmente) | Audio 16 kHz | Apache 2.0 / MIT según variante | Hugging Face |

La comparativa con modelos de la misma categoría (Hubert japonés con cabeza CTC) es limitada porque la información disponible no incluye otros modelos comparables publicados con métricas. El modelo base de `prj-beatrice` es la alternativa directa en PyTorch; la versión ONNX añade portabilidad y cuantización sin cambiar el comportamiento.

## Limitaciones y advertencias

- Modelo especializado en japonés; no soporta otros idiomas.
- No es un ASR de texto: su salida son log-probabilidades fonéticas (48 clases), no transcripciones legibles.
- La evaluación reportada se hizo sobre voz sintética (Windows "Microsoft Haruka Desktop"), no sobre corpus reales; el rendimiento en audio real no está documentado.
- La cuantización all-int8 degrada la tarea (108 → 97 aciertos en la comparativa del autor); se debe usar la versión MatMul int8 o fp32 si la precisión es crítica.
- Los frames de silencio y ruido tienden a `PAD`; el consumidor debe gestionar la integración de `pau`/`sil` en `PAD` y de `I`/`U` en `i`/`u` si necesita el esquema completo de 48 clases (el autor lo hace en YNC Neo).
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de `LICENSE` y `NOTICE`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de mantenimiento más allá de la actualización del 5 de diciembre de 2026.
- Dependencias de exportación fijadas (Python 3.12.13, torch 2.15.0+cpu, transformers 5.26.0, onnx 1.23.2, onnxruntime 1.32.0); reproducir el SHA-256 requiere ese entorno.

## Enlaces

- Repositorio ONNX: https://huggingface.co/mikasa0231/japanese-hubert-base-phoneme-ctc-v4-onnx
- Modelo base: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
- Revisión fijada del modelo base: `f5fe07043bcb0b77a86faf72ac6d8fc1ae558f99`
- Script de exportación en el repositorio: `conversion/export.py`
- Script de generación de audio de prueba: `conversion/make_test_wav.ps1`
- Ficheros de licencia en el repositorio: `LICENSE` y `NOTICE`
