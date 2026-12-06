# danielrosehill/Nemotron-Speech-Streaming-EN-0.6B-English-Hebrew-Codeswitching

## Resumen

Nemotron-Speech-Streaming-EN-0.6B-English-Hebrew-Codeswitching es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla (ASR) en streaming de NVIDIA, `nvidia/nemotron-speech-streaming-en-0.6b`, realizado por el desarrollador independiente danielrosehill. El objetivo del ajuste es anadir capacidad de code-switching entre ingles y hebreo sobre un modelo originalmente entrenado solo para ingles, de modo que pueda transcribir emisiones en las que el hablante alterna entre ambos idiomas dentro de una misma frase.

El modelo conserva la arquitectura original de NVIDIA: un encoder FastConformer combinado con un decodificador RNNT (Recurrent Neural Network Transducer), disenado para inferencia de baja latencia en modo streaming. Con aproximadamente 0,6 mil millones de parametros, es un modelo compacto orientado a despliegues en produccion donde el coste por hora de audio y la latencia importan mas que la precision bruta de los modelos grandes.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de adaptacion de un modelo ASR monolingue a un escenario bilingue mediante fine-tuning; por otro, advierte de que se trata de un modelo derivado de un autor individual, con acceso restringido, sin benchmarks publicados en la informacion disponible y sujeto a la licencia de NVIDIA, lo que exige cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + RNNT (decoder), disenada para streaming |
| Parametros totales | 0,6 mil millones (aproximadamente, segun el nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo ASR de streaming por chunks, no de contexto de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles y hebreo (code-switching); la model card declara `en` como idioma principal |
| Licencia | nvidia-open-model-license |
| Formato de pesos | pesos NeMo (`.nemo`); el repo ocupa 4,9 GB; no se indica GGUF ni safetensors |
| Modelo base | nvidia/nemotron-speech-streaming-en-0.6b |
| Libreria | NeMo (NVIDIA) |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tarea (pipeline) | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Nemotron Speech Streaming de NVIDIA: un encoder FastConformer, variante eficiente del Conformer que reduce el coste computacional del mecanismo de atencion, acoplado a un decodificador RNNT. Esta combinacion permite transcripcion en streaming con atencion limitada al pasado, lo que se traduce en latencia baja y consumo de memoria acotado, a cambio de renunciar a la atencion bidireccional completa sobre el audio.

Sobre el entrenamiento del ajuste fino, la informacion disponible solo indica que se usaron los datasets `danielrosehill/Read-Aloud-Voice-Sentences` y `openslr/librispeech_asr`. No se especifican el numero de horas de audio, la composicion exacta del corpus bilingue, la proporcion de segmentos con code-switching ni si se aplicaron tecnicas de aumentacion de datos o regularizacion. Tampoco hay informacion sobre el esquema de entrenamiento (learning rate, epochs, congelacion de capas) ni sobre evaluacion posterior. Cualquier afirmacion sobre la calidad del ajuste seria especulativa.

## Capacidades

- Reconocimiento automatico del haba (ASR) en modo streaming, con procesamiento por chunks de audio.
- Transcripcion de habla en ingles.
- Transcripcion de habla en hebreo, adquirida mediante el ajuste fino sobre el modelo base ingles.
- Code-switching ingles-hebreo: el objetivo declarado del ajuste es manejar emisiones donde el hablante alterna idiomas dentro de una misma frase.
- Salida de transcripcion con marcas de tiempo a nivel de token o segmento, segun la configuracion estandar de los modelos NeMo RNNT (no confirmado en la informacion disponible).
- No se documenta soporte de tool calling, agentes, vision, audio generation ni modo de razonamiento extendido; son capacidades ajenas a un modelo ASR.

## Casos de uso

- Transcripcion de reuniones bilingues ingles-hebreo: el modelo puede procesar audio en streaming y producir transcripciones donde los participantes alternan idiomas, un escenario frecuente en equipos tecnologicos israelies o en organizaciones con presencia en ambos mercados.
- Subtitulado en directo de webinars y eventos: gracias a su naturaleza streaming y a su tamano compacto (0,6B), puede desplegarse en infraestructura modesta y generar subtitulos con latencia baja durante la emision.
- Asistentes de voz para atencion al cliente: integrado en un pipeline de telefonia (por ejemplo, con un servidor NeMo o Riva), transcribe llamadas en las que el cliente mezcla hebreo e ingles, permitiendo analitica posterior o asistencia en tiempo real al agente.
- Generacion de actas y notas de voz: transcripcion de grabaciones personales o profesionales con mezcla de idiomas, seguida de un LLM que resuma o estructure el contenido.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de un archivo historico de grabaciones para hacerlas buscables, aprovechando el bajo coste de un modelo de 0,6B frente a alternativas de mayor tamano.
- Investigacion en code-switching: como modelo derivado de un checkpoint publico de NVIDIA, sirve de punto de partida para experimentos academicos sobre adaptacion de ASR monolingue a escenarios bilingues, aunque su acceso restringido limita la reproducibilidad.
- Accesibilidad: subtitulado automatico de contenido audiovisual para personas con discapacidad auditiva en entornos donde conviven ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (Word Error Rate) sobre conjuntos de evaluacion bilingues, ni comparaciones con el modelo base, ni resultados sobre LibriSpeech u otros corpus estandar. Tampoco se documentan mediciones de latencia o throughput del ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 0,6B en precision FP16 el peso de los parametros ronda 1,2 GB, y con overhead de activaciones y buffers de streaming es razonable esperar un consumo en el rango de 2 a 4 GB, aunque esta cifra es una estimacion y no un dato publicado.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano, el modelo deberia caber en GPUs consumer modernas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100, L4, T4).
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,6B, aunque no se confirma en la documentacion.
- Opciones de despliegue: al estar basado en NeMo, el camino natural es NVIDIA NeMo o NVIDIA Riva; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI, que no son adecuados para modelos ASR NeMo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Licencia | Acceso |
|---|---|---|---|---|---|
| Este modelo (fine-tune de danielrosehill) | ~0,6B | ingles + hebreo (code-switching) | si | nvidia-open-model-license | restringido (gated) |
| nvidia/nemotron-speech-streaming-en-0.6b | ~0,6B | ingles | si | nvidia-open-model-license | publico (modelo base) |
| Whisper large-v3 (OpenAI) | ~1,55B | multilingue (incluye hebreo) | no (procesamiento por ventanas, no streaming nativo) | MIT | publico |
| Modelos ASR de NVIDIA Riva/NeMo multilingues | variable | variable | segun configuracion | licencia NVIDIA | segun modelo |

La comparacion con Whisper large-v3 es la mas informativa para un evaluador: Whisper ofrece cobertura multilingue nativa y licencia MIT, pero no esta disenado para streaming de baja latencia, mientras que este modelo apuesta por streaming y un tamano cuatro veces menor a cambio de una cobertura de idiomas muy limitada (solo ingles y hebreo) y una licencia mas restrictiva. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion a cualquier evaluacion o despliegue automatizado.
- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste fino mejore la transcripcion de hebreo o de code-switching respecto al modelo base; el rendimiento real es desconocido.
- Riesgo de degradacion del ingles: al ajustar sobre un modelo base ingles con datos bilingues, es posible que se produzca olvido catastrofico parcial y que la calidad en ingles puro empeore respecto al checkpoint original de NVIDIA. No hay datos que lo confirmen ni lo descarten.
- Licencia: la nvidia-open-model-license impone condiciones de uso (incluidas obligaciones de atribucion y restricciones de uso aceptable) que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo MIT o Apache 2.0.
- Idiomas limitados: solo ingles y hebreo; no cubre otros idiomas ni variantes dialectales del hebreo o del ingles no representadas en los datos de ajuste.
- Sesgos y alucinaciones: como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso, con acentos no vistos o con vocabulario tecnico; no se documenta ningun analisis de sesgos por acento, genero o edad.
- Mantenimiento incierto: se trata de un fine-tune de un autor individual, sin garantias de soporte, actualizaciones o correccion de errores.
- Formato NeMo: el despliegue requiere el ecosistema NVIDIA (NeMo o Riva), lo que limita la portabilidad frente a formatos como GGUF u ONNX.
- Fecha de creacion futura en los metadatos (2026-10-18): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danielrosehill/Nemotron-Speech-Streaming-EN-0.6B-English-Hebrew-Codeswitching
- Modelo base: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Dataset de ajuste: https://huggingface.co/datasets/danielrosehill/Read-Aloud-Voice-Sentences
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- DOI asociado: https://doi.org/10.57967/hf/11107
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Framework NVIDIA NeMo: https://github.com/NVIDIA/NeMo
