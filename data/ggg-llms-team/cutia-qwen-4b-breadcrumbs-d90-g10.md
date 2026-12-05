# ggg-llms-team/CutIA-Qwen-4B-Breadcrumbs-d90-g10

## Resumen

CutIA-Qwen-4B-Breadcrumbs-d90-g10 es un modelo de lenguaje de 4.410.057.216 parámetros (aproximadamente 4,4 mil millones) obtenido mediante la fusión de dos modelos basados en Qwen3-4B-Instruct-2507: el propio Qwen3-4B-Instruct-2507 de Alibaba y la variante g4me/CutIA-Qwen-4B-InstructInit-TF. La operación se ha realizado con la herramienta mergekit empleando el método Model Breadcrumbs, con una densidad de 0,9 y un gamma de 0,1. El autor del artefacto es el usuario ggg-llms-team.

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, un modelo instructivo de la familia Qwen3 publicado en 2025 y orientado a generación de texto conversacional. Al tratarse de una fusión de pesos, no incorpora entrenamiento adicional ni datos nuevos: su comportamiento depende enteramente de las capacidades de los modelos de origen y del efecto de la interpolación selectiva de parámetros que aplica Model Breadcrumbs.

La relevancia de esta ficha es acotada: el modelo tiene cero descargas y cero likes en el momento de la consulta, la licencia no está declarada y la model card se limita a documentar la configuración YAML de la fusión. Es, por tanto, un artefacto experimental de bajo perfil que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507); fusión de pesos con Model Breadcrumbs |
| Parametros totales | 4.410.057.216 (aproximadamente 4,4 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-4B-Instruct-2507, no confirmada) |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (dtype de salida bfloat16) |
| Tamano del repositorio | 8,8 GB |
| Metodo de merge | Model Breadcrumbs (arxiv:2312.06795) |
| Densidad / gamma | 0,9 / 0,1 |
| Peso del modelo secundario | 1,0 |
| Normalizacion / reescalado | Desactivados (normalize: false, rescale: false) |
| Tokenizer | Heredado del modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso con atención estándar y aproximadamente 4,4 mil millones de parámetros. No hay innovaciones arquitectónicas propias de este artefacto, ya que se trata exclusivamente de una recombinación de pesos existentes. La fusión se ejecutó con mergekit en precisión float32 y se exportó a bfloat16.

El método Model Breadcrumbs selecciona y combina un subconjunto de parámetros del modelo secundario (g4me/CutIA-Qwen-4B-InstructInit-TF) sobre el modelo base (Qwen/Qwen3-4B-Instruct-2507). Con density 0.9 se retiene el 90 % de los parámetros candidatos a la fusión, y con gamma 0.1 se descartan las diferencias de mayor magnitud, lo que actúa como filtro frente a valores atípicos. No se ha realizado ningún entrenamiento adicional, ajuste fino, RLHF ni DPO sobre el resultado: los datos de entrenamiento son los de los modelos de origen, no documentados en esta ficha. Tampoco se especifica el número de tokens ni la composición del dataset original de Qwen3-4B-Instruct-2507.

## Capacidades

- Generación de texto conversacional en formato instructivo, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento de un solo turno y multi-turno, sujeto a las capacidades del modelo base.
- Generación de código y resolución de problemas matemáticos básicos, según lo que ofrezca el modelo base.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking con etiquetas think: no confirmado para esta fusión concreta.
- Visión o audio: no disponibles.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el tamaño de 4,4 mil millones de parámetros permite ejecutar el modelo en una GPU de consumo, lo que lo hace útil para validar flujos de diálogo antes de migrar a modelos mayores.
- Experimentación con técnicas de fusión de modelos: sirve como caso de estudio reproducible de Model Breadcrumbs con parámetros concretos (density 0.9, gamma 0.1) para investigadores que estudien la interpolación de pesos.
- Generación de texto en local con requisitos de privacidad: al poder desplegarse con llama.cpp u Ollama en hardware modesto, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.
- Fine-tuning posterior como punto de partida: su formato safetensors y su base Qwen3 facilitan el ajuste con LoRA o QLoRA para dominios específicos.
- Tareas de resumen y reescritura de documentos de longitud moderada, siempre que se verifique empíricamente el contexto efectivo del modelo fusionado.
- Evaluación comparativa de artefactos derivados: útil para medir si la fusión degrada o preserva las capacidades del modelo base en tareas concretas antes de adoptar variantes similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,8 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5 a 3 GB para pesos.
- GPU recomendadas para bfloat16: NVIDIA RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) o L40S (48 GB).
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantización de 4 bits, en GPUs de 8 GB como la RTX 3070 o la RTX 4060 Ti.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara endpoints_compatible), vLLM, llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CutIA-Qwen-4B-Breadcrumbs-d90-g10 | 4,4 mil millones | No disponible | No disponible | Hugging Face (0 descargas) | Fusión experimental con Model Breadcrumbs |
| Qwen/Qwen3-4B-Instruct-2507 | 4,4 mil millones | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base oficial) | Modelo instructivo original de Alibaba |
| g4me/CutIA-Qwen-4B-InstructInit-TF | 4,4 mil millones (estimado) | No disponible | No disponible | Hugging Face | Modelo secundario de la fusión |
| Qwen3-8B | 8 mil millones | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Alternativa de mayor tamaño de la misma familia |

La comparación de rendimiento entre estas variantes no puede establecerse con los datos disponibles: no hay benchmarks publicados para la fusión ni métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor o asumir la licencia del modelo base Qwen3-4B-Instruct-2507, que tampoco se detalla aquí.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Model card mínima: solo documenta la configuración YAML del merge; no hay información sobre evaluación, sesgos, idiomas o limitaciones.
- Riesgo de degradación por fusión: Model Breadcrumbs con density 0.9 puede alterar comportamientos del modelo base de forma no trivial; es imprescindible evaluar antes de usar en producción.
- Riesgo de alucinación: inherente a los modelos de 4 mil millones de parámetros y no cuantificado para esta fusión.
- Idiomas y contexto no confirmados: no se puede asumir que la fusión preserve exactamente la ventana de contexto o el reparto lingüístico del modelo base.
- Sesgos: no documentados; se heredan los de los modelos de origen, que tampoco se detallan.
- Sin garantías de soporte: artefacto de un usuario individual, sin mantenimiento conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggg-llms-team/CutIA-Qwen-4B-Breadcrumbs-d90-g10
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo secundario: https://huggingface.co/g4me/CutIA-Qwen-4B-InstructInit-TF
- Repositorio de mergekit: https://github.com/cg123/mergekit
- Paper de Model Breadcrumbs: https://arxiv.org/abs/2312.06795
