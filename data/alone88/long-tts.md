# Alone88/long-tts

## Resumen
long-tts 1.0 es un modelo ligero de síntesis de voz (text-to-speech) en mandarín desarrollado por el autor Alone88. Genera audio WAV mono a 24 kHz con una única voz femenina y ocho estilos de locución seleccionables. Su planteamiento principal es el despliegue totalmente offline: puede ejecutarse en teléfono móvil, ordenador y navegador sin conexión, con pesos de entre 5 y 35 MB según la precisión.

El modelo se publica con SDK nativos para HarmonyOS, Android e iOS, con un lector web basado en WebAssembly (HTML descargable que sintetiza en local con el texto sin salir del dispositivo), y con pesos para PyTorch en el lado Python. En esta última ruta se pueden alternar estilos de voz dentro de una misma frase mediante etiquetas en línea (plain, chat, gentle, query, bright, clear, care y alert).

Su relevancia es la combinación de tamaño muy reducido (18 MB en FP16) y velocidad de síntesis superior a tiempo real en dispositivos de consumo y móviles. El modelo se entrenó desde inicialización aleatoria durante 100 000 pasos sobre unas 50 horas de audio en mandarín sintetizado con la voz predefinida Serena de Qwen3-TTS 1.7B CustomVoice.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No detallada en la model card; se indica que parte de los bloques de red y de la pérdida de entrenamiento están adaptados de Chibi-TTS |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32, FP16 (recomendada), INT8 (grupos) e INT4 (grupos); en INT8/INT4 las matrices principales se expanden a FP16 al cargar |
| Idiomas soportados | Mandarín (zh) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`) y binarios nativos de formato propio (`.bin`) para SDK móviles y web; WebAssembly en la versión de navegador |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna más allá de indicar que algunos bloques de red y código de la pérdida de entrenamiento están adaptados de Chibi-TTS. El modelo produce voz de una única hablante femenina con ocho estilos diferenciables y salida PCM 16 bits mono a 24 kHz. Los binarios nativos incorporan el diccionario de pronunciación, de modo que el texto de entrada se procesa sin dependencias externas.

El entrenamiento parte de inicialización aleatoria durante 100 000 pasos. El corpus son aproximadamente 50 horas de audio en mandarín sintetizado con la voz Serena del modelo Qwen3-TTS 1.7B CustomVoice; en inferencia no se necesita ningún peso de Qwen. Las cuantizaciones INT8 e INT4 de los SDK almacenan con menor precisión pero expanden las matrices principales a FP16 en tiempo de carga, por lo que el ahorro principal es de almacenamiento.

## Capacidades
- Síntesis de voz en mandarín para frases cortas, con salida WAV mono a 24 kHz (PCM 16 bits en los SDK).
- Ocho estilos de locución: plain, chat, gentle, query, bright, clear, care y alert.
- Cambio de estilo dentro de una misma frase mediante etiquetas en línea en la ruta Python; en la web se elige un único estilo por síntesis.
- Funcionamiento completamente offline en móvil (HarmonyOS, Android, iOS), escritorio y navegador (WebAssembly/HTML local).
- Ejecución local sin envío del texto a la red: el HTML descargable sintetiza en el dispositivo.
- No incluye generación de texto, tool calling, razonamiento, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso
- Lectores de pantalla y accesibilidad en móvil: el SDK nativo integra el diccionario de pronunciación y funciona sin red, por lo que leer texto en pantalla o notificaciones no depende de conectividad ni de servicios en la nube. El tamaño de 18 MB (FP16) facilita incluirlo dentro de la aplicación.
- Asistentes de voz embebidos en dispositivos: con 45 ms de mediana por frase en un Huawei nova 15 (55,9× tiempo real) y 25 ms en Mac M5 (93,9×), la latencia es suficientemente baja para respuestas conversacionales en interfaces de voz o domótica.
- Anuncios de navegación y avisos en vehículo o robot sin conexión: la síntesis local evita depender de cobertura en trayectos, y los estilos alert y clear son adecuados para avisos con distintos niveles de prioridad.
- Prototipos de atención al público y guías turísticas: se pueden generar avisos o guiones breves con el estilo care o gentle (por ejemplo, mensajes de bienvenida o de cortesía) sin infraestructura de servidor.
- Pruebas y desarrollo de aplicaciones de voz: la ruta Python (`render.py`) permite sintetizar muestras de referencia con estilos controlados por etiquetas, útil para crear datasets de prueba o validar pipelines de audio en local.
- Generación de anuncios públicos en navegador: la versión HTML descargable permite sintetizar avisos o textos breves en el propio equipo del usuario sin enviar el contenido fuera, lo que encaja en entornos con requisitos de privacidad.
- Automatización de pruebas en CI: dado el tamaño de los pesos (17 MB en FP16) y que la inferencia es local, se puede integrar en pipelines para verificar que los textos de la aplicación se pronuncian y se codifican correctamente.

## Benchmarks y rendimiento
La model card publica mediciones de velocidad (no de calidad subjetiva ni métricas como MOS) sobre un conjunto fijo de cinco frases cortas en mandarín:

| Entorno | Mediana por frase | Velocidad en tiempo real |
|---|---|---|
| Huawei nova 15, nativo 4 hilos | 45,0 ms | 55,9× |
| Mac M5, nativo 4 hilos | 25,1 ms | 93,9× |
| Mac M5, Chrome 1 hilo | 149,7 ms | 16,6× |

Los tiempos no incluyen la carga del modelo ni la reproducción; los datos nativos corresponden a la implementación FP16 previa. No se han publicado resultados de MMLU, HumanEval, GSM8K ni métricas de calidad de audio (MOS, WER) en la información disponible.

## Requisitos de hardware
- VRAM/RAM: los pesos ocupan entre 5,06 MB (INT4) y 34,81 MB (FP32) en PyTorch; al cargar se restauran a FP32 en Python y a FP16 las matrices principales en los SDK. El consumo real de memoria no está publicado, pero el tamaño del repositorio completo es de 0,2 GB.
- GPU de escritorio: no se especifican requisitos; los tiempos publicados son de CPU (Mac M5 y móvil ARM), por lo que no es imprescindible una GPU dedicada.
- GPU de consumo: no aplica en el sentido habitual; cabe en CPU y en dispositivos móviles ARM64, que es el objetivo declarado (HarmonyOS, Android e iOS).
- Opciones de despliegue: Python con `torch` y `render.py` (requiere `huggingface_hub` para la descarga), SDK AAR para Android, `.zip` para HarmonyOS, `xcframework` para iOS y una página HTML con WebAssembly para navegador.
- Latencia y throughput: 45,0 ms por frase en Huawei nova 15 (4 hilos), 25,1 ms en Mac M5 (4 hilos) y 149,7 ms en Chrome a un hilo, según la tabla de rendimiento.
- Nota: los SDK publicados son de compilación cruzada y, según el autor, no se han probado en ejecución en esta versión.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Estilos/voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| long-tts 1.0 | No disponible (pesos de 5-35 MB) | Mandarín | 1 voz, 8 estilos | No disponible | Hugging Face, SDK móvil, web offline |
| Qwen3-TTS 1.7B CustomVoice | 1,7B | No disponible | Voz Serena (usada como generador del corpus) | No disponible en la información dada | Hugging Face |
| Chibi-TTS | No disponible | No disponible | No disponible | No disponible | Repositorio GitHub (citado como origen de parte del código) |

No se dispone de datos comparativos de calidad o velocidad frente a alternativas fuera de los modelos citados en la model card.

## Limitaciones y advertencias
- Solo admite mandarín (zh) y una única voz femenina; no cubre otros idiomas ni cambio de hablante.
- Recomendación del autor de usar frases cortas en mandarín; los números y símbolos especiales conviene reescribirlos como lectura en chino antes de la síntesis.
- En la versión web solo se selecciona un estilo por síntesis; el cambio de estilo intra-frase está limitado a la ruta Python.
- La licencia no aparece declarada en la información disponible, lo que impide confirmar condiciones de uso comercial; hay un archivo de avisos de terceros en el repositorio.
- El modelo se entrenó con audio sintético (Qwen3-TTS) y no con grabaciones humanas, lo que puede limitar la naturalidad y la expresividad; no hay MOS ni evaluaciones de calidad publicadas.
- Los SDK nativos son productos de compilación cruzada no probados en ejecución según el autor; conviene validar antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que refleja una validación comunitaria mínima.
- La búsqueda web realizada no devolvió resultados relacionados con el modelo; toda la información procede de la model card y del repositorio asociado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Alone88/long-tts
- Repositorio GitHub: https://github.com/anhao/long-tts
- Página de escucha de muestras: https://anhao.github.io/long-tts/
- Versión web offline (HTML): https://huggingface.co/Alone88/long-tts/resolve/main/web/long-tts.html?download=true
- Pesos PyTorch: https://huggingface.co/Alone88/long-tts/resolve/main/models/pytorch/FP32.pt?download=true (FP16: `FP16.pt`, INT8: `INT8.pt`, INT4: `INT4.pt` en la misma ruta)
- Pesos nativos: https://huggingface.co/Alone88/long-tts/resolve/main/models/native/FP16.bin?download=true (también FP32, INT8 e INT4)
- SDK Android: https://huggingface.co/Alone88/long-tts/resolve/main/sdk/android/long-tts.aar?download=true
- SDK HarmonyOS: https://huggingface.co/Alone88/long-tts/resolve/main/sdk/harmonyos/long-tts.zip?download=true
- SDK iOS: https://huggingface.co/Alone88/long-tts/resolve/main/sdk/ios/LongTTS.xcframework.zip?download=true
- Registro de mediciones de rendimiento: https://github.com/anhao/long-tts/blob/main/bench/platforms.csv
- Detalles de entrenamiento y evaluación: https://huggingface.co/Alone88/long-tts/blob/main/MODEL_CARD.md
- Licencias de terceros: https://huggingface.co/Alone88/long-tts/blob/main/THIRD_PARTY_NOTICES.md
- Checksums: https://huggingface.co/Alone88/long-tts/blob/main/SHA256SUMS
- Qwen3-TTS 1.7B CustomVoice (modelo usado para sintetizar el corpus): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Chibi-TTS (código adaptado): https://github.com/simulacra-inc/chibi-tts
