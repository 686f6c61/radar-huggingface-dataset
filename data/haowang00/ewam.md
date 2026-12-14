# HaoWang00/EWAM

## Resumen

EWAM (Emergent Depth-Wise Specialization in a Unified Embodied Model) es un modelo encarnado ("embodied") unificado desarrollado por Hao Wang y un amplio equipo de coautores, descrito en el preprint arXiv 2609.39973. El modelo procesa de forma conjunta tokens de visión-lenguaje, de vídeo futuro y de acción dentro de un único Diffusion Transformer con flow matching, sin separar el sistema en módulos de percepción, predicción y control. La tesis central del trabajo es que, sin ningún diseño explícito de etapas, la corriente de acción aprende por sí sola una especialización en profundidad: las capas superficiales recuperan semántica de la instrucción y de la escena actual, las intermedias se desplazan hacia representaciones del fotograma futuro predicho y las profundas quedan dominadas por autoatención de acción para el refinamiento motor.

El modelo se construye sobre dos componentes preexistentes: el backbone de generación de vídeo Wan2.2-TI2V-5B y el codificador visión-lenguaje Qwen3-VL-2B-Instruct. EWAM no redistribuye esos pesos; publica únicamente los checkpoints entrenados en formato DeepSpeed y remite a los repositorios oficiales para configuraciones, tokenizadores, VAE y codificador T5. El repositorio ocupa 85,2 GB e incluye cuatro checkpoints: uno de preentrenamiento multiorigen (fase 1), dos para RoboTwin 2.0 (clean-to-random e in-domain) y uno para LIBERO.

Es relevante ahora porque aborda un problema abierto en robótica aprendida: cómo unificar comprensión semántica, anticipación visual y generación de acciones sin una arquitectura en cascada con etapas cableadas. Los resultados reportados en simulación son altos (98,8 % de media en LIBERO y 92,9 % en dominio en RoboTwin 2.0), y el modelo se distribuye con licencia Apache 2.0, lo que facilita su evaluación y reproducción por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer con flow matching; integra un backbone de vídeo Wan2.2-TI2V-5B y un codificador visión-lenguaje Qwen3-VL-2B-Instruct, con corriente de acción unificada |
| Parametros totales | no disponible (el backbone de 5B de Wan2.2 no se incluye en el repo; el total del sistema no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en formato DeepSpeed, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el componente Qwen3-VL-2B-Instruct aporta capacidades multilingües, pero el modelo card no declara idiomas) |
| Licencia | Apache 2.0 para pesos y código de EWAM; Wan2.2 y Qwen3-VL conservan sus licencias originales |
| Formato de pesos | Directorios estilo DeepSpeed con `mp_rank_00_model_states.pt`; los backbones deben descargarse por separado en sus formatos originales |

## Arquitectura y entrenamiento

EWAM es un Diffusion Transformer que aplica flow matching sobre tres flujos de tokens simultáneos: visión-lenguaje (procesados por el experto Qwen3-VL-2B-Instruct), vídeo futuro (generado con el backbone Wan2.2-TI2V-5B y su VAE) y acción. La innovación descrita es la especialización emergente en profundidad de la corriente de acción: capas superficiales que actúan como recuperación semántica de la instrucción y la escena, capas intermedias que se alinean con las representaciones del fotograma futuro predicho y capas profundas dominadas por autoatención de acción para el refinamiento motor. Esto sugiere que el modelo aprende de forma implícita una jerarquía percepción-antecipación-control sin supervisión por etapas.

El entrenamiento se organiza en dos fases: una fase 1 de preentrenamiento multiorigen (checkpoint `pretrain/`) y una fase 2 de ajuste fino por benchmark (RoboTwin 2.0 clean-to-random, RoboTwin 2.0 in-domain y LIBERO). El modelo card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; tampoco especifica si hubo decodificación especulativa u otras optimizaciones de inferencia. Los datos de robot real se reportan en el informe técnico para plataformas Franka, Dobot y Unitree G1-D.

## Capacidades

- Comprensión visión-lenguaje: interpreta instrucciones en lenguaje natural junto con la observación visual actual de la escena.
- Anticipación visual: genera representaciones de fotogramas futuros como paso intermedio hacia la acción.
- Generación de acciones motoras: produce secuencias de acción para control robótico en un único flujo de difusión.
- Razonamiento multi-paso implícito: la especialización en profundidad sugiere un procesamiento jerárquico semántica → predicción → control, sin módulos separados.
- Manipulación robótica en simulación: evaluado en RoboTwin 2.0 y LIBERO con tasas de éxito altas.
- Transferencia a robots reales: resultados reportados en Franka, Dobot y Unitree G1-D en el informe técnico.
- Tool calling / function calling: no disponible.
- Capacidades de agente autónomo general: no disponible.
- Capacidades multilingües: no disponibles (dependen del componente Qwen3-VL-2B-Instruct, no declaradas para EWAM).
- Modo de razonamiento explícito (thinking) o audio: no disponible.

## Casos de uso

- Manipulación robótica de laboratorio en LIBERO: el checkpoint `libero/` permite reproducir y comparar políticas sobre las suites Spatial, Object, Goal y Long, con una media reportada del 98,8 %, lo que lo hace adecuado como línea base fuerte para investigación en manipulación.
- Evaluación de robustez en RoboTwin 2.0: los checkpoints `robotwin-c2r/` y `robotwin-indomain/` permiten medir la degradación al pasar de escenas limpias a aleatorizadas (77,2 % en C2C/C2R frente a 92,9 % en dominio), útil para estudiar generalización visual.
- Investigación en modelos encarnados unificados: sirve para estudiar la especialización emergente en profundidad de la corriente de acción, comparando capas superficiales, intermedias y profundas frente a arquitecturas en cascada.
- Preentrenamiento y ajuste fino propio: el checkpoint `pretrain/` está pensado como inicialización para una fase 2 con datos propios de un laboratorio, lo que permite adaptar el modelo a un robot o conjunto de tareas distinto.
- Predicción visual como señal auxiliar: al integrar un backbone de vídeo Wan2.2, el modelo puede emplearse para estudiar cómo la anticipación de fotogramas futuros mejora la planificación motora en entornos con oclusión.
- Prototipado en robots reales de bajo coste: los resultados en Franka, Dobot y Unitree G1-D sugieren su uso para validar políticas entrenadas en simulación antes de desplegar en hardware real.
- Docencia y reproducción académica: al publicarse pesos y código con Apache 2.0 y depender de backbones abiertos (Wan2.2 y Qwen3-VL), es viable montar prácticas de robótica aprendida sobre infraestructura de laboratorio.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Tasa de exito (%) |
|---|---|---|
| RoboTwin 2.0 | Clean-to-random (C2C / C2R / media) | 82,2 / 72,1 / 77,2 |
| RoboTwin 2.0 | In-domain (Clean / Randomized / media) | 93,0 / 92,8 / 92,9 |
| LIBERO | Spatial / Object / Goal / Long / media | 98,6 / 99,8 / 98,6 / 98,2 / 98,8 |

No se han publicado en la información disponible resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) ni comparaciones numéricas directas con otros modelos encarnados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 85,2 GB y el sistema combina un backbone de vídeo de 5B con un codificador visión-lenguaje de 2B, por lo que se requiere hardware de gama alta; no se publican cifras de VRAM por checkpoint.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño y el uso de DeepSpeed se presume necesaria al menos una GPU de datacenter (A100/H100), pero no se confirma.
- ¿Cabe en GPU de consumo? No disponible; no se documentan configuraciones para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: los checkpoints se distribuyen como directorios DeepSpeed (`mp_rank_00_model_states.pt`), lo que implica despliegue con DeepSpeed o el código oficial del repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay variantes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EWAM | no disponible (backbones 5B + 2B) | no disponible | LIBERO 98,8 %; RoboTwin 2.0 92,9 % (in-domain) | Apache 2.0 (backbones con sus licencias) | Pesos EWAM en HF; backbones por separado |
| Wan2.2-TI2V-5B | 5B (backbone de vídeo) | no disponible | no disponible | licencia original de Wan | Hugging Face (Wan-AI) |
| Qwen3-VL-2B-Instruct | 2B (codificador V-L) | no disponible | no disponible | licencia original de Qwen | Hugging Face (Qwen) |

No se dispone en la información proporcionada de otros modelos encarnados unificados (por ejemplo, políticas visión-lenguaje-acción comparables) con datos verificables para establecer una comparación numérica; por tanto, la comparativa con alternativas de la misma categoría se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al depender de Qwen3-VL y Wan2.2, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no evaluado; en el contexto de vídeo futuro y acción, el riesgo se traduce en predicciones visuales o trayectorias motoras plausibles pero incorrectas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se declaran, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- Degradación por aleatorización: la caída de 92,9 % a 77,2 % en RoboTwin 2.0 al pasar de dominio a clean-to-random indica sensibilidad a cambios visuales y de escena.
- Restricciones de licencia: EWAM es Apache 2.0, pero Wan2.2 y Qwen3-VL conservan sus licencias originales, que deben revisarse antes de uso comercial; el uso comercial del sistema completo queda condicionado por ambos componentes.
- Dependencia de backbones externos: los pesos publicados no incluyen el backbone; sin descargar Wan2.2-TI2V-5B y Qwen3-VL-2B-Instruct el modelo no es funcional.
- Formato de despliegue: la distribución en directorios DeepSpeed sin cuantizaciones limita el despliegue en entornos ligeros y exige infraestructura de inferencia específica.
- Validación en robot real: los resultados en Franka, Dobot y Unitree G1-D se remiten al informe técnico y no se detallan numéricamente en la model card.
- Madurez: repositorio con 0 descargas y 1 like en el momento de la consulta; no hay pipeline declarado ni variantes comunitarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaoWang00/EWAM
- Página del proyecto: https://wanghao00pro.github.io/EWAM-project/
- Paper (arXiv): https://arxiv.org/abs/2609.39973
- Código: https://github.com/Wanghao00pro/EWAM
- Backbone de vídeo Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Codificador visión-lenguaje Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
