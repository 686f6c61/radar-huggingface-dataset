# Javade1062/moss-tts-nano-persian-onnx

## Resumen
MOSS-TTS-Nano Persian ONNX es una exportación en formato ONNX del ajuste fino en persa (farsi) de MOSS-TTS-Nano, un modelo de texto a voz (TTS) de aproximadamente 100 millones de parámetros, desarrollado originalmente por el equipo OpenMOSS y ajustado al persa por el usuario nimaaaAI. Este repositorio, publicado por Javade1062, no entrena el modelo, sino que lo convierte a ONNX para facilitar la inferencia en dispositivo (on-device) y en navegador.

El modelo resuelve la síntesis de voz en persa con soporte de clonación de voz zero-shot a partir de una grabación corta de referencia, mediante un tokenizador de audio separado (MOSS-Audio-Tokenizer-Nano). Su relevancia radica en que permite desplegar TTS en persa sin GPU dedicada, con grafos optimizados por fases (prefill, decode step y decodificador local) y un tamaño de repositorio de 0,8 GB.

El repositorio se publica bajo licencia Apache-2.0 y está orientado a aplicaciones que necesiten descargar los pesos directamente, incluyendo metadatos y manifiesto para uso en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz basado en MOSS-TTS-Nano (prefill / decode step / decodificador local) con tokenizador de audio separado; detalles de la arquitectura interna no disponibles |
| Parametros totales | Aproximadamente 100 millones (según la denominación "100M" del modelo base); cifra exacta no disponible |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportación ONNX de precisión no especificada; no se detallan variantes cuantizadas |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos prefill, decode step y decodificador local, más pesos compartidos); tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento
Se trata de una exportación ONNX del ajuste fino en persa MOSS-TTS-Nano-Persian, derivado a su vez de OpenMOSS-Team/MOSS-TTS-Nano (referenciado como MOSS-TTS-Nano-100M-ONNX). La exportación separa la inferencia en varios grafos ONNX: prefill, paso de decodificación y decodificador local, con pesos compartidos y un tokenizador SentencePiece. Para la clonación de voz se incluye MOSS-Audio-Tokenizer-Nano-ONNX, con grafos de codificación y decodificación de audio.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del conjunto de datos, el uso de técnicas de alineación como RLHF o DPO, ni innovaciones técnicas adicionales más allá de la propia arquitectura del modelo base. El crédito por la arquitectura, el entrenamiento y el ajuste fino al persa corresponde a OpenMOSS y a nimaaaAI; este repositorio solo aloja la conversión a ONNX.

## Capacidades
- Síntesis de voz en persa a partir de texto (text-to-speech).
- Clonación de voz zero-shot a partir de una grabación corta de referencia, mediante el tokenizador de audio incluido.
- Inferencia en dispositivo y en navegador gracias al formato ONNX y a la inclusión de metadatos y manifiesto para navegador.
- Ejecución modular por fases (prefill, decode step, decodificador local), apta para entornos con memoria limitada.
- Soporte de un único idioma (persa); no se documentan capacidades multilingües, de tool calling, de agentes ni de razonamiento.

## Casos de uso
- Sistemas de lectura de texto a voz en persa para aplicaciones web: el modelo puede invocarse desde el navegador mediante ONNX Runtime Web, gracias al manifiesto y los metadatos incluidos, para locutar contenido sin depender de servicios de TTS en la nube.
- Asistentes de voz embebidos en dispositivo: con aproximadamente 100 millones de parámetros y formato ONNX, permite integrar síntesis en persa en aplicaciones móviles o de escritorio con recursos moderados.
- Accesibilidad para personas con discapacidad visual: convertir artículos, correos o notificaciones en persa a audio en local, evitando enviar texto sensible a terceros.
- Generación de audiolibros o podcasts en persa: el modelo sintetiza pasajes largos y permite clonar una voz de referencia para mantener consistencia de narrador.
- Sistemas de atención al cliente con respuestas pregrabadas dinámicamente: permite generar respuestas de voz en persa bajo demanda con una voz de marca clonada.
- Prototipado de aplicaciones de doblaje o localización al persa: permite generar pistas de voz de prueba a partir de guiones con una grabación de referencia breve.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no se indica en la información disponible; con alrededor de 100 millones de parámetros en ONNX, la inferencia en CPU es viable y la memoria requerida depende de la precisión del grafo exportado y del búfer de audio.
- GPU recomendadas: no disponible; el formato ONNX permite ejecución en CPU y, opcionalmente, en GPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas de consumo, dado el tamaño reducido del modelo, aunque no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador); no se documentan otras integraciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-TTS-Nano Persian ONNX (este) | Aproximadamente 100 millones | No disponible | No publicado | Apache-2.0 | Hugging Face, ONNX |
| nimaaaAI/MOSS-TTS-Nano-Persian (base del export) | Aproximadamente 100 millones | No disponible | No publicado | Apache-2.0 (según el export) | Hugging Face |
| OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX (base original) | Aproximadamente 100 millones | No disponible | No publicado | Apache-2.0 | Hugging Face, ONNX |

No hay datos de benchmarks ni de terceros comparables en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de síntesis imprecisa o alucinaciones fonéticas en textos persas con palabras técnicas, nombres propios o diacríticos poco frecuentes.
- Limitaciones de idioma: solo se declara soporte de persa (fa).
- Sesgos conocidos: no documentados; la calidad y el acento dependen del conjunto de datos de ajuste y de la grabación de referencia para la clonación.
- Clonación de voz: debe usarse solo con voces cuya autorización se tenga; el autor advierte explícitamente de esta restricción.
- Licencia: Apache-2.0 en el modelo base, pero se recomienda revisar también los términos de nimaaaAI/MOSS-TTS-Nano-Persian antes de uso comercial.
- No se detallan precisiones ni variantes cuantizadas de los grafos ONNX, lo que puede afectar a la calidad de salida y al rendimiento.
- El repositorio tiene 0 descargas y 0 likes; el ecosistema y el soporte son mínimos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Javade1062/moss-tts-nano-persian-onnx
- Modelo base persa: https://huggingface.co/nimaaaAI/MOSS-TTS-Nano-Persian
- Modelo original OpenMOSS: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX
