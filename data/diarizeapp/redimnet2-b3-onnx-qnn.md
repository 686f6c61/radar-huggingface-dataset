# diarizeapp/redimnet2-b3-onnx-qnn

## Resumen

ReDimNet2-B3 ONNX QNN es una compilación precompilada del modelo de reconocimiento de hablante ReDimNet2 (variante B3) desarrollado originalmente por PalabraAI, empaquetada por diarizeapp para su ejecución íntegra en la NPU Hexagon HTP de los SoC Qualcomm Snapdragon X Elite. El modelo resuelve dos tareas relacionadas: la verificación de hablante (generación de embeddings de identidad de voz) y, por composición, la diarización de hablantes en flujos de audio. Su relevancia actual reside en que demuestra un despliegue 100 % en NPU sin nodos de respaldo en CPU, algo poco habitual en modelos de audio en el ecosistema Qualcomm.

El artefacto no es un modelo entrenado desde cero, sino una exportación a formato ONNX con contexto QNN (`EPContext`) que incluye un binario de contexto específico para el hardware Hexagon HTP v73 (modelo de SoC 60). El repositorio ocupa aproximadamente 0,1 GB y el binario de contexto ronda los 30 MB, lo que lo hace muy ligero para integrarse en aplicaciones de escritorio o edge.

La arquitectura subyacente es ReDimNet2, una red de embeddings de hablante derivada de la familia ReDimNet, que emplea un diseño de transformer convolucional con atención multi-cabecera y agregación estadística para producir representaciones compactas de 192 dimensiones. El modelo trabaja sobre ventanas de 3 segundos con espectrogramas log-mel de 72 canales muestreados a 100 fps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (variante B3), red convolucional con atención para embeddings de hablante; exportada a ONNX con contexto QNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada fija de 3,0 s (72 x 300 frames log-mel a 100 fps) |
| Tipos de cuantizacion | cuantización integrada en el binario de contexto QNN para Hexagon HTP (precisión exacta no especificada); paridad coseno 0,99704 frente a FP32 |
| Idiomas soportados | en, multilingual (el modelo opera sobre características acústicas, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`redimnet2_b3_lm_fbank_qnn_ctx.onnx`) + binario de contexto QNN (`redimnet2_b3_lm_fbank_qnn_ctx_qnn.bin`) |

## Arquitectura y entrenamiento

ReDimNet2 es una evolución de la familia ReDimNet, orientada a la extracción de embeddings de hablante robustos. La variante B3 emplea bloques convolucionales con mecanismos de atención y agregación estadística sobre mapas de características temporales, produciendo un vector de 192 dimensiones normalizado en L2. La entrada es un espectrograma log-mel de 72 canales tipo Slaney calculado sobre ventanas de 3 segundos a 100 fps, lo que fija el tamaño de entrada en `[1, 1, 72, 300]`.

El artefacto publicado no incluye información sobre el dataset de entrenamiento, el número de tokens o utterances procesadas, ni sobre el uso de técnicas de refinamiento como RLHF o DPO, por lo que estos datos deben considerarse no disponibles en la información proporcionada. La innovación técnica destacable de esta compilación es la exportación completa a `EPContext` de QNN: el grafo se ejecuta íntegramente en la NPU Hexagon HTP (HTP v73, SoC model 60) con `other_nodes=0`, es decir, sin ningún nodo delegado a CPU. El wrapper ONNX actúa como interfaz y el binario `.bin` contiene el contexto compilado para el hardware.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones normalizados en L2 a partir de audio.
- Verificación de hablante (speaker verification) mediante comparación de similitud coseno entre embeddings.
- Diarización de hablantes por composición: segmentación temporal y agrupamiento de embeddings para identificar quién habla en cada tramo.
- Procesamiento de audio multilingüe, al operar sobre características acústicas independientes del idioma.
- Ejecución 100 % en NPU Hexagon HTP con latencia medida de 86 ms por turno en Snapdragon X Elite.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un modelo puramente de audio.
- No soporta agentes ni razonamiento multi-paso; su salida es un único vector por ventana de entrada.

## Casos de uso

- Diarización de reuniones en aplicaciones de escritorio para Snapdragon X Elite: el modelo procesa ventanas de 3 s y genera embeddings que un módulo de agrupamiento convierte en etiquetas de hablante, aprovechando la NPU para no consumir CPU ni batería.
- Transcripción con etiquetado de hablante en herramientas de notas: combinado con un ASR local, permite atribuir cada segmento transcrito a un hablante concreto en tiempo real.
- Verificación biométrica de voz en inicio de sesión local: comparar el embedding de una utterance con el enrollment del usuario mediante similitud coseno, con la ventaja de que el audio no sale del dispositivo.
- Control de acceso y autenticación en kioscos o dispositivos edge: la latencia de 86 ms por turno permite validaciones casi instantáneas en hardware Snapdragon.
- Análisis forense y de compliance de grabaciones: procesar archivos de audio por lotes para separar interlocutores y generar transcripciones atribuidas, útil en entornos regulados donde el procesamiento debe ser local.
- Subtitulado en directo con identificación de interlocutor en retransmisiones o videoconferencias: la ventana de 3 s y el bajo coste computacional permiten un pipeline en streaming.
- Investigación en biometría de voz: servir como extractor de características reproducible y ligero para experimentos de verificación de hablante en entornos con NPU Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de despliegue:

| Metrica | Valor |
|---|---|
| Latencia por turno en Snapdragon X Elite NPU | 86 ms |
| Aceleración frente a CPU ARM NEON de 12 hilos | 8,4x |
| Paridad coseno frente a referencia FP32 sin cuantizar | 0,99704 |
| Nodos en CPU (fallback) | 0 (`other_nodes=0`) |

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v73, SoC model 60, presente en Qualcomm Snapdragon X Elite.
- VRAM/RAM estimada: no disponible; el binario de contexto ocupa unos 30 MB y el repositorio completo 0,1 GB, por lo que el consumo de memoria es reducido.
- GPU recomendadas: no aplica; el artefacto está compilado específicamente para la NPU Hexagon, no para GPU.
- Compatibilidad con GPU de consumo: no; el binario QNN no se ejecuta en GPUs NVIDIA o AMD. El wrapper ONNX podría no ser portable a otros backends sin recompilación.
- Opciones de despliegue: ONNX Runtime con el Execution Provider de QNN en Windows on Snapdragon; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: 86 ms por ventana de 3 s en la NPU objetivo, lo que equivale a aproximadamente 11,6 ventanas por segundo en el mejor caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDimNet2-B3 ONNX QNN (este) | no disponible | ventana de 3 s | 86 ms/turno en NPU Hexagon; paridad coseno 0,99704 | Apache 2.0 | Hugging Face, solo Snapdragon X Elite |
| PalabraAI/redimnet2 | no disponible | no disponible | referencia FP32 del mismo modelo | no disponible | Hugging Face |
| Otros extractores de speaker embedding (p. ej. ECAPA-TDNN, WeSpeaker) | no disponible | ventanas variables | no disponible | variable | Hugging Face / repositorios |

La comparación con alternativas es limitada porque la información proporcionada no incluye datos de benchmarks de otros modelos. La diferencia principal de esta compilación frente al modelo base es la especialización en hardware Qualcomm y la pérdida mínima de precisión por cuantización.

## Limitaciones y advertencias

- Exclusividad de hardware: el binario de contexto QNN solo funciona en Snapdragon X Elite con HTP v73 (SoC model 60); no es portable a otras NPU, GPU o CPU sin recompilación.
- Ventana fija de 3 segundos: no admite entradas de longitud variable sin segmentación previa, lo que puede degradar la diarización en turnos muy cortos o muy largos.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo biométrico de voz puede presentar diferencias de rendimiento entre acentos, géneros, edades y calidades de micrófono; no hay datos publicados al respecto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en verificación de hablante y de confusiones entre voces similares.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base PalabraAI/redimnet2, no indicada en la información disponible.
- Falta de documentación: no se especifican parámetros totales, dataset de entrenamiento, ni métricas de error (EER, DER) en verificación y diarización, lo que dificulta evaluar su calidad frente a alternativas.
- Madurez: el repositorio tiene 72 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/redimnet2-b3-onnx-qnn
- Modelo base: https://huggingface.co/PalabraAI/redimnet2
