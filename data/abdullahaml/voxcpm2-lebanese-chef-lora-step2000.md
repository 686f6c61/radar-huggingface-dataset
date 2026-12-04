# abdullahaml/VoxCPM2-lebanese-chef-lora-step2000

## Resumen

VoxCPM2-lebanese-chef-lora-step2000 es un adaptador LoRA para el modelo de sintesis de voz openbmb/VoxCPM2, especializado en arabe libanes mediante fine-tuning sobre 8,893 horas de audio extraido de videos de cocina. Lo publica el usuario abdullahaml bajo licencia Apache 2.0 y no es un modelo autonomo: requiere cargar el checkpoint base VoxCPM2 para funcionar. Su relevancia radica en que demuestra un flujo de adaptacion de dominio y dialecto sobre un TTS generativo con un presupuesto de entrenamiento acotado (2000 pasos de un maximo de 6400) y un pico de memoria de 72,83 GB.

El adaptador emplea LoRA con rango 64 y alpha 64 aplicado simultaneamente a las capas del language model y del DiT (diffusion transformer) del modelo base. En el paso 2000 alcanza una perdida de validacion de 0,931229, ligeramente por encima del mejor valor de la ejecucion (0,904025 en el paso 1000), lo que sugiere un inicio de sobreajuste o una meseta temprana. El conjunto de validacion es pequeno (200 clips, 0,866 horas), por lo que la senal de generalizacion es limitada.

El repositorio ocupa 0,2 GB e incluye pesos safetensors del adaptador, configuracion de entrenamiento, curvas de TensorBoard, muestras de audio generadas y un clip de referencia del mismo hablante. Es un artefacto de investigacion y experimentacion mas que un producto listo para produccion: cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre VoxCPM2 (language model + DiT, text-to-speech generativo) |
| Parametros totales | no disponible (adaptador LoRA; r=64, alpha=64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe libanes (fine-tuning); el base VoxCPM2 soporta otros idiomas, no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (lora_weights.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre VoxCPM2, un TTS generativo que combina un language model con un DiT (diffusion transformer) para sintesis de audio. El fine-tuning usa LoRA con rango 64 y alpha 64 sobre ambos componentes (LM y DiT), con batch de 10 y acumulacion 1, max_batch_tokens de 5120 y un maximo planificado de 6400 pasos. El checkpoint publicado corresponde al paso 2000. El dataset consta de 2000 clips de entrenamiento (8,893 horas) y 200 de evaluacion (0,866 horas), extraidos de videos de cocina en arabe libanes; 600 filas de entrenamiento incluyen audio de referencia (ref_audio) para condicionamiento de voz. El pico de VRAM durante el entrenamiento fue de 72,83 GB, lo que indica que el proceso se ejecuto en hardware de clase A100/H100 de 80 GB.

No se documentan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. La innovacion principal es la adaptacion de dialecto y dominio (cocina) mediante LoRA de bajo rango sobre un TTS generativo, con separacion explicita entre pesos del adaptador y estados del optimizador (excluidos intencionadamente para reducir el tamano del repo). El clip reference.wav permite condicionar la generacion a una voz concreta del mismo hablante.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe libanes, con especializacion en vocabulario y prosodia de contenido culinario.
- Condicionamiento por audio de referencia (reference_wav_path) para preservar timbre y estilo de un hablante.
- Control de calidad de generacion mediante cfg_value (clasifier-free guidance) e inference_timesteps; el ejemplo de la model card usa cfg_value=2.0 y 10 pasos de inferencia.
- Salida de audio a 48 kHz (segun el ejemplo de uso con soundfile).
- Generacion por lotes mediante el script generate-sample.py (--num-samples).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto de la referencia, ni razonamiento multi-paso.

## Casos de uso

- Generacion de voces para recetas y contenido culinario en arabe libanes: el adaptador esta entrenado sobre 8,893 horas de videos de cocina, por lo que reproduce terminologia, entonacion y ritmo propios de ese dominio con mayor fidelidad que el modelo base.
- Doblaje y localizacion de videos de cocina: permite sintetizar narraciones con una voz de referencia concreta (reference.wav) para mantener coherencia de hablante a lo largo de una serie.
- Prototipado de asistentes de voz regionales: util para evaluar la calidad de un TTS en dialecto libanes antes de invertir en un modelo dedicado, cargando el adaptador sobre VoxCPM2 con pocas lineas de Python.
- Investigacion en adaptacion de dialecto: sirve como punto de partida reproducible (config, curvas, logs y muestras incluidas) para estudiar el efecto del rango LoRA y del numero de pasos en TTS arabe.
- Generacion de audiolibros o podcasts de tematica gastronomica: el condicionamiento por referencia permite fijar una voz estable en textos largos, aunque la longitud de contexto no esta documentada.
- Pruebas de calidad y evaluacion subjetiva: las muestras en samples/ y las metricas en reports/ permiten comparar el paso 2000 con el paso 1000 (mejor perdida de validacion) antes de decidir que checkpoint desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER, MCD, etc.) en la informacion disponible. La unica metrica reportada es la perdida de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion en paso 2000 | 0,931229 |
| Mejor perdida de validacion de la ejecucion | 0,904025 (paso 1000) |
| Pasos maximos planificados | 6400 |
| Pico de VRAM en entrenamiento | 72,83 GB |

## Requisitos de hardware

- Inferencia: requiere cargar el modelo base openbmb/VoxCPM2 ademas del adaptador (0,2 GB). La VRAM total depende del checkpoint base, cuyo tamano no se detalla en la informacion disponible.
- Entrenamiento: pico de 72,83 GB de VRAM, lo que exige GPU de clase A100 80 GB o H100 80 GB; no cabe en GPUs de consumo.
- GPU de consumo: no se puede confirmar que la inferencia quepa en RTX 4090 u otras GPUs consumer, ya que falta el dato de tamano del modelo base y de las cuantizaciones soportadas.
- Despliegue: la libreria voxcpm (VoxCPM.from_pretrained) con lora_config y lora_weights_path; el ejemplo oficial usa load_denoiser=False y optimize=False.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-lebanese-chef-lora-step2000 | LoRA sobre VoxCPM2 (TTS) | no disponible (r=64) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| openbmb/VoxCPM2 | TTS base | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas TTS arabes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint openbmb/VoxCPM2 el adaptador no genera audio.
- El paso 2000 presenta peor perdida de validacion (0,931229) que el paso 1000 (0,904025); puede indicar sobreajuste y conviene evaluar ambos checkpoints.
- Conjunto de validacion muy reducido (200 clips, 0,866 horas), lo que limita la fiabilidad de las metricas de generalizacion.
- Dominio estrecho: entrenado solo con videos de cocina en arabe libanes; el rendimiento fuera de ese registro o dialecto es incierto.
- Riesgo de alucinacion acustica y artefactos en textos fuera de distribucion, sin benchmarks objetivos que lo cuantifiquen.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base VoxCPM2, no detallada aqui.
- El repositorio excluye estados del optimizador, por lo que no es reanudable para entrenamiento sin regenerarlos.
- No se documentan sesgos especificos, cobertura multilingue ni limites de longitud de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullahaml/VoxCPM2-lebanese-chef-lora-step2000
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
