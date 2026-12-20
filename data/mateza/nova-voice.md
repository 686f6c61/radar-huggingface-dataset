# mateza/nova-voice

## Resumen

Nova Voice es un adaptador LoRA de síntesis de voz (text-to-speech) para kinyarwanda desarrollado por Mateza sobre el modelo base VoxCPM2 de OpenBMB. Su propósito es añadir soporte de kinyarwanda, un idioma que no está entre los oficialmente soportados por VoxCPM2, mediante ajuste supervisado, y se distribuye bajo licencia Apache 2.0 únicamente como adaptador y código de ejemplo; los pesos base deben descargarse por separado desde el repositorio de OpenBMB.

El adaptador emplea LoRA de rango 128 y alpha 128 aplicado a las proyecciones q/k/v/o tanto del módulo LM como del módulo DiT, con 384 tensores en F32 que suman 289.453.400 bytes. Genera audio WAV PCM16 mono a 48 kHz con un límite de entrada de 300 caracteres por pasada. Fue entrenado sobre una mezcla de corpus públicos de kinyarwanda (Common Voice, Badrex, MbazaNLP, AfriSpeak y una porción de LibriSpeech para retención de inglés) que totaliza aproximadamente 335.000 clips y entre 495 y 577 horas.

Su relevancia radica en que es un ejemplo documentado de adaptación de un TTS multimodal de código abierto a un idioma de bajos recursos, con trazabilidad de hashes, receta de entrenamiento archivada y advertencias explícitas sobre derechos del corpus. No obstante, el proyecto tiene 0 descargas y 0 likes en el momento de la ficha, no dispone de demo alojada y presenta dos cuestiones de licencia sin resolver en sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 128, alpha 128) sobre VoxCPM2 (módulos LM y DiT) |
| Parametros totales | No disponible para el adaptador; los pesos base de VoxCPM2 ocupan ~4,58 GB más ~377 MB de VAE de audio |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; límite de entrada de 300 caracteres por pasada |
| Tipos de cuantizacion | No disponible (adaptador en F32, 384 tensores) |
| Idiomas soportados | Kinyarwanda (rw) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter/lora_weights.safetensors`, 289.453.400 bytes) |
| Salida de audio | 48 kHz, mono, PCM16 WAV |
| Modelo base | openbmb/VoxCPM2 @ 7936080b41163874f38610f46f438e2c0757f9fd |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Nova Voice no es un modelo completo, sino un adaptador LoRA de rango 128 y alpha 128 aplicado sobre las proyecciones de atención q/k/v/o tanto del módulo LM como del módulo DiT de VoxCPM2. El adaptador consta de 384 tensores en precisión F32 con un total de 289.453.400 bytes y un digest SHA-256 documentado (`1e7f92e5c5a2e8727e29863526601c7d55e3c386fc86bdca3d63d57546ace527`). El modelo base VoxCPM2, publicado por OpenBMB bajo Apache 2.0, no se redistribuye en este repositorio y debe descargarse aparte.

El entrenamiento se realizó sobre una mezcla de corpus públicos de kinyarwanda de terceros: Common Voice 22.0 (configuración rw, hasta 200.000 clips, CC0-1.0), Badrex kinyarwanda-speech-500h (hasta 50.000 clips, licencia "CC" sin versión), MbazaNLP kinyarwanda-tts-dataset (~3.592 clips, ~6 h, CC-BY-4.0), AfriSpeak female y male (~1.892 y ~9.699 clips, licencia no declarada), y una porción de retención del 15% de LibriSpeech ASR (hasta 3.000 clips, CC-BY-4.0) para limitar el olvido de capacidades del modelo base. El total documentado es de aproximadamente 335.000 clips, entre 495 y 577 horas, con varios cientos de hablantes. La receta de entrenamiento (`voxcpm-lora.yaml`) especifica rango 128, alpha 128, dropout 0, `enable_lm` y `enable_dit` activos, learning rate 1e-4, weight decay 0,01, batch 1 con acumulación de gradiente de 16 vías, 304 pasos de warmup, entrada a 16 kHz y salida a 48 kHz. El checkpoint publicado corresponde al paso final `step_0005080` de la ejecución `mahoro-nova-rw-fulldata-20260718-001`.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto escrito en kinyarwanda, con salida en WAV PCM16 mono a 48 kHz.
- Capacidad de retención parcial de inglés gracias a la porción de LibriSpeech incluida en el entrenamiento.
- Límite de 300 caracteres por pasada de generación.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documenta modo de pensamiento ni capacidades de visión o audio de entrada.
- El adaptador se carga sobre el modelo base VoxCPM2 mediante `inference.py`, que recibe la ruta del modelo base y la del adaptador como argumentos separados.
- No hay demo alojada; la organización indica que su plan de Hugging Face no permite un Space gratuito.

## Casos de uso

- Síntesis de voz para herramientas educativas en kinyarwanda: el adaptador se integra en la aplicación de aula de Mateza para leer en voz alta contenido escrito en kinyarwanda, aprovechando la salida a 48 kHz y el límite de 300 caracteres por pasada, adecuado para frases y párrafos cortos.
- Traducción con salida de voz: combinado con un traductor, el modelo permite convertir texto traducido al kinyarwanda en audio para herramientas de traducción en dispositivos con recursos limitados.
- Evaluación de calidad TTS en idiomas de bajos recursos: el repositorio incluye `examples.json` con siete frases diseñadas para exponer marcadores de negación, horas y cantidades, cadenas nominales largas y la supervivencia de cláusulas finales, lo que lo hace útil como banco de pruebas para investigadores.
- Generación de audio offline en dispositivos: al ser un adaptador LoRA de 289 MB sobre un base de ~4,58 GB, puede desplegarse en entornos sin conexión una vez descargado el modelo base.
- Investigación sobre adaptación LoRA de TTS multimodal: la receta completa, los hashes y el manifiesto de artefactos permiten reproducir o auditar el proceso de ajuste de VoxCPM2 a un nuevo idioma.
- Prototipado de asistentes de voz en kinyarwanda: el adaptador sirve para construir prototipos de lectura de notificaciones o menús de navegación en kinyarwanda, aunque sin garantías de calidad por la falta de validación por hablantes nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos base de VoxCPM2 ocupan ~4,58 GB más ~377 MB de VAE de audio, y el adaptador añade 289 MB, por lo que se requiere al menos el espacio de los pesos base más el adaptador y las activaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de los pesos base (~4,96 GB en total) sugiere que podría caber en GPU de consumo con 8 GB o más de VRAM, pero no hay confirmación en la documentación.
- Opciones de despliegue: carga mediante `inference.py` con las rutas del modelo base y del adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Nova Voice es un adaptador LoRA específico para kinyarwanda sobre VoxCPM2; no se han encontrado en la información disponible alternativas de TTS para kinyarwanda con las que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El kinyarwanda no es un idioma oficialmente soportado por VoxCPM2; su comportamiento en este idioma es responsabilidad del adaptador y no una propiedad del modelo base.
- Las glosas de las siete frases de ejemplo están escritas a mano por un operador no nativo y no constituyen referencias validadas.
- Riesgo de alucinación y errores de pronunciación no cuantificado: no hay evaluación con hablantes nativos publicada.
- Dos cuestiones de derechos del corpus de entrenamiento están sin resolver: los datasets AfriSpeak no declaran licencia (el acceso al repositorio no equivale a permiso de redistribución ni de obra derivada) y el corpus Badrex de 500 h declara "CC" sin versión.
- La licencia Apache 2.0 cubre el adaptador y el código de ejemplo, pero no resuelve los derechos del corpus de entrenamiento.
- El editor y la aplicación de escritorio alrededor del modelo son propietarios y quedan fuera de esta publicación.
- No hay demo alojada y el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- Límite de entrada de 300 caracteres por pasada, lo que restringe la síntesis de textos largos a múltiples llamadas.
- El modelo base debe descargarse por separado; el repositorio solo contiene el adaptador y la configuración.
- No se aceptan clips de audio de referencia en la futura demo para evitar convertirlo en una herramienta de clonación de voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mateza/nova-voice
- Modelo base VoxCPM2 (OpenBMB): https://huggingface.co/openbmb/VoxCPM2
- Dataset Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset Badrex kinyarwanda-speech-500h: https://huggingface.co/datasets/badrex/kinyarwanda-speech-500h
- Dataset MbazaNLP kinyarwanda-tts-dataset: https://huggingface.co/datasets/mbazaNLP/kinyarwanda-tts-dataset
- Dataset AfriSpeak kinyarwanda female TTS: https://huggingface.co/datasets/DigitalUmuganda/afrispeak_kinyarwanda_female_tts_dataset
- Dataset AfriSpeak kinyarwanda male TTS: https://huggingface.co/datasets/DigitalUmuganda/afrispeak_kinyarwanda_male_tts_dataset
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
