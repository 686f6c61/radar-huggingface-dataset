# amoscheni/Central_kurdish_xlsr-onnx-int8

## Resumen

`amoscheni/Central_kurdish_xlsr-onnx-int8` es una conversión a ONNX con cuantización de 8 bits del modelo `Akashpb13/Central_kurdish_xlsr`, un wav2vec2 XLS-R de aproximadamente 300 millones de parámetros afinado para reconocimiento automático del habla (ASR) en kurdo central (sorani). El autor original del modelo es Akashpb13, que lo entrenó sobre el corpus Mozilla Common Voice en kurdo central; amoscheni se limita a exportarlo y cuantizarlo, sin reentrenamiento. La relevancia de esta ficha no está en el modelo base, sino en el artefacto resultante: un modelo de 355 MB que corre en CPU con una sola hebra y mantiene prácticamente la misma precisión que el original en float32.

La motivación declarada es el uso en una aplicación de aprendizaje de sorani que proporciona retroalimentación de pronunciación a nivel de letra. Para ese escenario, la latencia y el consumo de memoria importan más que la calidad absoluta de transcripción, y el modelo cuantizado ofrece aproximadamente 0,47 segundos de cómputo por segundo de audio con un pico de memoria de 0,7 GB para una grabación de 15 segundos. Es, por tanto, un componente de inferencia orientado a despliegue en dispositivos modestos, no un modelo de investigación.

El modelo resuelve un problema muy concreto: ASR de una variedad lingüística con pocos recursos (kurdo central, código ISO `ckb`), emitiendo logits por fotograma (uno cada 20 ms) sobre un vocabulario de 43 símbolos. No es un modelo conversacional ni multimodal; es un reconocedor CTC clásico. Su valor técnico está en demostrar que la cuantización dinámica de solo las matrices del transformer preserva la precisión en tareas CTC, un resultado que el autor documenta con métricas de acuerdo a nivel de fotograma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R), encoder convolucional + transformer con cabeza CTC |
| Parametros totales | ~300 M (heredado de XLS-R 300M; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; audio de entrada de longitud variable, un fotograma de salida cada 20 ms |
| Tipos de cuantizacion | INT8 dinamica (QInt8) solo en `MatMul`; el encoder convolucional conserva precision original |
| Idiomas soportados | kurdo central / sorani (`ckb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, `model.int8.onnx`) |
| Tamano del repositorio | 0.4 GB (pesos cuantizados: 355 MB; original: 1.26 GB) |
| Vocabulario de salida | 43 simbolos, blank `[PAD]` = 42 |
| Entrada | audio mono 16 kHz, float32, forma `(1, samples)`, normalizado a media 0 y varianza 1 |
| Modelo base | `Akashpb13/Central_kurdish_xlsr` (revision `d578ccc72e415e7f2738f43e4e2332a8590fd0a3`) |

## Arquitectura y entrenamiento

La arquitectura es la de wav2vec2 XLS-R: un extractor de características convolucional que convierte la forma de onda en una secuencia de representaciones latentes, seguido de un encoder transformer que modela contexto y una cabeza lineal CTC que produce logits por fotograma. El modelo base fue afinado por Akashpb13 sobre Mozilla Common Voice en kurdo central, aunque la model card de esta copia no detalla hiperparámetros, número de épocas ni composición exacta del dataset de afinamiento. No hay información sobre el preentrenamiento de XLS-R en esta ficha más allá de la referencia al modelo original.

La contribución técnica de esta copia es la exportación y cuantización. Se exportó con `torch.onnx.export` a opset 17 y se aplicó `onnxruntime.quantization.quantize_dynamic` con tipo `QInt8` restringido a operaciones `MatMul`, dejando el encoder convolucional en precisión original. No hubo reentrenamiento ni ajuste fino posterior a la cuantización. El resultado reduce el tamaño de 1,26 GB a 355 MB y mantiene un acuerdo del 99,1 % en la letra más probable a nivel de fotograma frente al modelo float32, con idéntico character error rate de 7,2 % en decodificación greedy sobre 120 clips nativos de Common Voice. Es un caso claro de cuantización dinámica post-entrenamiento aplicada con criterio selectivo (solo matmuls) para preservar la precisión.

## Capacidades

- Reconocimiento automático del habla en kurdo central (sorani) a partir de audio mono de 16 kHz.
- Salida CTC a nivel de carácter/fotograma: logits de 43 símbolos, un fotograma cada 20 ms, apta para decodificación greedy.
- Retroalimentación de pronunciación a nivel de letra, que es el caso de uso declarado por el autor (aplicación de aprendizaje de sorani).
- Inferencia en CPU con una sola hebra, sin necesidad de GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro, no un LLM.
- No tiene capacidades multimodales más allá del audio de entrada ni modo de razonamiento explícito.
- Monolingüe: únicamente `ckb`; no se documenta soporte de otras variedades kurdas ni de árabe.

## Casos de uso

- Retroalimentación de pronunciación en aplicaciones de aprendizaje de sorani: el modelo emite logits por fotograma que permiten comparar la secuencia de letras esperada con la detectada y señalar qué sonidos se pronuncian con poca claridad. Es el uso para el que fue creado y el que el autor documenta.
- Dictado y transcripción en dispositivos de gama baja: al correr en CPU con ~0,7 GB de pico de memoria para 15 segundos de audio, puede integrarse en aplicaciones de escritorio o móviles sin GPU dedicada.
- Subtitulado y transcripción de archivos de audio en kurdo central para archivos y medios comunitarios, donde no existen muchos modelos ASR disponibles para esta lengua.
- Preprocesamiento de corpus orales: transcripción automática de grabaciones de campo o entrevistas en sorani para su posterior anotación y análisis lingüístico.
- Verificación de calidad de grabaciones: al comparar la salida CTC con una transcripción de referencia se puede estimar si una grabación es inteligible, útil en pipelines de control de calidad de datasets de voz.
- Búsqueda por voz en aplicaciones de contenido en kurdo central: transcripción en tiempo de ejecución para indexar o buscar dentro de audio, dado el bajo coste computacional del modelo cuantizado.
- Despliegue en entornos con restricciones de memoria (contenedores pequeños, dispositivos embebidos) mediante ONNX Runtime, sin dependencias de PyTorch en producción.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son la comparación entre el original float32 y esta copia cuantizada, sobre 120 clips nativos de Common Voice en kurdo central:

| Metrica | Original (float32) | Esta copia (INT8) |
|---|---|---|
| Acuerdo a nivel de fotograma de la letra mas probable | referencia | 99,1 % |
| Character error rate (decodificacion greedy) | 7,2 % | 7,2 % |
| Tamano de pesos | 1,26 GB | 355 MB |
| Computo por segundo de audio (1 hebra CPU) | no disponible | ~0,47 s |
| Memoria pico (audio de 15 s) | no disponible | ~0,7 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros modelos ASR en kurdo central. Tampoco se documenta WER sobre el split de test completo de Common Voice.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. En GPU, el consumo sería inferior a 1 GB en INT8, pero no se documenta.
- GPU recomendadas: no disponibles; el autor no reporta inferencia en GPU.
- Cabe en cualquier CPU moderna: el pico de memoria es de ~0,7 GB para 15 segundos de audio, con ~0,47 s de cómputo por segundo de audio en una sola hebra.
- Despliegue: ONNX Runtime (`onnxruntime.InferenceSession`), tal como muestra el ejemplo de la model card. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia: aproximadamente 0,47 s de cómputo por segundo de audio en una hebra de CPU; el throughput escala con el número de hebras y con el hardware, aunque no se publican cifras adicionales.
- Almacenamiento: 355 MB para `model.int8.onnx`; el repositorio completo ocupa 0,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `amoscheni/Central_kurdish_xlsr-onnx-int8` (este) | ~300 M | audio variable, salida CTC cada 20 ms | ckb | Apache 2.0 | ONNX INT8 (355 MB) | Cuantizado, CPU-first |
| `Akashpb13/Central_kurdish_xlsr` | ~300 M | audio variable, salida CTC cada 20 ms | ckb | Apache 2.0 | PyTorch float32 (1,26 GB) | Modelo base original |
| wav2vec2 XLS-R 300M (original de Meta) | ~300 M | audio variable | multilingue (preentrenamiento) | no disponible en esta ficha | PyTorch | Preentrenado, sin afinar para ckb |
| Whisper (variantes) | 39 M – 1,55 B | audio de hasta 30 s | multilingue, kurdo no oficial | MIT | PyTorch, ONNX, GGUF | No se documenta calidad en ckb en esta ficha |

No se dispone de comparaciones de rendimiento con otros modelos ASR en kurdo central en la información proporcionada. La comparativa se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo monolingüe: solo kurdo central (sorani); no cubre kurdo del norte (kurmanji) ni otras variedades.
- Character error rate del 7,2 % en decodificación greedy sobre 120 clips de Common Voice; el rendimiento en audio fuera de dominio (ruido, acentos, micrófonos distintos) no está documentado y puede degradarse.
- La cuantización se aplicó solo a `MatMul`; aunque el acuerdo es del 99,1 %, no se han publicado evaluaciones sobre otros conjuntos de datos que confirmen la robustez de esa cifra.
- Riesgo de alucinación en el sentido ASR: el decodificador CTC puede producir secuencias plausibles pero incorrectas, especialmente en segmentos con ruido o silencio; no hay mecanismo de confianza calibrado documentado.
- Sesgos: el modelo base se afinó sobre Common Voice, un corpus con sesgos de composición demográfica y de micrófono; no se documenta análisis de sesgo por género, edad o dialecto.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que `model.int8.onnx` es un archivo modificado; el repositorio original no incluye fichero NOTICE.
- La retroalimentación de pronunciación refleja cómo oye el modelo, no el juicio de un hablante nativo; el autor lo señala explícitamente y debe tenerse en cuenta en aplicaciones educativas.
- No es un modelo conversacional ni soporta instrucciones en lenguaje natural; cualquier uso como asistente requiere un pipeline externo.
- Fecha de creación del repositorio: 2026-12-03, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amoscheni/Central_kurdish_xlsr-onnx-int8
- Modelo base: https://huggingface.co/Akashpb13/Central_kurdish_xlsr
- Revision del modelo base: `d578ccc72e415e7f2738f43e4e2332a8590fd0a3`
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Mozilla Common Voice (dataset de afinamiento del modelo base): https://commonvoice.mozilla.org/
- ONNX Runtime (runtime de inferencia): https://onnxruntime.ai/
- Documentacion de cuantizacion de ONNX Runtime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
