# gamamima/whisper-small-kikamba_lora_adapter_v17

## Resumen

El modelo `gamamima/whisper-small-kikamba_lora_adapter_v17` es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base `openai/whisper-small` de OpenAI, especializado en reconocimiento automatico del habla (ASR) para el idioma kikamba, una lengua bantu hablada principalmente en Kenia. Lo desarrolla el usuario de Hugging Face `gamamima` y se distribuye bajo licencia MIT. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de bajo rango que deben cargarse junto al modelo base mediante la libreria PEFT.

El adaptador resuelve un problema concreto: Whisper, pese a su cobertura multilingue, no incluye el kikamba entre sus idiomas soportados de forma nativa. El ajuste fino con LoRA permite especializar el modelo base para esta lengua con un coste computacional y de almacenamiento reducido (el repositorio ocupa aproximadamente 0,1 GB, frente a los cientos de MB o GB de un modelo completo). El entrenamiento se realizo sobre el subconjunto `Digital-Divide-Data/Kamba-ASR-Data-Subset-484H`.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no hay datos de benchmarks, no se especifican hiperparametros de entrenamiento, no se detalla la composicion exacta del dataset ni el rendimiento obtenido. Es un artefacto de investigacion de nicho, orientado a la transcripcion de audio en kikamba, y debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) con adaptador LoRA |
| Parametros totales | No disponible (modelo base Whisper small: ~244 M; el adaptador LoRA anade un subconjunto de parametros entrenables no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small procesa audio en ventanas de 30 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kikamba (unico idioma declarado) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-small`, un modelo de tipo transformer encoder-decoder disenado para ASR. Whisper small cuenta con aproximadamente 244 millones de parametros y procesa audio en segmentos de 30 segundos, generando transcripciones token a token. La tecnica LoRA introduce matrices de descomposicion de bajo rango en determinadas capas del modelo base, de modo que solo esos pesos adicionales se entrenan y se guardan, mientras el resto del modelo permanece congelado.

El entrenamiento se realizo sobre el dataset `Digital-Divide-Data/Kamba-ASR-Data-Subset-484H`, un subconjunto de datos ASR en kikamba. No se especifican en la model card el numero de tokens, las horas de audio, la composicion del dataset, los hiperparametros de entrenamiento (rango LoRA, alpha, tasa de aprendizaje, epocas) ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se indica si hubo etapas de alineacion o refinamiento posteriores. Esta ausencia de informacion impide reproducir el entrenamiento o evaluar su calidad de forma independiente.

## Capacidades

- Reconocimiento automatico del habla (ASR) en kikamba: transcribe audio a texto en esta lengua bantu.
- Especializacion linguistica: adapta un modelo base multilingue a un idioma no cubierto de forma nativa por Whisper.
- Integracion con el ecosistema transformers y PEFT: puede cargarse junto al modelo base mediante `PeftModel`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.
- No se declaran capacidades de traduccion, diarizacion de hablantes, tool calling, agentes, vision, audio generation ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y entrevistas en kikamba: el adaptador permite convertir grabaciones de audio en texto para documentacion comunitaria, periodismo local o investigacion linguistica, usando el modelo base Whisper small junto al adaptador.
- Subtitulado de contenido audiovisual en kikamba: util para productores de video que necesiten subtitulos en esta lengua, aunque la calidad debe validarse manualmente dado que no hay benchmarks publicados.
- Digitalizacion de archivos orales: transcripcion de grabaciones historicas o etnograficas en kikamba para su preservacion y busqueda textual.
- Asistentes de voz para servicios publicos locales: integracion en aplicaciones de atencion ciudadana en regiones de Kenia donde se habla kikamba, siempre con supervision humana.
- Investigacion en ASR de bajos recursos: el adaptador sirve como punto de partida para experimentos de ajuste fino LoRA en lenguas africanas con pocos datos, dado su bajo coste de almacenamiento (0,1 GB).
- Evaluacion comparativa de tecnicas LoRA: util como referencia en estudios sobre adaptacion eficiente de modelos de voz a idiomas de bajos recursos.
- Prototipado rapido en entornos con recursos limitados: al requerir solo el modelo base Whisper small (~244 M de parametros) mas un adaptador ligero, puede ejecutarse en hardware modesto para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de word error rate (WER), character error rate (CER), ni comparaciones con otros sistemas ASR para kikamba.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Whisper small en precision fp16 requiere aproximadamente 0,5 GB de VRAM; el adaptador LoRA anade una cantidad marginal (el repositorio completo ocupa 0,1 GB). En fp32, el modelo base ronda 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar el modelo sin problemas. Para despliegues en servidor, una T4 o A10 es mas que suficiente; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: transformers con PEFT (cargando el modelo base y el adaptador), y potencialmente llama.cpp u Ollama no aplican directamente porque Whisper no es un modelo de texto puro; para ASR se usaria el pipeline de transformers, WhisperX o Faster-Whisper (aunque la conversion del adaptador a estos formatos no esta documentada). La etiqueta `endpoints_compatible` indica soporte para Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gamamima/whisper-small-kikamba_lora_adapter_v17 | Adaptador LoRA sobre ~244 M | Ventanas de 30 s de audio | Kikamba | MIT | Hugging Face |
| openai/whisper-small | ~244 M | Ventanas de 30 s de audio | ~99 idiomas (sin kikamba nativo) | MIT | Hugging Face |
| gamamima/whisper_finetuned_kikamba | ~244 M (modelo fusionado) | Ventanas de 30 s de audio | Kikamba | No especificada en la informacion disponible | Hugging Face |
| Modelos ASR multilingues genericos (p. ej. MMS de Meta) | Variable | Variable | Cientos de idiomas | Variable | Hugging Face |

La comparacion con alternativas se limita a lo declarado en la model card. No hay datos de rendimiento que permitan una comparacion cuantitativa con otros sistemas ASR para kikamba.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay metricas de WER ni CER publicadas, por lo que se desconoce la calidad real de las transcripciones.
- Dataset de entrenamiento poco documentado: solo se conoce el nombre del subconjunto (`Kamba-ASR-Data-Subset-484H`), sin detalles sobre horas de audio, hablantes, dominios o calidad de las transcripciones.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible pero incorrecto en segmentos de audio ruidosos o silenciosos; este riesgo se acentua en lenguas de bajos recursos.
- Sesgos desconocidos: no se documenta la diversidad de hablantes (genero, edad, dialecto, acento) del dataset, lo que puede limitar la generalizacion.
- Limitacion de alcance: el adaptador solo cubre kikamba; no es un modelo multilingue ni traduce.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el modelo base Whisper small tambien es MIT, por lo que no hay conflicto conocido; aun asi, conviene verificar las condiciones del dataset de entrenamiento, que no se detallan.
- Versionado: el sufijo `v17` sugiere multiples iteraciones; no hay changelog ni garantia de que esta version sea la mejor.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Uso en produccion no recomendado sin evaluacion previa: al no haber metricas ni documentacion de entrenamiento, es imprescindible realizar una evaluacion propia con datos representativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gamamima/whisper-small-kikamba_lora_adapter_v17
- Modelo base: https://huggingface.co/openai/whisper-small
- Modelo fusionado alternativo: https://huggingface.co/gamamima/whisper_finetuned_kikamba
- Dataset de entrenamiento: https://huggingface.co/datasets/Digital-Divide-Data/Kamba-ASR-Data-Subset-484H
- Libreria PEFT: https://huggingface.co/docs/peft
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Paper de LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
