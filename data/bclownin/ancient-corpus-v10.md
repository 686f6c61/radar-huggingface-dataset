# bclownin/ancient-corpus-v10

## Resumen

Ancient Corpus V10 es un modelo de lenguaje autoregresivo de tipo decoder-only desarrollado por bclownin, entrenado desde cero sobre textos primarios antiguos y tardoantiguos. Con 201.768.456 parámetros, está especializado en ocho lenguas históricas: latín, griego antiguo, acadio, egipcio, copto, nórdico antiguo, sánscrito y siríaco. El modelo resuelve el problema de la escasez de herramientas de procesamiento del lenguaje natural de calidad para corpus clásicos y filológicos, un dominio donde los modelos generalistas rinden de forma deficiente por falta de datos de entrenamiento representativos.

La arquitectura combina un transformer decoder-only denominado QualityDecoder con un módulo Engram de memoria de n-gramas hasheada, atención híbrida local/global y un tokenizador BPE de 32.768 entradas. El contexto de entrenamiento es de 2.048 tokens, con 18 capas de ventana deslizante local de 1.024 tokens y 6 capas globales. El repositorio incluye tanto el checkpoint base pre-SFT como la versión ajustada para chat, además de grafos ONNX cuantizados para ejecución en navegador mediante WebGPU.

Su relevancia actual radica en que es un modelo pequeño, entrenado íntegramente desde cero y con licencia Apache-2.0, lo que lo hace desplegable en hardware modesto y adecuado para investigación en lingüística histórica, humanidades digitales y docencia de lenguas clásicas. La inclusión de un runtime JavaScript WebGPU/WASM permite su uso en el navegador sin infraestructura de servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (QualityDecoder) con módulo Engram de memoria de n-gramas hasheada |
| Parámetros totales | 201.768.456 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenamiento); ventana local de 1.024 en 18 capas, 6 capas globales |
| Tipos de cuantización | ONNX q4_b16_asym (339,9 MB) y q8 (400,6 MB); safetensors en FP32/BF16 según checkpoint |
| Idiomas soportados | la, grc, akk, egy, cop, syr, non, sa |
| Licencia | Apache-2.0 (con salvedad: licencia de respaldo CC BY-SA 4.0 para los pesos si la revisión legal lo requiere) |
| Formato de pesos | safetensors, ONNX, PyTorch (.pt como procedencia) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura decoder-only con anchura oculta de 768 y 24 capas. La atención es de tipo grouped-query con 12 cabezas de consulta y 4 de clave-valor, con dimensión de cabeza 64. El patrón de contexto es híbrido: 18 capas usan atención local de ventana deslizante de 1.024 tokens con RoPE theta 10.000, mientras que 6 capas (índices 3, 7, 11, 15, 19 y 23) aplican atención global con RoPE theta 1.000.000. La MLP es SwiGLU con dimensión de feed-forward 2.048 y normalización RMSNorm con epsilon 1e-5. El aislamiento de documentos se gestiona mediante doc_ids que reinician máscara de atención, posiciones RoPE, desplazamientos de n-gramas y convolución causal en los límites de documento.

El módulo Engram aporta 25.570.056 parámetros y se inyecta tras el bloque 0 con una puerta de contexto sigmoide y una ShortConv causal de kernel 4. Utiliza tablas hasheadas en cubos primos de 32.771 (orden 2) y 65.537 (orden 3), con 4 cabezas por orden y dimensión de cabeza 64. Durante el SFT de la Run 2 el módulo Engram permaneció congelado. El entrenamiento se realizó desde cero sobre el corpus r5, con 46,2 millones de palabras y 91,2 millones de tokens, usando los optimizadores Muon y AdamW. El tokenizador es un BPE a nivel de byte con vocabulario de 32.768 y frecuencia mínima 2. No se detalla en la información disponible si hubo fases de RLHF o DPO; sí se menciona una fase de cooldown pre-SFT y un ajuste supervisado (SFT) para la variante chat.

## Capacidades

- Generación de texto en ocho lenguas históricas: latín, griego antiguo, acadio, egipcio, copto, nórdico antiguo, sánscrito y siríaco.
- Conversación multi-turno en formato chat con marcadores específicos (`@@` para sistema, `>>` para usuario, `<<` para asistente).
- Modelo base disponible para continuación de texto y prompts sin formato de chat.
- Tokenización a nivel de byte, lo que permite manejar alfabetos no latinos (cuneiforme transliterado, copto, siríaco) sin tokens fuera de vocabulario.
- Ejecución en navegador mediante runtime JavaScript WebGPU/WASM con grafos ONNX cuantizados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en lingüística histórica: el modelo puede generar y completar textos en latín, griego y otras lenguas antiguas para comparar hipótesis de reconstrucción o analizar patrones morfosintácticos en corpus de entrenamiento controlado.
- Docencia de lenguas clásicas: generación de ejercicios de traducción y composición en latín y griego antiguo con contexto de 2.048 tokens, suficiente para pasajes breves y diálogos de práctica.
- Análisis de corpus acadio y egipcio: asistencia en la transliteración y generación de fórmulas repetitivas en textos administrativos y religiosos, donde los n-gramas hasheados del módulo Engram capturan secuencias rituales y burocráticas.
- Filología copta y siríaca: completado de pasajes patrísticos y litúrgicos, con la ventaja de que el tokenizador a nivel de byte maneja las escrituras propias sin pérdida.
- Estudios de nórdico antiguo y sánscrito: generación de variantes poéticas y prosísticas para análisis métrico o comparativo, aprovechando la ventana local de 1.024 tokens para mantener coherencia en estrofas.
- Despliegue educativo en navegador: integración del runtime WebGPU/WASM en plataformas de humanidades digitales para que estudiantes interactúen con el modelo sin instalar dependencias ni disponer de GPU dedicada.
- Experimentación en arquitecturas eficientes: el código Python independiente (model.py, sft.py, infer.py) permite estudiar el módulo Engram y la atención híbrida como caso de referencia para modelos pequeños especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa 807 MB en disco, lo que sugiere un peso en memoria de aproximadamente 0,8 GB en FP32. En cuantización q8 ONNX son 400,6 MB y en q4_b16_asym 339,9 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede ejecutar el modelo en cuantización q4 o q8. Una RTX 3060, RTX 4060 o superior es más que suficiente. Para FP32 completo basta con 2 GB de VRAM.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada de los últimos diez años, e incluso en iGPU con memoria compartida en cuantización q4.
- Opciones de despliegue: PyTorch con safetensors (infer.py), ONNX Runtime para CPU/GPU, y runtime JavaScript WebGPU/WASM incluido en el repositorio para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño reducido y la ventana de contexto de 2.048 tokens sugieren latencias bajas en hardware consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ancient Corpus V10 | 201,8 M | 2.048 | 8 lenguas antiguas | Apache-2.0 (respaldo CC BY-SA 4.0) | Hugging Face, ONNX, WebGPU |
| Modelos generalistas pequeños (p. ej. GPT-2 small) | ~124 M | 1.024 | Principalmente inglés | MIT / Apache-2.0 | Amplia |
| Modelos multilingües pequeños (p. ej. XLM-R small) | ~278 M | 512 | ~100 idiomas modernos | MIT | Amplia |

No se dispone de comparativas directas con modelos especializados en lenguas antiguas en la información proporcionada. La comparación con modelos generalistas es orientativa: Ancient Corpus V10 sacrifica cobertura de lenguas modernas y contexto largo a cambio de especialización en ocho lenguas históricas y un runtime de navegador.

## Limitaciones y advertencias

- El contexto de entrenamiento es de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas sin truncamiento.
- La decodificación greedy produce bucles verbatim con frecuencia (17 de 27 respuestas en la evaluación del autor); debe usarse la configuración sample_rp con temperature 0.7, top_p 0.9, rep_penalty 1.15 y no_repeat_ngram 4.
- Riesgo de alucinación en la generación de textos históricos: el modelo puede producir formas gramaticales plausibles pero incorrectas o inventar citas de autores clásicos.
- Sesgos derivados del corpus r5: la composición del dataset (79,2% de palabras bajo CC BY-SA) puede sobrerrepresentar ciertos géneros, épocas o ediciones digitales concretas.
- La licencia Apache-2.0 de los pesos está sujeta a revisión legal por la posible aplicación de ShareAlike del corpus; el autor designa CC BY-SA 4.0 como licencia de respaldo si la revisión identifica obstáculos. Para uso comercial conviene verificar el estado final de la licencia.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados complejos.
- El módulo Engram permaneció congelado durante el SFT, por lo que la adaptación al formato chat no modificó la memoria de n-gramas.
- El modelo no cubre lenguas modernas ni variantes diacrónicas no incluidas en el corpus.

## Enlaces

- Hugging Face: https://huggingface.co/bclownin/ancient-corpus-v10
- Checkpoint base pre-SFT: https://huggingface.co/bclownin/ancient-corpus-v10/tree/main/v10-r5-base-202m
- Grafos ONNX y runtime WebGPU: https://huggingface.co/bclownin/ancient-corpus-v10/tree/main/onnx-webgpu
- Atribuciones del corpus y aviso legal: https://huggingface.co/bclownin/ancient-corpus-v10/blob/main/NOTICE
