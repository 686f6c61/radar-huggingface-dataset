# EryriLabs/chatterbox-cymraeg

## Resumen

chatterbox-cymraeg es un modelo de síntesis de voz (text-to-speech) en galés desarrollado por EryriLabs mediante un ajuste fino completo del predictor de tokens T3 del modelo Chatterbox Multilingual de Resemble AI. El modelo resuelve la ausencia de soporte para galés en Chatterbox, que cubre 23 idiomas pero no incluye el galés ni dispone de un token `[cy]` en su vocabulario de 2.454 entradas. La solución adoptada reutiliza el token de finlandés (`language_id="fi"`) como etiqueta donante, reespecializada durante el entrenamiento.

El modelo mantiene la arquitectura original de Chatterbox: un predictor de tokens T3 de 0,5B parámetros basado en Llama, junto con el decodificador de flujo S3Gen y el codificador de voz, ambos congelados durante el ajuste. Se entrenó sobre 100,4 horas de Common Voice galés (74.505 clips, 1.475 hablantes) y el repositorio ocupa 3,2 GB. Es relevante porque habilita TTS en galés con clonación de voz sobre una arquitectura existente, reduciendo el WER medio entre un 47 % y un 60 % respecto al modelo base sin ajustar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Predictor de tokens T3 (Llama, 0,5B) + decodificador de flujo S3Gen + codificador de voz |
| Parámetros totales | Aproximadamente 0,5B (componente T3 entrenado); total del conjunto no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Galés (cy) |
| Licencia | MIT |
| Formato de pesos | safetensors (`t3_mtl23ls_v2.safetensors`), PyTorch (`s3gen.pt`, `ve.pt`) |

## Arquitectura y entrenamiento

El modelo parte de `ResembleAI/chatterbox` (`t3_mtl23ls_v2.safetensors`) y entrena únicamente el predictor de tokens T3 (0,5B parámetros, todos sus pesos). El decodificador de flujo S3Gen, el codificador de voz y el tokenizador permanecen congelados. La decisión de congelar S3Gen es deliberada: al ser el componente que transporta la sonorización (voicing), mantenerlo fuera del optimizador evita que el ajuste altere la ruta acústica, de modo que solo el predictor de tokens aprende galés.

El entrenamiento utilizó el corpus `techiaith/commonvoice_16_1_cy` (CC0-1.0): 74.505 clips, 100,4 horas, 1.475 hablantes, mono a 24 kHz, con particiones disjuntas por hablante y por frase (validación de 427 filas y 15 hablantes retenidos). Se aplicó AdamW con LR 2e-5 y decaimiento coseno, 200 pasos de warmup, bf16, 16 enunciados por paso, durante 3 épocas (13.971 pasos, pérdida final de entrenamiento 1.922). El entrenamiento se ejecutó en 2× RTX 3090 con DDP vía accelerate, aproximadamente 1,2 s/paso y 4,9 horas en total, usando el kit `99eren99/chatterbox-multilingual-finetuning`.

Como el tokenizador de Chatterbox no tiene token `[cy]`, se reutilizó el hueco del finlandés como etiqueta donante: el modelo solo vio `[fi]` durante el entrenamiento y ahora esa etiqueta significa galés. El tokenizador normaliza en NFKD, de modo que `ŵ` y `ŷ` se descomponen en letra base más circunflejo combinante y todos los grafemas galeses se codifican sin `[UNK]`.

## Capacidades

- Síntesis de voz en galés con clonación de voz (requiere `audio_prompt_path`).
- Generación de audio a 24 kHz mono.
- Decodificación controlable mediante `temperature`, `cfg_weight`, `exaggeration` y `repetition_penalty`.
- Uso de la etiqueta de idioma obligatoria `language_id="fi"` para indicar galés (pasar `"cy"` lanza `ValueError`).
- Cobertura completa de grafemas galeses, incluidos caracteres acentuados con circunflejo.
- No dispone de capacidades de visión, audio de entrada ni tool calling.

## Casos de uso

- **Locución de contenido en galés**: generar narración para artículos, podcasts o vídeos educativos en galés sin grabación humana, usando clonación de voz para mantener una voz consistente entre episodios.
- **Accesibilidad y lectores de pantalla**: integrar el modelo en aplicaciones que lean texto galés en voz alta, aprovechando la cobertura completa de grafemas y diacríticos galeses.
- **Aprendizaje de idiomas**: producir audio de práctica para estudiantes de galés con pronunciación controlada mediante los parámetros de decodificación y una voz de referencia.
- **Doblaje y localización**: generar pistas de voz en galés para materiales audiovisuales existentes, con voces clonadas por personaje.
- **Asistentes de voz localizados**: dotar de interfaz hablada en galés a servicios de atención al cliente o aplicaciones de accesibilidad.
- **Generación de audio de evaluación**: crear corpus sintéticos en galés para probar sistemas ASR, aprovechando la evaluación objetiva con WER ya realizada por el autor.

## Benchmarks y rendimiento

Evaluación sobre tres conjuntos congelados (97 prompts), con referencias de condicionamiento idénticas, semillas por prompt y ASR `techiaith/whisper-large-ft-cy-en` en modo greedy con `language=cy`. La sonorización (voicing) se reporta primero como puerta de validez; los tres conjuntos superan el umbral 0,50.

| Conjunto de evaluación | n | voicing | WER este modelo | WER Chatterbox base | CER medio |
|---|---:|---:|---:|---:|---:|
| `cv16_stage1_test` (hablantes y texto no vistos) | 40 | 0,534 | 0,263 | 0,663 | 0,088 |
| `bangor_code_switch` (galés/inglés) | 27 | 0,556 | 0,378 | 0,714 | 0,129 |
| `fleurs_cy_gb_test` (discurso leído externo) | 30 | 0,595 | 0,295 | 0,703 | 0,122 |

Reducción relativa del WER medio frente al base sin ajustar: 60 % / 47 % / 58 % respectivamente.

Duración y truncamiento:

| Conjunto | generado/humano (media) | clips > 30 s | sobre-duraciones | filas < 0,5× humano |
|---|---:|---:|---:|---:|
| `cv16_stage1_test` | 0,74 | 0 | 0 | 1 |
| `bangor_code_switch` | 1,16 | 0 | 0 | 0 |
| `fleurs_cy_gb_test` | 0,66 | 0 | 0 | 7 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el componente T3 tiene aproximadamente 0,5B parámetros y el repositorio pesa 3,2 GB, por lo que cabe en GPU consumer de 8-16 GB.
- GPU recomendadas: el autor entrenó en 2× RTX 3090; para inferencia basta una sola GPU consumer moderna (RTX 3090, RTX 4090) o incluso menos VRAM para cuantización BF16 o FP16.
- Compatibilidad consumer: sí, previsiblemente en RTX 30/40 y equivalentes; no se especifican requisitos exactos de VRAM en la información disponible.
- Opciones de despliegue: la librería `chatterbox` (`ChatterboxMultilingualTTS.from_local("step13971", device="cuda")`); soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto / voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chatterbox-cymraeg (este) | ~0,5B (T3) | Galés (cy) | Clonación de voz, 24 kHz | MIT | Hugging Face |
| ResembleAI/chatterbox (base) | ~0,5B (T3) | 23 idiomas (sin galés) | Clonación de voz | MIT | Hugging Face |
| Finnish-NLP/Chatterbox-Finnish | no disponible | Finés | Clonación de voz | no disponible | Hugging Face |

Alternativas de TTS en galés fuera de la familia Chatterbox: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- **Habla más rápido que las referencias humanas**: alrededor de un 13 % más corto en frases retenidas de Common Voice (0,74× frente a 0,845× del base sin entrenar).
- **Truncamiento en prompts largos y multi-frase**: 8 de 97 prompts salieron por debajo de la mitad de la duración humana; por WER, 4 están genuinamente cortados, todos ellos prompts largos de FLEURS. El modelo base sin entrenar también recorta 6 de los mismos 30 prompts FLEURS, por lo que es una propiedad de la familia y del ajuste de decodificación. Se recomienda partir el texto largo en frases.
- **Sonorización igual al base, no mejor**: 0,569 frente al base (dato parcial en la model card).
- **Etiqueta de idioma no obvia**: obligatorio usar `language_id="fi"` para galés; pasar `"cy"` lanza `ValueError`. Riesgo de error en integraciones si no se documenta.
- **Riesgo de alucinación del ASR de evaluación**: el autor advierte que un modelo ASR puede alucinar galés fluido sobre audio degenerado, por lo que los WER solo son válidos si el audio pasa la puerta de voicing.
- **Idioma único**: el modelo está especializado en galés; no hay evaluación demostrada en otros idiomas.
- **Licencia MIT**: permite uso comercial, pero se aplican las condiciones del modelo base ResembleAI/chatterbox y de su red neuronal; verificar términos de clonación de voz y consentimiento en usos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/chatterbox-cymraeg
- Web de EryriLabs (Welsh AI): https://asiant.ai
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Toolkit de fine-tuning: https://github.com/99eren99/chatterbox-multilingual-finetuning
- Corpus Common Voice galés: https://huggingface.co/datasets/techiaith/commonvoice_16_1_cy
- Modelo ASR de evaluación: https://huggingface.co/techiaith/whisper-large-ft-cy-en
- Referencia de fine-tune en finés: https://huggingface.co/Finnish-NLP/Chatterbox-Finnish
