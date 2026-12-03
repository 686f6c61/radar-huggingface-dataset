# harikrishnad1997/sushrota-sa-ctc-onnx

## Resumen

Su-śrotā Sanskrit ASR ONNX int8 es una conversión no oficial del modelo de reconocimiento de voz en sánscrito Su-śrotā (`sushrota_sanskrit_asr_v13b.nemo`), desarrollado por el profesor Prathosh A P en el Indian Institute of Science de Bengaluru. El modelo original parte de IndicConformer de AI4Bhārat y se ha ajustado específicamente para canto y recitación sánscrita. Esta conversión, publicada por harikrishnad1997, reempaqueta únicamente la ruta CTC del checkpoint para que pueda ejecutarse en dispositivos móviles mediante ONNX Runtime.

La arquitectura es un encoder Conformer de 17 capas con una cabeza CTC, con pesos cuantizados dinámicamente a int8 (138 MB). El modelo consume características log-mel de 80 bandas extraídas de audio mono a 16 kHz y produce una matriz de log-probabilidades de forma `[1, ⌈T/4⌉, 257]`, con una resolución temporal de 40 ms por fila. La cabeza CTC se ha recortado al segmento sánscrito del vocabulario multilingüe de IndicConformer: el índice 0 es el token blank y los índices 1–256 corresponden a tokens SentencePiece en escritura devanāgarī.

Su relevancia radica en que permite inferencia en el dispositivo (on-device) de un modelo de ASR especializado en sánscrito sin depender de la nube, algo útil para aplicaciones de aprendizaje de stotras y recitación. El modelo fue creado para la aplicación Shloka, que sigue la recitación de un usuario verso a verso en tiempo real. La licencia es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder de 17 capas) + cabeza CTC |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio variable, salida de ⌈T/4⌉ filas (40 ms por fila) |
| Tipos de cuantización | int8 (cuantización dinámica de pesos vía ONNX Runtime `quantize_dynamic`) |
| Idiomas soportados | sánscrito (sa) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); archivo `sa_ctc.int8.onnx` de 138 MB |

## Arquitectura y entrenamiento

El modelo es un encoder Conformer de 17 capas seguido de una cabeza CTC. La conversión conserva únicamente la ruta CTC (front end mel → encoder → cabeza CTC) y descarta el decodificador RNN-T y la red conjunta del checkpoint original. La cabeza CTC se recorta del vocabulario agregado multilingüe de IndicConformer: la salida 0 corresponde al blank (id original 5632), las salidas 1–256 son los tokens sánscritos (ids originales 4096–4351) y se aplica un log-softmax sobre esas 257 clases. La exportación se realizó con `torch.onnx` (opset 17) y la cuantización con `quantize_dynamic` de ONNX Runtime.

El front end mel no está incluido en el grafo (la exportación de STFT no es fiable entre runtimes); en su lugar se describe en `frontend.json` para que la aplicación lo calcule. El pipeline incluye pre-énfasis con coeficiente 0,97, ventanas de 512 muestras cada 160 muestras (10 ms) con una ventana de 400 muestras centrada, espectro de potencia de 257 bins multiplicado por el banco de filtros mel de 80 bandas, logaritmo con offset 2^−24 y normalización por banda (media y desviación típica muestral con offset 1e−5). Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz en sánscrito, orientado a canto y recitación (stotras, versos).
- Decodificación CTC greedy: argmax por fila, fusión de repeticiones, eliminación del blank y mapeo de ids a tokens SentencePiece en devanāgarī.
- Inferencia on-device mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Salida en escritura devanāgarī con separación de palabras mediante el token `▁`.
- Procesamiento de audio mono a 16 kHz con características log-mel de 80 bandas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta visión ni audio más allá de la transcripción de voz.
- No soporta otros idiomas distintos del sánscrito.

## Casos de uso

- Aplicaciones de aprendizaje de sánscrito: integración en apps como Shloka para seguir la recitación del usuario verso a verso en el dispositivo, comparando la transcripción CTC con el texto esperado y detectando desviaciones.
- Práctica de stotras y mantras: transcripción en tiempo real de la recitación para dar retroalimentación sobre pronunciación y métrica, sin enviar audio a la nube.
- Herramientas offline de estudio: transcripción de grabaciones de recitación en dispositivos móviles sin conectividad, gracias a los 138 MB del modelo int8.
- Archivado y etiquetado de audio sánscrito: transcripción por lotes de grabaciones de canto para generar subtítulos o índices buscables en devanāgarī.
- Investigación lingüística: análisis fonético y de pronunciación de recitaciones sánscritas con una resolución temporal de 40 ms por fotograma.
- Aplicaciones educativas de pronunciación: comparación alineada entre la salida CTC y el texto de referencia para evaluar la precisión de la recitación del estudiante.
- Integración en asistentes culturales o religiosos: transcripción de recitaciones en contextos de templo o estudio sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta conversión. La model card del modelo original reporta un CER aproximado del 4–6 % en canto, recitación y grabaciones en condiciones reales, pero esta conversión no se ha evaluado por separado más allá de comprobar que reproduce la salida del modelo original. Según el autor, en audio de prueba la salida greedy coincide con el modelo PyTorch de precisión completa en el 99,3 % de los fotogramas, con las mismas transcripciones.

| Métrica | Valor |
|---|---|
| CER (modelo original, según model card) | ~4–6 % |
| Coincidencia de fotogramas con PyTorch fp (conversión) | 99,3 % |
| Evaluación independiente de la conversión | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo ONNX int8 ocupa 138 MB, por lo que cabe holgadamente en memoria de dispositivos móviles y GPUs de gama baja.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU mediante ONNX Runtime. En GPU, cualquier tarjeta con suficiente memoria (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o móvil), con el front end mel implementado en la aplicación (numpy u otra librería).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el diseño apunta a inferencia on-device en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Su-śrotā ONNX int8 (esta conversión) | no disponible | audio variable | sánscrito | MIT | ONNX int8 |
| Su-śrotā original (`prathoshap/sushrota-sanskrit-asr`) | no disponible | audio variable | sánscrito | MIT | NeMo (RNN-T + CTC) |
| IndicConformer (AI4Bhārat) | no disponible | audio variable | multilingüe índico | MIT | NeMo |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en sánscrito; no transcribe otros idiomas.
- Solo se conserva la ruta CTC; se descartan el decodificador RNN-T y la red conjunta, lo que puede afectar a la calidad frente al modelo original en algunos escenarios.
- El front end mel no está incluido en el grafo ONNX; una implementación incorrecta del mismo degradará la transcripción.
- La conversión no se ha evaluado de forma independiente más allá de la comprobación de coincidencia con el modelo original.
- Riesgo de alucinación y errores en audio con ruido, acentos no nativos o recitación fuera de los dominios de entrenamiento.
- Sesgos potenciales derivados de los datos de entrenamiento del modelo original (grabaciones consentidas de recitadores), no documentados en detalle en la información disponible.
- Licencia MIT, que permite uso comercial, pero se recomienda observar los términos del modelo base y mantener el aviso de copyright de AI4Bhārat.
- Es una conversión no oficial; el autor recomienda citar y acreditar a los autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harikrishnad1997/sushrota-sa-ctc-onnx
- Modelo original Su-śrotā: https://huggingface.co/prathoshap/sushrota-sanskrit-asr
- IndicConformer (AI4Bhārat): https://github.com/AI4Bharat/IndicConformerASR
- Aplicación Shloka: https://github.com/harikrishnad1997/ShlokaLearner
