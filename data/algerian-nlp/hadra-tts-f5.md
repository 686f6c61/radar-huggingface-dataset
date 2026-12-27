# algerian-nlp/Hadra-TTS-f5

## Resumen

Hadra-TTS-f5 (publicado en el repositorio como EL-HARRACHI) es un modelo de síntesis de voz y clonación de voz zero-shot para dariya argelina (`arq`), desarrollado por Kamel Touati y el colectivo Algerian NLP Collective. Está construido sobre la arquitectura F5-TTS, un Diffusion Transformer (DiT) con flow matching, y se ha ajustado a partir del checkpoint árabe IbrahimSalah/Arabic-F5-TTS-v2.

El modelo resuelve la falta de voces TTS específicas para el dialecto argelino, un registro con abundante alternancia de código con el francés que los modelos TTS árabes estándar cubren mal. Se entrenó durante 48.574 pasos sobre 69.066 enunciados filtrados (~399 horas) procedentes de pódcasts conversacionales, historias expresivas y folclore oral.

Su relevancia actual radica en ser uno de los pocos recursos abiertos de TTS para `arq`, con soporte de clonación de voz a partir de una muestra de 5-12 s y salida a 24 kHz mediante el vocoder Vocos. El repo ocupa 3,5 GB y acumula 2.497 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS: Diffusion Transformer (DiT) con flow matching + vocoder Vocos |
| Parametros totales | no disponible (DiT con dim 1.024, depth 22, 18 cabezas, ff_mult 2, 8 capas convolucionales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | dariya argelina (`arq`); tag de idioma: `ar` |
| Licencia | algerian-nlp-community-model-1.0 (licencia personalizada "other"); aplican términos upstream |
| Formato de pesos | checkpoint PyTorch (`model_last.pt`) y `vocab.txt`; librería `f5-tts` |

## Arquitectura y entrenamiento

El modelo es un F5-TTS completo: un Diffusion Transformer con flow matching que condiciona la generación mel sobre tokens de caracteres (`text_dim=512`, `text_mask_padding=False`). La configuración del backbone es `dim=1024`, `depth=22`, `heads=18`, `ff_mult=2` y 8 capas convolucionales. La representación mel usa `n_fft=1024`, `hop_length=256`, `win_length=1024`, 100 canales mel y un vocoder Vocos que sintetiza audio a 24.000 Hz mono. El vocabulario es a nivel de carácter, con 2.580 tokens no vacíos.

El ajuste fino parte de `IbrahimSalah/Arabic-F5-TTS-v2` (checkpoint árabe de 547.500 pasos), reiniciando el contador de pasos y el estado del optimizador, y entrenando todos los parámetros del DiT con gradient checkpointing para caber en 16 GB de VRAM. Se realizaron 48.574 pasos sobre 69.066 enunciados argelinos filtrados (~399 horas) de 77.150 brutos (89,5 % de retención), con filtrado a duraciones de 2,0-12,0 s y densidad de 1,0-25,0 caracteres por segundo. El corpus abarca pódcasts conversacionales, historias expresivas y folclore oral. No se documenta uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en dariya argelina a 24 kHz mono.
- Clonación de voz zero-shot a partir de una muestra de referencia de 5-12 s con transcripción precisa.
- Manejo de alternancia de código con el francés: las palabras francesas se conservan mejor en alfabeto latino que transliteradas al árabe.
- Normalización de texto de entrenamiento (`normalize_darja`) para limpiar etiquetas, paréntesis y variantes ortográficas árabes.
- Inferencia por línea de comandos con `f5-tts_infer-cli` y carga programática mediante `CFM` y `DiT`.
- No soporta reconocimiento de voz ni traducción.

## Casos de uso

- Narración y audiolibros en dariya: el modelo genera voz natural a partir de texto normalizado, adecuado para convertir textos argelinos en audio de larga duración.
- Doblaje y locución para contenido audiovisual: con una muestra de 5-12 s se clona una voz concreta para doblar vídeos o pódcasts manteniendo la identidad del hablante.
- Salida de voz para asistentes: integrable como capa TTS de un asistente de voz que opere con usuarios argelinos, ya que el modelo está especializado en ese dialecto.
- Lectura de accesibilidad: síntesis de textos en dariya para personas con discapacidad visual, usando el habla clonada de una voz de referencia.
- Punto de partida para ajuste fino: la base DiT permite fine-tuning adicional sobre voces o dominios específicos (por ejemplo, una voz concreta para una marca o un dominio técnico).
- Generación de datos de audio para entrenar modelos ASR en dariya: sintetizar enunciados controlados para aumentar datasets de reconocimiento de habla.
- Producción de contenido de folclore o tradición oral: recrear narraciones con estilos expresivos similares a los datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la evaluación formal (MOS, inteligibilidad por ASR round-trip y similitud de hablante) está sin medir y no hay partición de test ni comparativas con líneas base. La cifra 0,4950 registrada en los detalles de entrenamiento es la pérdida de un solo batch, no una métrica de evaluación. Los conjuntos DZ-Eval, DZ-MMLU y MADAR son de texto y no evalúan síntesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no detallada por el autor; el entrenamiento se realizó con gradient checkpointing en 16 GB de VRAM.
- GPU recomendadas: no disponible en la documentación. El ajuste fino cabló en GPU de 16 GB, lo que sugiere que la inferencia (sin estados de optimizador) es viable en GPUs consumer con VRAM igual o superior.
- Cabe en GPU consumer: no se confirma un modelo concreto, pero el entorno de entrenamiento de 16 GB sugiere viabilidad en GPU de 16 GB o más.
- Opciones de despliegue: `f5-tts` (librería oficial), CLI `f5-tts_infer-cli` y demo interactiva en Streamlit (`f5tts-algerian-darja-demo.streamlit.app`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repo: 3,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hadra-TTS-f5 (EL-HARRACHI) | no disponible (DiT dim 1.024, depth 22) | no disponible | Dariya argelina (`arq`) | algerian-nlp-community-model-1.0 | Hugging Face, 2.497 descargas |
| IbrahimSalah/Arabic-F5-TTS-v2 | no disponible (F5-TTS) | no disponible | Árabe estándar | no disponible | Hugging Face (modelo base) |
| F5-TTS (original) | no disponible (F5-TTS) | no disponible | Inglés (y multilingüe) | no disponible | Hugging Face / GitHub |

No se dispone de comparativas de rendimiento objetivo con otros modelos TTS para dariya argelina; la única referencia de linaje es el modelo base árabe del que parte el ajuste fino.

## Limitaciones y advertencias

- Evaluación formal inexistente: no hay medidas de MOS, inteligibilidad ni similitud de hablante; no se ha puntuado ninguna partición de test.
- Rendimiento dependiente de la musicalidad del texto: la alternancia de código con francés solo funciona bien si las palabras francesas se mantienen en alfabeto latino.
- Dominio restringido a dariya argelina; no es válido para árabe estándar, otros dialectos ni reconocimiento de voz o traducción.
- Sesgo y toxicidad no evaluados por el autor; el corpus procede de pódcasts y folclore oral sin filtrado de contenido documentado.
- Riesgo de alucinación de audio: en TTS, text-to-speech puede producir prosodia o contenidos erróneos en textos fuera de distribución (no aplica un riesgo de alucinación de hechos como en LLM, pero sí artefactos de síntesis).
- Licencia personalizada (Community Model License 1.0) susceptible de restricciones de uso comercial no detalladas en la información disponible; deben revisarse los términos del enlace.
- No se permite clonación o suplantación de voz sin consentimiento explícito, ni decisiones automatizadas que afecten a personas.
- Limitación de duración durante el entrenamiento: enunciados de 2,0-12,0 s; no se documento capacidad para secuencias muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/algerian-nlp/Hadra-TTS-f5
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-HARRACHI/resolve/main/LICENSE-MODEL
- Demo interactiva: https://f5tts-algerian-darja-demo.streamlit.app/
- Modelo base: https://huggingface.co/IbrahimSalah/Arabic-F5-TTS-v2
