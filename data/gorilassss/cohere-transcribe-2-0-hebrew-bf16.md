# gorilassss/cohere-transcribe-2.0-hebrew-bf16

## Resumen

Cohere Transcribe 2.0 — Hebrew BF16 es un ajuste fino (fine-tuning) del modelo ASR `CohereLabs/cohere-transcribe-2.0` publicado por el usuario `gorilassss`. Su objetivo es mejorar el reconocimiento automático del habla en hebreo ampliando el vocabulario BPE (de 16.384 a 18.432 tokens, +2.048 subpalabras hebreas) y entrenando con 367,5 horas de audio hebreo empaquetado de formato largo (16–28 s), junto con repeticiones de anclaje en inglés y acentos.

La arquitectura base es un transformer encoder-decoder formado por un encoder Conformer de 48 capas y un decoder Transformer de 8 capas, con 2.149.366.135 parámetros totales y pesos en `bfloat16` (safetensors, ~4,0 GiB). Emplea averaging de pesos `ExplicitSWA` sobre 3 snapshots, una innovación relevante para estabilizar el entrenamiento en paquetes de audio largo.

El modelo es relevante ahora porque demuestra mejoras sustanciales en benchmarks de hebreo real (por ejemplo, de 27,17% a 13,69% de WER en `ivrit-ai/eval-whatsapp`), con un coste de entrenamiento muy reducido (~2,2 horas H100) y licencia Apache 2.0, lo que lo hace apropiado para evaluar despliegues de ASR hebreo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Conformer de 48 capas + decoder Transformer de 8 capas (modelo base `cohere_asr_v2`) |
| Parámetros totales | 2.149.366.135 (~2,15 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de formato largo de 16–28 s en entrenamiento) |
| Tipos de cuantización | No disponible (pesos publicados en `bfloat16`; no se lista GGUF ni otros formatos) |
| Idiomas soportados | Hebreo (`he`), inglés (`en`), francés (`fr`), alemán (`de`), árabe (`ar`, incl. darija marroquí) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en `bfloat16` (~4,0 GiB; LoRA `r=64` fusionado en las 48 capas del Conformer) |
| Modelo base | `CohereLabs/cohere-transcribe-2.0` |
| Pipeline | `automatic-speech-recognition` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `cohere_asr_v2`: un encoder Conformer de 48 capas y un decoder Transformer de 8 capas. Sobre esa base se ajustó con LoRA (`r=64`), que se fusionó limpiamente en todas las capas del Conformer, y se extendió el vocabulario BPE de 16.384 a 18.432 tokens incorporando 2.048 subpalabras hebreas inicializadas a partir de embeddings de bytes UTF-8.

El entrenamiento se realizó en dos fases. La fase 1 fue un warm-start multilingüe de 52 horas de audio en H100 (45,3 minutos). La fase 2 utilizó 367,5 horas de audio hebreo empaquetado de formato largo (16–28 s) con repeticiones de anclaje en inglés (7%) y de acentos darija/francés (3%), con entropía cruzada sin ponderar (`label_smoothing=0.02`), y `ExplicitSWA` sobre 3 snapshots. El coste total fue de aproximadamente 2,2 horas de H100.

## Capacidades

- Reconocimiento automático del habla (ASR) en hebreo con vocabulario subdimensional adaptado al idioma.
- Transcripción de audio de formato largo (paquetes de 16–28 s) con decodificación greedy.
- Transcripción multilingüe en los idiomas declarados: inglés, francés, alemán y árabe (darija marroquí), con robustez a acentos israelíes mediante repeticiones de anclaje.
- Modo de transcripción `verbatim` y selección de idioma mediante `language="he"` en el processor.
- Preservación y mejora leve del rendimiento en inglés (repetición del 7%).
- No se declara soporte de tool calling, agentes, visión ni audio adicional más allá del pseudóptimo ASR.

## Casos de uso

- Transcripción de notas de voz y audios de WhatsApp en hebreo: el modelo está evaluado específicamente en `ivrit-ai/eval-whatsapp`, con un WER del 13,69%, por lo que es adecuado para pipelines de ASR coloquial de mensajería.
- Subtitulado y transcripción de reuniones largas en hebreo: el entrenamiento en formato largo de 16–28 s facilita manejar clips más largos y contenido conversacional.
- Atención al cliente con soporte en hebreo: integración en un flujo `automatic-speech-recognition` para transcribir llamadas y chats de voz antes de pasar al análisis de texto.
- Investigación lingüística sobre hebreo hablado: el vocabulario BPE ampliado con 2.048 subpalabras hebreas mejora la tokenización de términos nativos, útil en corpus de estudio.
- Sistemas de transcripción en centros sanitarios o educativos en Israel: el modelo puede transcribir audiovisuales hebreos con licencia Apache 2.0, sin restricciones comerciales.
- Procesado de audio multilingüe con hebreo e inglés: el modelo mantiene rendimiento en inglés (11,63% → 10,54% de WER en LibriSpeech test-other) y soporta reproducción de francés/alemán/árabe con degradación documentada.
- Archivado y búsqueda sobre audio en hebreo: transcripción automática con WER de 8,55% en `ivrit-ai/eval-d1` y 20,47% en FLEURS limpio para habilitar búsqueda semántica.

## Benchmarks y rendimiento

| Benchmark | Idioma | Clips | Checkpoint multilingüe 52h | 367h + SWA (este modelo) | Delta |
|---|---|---:|---:|---:|---:|
| `ivrit-ai/eval-whatsapp` | `he` | 54 | 27,17% | **13,69%** | -13,48% |
| `ivrit-ai/eval-d1` | `he` | 17 | 19,33% | **8,55%** | -10,78% |
| `fleurs_clean` (500/792 filtrados con `ivrit-ai/hebrew-asr-bench`) | `he` | 500 | — | **20,47%** | Primera referencia |
| `librispeech_other` (200) | `en` | 200 | 11,63% | **10,54%** | -1,09% |

Notas de anclaje multilingüe/accent (medidas y declaradas):

- Inglés: preservado y mejorado con repetición del 7%.
- Francés: VoxPopuli 96,16% → 11,94% de WER (checkpoint multilingüe 52h, repetición 3%).
- Alemán: VoxPopuli 99,71% → 30,68% de WER (repetición 1%).
- Árabe (darija marroquí): 3,62 h en la mezcla de anclaje (3%), sin benchmark separado en este checkpoint.
- Yiddish: no incluido en este checkpoint (planificado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; los pesos publicados son ~4,0 GiB en `bfloat16`, más memoria de activaciones del encoder Conformer (48 capas).
- GPU recomendadas: no disponible; el autor usó Modal H100 para el entrenamiento (fase 1 y 2).
- Compatibilidad con GPU de consumo: no disponible. Con ~4 GiB en `bfloat16` y la arquitectura Conformer 48+8, se requiere verificación empírica; no se dispone de datos de despliegue en RTX 4090.
- Opciones de despliegue: el autor documenta `transformers >= 5.27.0` con `AutoModelForSpeechSeq2Seq`, `AutoProcessor`, `dtype=torch.bfloat16`, `device_map="auto"` y `generate` greedy. No se mencionan vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `gorilassss/cohere-transcribe-2.0-hebrew-bf16` (este) | 2.149.366.135 | Conformer 48 capas + Transformer 8 capas | No disponible (audio 16–28 s empaquetado) | Apache 2.0 | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0` (base) | No disponible | Conformer + Transformer (`cohere_asr_v2`) | No disponible | Apache 2.0 (heredada en base) | Hugging Face |
| Checkpoint multilingüe 52h (referencia del autor) | No disponible | `cohere_asr_v2` | No disponible | Apache 2.0 | No distribuido en este repo |
| `ivrit-ai/hebrew-asr-bench` (herramienta de evaluación) | No aplica | Conjunto de evaluación | No aplica | No disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación y errores en transcripción: el WER en FLEURS limpio sigue en 20,47%, por lo que la precisión en audio ruidoso o con acentos poco representados puede degradarse.
- Sesgos de dominio: el entrenamiento se centra en hebreo coloquial y datos de WhatsApp; audios formales, técnicos o con jerga específica pueden mostrar WER más alto.
- Idiomas: alemán degradado (30,68% de WER en VoxPopuli) y francés solo evaluado en el checkpoint previo; árabe solo con anclaje de darija, sin benchmark. El yiddish no está soportado.
- Longitud de audio: no se declara un contexto máximo de entrada; el entrenamiento se empaquetó en clips de 16–28 s, por lo que audios muy largos require chunking externo.
- Compatibilidad de librería: requiere `transformers >= 5.27.0`; versiones anteriores pueden no cargar el processor o el modelo correctamente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar las atribuciones al modelo base `CohereLabs/cohere-transcribe-2.0` y al autor del fine-tuning.
- Reproducibilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha; conviene verificar integridad de pesos y la demo antes de usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gorilassss/cohere-transcribe-2.0-hebrew-bf16
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Demo Space: https://huggingface.co/spaces/gorilassss/cohere-transcribe-2.0-hebrew-demo
- Conjunto de evaluación `ivrit-ai/eval-whatsapp`: https://huggingface.co/datasets/ivrit-ai/eval-whatsapp
- Conjunto de evaluación `ivrit-ai/eval-d1`: https://huggingface.co/datasets/ivrit-ai/eval-d1
- Benchmark ASR hebreo: https://huggingface.co/datasets/ivrit-ai/hebrew-asr-bench
- Dataset de darija marroquí: https://huggingface.co/datasets/mohamedmou/moroccan-darija-asr-dataset-split
- Dataset de yiddish (planificado): https://huggingface.co/datasets/ivrit-ai/crowd-whatsapp-yi-whisper-training
