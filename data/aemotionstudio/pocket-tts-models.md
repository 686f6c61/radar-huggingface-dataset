# AEmotionStudio/pocket-tts-models

## Resumen

Pocket TTS es un modelo de texto a voz (TTS) desarrollado por Kyutai, diseñado para funcionar en CPU y con capacidad de streaming. Este repositorio, `AEmotionStudio/pocket-tts-models`, es un espejo que redistribuye sin modificaciones los checkpoints oficiales de Kyutai (obtenidos de la publicación sin gate `kyutai/pocket-tts-without-voice-cloning`) para que el descargador integrado de MAESTRO disponga de una fuente estable por idioma.

El modelo principal tiene 100M de parámetros en su checkpoint de inglés por defecto y se publica en siete idiomas (inglés, francés, alemán, español, italiano, portugués y neerlandés), junto con variantes reducidas de inglés de 18,2M, 6,9M y 1,9M de parámetros. Es relevante porque ejecuta síntesis de voz de calidad utilizable en CPU sin GPU y con soporte de streaming, lo que lo hace apto para aplicaciones en dispositivo. El repositorio también incluye una sección separada con Phonon-31m-en de Gradium, un modelo inglés de 31M construido sobre Pocket TTS y el codec Mimi de Kyutai, licenciado bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; generador TTS de Kyutai con codec de audio Mimi (mencionado en la sección de Phonon) |
| Parametros totales | 100M (checkpoint inglés por defecto); variantes de 18,2M, 6,9M y 1,9M; Phonon-31m-en: 31M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; Phonon en bf16) |
| Idiomas soportados | Inglés, francés, alemán, español, italiano, portugués y neerlandés (Phonon: solo inglés) |
| Licencia | CC-BY-4.0 (Kyutai); Phonon-31m-en: Apache-2.0 (Gradium) |
| Formato de pesos | safetensors (más tokenizer.json y tokenizer.model; Phonon también ofrece GGUF upstream) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un sistema de síntesis de voz de Kyutai que emplea el codec de audio Mimi, con pesos en safetensors y tokenizadores específicos por generación (SentencePiece en v3.0.x, tokenizer.json + tokenizer.model en v4). No se indican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otras técnicas de ajuste. El único indicio de entrenamiento específico es la variante `english_2026-10_wer_rl`, descrita como inglés ajustado por reinforcement learning para reducir la tasa de error de palabra (WER).

Una característica técnica destacable es la publicación de checkpoints por tamaño (100M, 18,2M, 6,9M y 1,9M) que permiten ajustar el compromiso entre calidad y consumo de recursos, y el hecho de que Kyutai entrena los checkpoints "in place", por lo que el espejo versiona cada generación en rutas inmutables (v4/ y languages/) para garantizar compatibilidad con la versión correspondiente de la librería `pocket-tts` (v4.0.1+ frente a 3.0.x). Las voces predefinidas son embeddings fijos (27 en v4, 26 en v3.0.x por idioma); los tensores `mimi.encoder*` están puestos a cero en esta versión sin gate, por lo que no hay clonación de voz.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Ejecución en CPU, sin requisito de GPU.
- Salida de audio en streaming.
- Siete idiomas: inglés, francés, alemán, español, italiano, portugués y neerlandés.
- Voces predefinidas mediante embeddings fijos por idioma (27 en v4, 26 en v3.0.x).
- Variantes de inglés con distinto tamaño (100M, 18,2M, 6,9M, 1,9M) para distintos presupuestos de cómputo.
- Variante de inglés ajustada con RL para reducir WER (`english_2026-10_wer_rl`).
- Phonon-31m-en (Gradium, Apache-2.0): TTS en inglés con 37 voces (en-us, en-gb y 12 personajes).
- No se documentan en la información disponible capacidades de clonación de voz (explícitamente ausente en esta versión sin gate), tool calling, visión ni razonamiento de agente.

## Casos de uso

- Lectura de artículos o documentos en aplicaciones de accesibilidad: el modelo convierte texto en voz en CPU, lo que permite integración en lectores de pantalla y apps sin GPU ni conexión a servicios en la nube.
- Asistentes de voz en dispositivo (edge): al soportar streaming y ejecución en CPU, encaja en asistentes locales que necesitan baja latencia y no pueden depender de API externas.
- Interfaces de voz multilingües en comercio electrónico: con siete idiomas y voces predefinidas, permite ofrecer respuestas habladas en español, francés, alemán, etc., desde el mismo despliegue.
- E-learning y audiolibros: las variantes de 100M y de menor tamaño permiten generar narraciones por lotes con distinto coste de cómputo según el presupuesto.
- Sistemas de anuncios y avisos en tiempo real (aeropuertos, transporte, comercio): el modo streaming y el bajo coste en CPU facilitan la generación dinámica de mensajes de voz.
- Prototipado de aplicaciones TTS en investigación: la disponibilidad de checkpoints de 1,9M a 100M y la licencia CC-BY-4.0 permiten experimentos comparativos de calidad frente a coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que la variante `english_2026-10_wer_rl` está ajustada con RL para reducir la tasa de error de palabra, sin cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada: no se aportan cifras oficiales; por tamaño de pesos, las variantes de 18,2M, 6,9M y 1,9M son aptas para CPU y dispositivos de baja memoria, mientras que el checkpoint de 100M y Phonon-31m-en requieren más memoria pero siguen orientados a CPU.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecutarse en CPU, por lo que no requiere GPU.
- Cabe en cualquier equipo con CPU moderna y memoria suficiente para los pesos en safetensors (el repo completo ocupa 6,8 GB, pero cada checkpoint individual es mucho menor).
- Opciones de despliegue: librería `pocket-tts` (v3.0.x o v4.0.1+ según checkpoint); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pocket TTS (Kyutai) | 100M (y 18,2M / 6,9M / 1,9M) | 7 | CC-BY-4.0 | Hugging Face (sin gate) |
| Phonon-31m-en (Gradium) | 31M | 1 (inglés) | Apache-2.0 | Hugging Face |
| Otros modelos TTS de código abierto | no disponible en la información | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin clonación de voz: los tensores `mimi.encoder*` están a cero en esta versión sin gate; solo se admiten las voces predefinidas.
- Dos voces predefinidas derivan de datasets no comerciales: `cosette` (Expresso, CC BY-NC 4.0) y `jean` (EARS, CC BY-NC 4.0). No deben usarse en trabajo comercial; se recomienda usar las demás.
- Licencia CC-BY-4.0 exige atribución a Kyutai; Phonon-31m-en exige atribución a Gradium bajo Apache-2.0.
- Uso prohibido (según upstream): suplantación o clonación de voz sin consentimiento explícito y lícito, desinformación o engaño, y contenido ilegal, dañino, difamatorio, abusivo, discriminatorio o invasivo de la privacidad.
- Riesgo de errores de pronunciación y WER variable según idioma y variante; la variante `english_2026-10_wer_rl` existe precisamente por la mejora del WER en inglés.
- No se documentan límites de contexto ni sesgos conocidos.
- No mezclar generaciones: los checkpoints de `v4/` requieren `pocket-tts` ≥ 4.0.1 y los de `languages/` (raíz) requieren 3.0.x.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEmotionStudio/pocket-tts-models
- Repositorio original sin gate: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Repositorio con gate (clonación de voz): https://huggingface.co/kyutai/pocket-tts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Paper: https://arxiv.org/abs/2509.06926
- Informe técnico: https://kyutai.org/blog/2026-01-13-pocket-tts
- Código: https://github.com/kyutai-labs/pocket-tts
- Phonon-31m-en: https://huggingface.co/gradium/phonon-31m-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
