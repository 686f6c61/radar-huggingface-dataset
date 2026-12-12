# Izahat2/MakoraTTS-18M-Small-EN

## Resumen

MakoraTTS-18M-Small-EN es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario Izahat2, derivado del proyecto Kyutai Pocket-TTS y adaptado específicamente para inglés. Con 26,4 millones de parámetros reales (etiquetado comercialmente como "18M"), genera audio a 24 kHz a partir de texto y permite condicionar la salida a una grabación de voz de referencia para clonación. Su rasgo más distintivo es el control expresivo mediante etiquetas en línea: 21 emociones, 9 eventos vocales y 3 estilos de habla integrados directamente en el tokenizador.

El modelo resuelve el problema de la síntesis expresiva de bajo coste computacional: cabe en CPU y ofrece un factor de tiempo real (RTF) de 0,134 en un Intel Core i7-13650HX con 4 hilos, es decir, aproximadamente 7,5 veces más rápido que tiempo real. Incorpora además generación en streaming, lo que lo hace apto para aplicaciones interactivas donde la latencia importa.

Es relevante ahora porque demuestra que un modelo de decenas de millones de parámetros puede ofrecer clonación de voz, control emocional granular y streaming, capacidades tradicionalmente reservadas a sistemas mucho mayores. Su licencia CC BY 4.0 facilita la reutilización, aunque el ecosistema (librería pocket-tts, código de inferencia en un repositorio de fine-tuning separado) todavía es incipiente y el modelo no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Kyutai Pocket-TTS (codec Mimi + modelo generativo de audio); detalles internos no disponibles |
| Parametros totales | 26.418.290 (etiquetado como 18M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo EMA fusionado + codec Mimi) |

Otros datos: frecuencia de muestreo de 24 kHz, tamaño del repositorio 0,1 GB, pipeline text-to-speech, semilla por defecto 42.

## Arquitectura y entrenamiento

El modelo se basa en el proyecto Kyutai Pocket-TTS y ha sido adaptado para inglés. Según la model card, el archivo `model.safetensors` contiene un modelo EMA fusionado junto con el codec Mimi, y se acompaña de `tokenizer.model` y `config.yaml` con la configuración de arquitectura. El tokenizador inglés incorpora 33 etiquetas en línea (21 emociones, 9 eventos vocales y 3 estilos), lo que indica que el control expresivo está integrado a nivel de tokenización y no como un módulo externo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específico. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La única medición de rendimiento publicada es de inferencia: 0,427 segundos para generar una muestra de 3,20 segundos en CPU (RTF 0,134).

## Capacidades

- Generación de voz en inglés a 24 kHz a partir de texto.
- Clonación de voz mediante un prompt de audio de referencia (`--voice-prompt` o `voice_prompt` en la API).
- Control emocional con 21 etiquetas: elation, amusement, enthusiasm, determination, pride, contentment, affection, relief, contemplation, confusion, surprise, awe, longing, arousal, anger, fear, disgust, bitterness, sadness, shame y helplessness.
- Eventos vocales con 9 etiquetas: cough, laughter, crying, screaming, burping, humming, sigh, sniff y sneeze, con indicaciones de cue hablado sugeridas (por ejemplo, "Ahem" tras `<cough>`).
- Estilos de habla: singing, shouting y whispering mediante etiquetas con barras verticales.
- Generación en streaming por fragmentos (chunks) como arrays NumPy a la frecuencia de muestreo del modelo.
- Inferencia en CPU y GPU (CUDA).
- No se documenta soporte de tool calling, agentes ni otras modalidades (visión, audio de entrada más allá del prompt de voz).

## Casos de uso

- Audiolibros y narración expresiva: las 21 etiquetas emocionales permiten marcar el tono de cada pasaje (por ejemplo, `[sadness]` en un fragmento dramático) sin necesidad de múltiples grabaciones, manteniendo una voz consistente mediante clonación.
- Asistentes de voz interactivos: el modo streaming entrega audio por fragmentos mientras se genera, lo que reduce la latencia percibida en diálogos; el RTF de 0,134 en CPU permite desplegarlo sin GPU dedicada.
- Doblaje y localización de contenido: la clonación de voz con una muestra de referencia facilita generar versiones en inglés de un locutor existente conservando su timbre.
- Contenido para redes y podcasting: los eventos vocales (risas, suspiros, toses) y estilos como whispering o shouting permiten producir efectos sonoros integrados en la propia síntesis, simplificando el posproducción.
- Prototipado de interfaces de voz en desarrollo: la API Python (`MakoraTTS.generate` y `tts.stream`) y la ejecución en CPU con 4 hilos hacen viable integrar TTS en entornos de CI o máquinas sin GPU.
- Accesibilidad y lectura de textos: conversión de documentos a audio con control de estilo (por ejemplo, `|whispering|` para contenido sensible o narración neutra para lectura prolongada).
- Pruebas de concepto de clonación de voz: con licencia CC BY 4.0 y un modelo de 0,1 GB, es adecuado para experimentar con voces sintéticas en investigación aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la medición de inferencia en CPU: 0,427 s para una muestra de 3,20 s (RTF 0,134, aproximadamente 7,5× tiempo real) en un Intel Core i7-13650HX con 4 hilos de PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 26,4 M de parámetros y pesos en safetensors, el modelo ocupa del orden de decenas de MB en precisión estándar, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA (el autor documenta `--device cuda`); no se especifican modelos concretos como A100, H100 o RTX 4090.
- CPU: funciona en CPU; el autor reporta 4 hilos de PyTorch en un Intel Core i7-13650HX.
- Despliegue: script `run_tts.py` del repositorio MakoraTTS-finetuning, con dependencias en `requirements.txt`; API Python propia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este pipeline TTS).
- Latencia y throughput: RTF 0,134 en CPU (generación solamente); no hay datos de GPU ni de streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MakoraTTS-18M-Small-EN | 26,4 M | No disponible | Inglés | CC BY 4.0 | Clonación, 33 etiquetas expresivas, streaming, RTF 0,134 en CPU |
| Kyutai Pocket-TTS (modelo base) | No disponible | No disponible | No disponible | CC BY 4.0 | Proyecto original del que deriva; MakoraTTS lo adapta al inglés |
| Otros TTS pequeños (p. ej. Piper, Kokoro) | No disponible en esta ficha | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada para una comparación rigurosa |

La comparación con alternativas de la misma categoría no puede completarse con datos verificados a partir de la información disponible; se indica "no disponible" para evitar cifras no contrastadas.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- El resultado audible de las etiquetas "puede variar" según la propia model card: el control expresivo es una sugerencia al modelo, no una garantía.
- No se documentan sesgos conocidos, pero al ser un modelo de voz entrenado con datos no especificados, puede heredar sesgos de acento, género o prosodia del corpus original.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta de palabras fuera del dominio de entrenamiento; no hay evaluación publicada.
- La clonación de voz plantea riesgos de suplantación y uso indebido; la licencia CC BY 4.0 permite uso comercial con atribución, pero no exime de obligaciones legales sobre derechos de voz e imagen.
- El ecosistema es incipiente: 0 descargas y 0 likes en Hugging Face, código de inferencia alojado en un repositorio de fine-tuning separado y dependencia de la librería pocket-tts.
- No hay información sobre cuantizaciones, longitud de contexto ni límites de texto de entrada; conviene validar el comportamiento en produccion con textos largos.
- El modelo se presenta como "18M" pero tiene 26,4 M de parámetros reales según safetensors; tenerlo en cuenta en estimaciones de recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Izahat2/MakoraTTS-18M-Small-EN
- Proyecto base Kyutai Pocket-TTS: https://huggingface.co/kyutai/pocket-tts
- Repositorio de fine-tuning referenciado (MakoraTTS-finetuning): no disponible como URL directa en la información proporcionada
- Paper, blog o demo adicionales: no disponible
