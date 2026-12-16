# anchpop/pizza-tts

## Resumen

Pizza TTS es un modelo de sintesis de voz (text-to-speech) desarrollado por anchpop dentro del proyecto Lexide, disenado para sintetizar voz mono a 24 kHz directamente en dispositivo. Su caracteristica principal es que la inferencia se ejecuta mediante un motor en Rust que funciona tanto de forma nativa como en un worker de navegador mediante WebAssembly, lo que permite sintetizar voz en el cliente sin depender de servidores externos.

El modelo se distribuye como paquetes independientes por idioma o variante regional (ingles, frances, aleman, italiano, espanol de Espana, espanol de Latinoamerica, portugues de Brasil, ruso, hindi, chino mandarin, japones, coreano y tailandes). Cada paquete `.voca` ocupa aproximadamente 32 MB e incluye un tokenizador, la configuracion del front-end, la lista de hablantes y cinco grafos ONNX. Los pesos del lado de texto usan cuantizacion de 8 bits y el renderizador usa pesos float16 con una fuente de tono suavizada.

Es relevante porque combina un tamano muy reducido (unos 32 MB por voz) con ejecucion local en navegador y nativo, lo que lo hace adecuado para aplicaciones web, dispositivos con recursos limitados y escenarios de privacidad donde el texto no debe salir del cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con cinco grafos ONNX (tokenizador, front-end de texto, encoder de texto, renderizador acustico y vocoder) derivado por destilacion de profesores StyleTTS |
| Parametros totales | no disponible (repo de 0.8 GB con 13 paquetes de ~32 MB cada uno) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa texto por fragmentos) |
| Tipos de cuantizacion | 8 bits en los pesos del lado de texto; float16 en el renderizador |
| Idiomas soportados | en, fr, de, it, es (Espana y Latinoamerica), pt (Brasil), ru, hi, zh (mandarin), ja, ko, th |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos individuales) y paquetes `.voca` con tokenizador, configuracion, hablantes y cinco grafos ONNX |

## Arquitectura y entrenamiento

Pizza TTS sigue una arquitectura de sintesis neuronal por etapas materializada en cinco grafos ONNX por voz. El front-end de texto convierte la entrada en fonemas: los ocho primeros paquetes (en, fr, de, it, es, pt, ru) usan espeak-ng proporcionado por el llamador, mientras que hindi, mandarin, japones, coreano y tailandes cargan un front-end en Rust especifico del idioma dentro del worker de voz. El japones incluye un diccionario NAIST seleccionado por frecuencia, el coreano usa reglas de lectura irregular offline de g2pk2 y reglas nativas de cambio de sonido, y el tailandes emplea un diccionario de pronunciacion de Wiktionary con segmentacion de palabras y silabas.

El entrenamiento se basa en destilacion desde profesores acusticos StyleTTS propios de Lexide. El ingles usa el profesor v11 entrenado con 47,08 horas de voz sintetica de Google Gemini (`eng_gemini_multi_v7`); el resto de voces usan profesores v10 especificos de cada idioma entrenados con clips de frases y palabras generados por Gemini (`<language>_gemini_multi_v3`). Para cada voz publica, el encoder de texto del estudiante aprendio a igualar al profesor sobre representaciones emparejadas del mismo texto: el profesor recibio las lecturas anotadas del proyecto y el estudiante recibio los fonemas del front-end publico sin pistas lexicas. El renderizador acustico proviene del profesor correspondiente.

## Capacidades

- Sintesis de voz mono a 24 kHz en dispositivo, tanto en nativo como en navegador mediante WebAssembly.
- Soporte de 13 variantes de idioma o region: ingles, frances, aleman, italiano, espanol de Espana, espanol de Latinoamerica, portugues de Brasil, ruso, hindi, chino mandarin, japones, coreano y tailandes.
- Front-end de texto integrado para hindi, mandarin, japones, coreano y tailandes; front-end espeak-ng externo para los ocho primeros idiomas.
- Lista de hablantes incluida en cada paquete `.voca` (multi-hablante por voz).
- Carga selectiva de una voz y su front-end de pronunciacion al seleccionar el idioma en el navegador.
- Liberacion de recursos del worker y su diccionario al cambiar de idioma.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido web en el navegador: el modelo se ejecuta en un worker WebAssembly y sintetiza articulos o notificaciones sin enviar texto a un servidor, lo que preserva la privacidad del usuario y elimina costes de infraestructura.
- Asistentes de voz locales en aplicaciones de escritorio: el motor en Rust con ONNX Runtime nativo permite sintetizar respuestas en tiempo real en equipos de sobremesa con CPU, sin GPU dedicada.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o extensiones que convierten texto seleccionado en voz en 13 idiomas con paquetes de ~32 MB descargables bajo demanda.
- Aplicaciones moviles o embebidas con recursos limitados: el tamano reducido por voz y la cuantizacion de 8 bits en el lado de texto permiten desplegar TTS en dispositivos con poca memoria.
- Generacion de audio para contenido educativo o e-learning: sintesis de narraciones en multiples idiomas y variantes regionales (espanol de Espana frente a Latinoamerica, portugues de Brasil) para adaptar el contenido a la audiencia.
- Prototipado de interfaces conversacionales: la API JavaScript (`loadVoice` y `speak`) facilita integrar TTS en demos web sin backend, devolviendo muestras y frecuencia de muestreo directamente.
- Sistemas de anuncios o avisos en kioscos y paneles: ejecucion nativa en Rust con ONNX Runtime para generar mensajes hablados en local con baja dependencia de red.

## Benchmarks y rendimiento

El autor publica una comparativa de velocidad en ingles medida como duracion de audio dividida por tiempo de sintesis (veces tiempo real), mediana de tres pasadas sobre las mismas cinco frases en un hilo de Ryzen 9 3900X con ONNX Runtime nativo:

| Modelo | Veces tiempo real |
|---|---:|
| Paradee 8M | 33,1x |
| Pizza TTS | 16,8x |
| Matcha-TTS | 12,6x |
| nano-edge-tts | 12,5x |
| Piper Medium | 10,6x |
| Linnet en-35M | 8,5x |
| Pocket TTS 2M | 8,2x |

No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni de otros idiomas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada paquete de voz ocupa unos 32 MB, por lo que la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no requiere GPU; el autor mide rendimiento en CPU (Ryzen 9 3900X, un hilo) con ONNX Runtime nativo.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo esta pensado para ejecucion en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime nativo a traves del motor en Rust de Lexide, y WebAssembly en navegador mediante el worker de voz; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 16,8x tiempo real en ingles en un hilo de Ryzen 9 3900X con ONNX Runtime nativo; el resto de idiomas no tiene mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Ejecucion | Licencia | Velocidad (ingles, Ryzen 9 3900X) |
|---|---|---|---|---|---|
| Pizza TTS | ~32 MB por voz | 13 variantes | ONNX nativo y WebAssembly | Apache 2.0 | 16,8x |
| Piper Medium | no disponible | no disponible | no disponible | no disponible | 10,6x |
| Matcha-TTS | no disponible | no disponible | no disponible | no disponible | 12,6x |
| nano-edge-tts | no disponible | no disponible | no disponible | no disponible | 12,5x |
| Pocket TTS 2M | 2M parametros | no disponible | no disponible | no disponible | 8,2x |

La comparativa se limita a los datos de velocidad publicados por el autor; no hay informacion disponible sobre parametros, contexto, calidad o licencia de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Las lecturas del front-end publico pueden diferir de las del profesor en nombres propios y grafias ambiguas, ya que el front-end predice pronunciaciones a partir de texto sin pistas lexicas.
- Los ocho primeros idiomas dependen de espeak-ng proporcionado por el llamador; se recomienda usar la revision fijada ee9fa7cc (19 de noviembre de 2026) con sus diccionarios correspondientes, ya que versiones antiguas pueden emitir una ʲ de enlace y el ruso tiene consonantes palatalizadas significativas.
- El modelo se entreno con voz sintetica de Google Gemini, por lo que puede heredar sesgos o artefactos del profesor.
- No hay datos publicados de calidad subjetiva (MOS), sesgos demograficos ni evaluaciones por idioma distintos del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el uso de espeak-ng y de diccionarios externos (NAIST, Wiktionary, g2pk2) puede estar sujeto a sus propias licencias.
- El modelo es exclusivamente TTS: no procesa audio de entrada, no hace razonamiento ni tool calling, y no debe evaluarse como modelo de lenguaje.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/anchpop/pizza-tts
- Demo y benchmark: https://anchpop.github.io/lexide/pizza/
- Repositorio Lexide (motor y front-ends): https://github.com/anchpop/lexide
- Adaptador espeak-ng para navegador: https://github.com/anchpop/lexide/tree/main/tts/web-espeak
- Revision fijada de espeak-ng: https://github.com/espeak-ng/espeak-ng/commit/ee9fa7cc4704d683020526f47a9655f14c8d5f4c
