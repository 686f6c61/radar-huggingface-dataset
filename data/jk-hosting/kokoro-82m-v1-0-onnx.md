# jk-hosting/Kokoro-82M-v1.0-ONNX

## Resumen

Kokoro-82M-v1.0-ONNX es una conversión al formato ONNX del modelo de síntesis de voz Kokoro-82M, desarrollado originalmente por hexgrad. Este repositorio, publicado por el usuario jk-hosting, empaqueta los pesos en ONNX para su uso con transformers.js y ONNX Runtime, lo que permite ejecutar el modelo tanto en navegador como en entornos Python sin necesidad de PyTorch. Se trata de un modelo text-to-speech de tan solo 82 millones de parámetros, una cifra muy reducida para la calidad que reporta su model card.

El modelo resuelve el problema de generar audio hablado a partir de texto con un coste computacional bajo, lo que lo hace apto para despliegues en dispositivos con recursos limitados, aplicaciones web del lado del cliente y prototipado rápido. Su relevancia radica en la combinación de un tamaño reducido con una licencia permisiva Apache 2.0 y una integración sencilla mediante la librería kokoro-js.

La arquitectura interna no se detalla en la información proporcionada. El modelo está orientado exclusivamente al idioma inglés y emplea un vocabulario de fonemas con una longitud de contexto de 512 tokens. El repositorio tiene un tamaño de 1,4 GB e incluye múltiples cuantizaciones (fp32, fp16, q8, q4, q4f16, entre otras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo text-to-speech; detalles internos no publicados en la informacion) |
| Parametros totales | 82 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (510 utiles mas tokens de pad) |
| Tipos de cuantizacion | fp32, fp16, q8, q4, q4f16, uint8, uint8f16, q8f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx, model_q8f16.onnx, model_uint8.onnx, model_uint8f16.onnx, model_q4.onnx, model_q4f16.onnx) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de su naturaleza text-to-speech (texto de entrada, audio de salida) y su tamaño de 82 millones de parámetros. No se especifican el tipo de red (transformer, difusión, etc.), los datos de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o ajuste fino supervisado.

El modelo trabaja con fonemas como unidad de entrada: el texto debe convertirse primero a fonemas mediante una herramienta externa (misaki, según la model card) y luego mapearse a identificadores numéricos según el config.json del modelo base. La salida es audio muestreado a 24 kHz. Cada generación utiliza un vector de estilo (ref_s) de forma (1, 256) que se selecciona en función de la longitud de la secuencia de tokens y que condiciona las características de la voz. No se han documentado innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Síntesis de voz a partir de texto en inglés con salida de audio a 24 kHz.
- Selección de voz entre un conjunto predefinido de hablantes (voces americanas femeninas y masculinas identificadas en la model card, como af_heart, af_bella, am_adam, entre otras).
- Control de velocidad de habla mediante el parámetro speed.
- Ejecución en navegador mediante transformers.js y kokoro-js.
- Ejecución en Python mediante ONNX Runtime con sesiones de inferencia directas.
- Soporte de múltiples niveles de cuantización para adaptar el consumo de recursos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones web: el modelo puede ejecutarse en el navegador con transformers.js y q8, generando audio sin enviar el texto a un servidor, lo que preserva la privacidad y reduce la latencia de red.
- Asistentes de accesibilidad: conversión de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o móviles, aprovechando el reducido tamaño del modelo (82 M de parámetros) para funcionar en hardware modesto.
- Generación de narraciones para vídeos y pódcasts: producción de locuciones en inglés con distintas voces y control de velocidad, integrable en pipelines de edición automatizada.
- Prototipado de interfaces conversacionales: creación rápida de demos de asistentes por voz en inglés sin depender de servicios en la nube, usando la API de kokoro-js.
- Sistemas de anuncios y notificaciones por voz: generación dinámica de mensajes hablados en aplicaciones de domótica o kioscos, con cuantización q4 para minimizar el uso de memoria.
- Investigación en TTS: base ligera para experimentos de síntesis de voz, comparación de cuantizaciones y evaluación de calidad perceptual en entornos con recursos limitados.
- Educación de idiomas: reproducción de frases en inglés con diferentes voces para prácticas de pronunciación y comprensión auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 82 M de parámetros, los pesos en fp32 ocupan aproximadamente 328 MB, en fp16 unos 164 MB y en q8 alrededor de 82 MB, aunque estas cifras son estimaciones a partir del número de parámetros y no datos publicados.
- GPU recomendadas: no se especifican en la información. Por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso para ejecución en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se confirma en la documentación.
- Opciones de despliegue: transformers.js con kokoro-js (JavaScript), ONNX Runtime en Python, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro-82M-v1.0-ONNX (este) | 82 M | 512 tokens | en | Apache 2.0 | ONNX |
| hexgrad/Kokoro-82M (base) | 82 M | 512 tokens | en | Apache 2.0 | safetensors (no confirmado) |
| Otros modelos TTS ligeros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni validado para otros idiomas.
- La longitud de contexto está limitada a 512 tokens (510 útiles), lo que restringe la longitud de las frases que se pueden sintetizar en una sola pasada.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos no especificados, puede reproducir sesgos presentes en las voces y el corpus de entrenamiento.
- Riesgo de alucinación no aplica en el sentido habitual de generación de texto, pero la calidad de la síntesis puede degradarse con entradas fuera de distribución, puntuación atípica o fonemas no representados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original (hexgrad/Kokoro-82M) y de las voces utilizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- No se proporcionan garantías de calidad ni resultados de evaluación objetivos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jk-hosting/Kokoro-82M-v1.0-ONNX
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Librería kokoro-js en NPM: https://npmjs.com/package/kokoro-js
- Herramienta misaki para conversión a fonemas: https://github.com/hexgrad/misaki
- Configuración del modelo base (mapeo de fonemas a ids): https://huggingface.co/hexgrad/Kokoro-82M/blob/785407d1adfa7ae8fbef8ffd85f34ca127da3039/config.json
