# Calonca/cohere-transcribe-2.0-nano-gguf

## Resumen

Cohere Transcribe 2.0 Nano en formato GGUF es una cuantizacion no oficial de `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs. La version publicada por Calonca empaqueta el modelo en un unico archivo de 347 MB con pesos en 4 bits, pensado para ejecutarse en el navegador mediante WebGPU a traves de transcribe.cpp.

El modelo resuelve transcripcion de voz multilingue (14 idiomas, incluido espanol) en entornos con recursos limitados: el archivo completo cabe en 347 MB y sus primeros 293 MB (sin los pesos de temporizacion de palabras) son suficientes para arrancar. Con 456.018.823 parametros en su version original, esta pensado para usarse en una extension de Chrome de subtitulos en directo ("Rubiyomi Live Subs"), que lo carga directamente sin volver a redondear los pesos.

Es relevante porque demuestra un flujo de despliegue de ASR 100% en cliente, sin servidor, con una perdida de precision medida y acotada frente al modelo base de 32 bits (9,9% frente a 8,9% de tasa de error de caracteres en japones sobre FLEURS). No obstante, el archivo solo es compatible con transcribe.cpp y no con llama.cpp ni CrispASR, segun el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (modelo de reconocimiento automatico del habla) |
| Parametros totales | 456.018.823 (modelo base); archivo GGUF de 347 MB |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; procesa audio en fragmentos de hasta 35 segundos |
| Tipos de cuantizacion | Q4_1 (capas de encoder y decoder), Q8_0 (embeddings y puente encoder-decoder), BF16 (primera capa lineal del encoder), 32 bits (temporizacion de palabras) |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `cohere-transcribe-2.0-nano-Q4_1.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder propia de sistemas ASR. En la version GGUF, las capas del encoder y del decoder se cuantizan a 4 bits (Q4_1, 263 MB), mientras que los embeddings y el puente entre encoder y decoder se mantienen a 8 bits (Q8_0, 19 MB), la primera capa lineal del encoder en BF16 (6 MB) y los pesos de temporizacion de palabras en 32 bits (54 MB). El resto (configuracion, tokenizador, filtros mel y pesos pequenos) ocupa 5 MB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El proceso de empaquetado y cuantizacion de esta version esta documentado por el autor en el repositorio `rubiyomi-live-subs` (ruta `engine/pack/GGUF.md`). El archivo conserva los nombres y ajustes esperados por transcribe.cpp y ha sido probado con el commit `fcdf11c` de ese motor.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas, entre ellos espanol.
- Reconocimiento de voz sobre audio a 16 kHz mono, procesado en fragmentos de hasta 35 segundos.
- Temporizacion de palabras (word timing) incluida en el archivo GGUF, con pesos de 32 bits.
- Ejecucion en navegador mediante WebGPU a traves de transcribe.cpp, sin backend servidor.
- Uso en extension de Chrome para subtitulos en directo (Rubiyomi Live Subs).
- No dispone de tool calling, capacidades de agente, vision, audio de salida ni generacion de texto general: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulos en directo en el navegador: la extension Rubiyomi Live Subs carga el GGUF directamente y transcribe audio en tiempo real con WebGPU, sin enviar datos a un servidor, lo que reduce la latencia y evita problemas de privacidad.
- Transcripcion local de reuniones o clases: se ejecuta en el portatil del usuario con transcribe-cli (16 kHz mono) y el archivo de 347 MB, sin GPU dedicada obligatoria ni conexion.
- Generacion de subtitulos offline para video: la temporizacion de palabras incluida permite alinear los subtitulos con el audio sin herramienta externa adicional.
- Transcripcion multilingue de material audiovisual: cubre 14 idiomas, lo que permite procesar entrevistas o documentales en distintos idiomas con un unico modelo.
- Procesado en entornos con memoria muy limitada: al caber en 347 MB en disco y usar Q4_1, es viable en dispositivos con poca RAM o en contenedores pequenos.
- Integracion en pipelines de transcripcion en lote con transcribe-cli: la interfaz de linea de comandos (`transcribe-cli -m ... -l ja archivo.wav`) permite automatizar la transcripcion de grabaciones.

## Benchmarks y rendimiento

Datos proporcionados por el autor en la model card. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

Comparativa con el modelo original (japones, 34 minutos de FLEURS, 7.179 caracteres, tasa de error de caracteres sin espacios, puntuacion ni mayusculas):

| Modelo | Caracteres erroneos |
|---|---|
| Original, 32 bits | 8,9% (639) |
| Esta version GGUF, motor de la extension | 9,9% (708) |

Comparativa en transcribe.cpp sobre 222 frases de FLEURS (japones en caracteres, resto en palabras):

| Modelo | Japones (142) | Ingles (40) | Italiano (40) |
|---|---|---|---|
| Este archivo | 4,14% | 4,02% | 1,68% |
| Q4_K_M de transcribe.cpp (335 MB) | 3,97% | 4,02% | 1,57% |

El autor indica que estas diferencias estan dentro del margen del azar y que este archivo no es mas preciso ni claramente peor que la version Q4_K_M de transcribe.cpp. Los demas idiomas no se probaron.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo ocupa 347 MB en disco; puede ejecutarse en CPU o GPU. No se han publicado cifras de VRAM concretas.
- GPU recomendadas: no disponible. El despliegue principal es via WebGPU en el navegador, que usa la GPU del dispositivo.
- ¿Cabe en GPU consumer? Si; con 347 MB deberia caber en cualquier GPU actual, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: transcribe.cpp (CLI y motor en navegador con WebGPU). llama.cpp y CrispASR no abren el archivo segun sus fuentes de diciembre de 2026, porque esperan otros nombres.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano GGUF (esta version) | 456M (base) | Fragmentos hasta 35 s | Apache 2.0 | Hugging Face, un archivo de 347 MB |
| Q4_K_M de transcribe.cpp (handy-computer) | 456M (base) | Fragmentos hasta 35 s | Apache 2.0 | Hugging Face, 335 MB, varias tallas |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 456M | Fragmentos hasta 35 s | Apache 2.0 | Hugging Face, pesos en 32 bits |

La diferencia practica entre esta version y la Q4_K_M de transcribe.cpp es minima en precision y tamano (347 MB frente a 335 MB); la version de Calonca existe porque la extension lee exactamente sus propios numeros sin volver a redondearlos.

## Limitaciones y advertencias

- Cuantizacion no oficial: Cohere no avala esta publicacion; la licencia es Apache 2.0 y el archivo `NOTICE` lista los cambios realizados.
- Precision reducida frente al original: 9,9% frente a 8,9% de error de caracteres en japones sobre FLEURS.
- Saltos de frases: segun el autor, el modelo omite algunas frases completas en grabaciones largas, lo que explica aproximadamente la mitad de esos errores.
- Voces silenciosas: en grabaciones FLEURS de mujeres con unos 40 dB menos que los hombres, el modelo omite voces tenues tras voces fuertes.
- Entorno ruidoso: FLEURS es voz leida y clara; con musica, ruido o varias personas hablando se esperan mas errores.
- Compatibilidad de motor: solo probado con transcribe.cpp (commit `fcdf11c`); no se abre en llama.cpp ni en CrispASR segun sus fuentes de diciembre de 2026.
- Entrada fija: audio a 16 kHz y un canal; no se conoce soporte de otros formatos o canales.
- Poca validacion: solo japonés, ingles e italiano tienen cifras publicadas; los demas idiomas no se probaron.
- Modelo recien publicado (26 de diciembre de 2026): 0 descargas y 0 likes en el Hub en el momento de la ficha, sin validacion comunitaria.
- Riesgo de alucinacion: como todo ASR, puede omitir o malinterpretar fragmentos de audio; la temporizacion de palabras tiene 32 bits y no se ha medido su error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Calonca/cohere-transcribe-2.0-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de la extension: https://github.com/Calonca/rubiyomi-live-subs
- Documentacion del empaquetado GGUF: https://github.com/Calonca/rubiyomi-live-subs/blob/main/engine/pack/GGUF.md
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- GGUF alternativo de transcribe.cpp: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
