# AtomGradient/Qwen3-Chronos-TTS-0.6B

## Resumen

Qwen3-Chronos-TTS-0.6B es un paquete de pesos para síntesis de voz (text-to-speech) publicado por el usuario AtomGradient en Hugging Face, adaptado específicamente para el SDK Chronos 0.6.16 sobre el backend Apple Metal / Accelerate. Se trata de una conversión de los pesos de Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice a formato safetensors de 6 bits, pensada para ejecución on-device en hardware Apple.

El modelo resuelve la necesidad de disponer de un TTS de 0,6B de parámetros ejecutable localmente en dispositivos Apple sin depender de servicios en la nube, manteniendo el formato de pesos y la estructura de ficheros que espera el SDK Chronos. Es relevante ahora como ejemplo de empaquetado orientado a inferencia local con cuantización agresiva (6 bits) y un manifiesto con checksums SHA-256 para verificación de integridad.

El repositorio ocupa 1,8 GB y no incluye información sobre licencia, idiomas soportados ni benchmarks en la información disponible. La model card es mínima y se centra en instrucciones de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica Qwen3-TTS, sin detalles en la model card) |
| Parámetros totales | 0,6B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits (safetensors 6-bit) |
| Idiomas soportados | no disponible (el ejemplo de la model card usa `language="english"`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (6-bit), con manifiesto de ficheros y checksums SHA-256 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO. La model card únicamente indica que el paquete adapta los pesos de Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice para el backend Apple Metal / Accelerate mediante safetensors de 6 bits.

La innovación técnica destacable es el propio empaquetado: conversión a 6 bits compatible con Metal/Accelerate, un manifiesto que lista los ficheros requeridos por el SDK con tamaños y checksums SHA-256, y una interfaz de sesión (`TTSSession.open_apple`) que expone síntesis con selección de voz (`voice_id`) e idioma (`language`). El sufijo "12Hz" del modelo original sugiere una tasa de frameo de 12 Hz, aunque no se detalla en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés, según el ejemplo de la model card.
- Selección de voz mediante el parámetro `voice_id` (el ejemplo usa `"serena"`).
- Selección de idioma mediante el parámetro `language` (el ejemplo usa `"english"`).
- Ejecución on-device en Apple Metal / Accelerate.
- Salida de audio con PCM y tasa de muestreo accesibles desde el objeto de audio devuelto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (solo se documenta inglés en el ejemplo).
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- **Síntesis de voz local en macOS/iOS**: integrar el modelo en una aplicación de escritorio o móvil Apple para leer notificaciones o mensajes en voz alta sin enviar texto a servidores externos, aprovechando el backend Metal/Accelerate y el formato de 6 bits para reducir huella de memoria.
- **Asistentes de accesibilidad**: convertir texto de pantalla en audio para usuarios con discapacidad visual en dispositivos Apple, con latencia baja al ejecutarse on-device y sin dependencia de red.
- **Lectura de contenidos en aplicaciones**: narrar artículos, correos o resúmenes dentro de una app nativa usando `TTSSession.open_apple` y eligiendo la voz con `voice_id`.
- **Prototipado de interfaces conversacionales**: generar respuestas habladas en demos de asistentes o chatbots ejecutadas íntegramente en un Mac, evitando costes de API de TTS en la nube.
- **Sistemas de aviso en entornos industriales o de laboratorio**: emitir avisos verbales locales en equipos Apple conectados a sensores, donde no se permite salida a Internet.
- **Generación de audio para pruebas automatizadas**: producir clips de voz sintética en pipelines de test de aplicaciones de audio, verificando integridad de ficheros mediante los checksums SHA-256 del manifiesto.
- **Integración en herramientas de línea de comandos**: usar el SDK Chronos desde scripts para convertir lotes de frases a audio con una voz fija, útil para generar prompts de audio o material de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial. El repositorio ocupa 1,8 GB en disco con pesos safetensors de 6 bits; el consumo en memoria durante la inferencia no se detalla.
- **GPU recomendadas**: hardware Apple con soporte Metal / Accelerate (Apple Silicon). No se documentan GPU NVIDIA ni AMD.
- **Compatibilidad con GPU de consumo**: el backend objetivo es Apple Metal, por lo que se orienta a Mac con chip Apple Silicon; no hay datos sobre RTX 4090 u otras GPU de consumo.
- **Opciones de despliegue**: SDK `chronos-infer==0.6.16` con `TTSSession.open_apple`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Chronos-TTS-0.6B | 0,6B (sin verificar) | no disponible | no disponible | no disponible | Hugging Face, safetensors 6-bit para Apple Metal |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo original del que deriva) |
| Alternativas TTS on-device de 0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable identificable en la información proporcionada es el modelo original Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, del que este paquete adapta los pesos. No se dispone de datos de rendimiento ni de licencia de ninguno de los dos.

## Limitaciones y advertencias

- La model card no especifica licencia; antes de uso comercial es necesario consultar el fichero NOTICE.md y la licencia del modelo original Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice.
- El recuento de parámetros (0,6B) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- Solo se documenta inglés en el ejemplo; el soporte multilingüe real es desconocido.
- El backend está limitado a Apple Metal / Accelerate; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- El paquete depende de una versión concreta del SDK (`chronos-infer==0.6.16`); cambios de versión pueden romper la compatibilidad.
- Es necesario descargar la carpeta completa y preservar su estructura, ya que el manifiesto referencia ficheros con tamaños y checksums SHA-256.
- No hay datos sobre sesgos, riesgo de alucinación (en TTS, artefactos o pronunciación incorrecta) ni latencia en producción.
- El repositorio tiene muy poca tracción (40 descargas, 0 likes) y fue creado en diciembre de 2026; conviene tratarlo como un artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3-Chronos-TTS-0.6B
- Modelo original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Aviso de atribución de pesos: NOTICE.md (referenciado en la model card, sin URL directa en la información disponible)
