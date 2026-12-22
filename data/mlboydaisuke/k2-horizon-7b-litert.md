# mlboydaisuke/K2-Horizon-7B-LiteRT

## Resumen

K2-Horizon-7B-LiteRT es una conversión cuantizada a int8 del modelo IFM/K2-Horizon-7B, empaquetada en un único archivo `.litertlm` para su uso con LiteRT-LM, el runtime de inferencia de Google AI Edge. El modelo base es un transformer de aproximadamente 9.000 millones de parámetros (denominado "7B-core" en su model card original) con capacidad de razonamiento explícito: genera un bloque de pensamiento antes de la respuesta final, que se expone por un canal separado del runtime.

La relevancia de esta ficha radica en que demuestra el flujo de despliegue local de un modelo de razonamiento en hardware de consumo: GPU de Apple Silicon vía WebGPU/Metal o CPU x86-64 en Linux, sin necesidad de CUDA ni de infraestructura de servidor. El archivo pesa 9,07 GB, con todos los pesos lineales y el embedding de tokens en int8, y está pensado para ejecutarse con `litert-lm==0.21.0`.

La limitación principal es una ventana de contexto de solo 4.096 tokens compartida entre entrada y respuesta, lo que restringe su uso a tareas de un solo turno o conversaciones cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia K2-Horizon, "7B-core"); detalles internos no disponibles |
| Parametros totales | 8.999.178.240 (aprox. 9,0 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | int8 en todos los pesos lineales y en el embedding de tokens; existe variante int4 de MLP en litert-community/K2-Horizon-7B (6,66 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo unico de 9.074.130.944 bytes |

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-7B es un transformer de aproximadamente 9.000 millones de parámetros. La model card de esta conversión no documenta la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni los datos de entrenamiento del modelo original: número de tokens, composición del dataset, uso de RLHF o DPO, o cualquier innovación técnica. Toda esa información debe consultarse en la ficha del modelo base.

El rasgo técnico distintivo que sí se documenta es el modo de razonamiento: el modelo "piensa antes de responder", emitiendo un bloque de pensamiento que LiteRT-LM entrega por un canal independiente del texto de respuesta. En conversaciones multi-turno, LiteRT-LM 0.21.0 excluye ese pensamiento de la caché KV por defecto mediante la opción `filter_channel_content_from_kv_cache`: tras una respuesta con pensamiento, restaura la caché a un punto guardado anteriormente en el turno y vuelve a hacer prefilling sin el pensamiento, en segundo plano. La conversión a int8 se realizó a partir de los pesos del autor en la revisión `4e551ff236eed827690a6804b6d360135347a835`, reutilizando el chat template y el tokenizer del archivo de litert-community/K2-Horizon-7B.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito (bloque de pensamiento separado de la respuesta).
- Razonamiento aritmético y de sentido común de nivel básico: en las pruebas del autor resolvió correctamente un problema de duración entre horas, la capital de Francia, una suma y la fórmula del agua.
- Conversaciones multi-turno gestionadas por LiteRT-LM, con filtrado del pensamiento en la caché KV.
- Streaming de la respuesta por canales (`conversation.send_message_stream`), lo que permite separar pensamiento y respuesta en la interfaz.
- Ejecución en GPU de Apple Silicon (acelerador WebGPU sobre Metal) y en CPU x86-64 de Linux.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente local de preguntas y respuestas en un Mac con Apple Silicon: el modelo se ejecuta íntegramente en la GPU vía WebGPU/Metal con LiteRT-LM, sin conexión a servicios externos, adecuado para consultas puntuales de un solo turno dentro del límite de 4.096 tokens.
- Automatización de cálculo y razonamiento paso a paso en scripts de escritorio: el canal de pensamiento permite auditar el razonamiento intermedio (con `--show-thought`) para depurar respuestas aritméticas o de lógica sencilla.
- Procesamiento por lotes en servidores Linux x86-64 sin GPU: la ejecución en CPU con LiteRT-LM permite integrar el modelo en pipelines offline donde no hay aceleradores disponibles, aceptando el coste de memoria (17,8 GB de RSS máximo medido).
- Prototipado de aplicaciones de chat con razonamiento visible: el streaming por canales facilita construir interfaces que muestran el pensamiento en un panel plegable y la respuesta en el panel principal.
- Evaluación comparativa de cuantizaciones: al existir una variante int4 (6,66 GB) y esta int8 (9,07 GB), sirve para medir el compromiso entre tamaño, memoria y calidad en un mismo runtime.
- Demostraciones educativas de inferencia local: el ejemplo incluido en la model card (un script de ~30 líneas con `litert_lm`) permite ilustrar el ciclo completo de descarga, carga y generación en un entorno virtual limpio.
- Clasificación o extracción de respuestas cortas y deterministas: con decodificación greedy y el pensamiento desactivado en la petición, el autor obtuvo respuestas exactas en preguntas de formato estricto ("Answer with the number only").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ejecutó GSM8K, ni cálculo de perplejidad, ni chat multi-turno sobre este archivo, y que ninguna de las puntuaciones de la ficha de litert-community/K2-Horizon-7B se midió sobre esta conversión.

La única evaluación documentada es una comprobación de cuatro preguntas con decodificación greedy, pensamiento desactivado y un máximo de 1.024 tokens de salida, con 4/4 aciertos idénticos en ambas máquinas:

| Pregunta | Respuesta |
|---|---|
| What is the capital of France? Answer in one short sentence. | The capital of France is Paris. |
| What is 12 plus 30? Answer with the number only. | 42 |
| What day comes after Monday? Answer with one word. | Tuesday |
| What is the chemical formula of water? Answer with the formula only. | H₂O |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo ocupa 9,07 GB; en CPU Linux el RSS máximo medido durante la ejecución fue de 17,8 GB, aproximadamente el doble del tamaño del archivo.
- GPU recomendadas: el autor solo verificó una Apple M4 Max con 128 GB de memoria (GPU vía WebGPU sobre Metal). No se probó en GPU bajo Linux ni en Mac con menos de 128 GB.
- CPU: verificada en Intel Xeon E5-2620 v3 (x86-64) con Linux.
- Cabe en GPU de consumo: no hay datos; el archivo de 9,07 GB más el overhead de ejecución hace inviable un despliegue en GPUs con 8-12 GB de VRAM, y no se ha medido en ninguna.
- Opciones de despliegue: exclusivamente LiteRT-LM 0.21.0 (PyPI) con Python 3.11 o superior; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tiempos de generación ni tokens por segundo.
- Plataformas no verificadas: CPU de Mac, Windows, GPU bajo Linux y teléfonos móviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| mlboydaisuke/K2-Horizon-7B-LiteRT (este) | ~9,0 B | 4.096 | int8, `.litertlm` (9,07 GB) | Apache 2.0 | Verificado en M4 Max (GPU) y Xeon x86-64 (CPU) |
| litert-community/K2-Horizon-7B | ~9,0 B (mismo base) | no disponible | int4 en MLP, `.litertlm` (6,66 GB) | Apache 2.0 | Mismo modelo base; el autor de esta ficha reutiliza su tokenizer y chat template |
| IFM/K2-Horizon-7B | ~9,0 B | no disponible | Pesos originales | no disponible | Modelo base sin cuantizar; fuente de los pesos de esta conversión |

No se dispone de datos de benchmarks comparativos entre estas tres variantes en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 4.096 tokens compartidos entre entrada y respuesta. Un prompt de 9.016 tokens provoca `RESOURCE_EXHAUSTED`; tras ese error hay que iniciar una conversación nueva y mantener la entrada muy por debajo de 4.096 tokens.
- El pensamiento consume presupuesto de salida: cuenta dentro de `max_output_tokens`, de modo que un razonamiento largo puede agotar el límite y dejar la respuesta vacía (con límite de 48 tokens, la salida fue solo pensamiento).
- Solo inglés: la etiqueta de idioma es `en` y no se documenta soporte multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad más allá de cuatro preguntas de comprobación; no hay datos de perplejidad ni de GSM8K.
- Consumo de memoria elevado en CPU: 17,8 GB de RSS para un archivo de 9,07 GB, lo que descarta máquinas con menos de 32 GB de RAM.
- Cobertura de plataformas limitada: no verificado en Windows, en CPU de Mac, en GPU bajo Linux ni en móviles; el soporte de GPU solo está comprobado en Apple Silicon con macOS 27.0.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones del modelo base IFM/K2-Horizon-7B no se detallan en esta ficha y conviene verificarlas antes de producción.
- Madurez del ecosistema: el repositorio tiene 5 descargas y 0 likes, y el runtime LiteRT-LM está en versión 0.21.0; no hay integración con los servidores de inferencia habituales (vLLM, TGI, llama.cpp).
- Estado de la información: la ficha del modelo base no documenta arquitectura interna ni datos de entrenamiento, por lo que no se pueden evaluar sesgos conocidos ni la composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/K2-Horizon-7B-LiteRT
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Variante int4 de la comunidad: https://huggingface.co/litert-community/K2-Horizon-7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
