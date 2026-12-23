# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac75

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r32-frac75` es un adaptador LoRA de rango 32 sobre `openai/whisper-small`, entrenado para transcripcion automatica del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica Jacob Moore (usuario `billingsmoore`) como checkpoint de investigacion asociado a un estudio de evaluacion de ASR tibetano en multiples dialectos y regimenes de adaptacion (arXiv:2610.27002).

El modelo resuelve un problema de recursos limitados: el tibetano tiene pocos corpus de voz publicos y los modelos Whisper multilingues rinden mal en esta lengua. La propuesta consiste en adaptar un Whisper Small (unos 244 millones de parametros en el modelo base) mediante LoRA de rango 32 y alpha 64, entrenado sobre el 75 % de los datos de entrenamiento de NICT-Tib1, manteniendo el presupuesto de epocas fijo en 4,24 independientemente de la fraccion de datos.

Es relevante porque forma parte de una ablacion sistematica de rango de LoRA frente a tamano de datos, y porque introduce metricas mas alla del CER, como el SER (syllable error rate) y el BoTok-SWER, adecuadas para una lengua de escritura no latina. El autor lo declara explicitamente como checkpoint de investigacion y no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder de speech-to-text) con adaptador LoRA (rango 32, alpha 64) |
| Parametros totales | No disponible de forma explicita; el modelo base `openai/whisper-small` tiene aproximadamente 244 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; Whisper Small usa ventanas de audio de 30 segundos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (codigo `bo`), variante Lhasa / U-Tsang |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA de rango 32 y alpha 64 montado sobre `openai/whisper-small`, un transformer encoder-decoder disenado para transcripcion de voz. El repositorio no contiene el modelo completo ni el procesador: el feature extractor y el tokenizer son los originales de Whisper Small y deben cargarse desde el modelo base. El tamano del repositorio es de 0,1 GB, coherente con un adaptador y no con pesos completos.

El entrenamiento se realizo sobre una submuestra del 75 % de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1e-3 seleccionada sobre dos hablantes de entrenamiento reservados, y un presupuesto fijo de 4,24 epocas independiente de la fraccion de datos. Se publica con los pesos finales, sin seleccion de checkpoint. Forma parte de una ablacion de rango de LoRA frente a tamano de datos que compara con ajuste completo; no se indica el numero total de tokens de audio ni si hubo tecnicas de aumento de datos.

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (dialecto U-Tsang), con salida en escritura tibetana.
- Evaluacion con metricas a nivel de caracter, silaba y palabra segmentada (CER, SER, BoTok-SWER, BERT-SWER, PER).
- Decodificacion greedy con un maximo de 444 tokens nuevos por segmento.
- Funcionamiento sobre ventanas de audio de 30 segundos propias de Whisper.
- No soporta tool calling, function calling ni agentes: es un modelo puramente de ASR.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de vision o audio generativo.
- Capacidad multilingue limitada al tibetano; el comportamiento en otras lenguas no esta documentado.

## Casos de uso

- Transcripcion de grabaciones de campo en tibetano de Lhasa: el modelo convierte audio de entrevistas o corpus linguisticos en texto tibetano con un CER de 0,1066 sobre el conjunto de test de NICT-Tib1, util para digitalizar material de investigacion.
- Evaluacion comparativa de metodos de adaptacion: sirve como punto de referencia en estudios que comparan LoRA de distintos rangos y tamanos de datos frente a ajuste completo, gracias a que el autor publica toda la rejilla de ablacion.
- Punto de partida para ajuste adicional: al ser un adaptador ligero de 0,1 GB, se puede cargar sobre Whisper Small y continuar el entrenamiento con datos propios de un hablante o dialecto concreto.
- Prototipado de subtitulado o transcripcion de archivos de audio tibetanos en entornos de investigacion, siempre con revision humana por el riesgo de errores en hablantes y condiciones no vistas.
- Generacion de transcripciones para anotacion asistida de nuevos corpus: el modelo pretranscribe y los anotadores corrigen, reduciendo el coste frente a la transcripcion manual.
- Validacion de metricas alternativas: permite reproducir los resultados de SER y BoTok-SWER del articulo y comprobar su comportamiento frente al CER en una lengua no latina.
- Docencia y experimentacion con PEFT: ejemplo practico de adaptacion de un modelo de voz con LoRA de rango 32 sobre un corpus de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados, micro-promediado, decodificacion greedy con maximo de 444 tokens nuevos). Ninguno de los valores esta verificado de forma independiente.

| Metrica | Valor |
|---|---|
| CER | 0,1066 |
| SER | 0,1597 |
| BoTok-SWER (Segmented WER) | 0,1902 |
| BERT-SWER | 0,3154 |
| PER (Phonological Error Rate) | 0,0947 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card; el articulo asociado contiene la comparativa completa de la ablacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, Whisper Small en precision completa ocupa del orden de 1 GB de pesos, mas el adaptador LoRA (0,1 GB de repositorio) y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para Whisper Small; no se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque el autor no publica mediciones.
- Opciones de despliegue: carga mediante `transformers` y `peft` (WhisperProcessor + WhisperForConditionalGeneration + PeftModel). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en general no soportan adaptadores LoRA de Whisper.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento en tibetano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper Small + LoRA r32, 75 % datos) | Base ~244 M + adaptador LoRA | Ventanas de 30 s | CER 0,1066; SER 0,1597 en NICT-Tib1 test | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `openai/whisper-small` sin ajustar | ~244 M | Ventanas de 30 s | No disponible en la informacion proporcionada (el articulo cita un resultado "Standard" como referencia) | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR del mismo autor | Base Whisper Small + LoRA de distinto rango o fraccion de datos | Ventanas de 30 s | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (coleccion `billingsmoore/tibetan-asr`) |

No se dispone de datos de benchmarks de modelos alternativos de ASR tibetano en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion, no modelo de produccion: el propio autor advierte de que se publica para reproducir y verificar los resultados del estudio, no para ser el mejor modelo disponible de ASR tibetano.
- Rendimiento dependiente del dominio: el CER de 0,1066 y el SER de 0,1597 corresponden al conjunto de test de NICT-Tib1 (hablantes y condiciones de Lhasa); cabe esperar mas errores con otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabacion.
- Sesgo de dominio y de hablantes: entrenado solo con el 75 % de NICT-Tib1, con tasa de aprendizaje y presupuesto de epocas fijados en una validacion de dos hablantes; no se documenta cobertura de genero, edad ni ruido ambiental.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible no presente en el audio, especialmente con silencios, ruido o audio fuera de dominio; requiere revision humana.
- Limitacion de contexto: Whisper procesa ventanas de 30 segundos; audios mas largos deben segmentarse y los cortes pueden degradar la precision.
- Sin seleccion de checkpoint: se publican los pesos finales del entrenamiento, lo que puede no corresponder al mejor punto intermedio.
- Licencia Apache 2.0 permisiva para uso comercial, pero el corpus de entrenamiento NICT-Tib1 se distribuye bajo CC BY 4.0, por lo que se debe respetar la atribucion correspondiente.
- El repositorio solo contiene el adaptador LoRA: es imprescindible cargar `openai/whisper-small` y su procesador, y no funciona como modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac75
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (reempaquetado): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original en OpenSLR (SLR158): https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access (doi): https://doi.org/10.1109/ACCESS.2026.3709206
- Articulo NICT-Tib1 (doi): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
