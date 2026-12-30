# gougocoffee/MiMo-V2.6-Pro-MOPD

## Resumen

MiMo-V2.6-Pro-MOPD es un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado en el ecosistema Xiaomi MiMo, publicado en Hugging Face por el usuario gougocoffee. El checkpoint corresponde a la etapa MOPD (Mezcla de Destilación On-Policy) aplicada sobre MiMo-V2.6-Pro-RL, que destila varios profesores especializados en dominios concretos (desarrollo de juegos de largo horizonte, investigación científica, inteligencia encarnada) hacia un único modelo estudiante. Es relevante ahora porque mitiga un fallo específico de los agentes basados en tool calling: la repetición de llamadas a herramientas que aparentan actividad sin progreso real.

El modelo está diseñado para tareas de generación de texto, razonamiento, visión, vídeo y audio, con una ventana de contexto de 1 millón de tokens. Su arquitectura combina una columna vertebral de atención híbrida (SWA y GA) con codificadores multimodales (MiMo ViT para visión y un AudioTokenizer para audio) y un módulo de predicción multi-token de 5 capas para decodificación especulativa.

Según la model card, el checkpoint reporta 1.02 billones (1,02T) de parámetros totales con 42.000 millones (42B) activos. No obstante, el recuento de parámetros no está verificado, el tamaño del repositorio es de 573,5 GB y el modelo usa código personalizado, lo que exige revisar la ficha original antes de llevar a producción o asumir cifras de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (Mixture of Experts); backbone híbrido SWA/GA |
| Parametros totales | 1.02T según la model card (no verificado) |
| Parametros activos | 42B según la model card |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8-bit, FP8 (etiquetas del repo; no se detallan esquemas por módulo) |
| Idiomas soportados | Ingles, chino |
| Licencia | MIT |
| Formato de pesos | safetensors; requiere código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La columna vertebral es un transformer MoE híbrido con 70 capas (60 de ventana deslizante SWA y 10 de atención global GA), tamaño oculto de 6144 y cabeceras Q/KV de 128/8 para SWA y de 128/8 para GA (los datos de la card se cortan en GA). La modalidad visual la aporta un MiMo ViT de 681 millones de parámetros con 28 capas (24 SWA y 4 full), y la modalidad de audio se compone de un AudioTokenizer de 308 millones más un codificador de parches de audio de 127 millones. Además incluye MTP (Multi-Token Prediction) implementado como un decodificador especulativo de 5 capas, orientado a acelerar la generación por decodificación especulativa. No se ha facilitado en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

El entrenamiento MOPD2 combina tres flujos de destilación on-policy sobre un estudiante único: MOPD estándar (profesores mixRL que supervisan rollouts autónomos completos), Teacher-Prefix OPD (prefijos tomados de rollouts del profesor) y SFT-Prefix OPD (prefijos de demostraciones SFT para tareas abiertas donde la recompensa es difícil de verificar). Los profesores pertenecen a dos familias: mixRL (entrenados con tareas verificables) y SFT (demostraciones sintéticas). El blog técnico indica que la mitigación de repetición de llamadas a herramientas se logra con una ejecución corta de un profesor especializado que converge rápido y se integra en la pasada normal de MOPD. La información disponible no detalla el uso de RLHF o DPO específicos para este checkpoint.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y código (capacidades heredadas de la línea MiMo-V2.6).
- Comprensión de imágenes mediante MiMo ViT (visión-lenguaje).
- Comprensión de vídeo y de audio mediante codificadores multimodales dedicados.
- Procesamiento de contexto largo de hasta 1 millón de tokens.
- Soporte de tool calling y de agentes con razonamiento multi-paso.
- Mecanismo MTP de decodificación especulativa que reduce latencia en inferencia.
- Capacidad mejorada para evitar la repetición de llamadas a herramientas en entornos agénticos.

## Casos de uso

- Agentes de automatización en producción: el modelo puede orquestar cadenas de llamadas a APIs y herramientas en las que la repetición de tool calls era un fallo documentado; el checkpoint MOPD está entrenado para reducir esa tasa de repetición. Encaja en flujos con muchas herramientas externas, porque la mitigación está integrada en el entrenamiento.
- Atención al cliente con contexto largo: con 1M tokens de ventana, un asistente puede mantener historiales extensos de conversaciones multi-turno con documentos de referencia asociados sin truncar, algo útil en soporte técnico y banca.
- Análisis de vídeo para operaciones industriales: el codificador visual de 681M permite comprender flujos de vídeo en tareas de inspección, con la ventana de contexto larga como soporte para secuencias extensas.
- Procesamiento de audio y transcripción estructurada: la combinación AudioTokenizer de 308M y codificador de parches de 127M habilita análisis de reuniones, llamadas o notas de voz dentro de la misma pila multimodal.
- Investigación científica asistida: la card indica que los profesores MOPD cubren dominios como investigación científica, de modo que el modelo puede usarse en revisión de literatura, generación de hipótesis y redacción técnica; cualquier uso será asistivo, no autónomo.
- Desarrollo de juegos con horizonte largo: los profesores específicos de game development apuntan a tareas de planificación prolongada que el modelo puede usar para prototipado de guiones de juego, diseño de mecánicas o generación de código de gameplay.
- Asistencia a la programación agéntica: con soporte de tool calling y decodificación especulativa MTP, el modelo puede integrarse en entornos tipo IDE o CI/CD donde sea necesario reducir la latencia de generación, aunque el tamaño de 1.02T implica infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una figura de tasa de repetición de llamadas a herramientas por nivel de contexto y arnés de agente, pero no ofrece valores numéricos de MMLU, HumanEval, GSM8K ni de otras pruebas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 1.02T de parámetros totales según la card, la inferencia en 8-bit o FP8 requeriría cientos de GB de memoria, muy por encima de cualquier GPU de consumo; esto es una estimación de orden de magnitud, no un dato del autor.
- GPU recomendadas: no disponible. Para un modelo de este tamaño se esperaría un clúster multi-nodo con GPUs de centro de datos (H100, H200 o A100 de 80 GB), pero la información no especifica requisitos.
- ¿Cabe en GPU de consumo?: la información no lo afirma; por el número de parámetros reportado, no es esperable que quepa en una RTX 4090 o similares sin cuantización agresiva y en un entorno multi-GPU, y no hay datos verificados para confirmarlo.
- Opciones de despliegue: `transformers` con `custom_code` (formato safetensors); no se han referenciado configuraciones específicas para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La única referencia de optimización es la decodificación especulativa por MTP de 5 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Estado |
|---|---|---|---|---|---|
| MiMo-V2.6-Pro-MOPD (este) | 1.02T totales / 42B activos (no verificado) | 1M tokens | Texto, imagen, vídeo, audio | MIT | Publicado |
| MiMo-V2.6-Pro-RL | No disponible en la información | No disponible | No disponible | No disponible | Publicado (checkpoint base) |
| MiMo-V2.6-Flash-RL | No disponible | No disponible | No disponible | No disponible | Publicado |
| MiMo-V2.6-Flash-MOPD | No disponible | No disponible | No disponible | No disponible | Publicado |

La información proporcionada no incluye detalles de otros modelos comparables fuera de la propia familia MiMo-V2.6; por tanto, los parámetros, contexto y rendimiento de las alternativas quedan como no disponibles. No se dan datos de otros modelos abiertos de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado información sobre sesgos en la documentación disponible.
- Riesgo de alucinación: el modelo es de tipo generativo y la card no aporta tasas de alucinación medidas; conviene tratar como no verificables sus salidas en tareas abiertas.
- Repetición de llamadas a herramientas: era el motivo principal del desarrollo de este checkpoint; la mitigación se demuestra en la figura de la card, pero no hay cifras cerradas en el texto disponible para evaluar cuánto reduce la tasa.
- Limitaciones de idioma: solo inglés y chino declarados; no hay evaluación de calidad en castellano ni en otras lenguas.
- Recuento de parámetros no verificado: el propio repositorio advierte que el recuento no está verificado, por lo que el tamaño y los requisitos de memoria son orientativos hasta revisar los safetensors.
- Código personalizado: el repo etiqueta `custom_code`, lo que obliga a ejecutar código del autor al cargar el modelo; conviene auditar ese código antes de usarlo en producción.
- Licencia MIT: permisiva para uso comercial, pero al ser un modelo derivado de otros checkpoints conviene confirmar que los términos de los evitamientos aguas arriba son compatibles con uso comercial.
- Tamaño de repositorio de 573,5 GB: la descarga y el almacenamiento requieren planificación de infraestructura.
- Al ser un modelo de parámetros masivos, el despliegue en entornos con recursos limitados no es práctico y debe integrarse con infraestructura dedicada.

## Enlaces

- Ficha en Hugging Face (repositorio indicado): https://huggingface.co/gougocoffee/MiMo-V2.6-Pro-MOPD
- Ficha del checkpoint base XiaomiMiMo/MiMo-V2.6-Pro-RL: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Ficha original XiaomiMiMo/MiMo-V2.6-Pro-MOPD: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD
- Informe técnico (PDF): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Blog de Xiaomi MiMo sobre MiMo-V2.6: https://mimo.xiaomi.com/mimo-v2-6
- Blog técnico sobre repetición de llamadas a herramientas: https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition
- Plataforma API de Xiaomi MiMo: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Discord de la comunidad: https://discord.gg/kKC2kNnQEX
- Telegram de la comunidad: https://t.me/+3T-I0pekOVIyNDBl
- Reddit de la comunidad: https://www.reddit.com/r/XiaomiMiMo_Official/
- ModelScope (MiMo-V2.6-Pro-MOPD): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-MOPD
- ModelScope (MiMo-V2.6-Pro-RL): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-RL
- ModelScope (MiMo-V2.6-Flash-RL): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Flash-RL
- ModelScope (MiMo-V2.6-Flash-MOPD): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
