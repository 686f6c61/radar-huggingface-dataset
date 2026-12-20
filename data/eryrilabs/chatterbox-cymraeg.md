# EryriLabs/chatterbox-cymraeg

## Resumen

`chatterbox-cymraeg` es un modelo de texto a voz (TTS) en galés (cymraeg) desarrollado por EryriLabs mediante un ajuste fino completo del predictor de tokens T3 de Chatterbox Multilingual T3, el modelo multilingüe de Resemble AI. El modelo parte de un backbone tipo Llama de unos 0,5B de parámetros y se ha entrenado sobre 100,4 horas de Common Voice en galés (74.505 clips, 1.475 hablantes), manteniendo congelados el decodificador de flujo S3Gen y el codificador de voz. El resultado es un TTS con clonación de voz que reduce el WER medio relativo entre un 47% y un 60% frente al modelo base sin ajustar en tres conjuntos de evaluación externos.

Su relevancia radica en dos aspectos: primero, demuestra que es posible adaptar un TTS multilingüe a un idioma de bajos recursos como el galés sin reentrenar toda la pila acústica; segundo, documenta una solución técnica poco habitual —reutilizar el token de idioma finlandés `[fi]` como etiqueta donante— porque el tokenizador de Chatterbox no dispone de token `[cy]`. La inferencia debe invocarse obligatoriamente con `language_id="fi"`, ya que pasar `"cy"` lanza un `ValueError`.

La ficha describe un modelo de investigación con evaluación objetiva detallada, licencia MIT y un tamaño de repositorio de 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox Multilingual T3 (predictor de tokens tipo Llama) + S3Gen flow decoder + voice encoder; solo T3 se ajusta |
| Parametros totales | T3: ~0,5B (el resto de componentes congelados, tamano no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors bf16 y checkpoints .pt) |
| Idiomas soportados | Galés (cy) mediante la etiqueta donante `[fi]`; el modelo base soporta 23 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (`t3_mtl23ls_v2.safetensors`) y PyTorch `.pt` (`s3gen.pt`, `ve.pt`) |
| Frecuencia de muestreo | 24 kHz mono |
| Tamano del repositorio | 3,2 GB |
| Libreria | chatterbox |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo únicamente del componente T3 (predictor de tokens de ~0,5B parámetros, arquitectura tipo Llama) de Chatterbox Multilingual. El decodificador de flujo S3Gen, el codificador de voz y el tokenizador permanecen congelados respecto al modelo base `ResembleAI/chatterbox` (`t3_mtl23ls_v2.safetensors`). Congelar S3Gen es la decisión de diseño clave: ese componente es el que porta la sonoridad (voicing), de modo que la ruta acústica queda fuera del alcance del optimizador y solo el predictor de tokens aprende galés.

El entrenamiento se realizó sobre el corpus `techiaith/commonvoice_16_1_cy` (CC0-1.0, commit `910ee33ed03c3f2edf554df6b15f08f4deac8f3c`): 74.505 clips, 100,4 horas, 1.475 hablantes, 24 kHz mono. Los splits son disjuntos por hablante y por frase, con 427 filas y 15 hablantes reservados para validación. La receta emplea AdamW con LR 2e-5 y decaimiento coseno, 200 pasos de warmup, bf16 y 16 enunciados por paso, durante 3 épocas (13.971 pasos, pérdida final de entrenamiento 1,922). El cómputo se ejecutó en 2× RTX 3090 con DDP vía accelerate, a ~1,2 s por paso (~4,9 h totales), usando el toolkit `99eren99/chatterbox-multilingual-finetuning`.

La innovación técnica más destacable es el uso de la etiqueta `[fi]` como token donante. El tokenizador de Chatterbox tiene un vocabulario de 2.454 entradas sin token `[cy]`; los nueve slots `[PLACEHOLDER55..63]` son inalcanzables porque `MTLTokenizer.encode` pasa a minúsculas la etiqueta que construye. Se eligió el slot finlandés porque existe evidencia publicada de que admite un ajuste fino completo a un idioma nuevo (`Finnish-NLP/Chatterbox-Finnish`) y porque el finlandés comparte con el galés ortografía transparente y acento no final. Tras el entrenamiento, el modelo solo vio `[fi]`, por lo que esa etiqueta significa galés para él. Los grafemas galeses están cubiertos sin `[UNK]` porque el tokenizador aplica normalización NFKD antes de codificar, descomponiendo `ŵ` y `ŷ` en letra base más acento circunflejo combinado.

## Capacidades

- Síntesis de voz en galés (cymraeg) con calidad de locución natural.
- Clonación de voz mediante `audio_prompt_path` con un fichero WAV de referencia.
- Control de decodificación mediante parámetros expuestos: `temperature`, `cfg_weight`, `exaggeration` y `repetition_penalty`.
- Manejo de cambio de código galés/inglés (evaluado en `bangor_code_switch`).
- Cobertura completa de grafemas galeses, incluidos diacríticos (`ŵ`, `ŷ`), sin tokens desconocidos.
- Generación de audio a 24 kHz mono.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá del prompt de referencia para clonación.

## Casos de uso

- Lectura de contenidos en galés para medios digitales: el modelo puede convertir artículos, notas de prensa o boletines en audio a 24 kHz con voz clonada de un locutor de referencia, adecuado porque el WER de 0,263 en hablantes y textos no vistos indica inteligibilidad alta.
- Accesibilidad y lectura de pantalla en galés: integración en aplicaciones de lectura para usuarios con discapacidad visual, aprovechando que el tokenizador cubre todos los grafemas galeses sin `[UNK]`.
- Doblaje y locución de material educativo: generación de pistas de voz para cursos, audioguías o contenido formativo en galés, con control de prosodia mediante `exaggeration` y `cfg_weight`.
- Atención al cliente telefónica en galés: síntesis de respuestas en sistemas IVR, con la salvedad de dividir los textos largos en frases para evitar truncamientos.
- Generación de audiolibros y pódcast: producción de narraciones con voz consistente mediante una referencia de hablante fija, dado que el modelo fue entrenado con 1.475 hablantes distintos.
- Investigación en TTS de bajos recursos: base reproducible para experimentos de adaptación de idioma con etiqueta donante, gracias a la evaluación objetiva publicada y al toolkit de ajuste fino abierto.
- Prototipado de asistentes conversacionales en galés: el modelo maneja cambio de código galés/inglés (WER 0,378 en `bangor_code_switch`), útil en entornos bilingües.

## Benchmarks y rendimiento

Evaluación objetiva con ASR `techiaith/whisper-large-ft-cy-en` (commit `014eacd47a907794bf093d033488c5edff9cdf58`), decodificación greedy, `language=cy`, WER/CER con normalización NFC, casefold y eliminación de puntuación vía jiwer. La sonoridad (voicing) se reporta primero y actúa como puerta: todos los conjuntos superan 0,50.

| Conjunto de evaluacion | n | voicing | WER este modelo | WER Chatterbox base | CER medio |
|---|---:|---:|---:|---:|---:|
| `cv16_stage1_test` (hablantes y texto no vistos) | 40 | 0,534 | 0,263 | 0,663 | 0,088 |
| `bangor_code_switch` (galés/inglés) | 27 | 0,556 | 0,378 | 0,714 | 0,129 |
| `fleurs_cy_gb_test` (habla leída externa) | 30 | 0,595 | 0,295 | 0,703 | 0,122 |

Frente al modelo base sin ajustar con la misma decodificación, la reducción relativa del WER medio es del 60%, 47% y 58% respectivamente.

Duración y truncamiento:

| Conjunto | Duracion generada/humana | Clips > 30 s | Excesos | Filas < 0,5× humana |
|---|---:|---:|---:|---:|
| `cv16_stage1_test` | 0,74 | 0 | 0 | 1 |
| `bangor_code_switch` | 1,16 | 0 | 0 | 0 |
| `fleurs_cy_gb_test` | 0,66 | 0 | 0 | 7 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un T3 de ~0,5B parámetros en bf16 más S3Gen y el codificador de voz, el repositorio ocupa 3,2 GB, por lo que se espera un consumo en el rango de pocos GB en GPU, aunque el dato exacto no está publicado.
- GPU recomendadas: el autor entrenó con 2× RTX 3090; para inferencia se usa `device="cuda"` en el ejemplo oficial, sin GPU concreta recomendada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño de pesos sugiere que podría caber en GPU de consumo de gama alta, pero no hay medición publicada.
- Opciones de despliegue: librería `chatterbox` (`ChatterboxMultilingualTTS.from_local("step13971", device="cuda")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `EryriLabs/chatterbox-cymraeg` | T3 ~0,5B (resto congelado) | No disponible | WER 0,263 / 0,378 / 0,295 en los tres conjuntos | MIT | Hugging Face, 0 descargas, 0 likes |
| `ResembleAI/chatterbox` (base) | T3 ~0,5B | No disponible | WER 0,663 / 0,714 / 0,703 en los mismos conjuntos | No disponible en la informacion | Hugging Face |
| `Finnish-NLP/Chatterbox-Finnish` | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No hay más modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Habla más rápido que las referencias humanas: aproximadamente un 13% más corto en frases retenidas de Common Voice (0,74× en `cv16_stage1_test`, frente a 0,845× del base sin entrenar). El ajuste comprimió la dicción hacia el estilo más apretado de los clips de Common Voice.
- Los prompts largos de varias frases pueden truncarse: de 97 prompts, 8 quedaron por debajo de la mitad de la duración humana; por WER, 4 están genuinamente cortados (el resto son completos pero rápidos), y todos los cortados son prompts largos de FLEURS. El base sin entrenar corta 6 de los mismos 30 prompts de FLEURS, por lo que es una propiedad de la familia y de la configuración de decodificación. Recomendación: dividir el texto largo en frases.
- La sonoridad está a la par del base, no mejor: 0,569 frente a 0,564 en el conjunto de seis prompts. El ajuste aportó pronunciación, no calidad acústica de voicing.
- Uso obligatorio de `language_id="fi"` en la inferencia; pasar `"cy"` provoca `ValueError`. Cualquier integración debe respetar esta convención.
- El modelo solo ha visto datos de Common Voice en galés (CC0-1.0); puede presentar sesgos de dominio y de estilo propios de ese corpus (habla leída, condiciones de grabación diversas).
- Riesgo de alucinación de audio: el propio autor advierte que un ASR puede alucinar galés fluido sobre audio degenerado, de ahí que el WER solo sea interpretable tras comprobar la sonoridad.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los componentes congelados heredados de `ResembleAI/chatterbox`, cuya licencia no se detalla en la información disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/chatterbox-cymraeg
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Toolkit de ajuste fino: https://github.com/99eren99/chatterbox-multilingual-finetuning
- Corpus de entrenamiento: https://huggingface.co/datasets/techiaith/commonvoice_16_1_cy
- ASR de evaluación: https://huggingface.co/techiaith/whisper-large-ft-cy-en
- Referencia de ajuste al finlandés: https://huggingface.co/Finnish-NLP/Chatterbox-Finnish
