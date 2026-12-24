# mateza/nova-voice

## Resumen

Nova Voice es un adaptador LoRA de síntesis de voz en kinyarwanda desarrollado por Mateza sobre el modelo base VoxCPM2 de OpenBMB (licencia Apache 2.0). El modelo convierte texto escrito en kinyarwanda en audio mono a 48 kHz, pensado para uso sin conexión y en dispositivos dentro de las herramientas de aula y traducción de Mateza.

Su relevancia radica en que el kinyarwanda no es uno de los idiomas oficialmente soportados por VoxCPM2: el adaptador añade esa capacidad mediante ajuste fino supervisado con LoRA de rango 128 sobre un corpus mixto de terceros compuesto por datasets públicos de Hugging Face. El repositorio publica únicamente el adaptador y la configuración (0,3 GB en total), sin redistribuir los pesos base; el límite de entrada es de 300 caracteres por pasada.

El modelo se distribuye con licencia Apache 2.0 para el adaptador y el código de ejemplo, mientras que el editor y la aplicación de escritorio que lo rodean siguen siendo propietarios y quedan fuera de esta publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128, alpha 128) sobre VoxCPM2 (LM + DiT, con VAE de audio); q/k/v/o en LM y DiT, 384 tensores F32 |
| Parametros totales | No disponible (adaptador de 289.453.400 bytes; pesos base ~4,58 GB + VAE de audio ~377 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (límite de entrada: 300 caracteres por pasada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kinyarwanda (rw), inglés (en) |
| Licencia | Apache 2.0 (adaptador y código de ejemplo) |
| Formato de pesos | Safetensors (`lora_weights.safetensors` + `lora_config.json`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 128 con alpha 128 sobre las proyecciones q/k/v/o tanto del LM como del bloque DiT de VoxCPM2. El conjunto de adaptadores pesa 289.453.400 bytes en 384 tensores F32, con digest de artefacto `1e7f92e5c5a2e8727e29863526601c7d55e3c386fc86bdca3d63d57546ace527`. El ajuste se ejecutó hasta el paso final `step_0005080` (5080/5080) según la receta `configs/mahoro-voice-v0.1.json`.

El corpus de entrenamiento es una mezcla de voz en kinyarwanda de terceros procedente de datasets públicos de Hugging Face: `fsicoli/common_voice_22_0` (config `rw`, hasta 200.000 clips, CC0-1.0), `badrex/kinyarwanda-speech-500h` (hasta 50.000 clips, licencia "CC" sin versión especificada), `mbazaNLP/kinyarwanda-tts-dataset` (~3.592 clips / ~6 h, CC-BY-4.0) y los datasets `DigitalUmuganda/afrispeak_kinyarwanda_female_tts_dataset` (~1.892 clips / ~2 h) y `male` (~9.699 clips / ~9 h), ambos sin licencia declarada aguas arriba. También se referencia `openslr/librispeech_asr` (`clean`) en la información disponible. El autor no reclama originalidad sobre este corpus ni detalla el número total de tokens de audio ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en kinyarwanda con salida WAV PCM16 mono a 48 kHz.
- Entrada de texto limitada a 300 caracteres por pasada.
- Timbre por defecto del modelo base cuando no se proporciona clip de referencia.
- Uso sin conexión: la inferencia no descarga nada con `--adapter` y `--base` locales.
- Ejecución en CPU verificada (carga del adaptador sin claves omitidas), además de GPU si se dispone de ella.
- Capacidad de inglés declarada en los metadatos del modelo, aunque la contribución principal del adaptador es el kinyarwanda.
- No dispone de capacidades de visión, audio de entrada ni tool calling.

## Casos de uso

- Herramientas de aula en kinyarwanda: el modelo convierte texto de materiales didácticos en audio para uso offline en equipos sin conexión, gracias a que las pesas base más el adaptador caben en un entorno local sin descargas.
- Aplicaciones de traducción con lectura en voz alta: integrado como paso final de un pipeline texto→voz sobre las frases traducidas al kinyarwanda, con el límite de 300 caracteres por pasada segmentando párrafos.
- Accesibilidad para lectores con baja visión o dislexia en entornos educativos de Ruanda, generando locuciones de documentos escritos con el timbre por defecto del modelo base.
- Producción de audiolibros o avisos institucionales de longitud moderada: la salida a 48 kHz mono PCM16 es apta para publicación y archivo sin remuestreo.
- Prototipado de investigación en TTS de bajos recursos: sirve como caso de referencia de cómo adaptar un modelo multilingüe no nativo de un idioma mediante LoRA, con receta y digest publicados para reproducibilidad.
- Evaluación de calidad de síntesis con conjuntos controlados: los siete ejemplos de `examples.json` están diseñados para exponer negaciones, horas, cantidades y cadenas nominales largas, útiles como batería mínima de regresión.
- Generación de clips de escucha y demostración: la página estática de Hugging Face Spaces permite revisar muestras pregeneradas con su duración, pico y SHA-256 para verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la ejecución registrada del 20 de diciembre de 2026 demuestra la corrección de la ruta de carga (adaptador cargado sin claves omitidas, salida 48 kHz mono PCM16) y no constituye una puntuación de calidad.

## Requisitos de hardware

- Pesos base: ~4,58 GB de modelo + ~377 MB de VAE de audio para `openbmb/VoxCPM2`; el adaptador añade ~289 MB.
- Inferencia en GPU: no se han publicado estimaciones de VRAM concretas; por tamaño de pesos, el modelo base cabe en GPUs de 8-16 GB en precisión FP16, aunque no está confirmado en la información disponible.
- Inferencia en CPU: verificada en la ejecución del 20 de diciembre de 2026; el coste es de aproximadamente 33 segundos de cómputo por cada segundo de habla.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible de forma explícita.
- Opciones de despliegue: ejecución directa con `voxcpm==2.0.3`, `torch==2.6.0`, `torchaudio==2.6.0`, `transformers==4.51.3` y `soundfile` con Python 3.12 mediante `inference.py`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~33 s de CPU por segundo de audio sintetizado; no hay cifras de GPU disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova Voice (mateza/nova-voice) | LoRA sobre VoxCPM2 (~4,58 GB base + 289 MB adaptador) | 300 caracteres por pasada | rw, en | Apache 2.0 | Hugging Face (adaptador; base aparte) |
| VoxCPM2 (openbmb/VoxCPM2) | ~4,58 GB modelo + ~377 MB VAE | No disponible | Idiomas oficiales sin kinyarwanda | Apache 2.0 | Hugging Face (ungated) |
| Otros modelos TTS en kinyarwanda | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El kinyarwanda no es un idioma oficial de VoxCPM2: el comportamiento en ese idioma depende del adaptador y no del modelo base.
- El corpus de entrenamiento es de terceros y el autor no reclama originalidad; dos datasets de Digital Umuganda no declaran licencia aguas arriba, lo que introduce incertidumbre legal para usos derivados.
- Algunos datos de entrenamiento proceden de ASR (Common Voice, Zindi/RCA) con posible ruido de transcripción, y las glosas de `examples.json` están escritas a mano por un operador no nativo y no son referencias validadas.
- Límite estricto de 300 caracteres por pasada; las cadenas largas o las cláusulas finales pueden no conservarse correctamente (los propios ejemplos buscan exponer este fallo).
- Riesgo de alucinación y de pronunciación incorrecta en cifras, horas y negaciones, señalado por el diseño de las pruebas del autor.
- No se recomienda usar clips de audio arbitrarios como referencia: un clip de referencia controla el timbre y convertiría el modelo en una herramienta de clonación de voz; el autor excluye deliberadamente esa función.
- No hay demo interactiva; la página de Spaces es estática con clips pregenerados, y el coste de CPU (~33 s por segundo de audio) impide respuestas en tiempo real en ese entorno.
- Dependencias muy fijadas: versiones posteriores de `torch` rompen el import de `voxcpm 2.0.3` por `torch.jit.script`.
- El editor y la aplicación de escritorio asociados son propietarios y no forman parte de esta publicación.
- Restricciones de licencia para uso comercial: el adaptador es Apache 2.0, pero las cláusulas de los datasets subyacentes y la falta de licencia declarada en dos de ellos deben revisarse antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mateza/nova-voice
- Página de escucha (Space estático): https://huggingface.co/spaces/mateza/nova-voice
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Dataset `fsicoli/common_voice_22_0`: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset `badrex/kinyarwanda-speech-500h`: https://huggingface.co/datasets/badrex/kinyarwanda-speech-500h
- Dataset `mbazaNLP/kinyarwanda-tts-dataset`: https://huggingface.co/datasets/mbazaNLP/kinyarwanda-tts-dataset
- Dataset `DigitalUmuganda/afrispeak_kinyarwanda_female_tts_dataset`: https://huggingface.co/datasets/DigitalUmuganda/afrispeak_kinyarwanda_female_tts_dataset
- Dataset `DigitalUmuganda/afrispeak_kinyarwanda_male_tts_dataset`: https://huggingface.co/datasets/DigitalUmuganda/afrispeak_kinyarwanda_male_tts_dataset
- Dataset `openslr/librispeech_asr`: https://huggingface.co/datasets/openslr/librispeech_asr
