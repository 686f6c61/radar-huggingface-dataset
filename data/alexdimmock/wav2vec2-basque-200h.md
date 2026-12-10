# alexdimmock/wav2vec2-basque-200h

## Resumen

wav2vec2-basque-200h es un modelo de reconocimiento automático del habla (ASR) publicado en Hugging Face por el usuario alexdimmock, construido sobre la arquitectura wav2vec2 de Meta AI (paper arXiv:1910.09700). El nombre del repositorio indica un ajuste fino orientado al euskera (vasco) a partir de aproximadamente 200 horas de audio, aunque la model card no documenta ni el dataset, ni el procedimiento de entrenamiento, ni los resultados de evaluación.

El modelo cuenta con 315.472.545 parámetros en formato safetensors, lo que corresponde a la configuración base de wav2vec2 (un extractor convolucional de características más un transformer de 12 capas). El repositorio ocupa 138,8 GB, un tamaño desproporcionado para el número de parámetros, lo que sugiere la presencia de múltiples checkpoints intermedios o artefactos de entrenamiento además de los pesos finales.

La relevancia del modelo es limitada y muy específica: el euskera es una lengua de bajos recursos con pocos sistemas ASR públicos, de modo que cualquier checkpoint ajustado en este idioma tiene valor potencial para investigación y para prototipos de transcripción. Sin embargo, la ausencia total de documentación, licencia declarada y métricas hace que no sea apto para producción sin una evaluación previa por parte del usuario. El modelo apenas registra 14 descargas y ningún "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (CNN de extracción de características + transformer encoder) |
| Parametros totales | 315.472.545 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (wav2vec2 procesa audio en ventanas; el límite práctico depende de la implementación, típicamente segmentos de unos 10-30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización dinámica de PyTorch, pero no documentada por el autor) |
| Idiomas soportados | euskera (inferido del nombre del repositorio; no declarado en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es wav2vec2, un modelo auto-supervisado para audio que combina un extractor convolucional de características (que convierte la forma de onda cruda en representaciones latentes) con un transformer encoder que modela el contexto temporal. En su configuración base, el modelo tiene 12 capas, dimensión oculta de 768 y 12 cabezas de atención, lo que concuerda con los 315 millones de parámetros observados. Para ASR se añade una cabeza de clasificación CTC sobre el vocabulario de caracteres o subpalabras del idioma.

No hay información sobre el entrenamiento: la model card es la plantilla automática de Hugging Face con todos los campos marcados como "[More Information Needed]". Se desconoce el dataset de audio utilizado (el nombre sugiere unas 200 horas de euskera), si hubo preentrenamiento multilingüe previo, el número de épocas, la precisión numérica empleada, el vocabulario de salida o si se aplicaron técnicas de aumento de datos. Tampoco se documenta ninguna innovación técnica adicional más allá de las propias de wav2vec2 (aprendizaje contrastivo con cuantización de representaciones en la fase de preentrenamiento y ajuste fino con CTC en la fase supervisada).

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en euskera, presumiblemente.
- Salida basada en CTC, lo que permite alineamientos a nivel de frame y transcripción sin modelo de lenguaje externo.
- Procesamiento de audio en formato de forma de onda raw a 16 kHz, tal como espera el procesador wav2vec2.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta capacidad multilingüe; el nombre del repositorio apunta a un modelo monolingüe en euskera.
- No dispone de modo de razonamiento, visión, audio generativo ni etiquetas think.
- No se documenta puntuación, diarización ni normalización de texto en la salida.

## Casos de uso

- Transcripción de entrevistas y corpus orales en euskera: el modelo puede convertir grabaciones de campo en texto para proyectos de lingüística y archivo, siempre que se valide la tasa de error sobre el dominio concreto antes de confiar en la salida.
- Subtitulado de vídeo en euskera: integrado en un pipeline con ffmpeg y el pipeline de transformers, permite generar subtítulos preliminares que después se revisan manualmente; es adecuado por su carácter monolingüe y su coste de inferencia bajo.
- Prototipos de asistentes de voz para euskera: sirve como componente ASR en un sistema de comandos o dictado, dado su tamaño contenido (315 M de parámetros) que permite ejecución en CPU con latencia aceptable para audio corto.
- Investigación en ASR de bajos recursos: al ser uno de los pocos checkpoints públicos ajustados en euskera, resulta útil como línea base para comparar técnicas de adaptación, aumento de datos o decodificación con modelos de lenguaje.
- Generación de datasets pseudo-etiquetados: se puede usar para transcribir grandes volúmenes de audio en euskera y filtrar después por confianza CTC, creando corpus de entrenamiento para modelos posteriores.
- Accesibilidad y documentación administrativa: transcripción de actas, sesiones parlamentarias o consultas ciudadanas en euskera para su posterior indexación y búsqueda, con revisión humana obligatoria por la falta de métricas publicadas.
- Evaluación comparativa de decodificadores: su salida CTC permite experimentar con decodificación greedy, beam search y shallow fusion con modelos de lenguaje en euskera para medir la ganancia de WER.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, CER ni comparaciones con otros sistemas, y no se ha identificado ningún informe externo asociado al repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB para los pesos (315 M de parámetros × 4 bytes), más activaciones y memoria del procesador de audio; en la práctica, entre 2 y 3 GB.
- VRAM estimada en fp16 o bf16: alrededor de 0,7 GB para los pesos, con un total práctico inferior a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente (RTX 3050, RTX 3060, T4, L4). Para procesamiento por lotes de audio largo, una A10G o L4 ofrece mejor throughput.
- Cabe holgadamente en GPU de consumo: RTX 2060, RTX 3060, RTX 4060, e incluso en iGPU con suficiente memoria compartida para audio corto.
- Ejecución en CPU: viable para transcripciones de audio de pocos segundos; el cuello de botella es el extractor convolucional sobre la forma de onda.
- Opciones de despliegue: pipeline de transformers con `Wav2Vec2ForCTC`, servidor de inferencia de Hugging Face (TGI no soporta ASR de forma nativa), ONNX Runtime para exportación, o TorchScript. No se dispone de conversión GGUF oficial ni de soporte documentado en llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexdimmock/wav2vec2-basque-200h | 315 M | no disponible | euskera (inferido) | no disponible | Hugging Face, 14 descargas |
| facebook/wav2vec2-base-960h | 95 M | segmentos de audio cortos | inglés | Apache 2.0 | Hugging Face, ampliamente usado |
| facebook/wav2vec2-large-xlsr-53 | 317 M | segmentos de audio cortos | multilingüe (53 idiomas, euskera no confirmado) | Apache 2.0 | Hugging Face, muy usado |
| openai/whisper-small | 244 M | 30 s por ventana | multilingüe (incluye euskera de forma limitada) | MIT | Hugging Face, ecosistema amplio |

La comparación es aproximada: no existen métricas públicas del modelo de euskera que permitan contrastar calidad. Frente a wav2vec2-large-xlsr-53, el modelo aquí descrito comparte tamaño pero carece de documentación y licencia explícita. Frente a Whisper, la diferencia principal es el paradigma (CTC frente a encoder-decoder) y la disponibilidad de ecosistema y garantías legales.

## Limitaciones y advertencias

- La model card está generada automáticamente y no contiene información sobre datos, entrenamiento ni evaluación; no es posible verificar la calidad del ajuste en euskera.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; en la práctica, esto bloquea su adopción en productos sin contacto previo con el autor.
- No se documentan sesgos; al ser un modelo de ASR, es previsible que herede los sesgos acústicos y demográficos del corpus de entrenamiento (acentos, género, edad, calidad de grabación), pero no hay análisis disponible.
- Riesgo de alucinación en la transcripción: los modelos CTC pueden producir salidas incoherentes en audio con ruido, música o silencios largos; sin métricas de WER no se puede acotar este riesgo.
- El tamaño del repositorio (138,8 GB) frente al de los pesos (aproximadamente 1,3 GB en fp32) sugiere checkpoints intermedios y artefactos; conviene revisar la rama y los archivos antes de descargar.
- No hay garantía de soporte de puntuación, mayúsculas ni normalización en la salida, lo que exige postprocesado para texto legible.
- El idioma no está declarado formalmente; la etiqueta de euskera procede únicamente del nombre del repositorio.
- Las 14 descargas y la ausencia de validación comunitaria implican que el modelo no ha sido auditado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexdimmock/wav2vec2-basque-200h
- Paper de wav2vec2 (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Repositorio de referencia de wav2vec2 en fairseq: https://github.com/facebookresearch/fairseq/tree/main/examples/wav2vec
- Documentación de Wav2Vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Calculadora de impacto ambiental citada en la model card: https://ml2co2.github.io/impact
- Paper de Lacoste et al. (2019) sobre impacto ambiental: https://arxiv.org/abs/1910.09700
