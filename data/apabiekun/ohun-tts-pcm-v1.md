# apabiekun/ohun-tts-pcm-v1

## Resumen

Ohùn TTS v1 es un modelo de síntesis de voz (text-to-speech) especializado en nigerian pidgin, un criollo de base inglesa hablado en Nigeria. Lo desarrolla el autor apabiekun como parte del proyecto Ohùn, una iniciativa de modelos de voz para lenguas nigerianas, y se publica bajo licencia CC BY 4.0. El modelo es un fine-tune de ResembleAI/chatterbox (variante multilingüe v2, checkpoint `t3_mtl23ls_v2`), del que solo se reentrena el módulo T3, el modelo que convierte texto en tokens de habla.

El problema que resuelve es concreto: Chatterbox base ya pronuncia palabras en pidgin cuando se le indica que lea en inglés, pero con acento extranjero. Este ajuste mantiene el vocabulario y corrige la fonética para producir una voz con acento nigeriano. Para ello se añade un token de idioma `[pcm]` (id 2454, inicializado como copia de `[en]`), con lo que el vocabulario de texto crece hasta 2.455 entradas; el resto de la arquitectura (S3Gen y el codificador de voz) permanece sin cambios.

El modelo ocupa 2,1 GB en el repositorio y se distribuye en formato safetensors junto con el tokenizador y un fichero de metadatos `ohun.json`. Su relevancia radica en que cubre una lengua con muy pocos recursos de TTS de calidad, con resultados medidos mediante round-trip WER y una prueba de escucha ciega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox multilingue v2 (`t3_mtl23ls_v2`); solo se reentrena el modulo T3 (texto a tokens de habla); S3Gen y el codificador de voz son los del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pcm (nigerian pidgin) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`t3.safetensors`), mas `tokenizer.json` y `ohun.json` |
| Tamano del repositorio | 2,1 GB |
| Modelo base | ResembleAI/chatterbox |
| Libreria | chatterbox |
| Pipeline | text-to-speech |
| Dataset de entrenamiento | asr-nigerian-pidgin/nigerian-pidgin-1.0 (CC BY 4.0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Chatterbox multilingüe, un sistema TTS con un módulo T3 que genera tokens de habla a partir de texto y un módulo S3Gen que los convierte en audio, además de un codificador de voz que permite clonar la voz a partir de una muestra de referencia. En este fine-tune únicamente se entrena T3: se amplía la matriz de embeddings de texto y la cabeza de salida para acomodar el nuevo token `[pcm]` (vocabulario de texto de 2.455 entradas) y se cargan los pesos ajustados. El resto del pipeline queda idéntico al base.

Los datos de entrenamiento proceden del dataset nigerian-pidgin-1.0 (CC BY 4.0), con aproximadamente 6,8 horas de audio de 10 hablantes, divididas en train y validación; las frases del conjunto de test de round-trip se reservaron. No se usó WaZoBiaSpeech porque su licencia prohíbe TTS y clonación de voz. Cada clip se condiciona, igual que en síntesis, con otro clip del mismo hablante. La pérdida es entropía cruzada de siguiente token sobre tokens de habla, con un término pequeño de texto; un clip por pasada hacia delante y 16 acumulados por actualización. Se entrenó con AdamW, tasa de aprendizaje 2e-5, 100 actualizaciones de warm-up y decaimiento coseno, con 1.224 actualizaciones planificadas de unos 2,3 s cada una en una L4 de Colab (pico de 10,7 GB). La pérdida de habla en validación fue mínima (4,130) en la actualización 408, que es el checkpoint publicado.

## Capacidades

- Síntesis de voz en nigerian pidgin con acento nigeriano.
- Clonación de voz a partir de una muestra de 8 a 15 segundos del hablante objetivo, que determina el timbre y el acento; el pidgin lo aporta el fine-tune.
- Control de expresividad y prosodia mediante los parámetros `exaggeration`, `cfg_weight` y `temperature` (valores probados: 0,7 / 1,0 / 0,55).
- Control de la duración mediante un presupuesto de tokens de habla de aproximadamente 14 por palabra (`max_new_tokens` en `t3.inference`), que evita que un clip se alargue indefinidamente.
- Marcado de agua Perth de Resemble AI en todo el audio generado.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Audiolibros y narración en nigerian pidgin: el modelo lee texto en pidgin con una voz que un hablante nativo identifica como nigeriana (puntuación de 4,6 sobre 5 en la prueba de escucha), lo que lo hace adecuado para contenido educativo o de entretenimiento dirigido a ese público.
- Atención al cliente por voz: permite generar avisos y respuestas habladas en pidgin para servicios telefónicos o IVR, con la ventaja de que el texto se controla por completo y la voz se puede fijar con una muestra limpia del locutor.
- Accesibilidad y lectura de contenidos: conversión de artículos o mensajes escritos en pidgin a audio para usuarios con discapacidad visual o baja alfabetización, usando el presupuesto de tokens para acotar la duración de cada fragmento.
- Doblaje y locución de bajo coste: generación de pistas de voz para vídeos cortos o anuncios en pidgin, con clonación de la voz de un locutor que haya dado su consentimiento.
- Datos sintéticos para entrenamiento de ASR: el propio autor usa el modelo en un bucle de round-trip con Ohùn STT v3.1 para evaluar la inteligibilidad; ese mismo enfoque sirve para generar corpus de audio etiquetado en pidgin.
- Investigación en lenguas de bajos recursos: punto de partida para fine-tunes sobre otras lenguas nigerianas, dado que el procedimiento de añadir un token de idioma y reentrenar solo T3 está documentado y es reproducible en una GPU L4.

## Benchmarks y rendimiento

Round-trip: el modelo lee 50 frases reservadas del conjunto de test de nigerian-pidgin-1.0 y Ohùn STT v3.1 las transcribe; el WER mide palabras erróneas por cada 100 respecto a la frase dada. Misma muestra de voz y ajustes para todos.

| 50 frases en pidgin | Round-trip WER | CER |
|---|---|---|
| Ohùn TTS v1 | 12,6% | 7,7% |
| Chatterbox base (leyendo como inglés) | 17,2% | 8,6% |
| Hablantes reales en los mismos clips | 16,9% | no disponible |

Prueba de escucha ciega: 10 frases, cada una como v1, base y grabación real, mezcladas y sin etiquetar, valoradas de 1 a 5 por un hablante nativo de pidgin.

| | Suena a nigeriano hablando pidgin | Natural |
|---|---|---|
| Ohùn TTS v1 | 4,6 | 4,7 |
| Chatterbox base | 1,5 | 1,2 |
| Grabaciones reales | 4,8 | 4,4 |

v1 superó al base en las 10 frases. Ningún clip salió vacío ni se alargó. Velocidad: aproximadamente 1 segundo de cómputo por segundo de habla en una L4.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzó un pico de 10,7 GB en una L4; la inferencia requiere menos, aunque no se publica una cifra exacta.
- GPU recomendadas: NVIDIA L4 (velocidad medida de 1 s de cómputo por segundo de audio); cualquier GPU con al menos 10-12 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 12 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070), aunque no hay mediciones publicadas para estas tarjetas.
- Opciones de despliegue: la librería `chatterbox` con PyTorch (el ejemplo de la model card usa `ChatterboxMultilingualTTS.from_pretrained("cuda")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: alrededor de 1 segundo de cómputo por segundo de habla en L4; no hay datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ohùn TTS v1 | no disponible | no disponible | pcm | CC BY 4.0 | Fine-tune de Chatterbox; WER round-trip 12,6% en pidgin |
| Chatterbox base (ResembleAI) | no disponible | no disponible | multilingue | MIT | Modelo base; 17,2% de WER round-trip en pidgin y valoración de naturalidad de 1,2 sobre 5 |
| Ohùn STT v3.1 | no disponible | no disponible | pcm | no disponible | Modelo de reconocimiento de voz del mismo proyecto, usado para evaluar el TTS |

No se dispone de datos de otros sistemas TTS en pidgin en la información proporcionada.

## Limitaciones y advertencias

- Datos escasos: solo 10 hablantes y 6,8 horas de audio; los hablantes de test también aparecen en entrenamiento (las frases sí son nuevas).
- Evaluación de escucha realizada por un único oyente; el autor indica que se planean más.
- Solo pidgin: el modelo puede haber perdido parte de su capacidad en inglés durante el ajuste.
- La calidad de la voz depende críticamente de la muestra de referencia: ruido de fondo o música se transfieren al audio generado; se recomienda una grabación limpia y cercana.
- Riesgo de alucinación o artefactos en la síntesis: no se documentan tasas, pero el presupuesto de tokens de habla (unos 14 por palabra) se recomienda precisamente para evitar clips que se alarguen.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; hay que acreditar a nigerian-pidgin-1.0 (CC BY 4.0) y a Chatterbox de Resemble AI (MIT). WaZoBiaSpeech no se usó por prohibir su licencia TTS y clonación.
- Consentimiento: solo debe usarse la voz de personas que hayan dado su consentimiento; todo el audio generado lleva la marca de agua Perth de Resemble AI.
- El modelo no incluye capacidades de razonamiento, tool calling ni procesamiento de audio de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apabiekun/ohun-tts-pcm-v1
- Modelo base Chatterbox: https://huggingface.co/ResembleAI/chatterbox
- Modelo STT del proyecto Ohùn: https://huggingface.co/apabiekun/ohun-stt-v3.1
- Dataset de entrenamiento: https://huggingface.co/datasets/asr-nigerian-pidgin/nigerian-pidgin-1.0
