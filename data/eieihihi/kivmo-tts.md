# eieihihi/kivmo-tts

## Resumen

kivmo-tts es un modelo de síntesis de voz (text-to-speech) en mandarín desarrollado por el usuario eieihihi, diseñado para funcionar de forma completamente offline incluso sobre CPU. Se trata de un modelo estudiante de aproximadamente 49,3 millones de parámetros obtenido mediante destilación de conocimiento a partir de Qwen3-TTS-12Hz-1.7B-CustomVoice (voz Serena) como profesor. El modelo genera audio WAV mono a 24 kHz a partir de texto en mandarín, con soporte para estilos de habla predefinidos y control de velocidad.

El proyecto resuelve un problema práctico: disponer de un sistema de lectura en voz alta en mandarín que quepa en menos de 100 MB y se ejecute en un ordenador convencional sin conexión a la nube, sin cargar el modelo profesor ni requerir grabaciones de referencia. Se publica en dos variantes de pesos: FP16 original (99,78 MB) e INT8 cuantizada (50,85 MB), ambas con vocoder y diccionario de pronunciación incluidos en un único archivo Safetensors.

Es relevante porque demuestra que un modelo de TTS de calidad razonable para lectura de notificaciones, cuentos y avisos puede ejecutarse a aproximadamente 2,1 veces tiempo real en un Intel Core i7-10700 con 4 hilos de CPU, lo que abre casos de uso en dispositivos sin GPU y en aplicaciones de escritorio o embebidas. El modelo se publica como versión de investigación, de una sola voz y dedicado exclusivamente al mandarín.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto contextual, predictor de duración y prosodia, generador de espectrograma basado en flujo condicional y decodificador de onda Vocos |
| Parametros totales | 49.313.989 (incluye unos 13,53 millones del vocoder Vocos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (original) e INT8 (cuantización simétrica por canal de salida en pesos 2D y 3D, con escala FP16 por canal) |
| Idiomas soportados | Mandarín (zh); admite algunas palabras, letras, números y operaciones comunes en inglés |
| Licencia | No disponible |
| Formato de pesos | Safetensors (FP16: 99.780.166 bytes; INT8: 50.845.548 bytes) |

## Arquitectura y entrenamiento

kivmo-tts es un modelo de destilación de conocimiento con una arquitectura en cascada típica de TTS neural: un codificador de texto contextual, un módulo de predicción de duración y prosodia, un generador de espectrograma mediante flujo condicional en 18 pasos y un decodificador de onda basado en Vocos de aproximadamente 13,53 millones de parámetros. El modelo decide por sí mismo la duración de cada pronunciación y sintetiza el audio completo, produciendo salida mono a 24 kHz en WAV de PCM de 16 bits.

El entrenamiento se realizó destilando de Qwen3-TTS-12Hz-1.7B-CustomVoice con la voz Serena como profesor: para la misma frase en distintos estilos y velocidades se capturaron códigos de voz, distribuciones de probabilidad del primer código y estados ocultos de las capas 14 y 28. El estudiante aprende simultáneamente esas representaciones internas comprimidas, el espectrograma y la prosodia. La versión publicada corresponde a los pesos BS1, que incluyen mejoras en el tratamiento de palabras con tono neutro, el enlace prosódico entre frases consecutivas en textos largos y el desambiguación de cifras en contexto (por ejemplo, "12:10" como marcador o como registro horario). No se han publicado detalles sobre el tamaño total del corpus, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en mandarín a partir de texto en caracteres chinos, con salida de audio WAV mono a 24 kHz.
- Diez estilos de voz predefinidos: neutral, chat, news, reading, host, kids, notice, surprise, comfort y serious.
- Control de velocidad mediante los modos slow, normal y fast, con un factor de velocidad ajustable entre 0.65 y 1.5.
- Pronunciación razonable de cifras y expresiones en contexto: la salida expone el texto expandido en `info["spoken"]` para verificar cómo se leyeron números, horas, marcadores, fechas, cantidades y direcciones.
- Soporte parcial de palabras y siglas en inglés dentro de frases en mandarín (por ejemplo, WiFi, PDF).
- Resolución de polifonía en algunos caracteres ambiguos, como la distinción entre luò y là en el caso de "落".
- Control por semilla aleatoria para explorar variantes de lectura.
- Inferencia en CPU sin conexión a la nube, en GPU CUDA si el entorno lo permite.
- No ofrece clonación de voz, instrucciones de tono libres ni modos de razonamiento o tool calling.

## Casos de uso

- Avisos y notificaciones locales en aplicaciones de escritorio: el modelo puede leer en voz alta mensajes cortos en mandarín con el estilo notice o chat, en CPU y sin red, porque el archivo de pesos ocupa menos de 100 MB y se carga en memoria sin dependencias externas.
- Lectura de cuentos infantiles: el estilo kids y el control de velocidad slow permiten reproducir párrafos más largos con pronunciación cuidada, aunque hay que vigilar la estabilidad de la entonación en textos extensos.
- Accesibilidad y lectura de pantalla en mandarín: un asistente puede leer texto seleccionado por el usuario con el estilo reading y el modo fast o normal, integrándose en el sistema operativo o en un lector de documentos.
- Locución de boletines y anuncios en megafonía: el estilo host y notice cubre la lectura de información como avisos de estación, con tiempos de generación de aproximadamente 2,1 veces tiempo real en CPU.
- Prototipado de interfaces de voz para idioma chino: los estilos predefinidos y la semilla permiten probar rápidamente variantes de locución en aplicaciones de chat o asistentes sin depender de un servicio en la nube.
- Generación automática de audio para contenidos de noticias o documentación: con las notas sobre cifras y marcadores, el modelo puede leer informaciones cubiertas por el estilo news, verificando el texto expandido antes de publicar.
- Investigación sobre destilación de modelos de TTS: el proyecto incluye la descripción del esquema de captura de señales intermedias del profesor y el script `int8_weights.py`, lo que lo hace útil como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor sí publica una evaluación interna de tasa de error sobre transcripciones automáticas en 60 frases diseñadas para probar la desambiguación de cifras. Se comparan las versiones BB2 y BS1 en las 54 frases que ambas pueden leer, con dos reconocedores de voz distintos frente a la transcripción correcta:

| Reconocedor | BB2 | BS1 | Media del profesor en tres pasadas |
|---|---:|---:|---:|
| Paraformer | 9,01 % | 1,35 % | 0,73 % |
| FireRedASR | 8,42 % | 0,51 % | 0,42 % |

Los valores son tasas de edición de caracteres; cuanto más bajo, mejor. En cuanto a velocidad, el autor reporta 8,69 segundos para generar un aviso de 18,21 segundos ('候车广播') en un Intel Core i7-10700 con 4 hilos de CPU, aproximadamente 2,1 veces tiempo real incluyendo la carga del modelo, con los pesos FP16. La versión INT8 ha pasado comprobaciones de síntesis en CPU y CUDA, pero no se ha sometido a pruebas de escucha a ciegas ni a evaluaciones de tasa de edición comparables. No hay resultados en la información disponible para la salida en CUDA ni para otros modelos comparables.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. La inferencia funciona en CPU con memoria RAM del sistema; el repositorio completo ocupa 0,2 GB y los pesos pesan 99,780.166 bytes (FP16) o 50.845.548 bytes (INT8).
- GPU recomendadas: no se han publicado recomendaciones concretas; el autor indica que se puede usar `--device cuda` si se dispone de una build de PyTorch con CUDA.
- Consumer GPU: no hay compatibilidad publicada con tarjetas concretas, pero dado el tamaño del modelo (≈49,3 M de parámetros) es razonable esperar compatibilidad con la mayoría de GPU de consumo actuales, aunque no hay datos verificados.
- Opciones de despliegue: la inferencia estática se realiza con los scripts Python `speak_j.py` y el módulo `KivmoTTS` incluido en el repositorio. Para usuarios de Windows se ofrecen `Speak.cmd` y `Speak-INT8.cmd`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en Intel Core i7-10700, 4 hilos de CPU, FP16, 8,69 s para 18,21 s de audio (≈2,1× tiempo real). No hay cifras publicadas para INT8, GPU u otros equipos.
- Entorno probado: Windows, Python 3.10 y PyTorch 2.5.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kivmo-tts (este modelo) | ≈49,3 M (incl. ≈13,53 M de vocoder) | No disponible | Tasa de edición de caracteres del 1,35 % (Paraformer) y 0,51 % (FireRedASR) en 54 frases de cifras; 2,1× tiempo real en Intel Core i7-10700 (4 hilos, FP16) | No disponible | Hugging Face y GitHub |
| Qwen3-TTS-12Hz-1.7B-CustomVoice (profesor) | 1,7 B | No disponible | Tasa de edición de caracteres del 0,73 % y 0,42 % en el mismo conjunto, media de tres pasadas | No disponible | No disponible |
| Versión previa BB2 del propio proyecto | No disponible | No disponible | 9,01 % y 8,42 % en el mismo conjunto; 6 de 60 frases no se pudieron resolver | No disponible | No disponible |

No se han proporcionado datos sobre otros modelos comparables de la misma categoría. La comparación con Qwen3-TTS se limita a la tasa de edición en el conjunto de prueba interno, no a benchmarks públicos.

## Limitaciones y advertencias

- Es una versión de investigación, de una sola voz y en mandarín; no está pensada como producto final.
- No admite clonación de voz ni instrucciones de tono libres; solo diez estilos predefinidos y control de velocidad.
- La entonación, el acento y la altura tonal pueden volverse inestables en textos largos.
- Puede leer mal fórmulas complejas, nombres propios y caracteres poco frecuentes; algunas palabras en inglés se deletrean letra a letra.
- La naturalidad y la similitud con la voz de referencia no se han evaluado mediante pruebas a ciegas formales.
- Las cifras de tasa de edición provienen de un conjunto centrado en desambiguación de números y no representan el error sobre textos cotidianos; además, los propios reconocedores automáticos cometen errores por homófonos, como confundir "用时五分十八秒" con "用十五分十八秒".
- Riesgo de alucinación y errores en la expansión de números, horas, importes o direcciones; se recomienda verificar el texto expandido en `info["spoken"]` antes de publicar audio.
- La licencia no está declarada: no puede asumirse su uso comercial. Los términos de los componentes de terceros (Qwen3-TTS, Vocos, pypinyin, CMUdict) se recogen en `LICENSES.txt`, pero no están replicados en la ficha.
- Los datos de rendimiento son autorreportados y de un único equipo; no hay mediciones independientes de latencia ni de calidad.
- La versión INT8 no cuenta con evaluación a ciegas ni medición comparativa de tasa de edición.
- Sesgos conocidos: ninguno documentado por el autor; no se han realizado análisis de sesgo.
- El autor recomienda etiquetar claramente como síntesis IA cualquier audio producido cuando se publique.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/eieihihi/kivmo-tts
- Repositorio GitHub del proyecto: https://github.com/ClarkWain/kivmo-tts
- Descarga de pesos FP16 en Hugging Face: https://huggingface.co/eieihihi/kivmo-tts/resolve/main/kivmo-tts.safetensors
- Descarga de pesos INT8 en Hugging Face: https://huggingface.co/eieihihi/kivmo-tts/resolve/main/kivmo-tts-int8.safetensors
- Descarga de pesos FP16 en GitHub: https://raw.githubusercontent.com/ClarkWain/kivmo-tts/main/kivmo-tts.safetensors
- Descarga de pesos INT8 en GitHub: https://raw.githubusercontent.com/ClarkWain/kivmo-tts/main/kivmo-tts-int8.safetensors
- Archivo de sumas de comprobación SHA256: https://huggingface.co/eieihihi/kivmo-tts/blob/main/SHA256SUMS
- Aviso de licencias de terceros: https://huggingface.co/eieihihi/kivmo-tts/blob/main/LICENSES.txt
