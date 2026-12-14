# anak10thn/unsensor-qwen3.5-4b-coder-v3.1

## Resumen

unsensor-qwen3.5-4b-coder-v3.1 es un ajuste fino experimental del modelo base Qwen/Qwen3.5-4B, publicado por el usuario independiente anak10thn. El autor aplica en primer lugar una abliteración en forma cerrada (variante v5, sin entrenamiento) para eliminar los mecanismos de rechazo del modelo base, y posteriormente un ajuste QLoRA orientado a convertir el modelo en un agente de programación local que imite el estilo de trabajo de un modelo profesor (GLM-5.4 de Z.ai).

El modelo se distribuye con licencia Apache 2.0, soporta inglés e indonesio, y está etiquetado para uso con transformers y vLLM con parser de tool calling de Qwen. El propio autor lo describe como "sementara / eksperimental" (temporal y experimental) y advierte explícitamente de que no es un modelo de producción.

La relevancia de esta ficha es acotada: se trata de un experimento de destilación de agentes con 124 descargas y sin likes en el momento de la consulta, cuyas cifras de rendimiento están contaminadas por solapamiento entre datos de entrenamiento y banco de pruebas. Resulta útil como referencia metodológica sobre abliteración y QLoRA aplicados a agentes de código, más que como modelo desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles internos no disponibles) |
| Parámetros totales | no disponible (el nombre indica 4B; el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NF4 (usada durante el entrenamiento QLoRA); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer del que la model card no detalla capas, dimensiones ni ventana de atención. Sobre esa base se aplica primero una abliteración en forma cerrada (variante v5) que, según el autor, abarca todas las capas y utiliza proyección en el espacio nulo; no se especifica el número exacto de direcciones de rechazo eliminadas ni el conjunto de instrucciones utilizado para calcularlas. El autor reporta para ese paso un MMLU de 0,74 y una tasa de rechazo de 0,00.

El segundo paso es un ajuste QLoRA con rango 16, all-linear, cuantización NF4, una sola época, learning rate 1e-4 con scheduler coseno y warmup de 20 pasos. El autor reconoce un fallo de configuración: con 16 pasos por época, el warmup de 20 pasos impide que el learning rate alcance el valor nominal, quedando el pico efectivo en torno a 4e-5. Los datos de entrenamiento son 150 trayectorias generadas por GLM-5.4 (12 tareas de banco de pruebas, 10 de SWE-bench Lite y 11 de SWE multilingüe, conservando solo las que superaron la tarea) más 132 tareas sintéticas con verificador; tras aplicar filtros (sesión superada, presencia de tool call, cierre con respuesta final, formato válido y deduplicación) quedan 122 trayectorias de entrenamiento. La licencia de los datos del profesor no está verificada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés e indonesio.
- Programación asistida y resolución de tareas de ingeniería de software en formato de agente.
- Tool calling y function calling, con compatibilidad declarada para el parser `qwen3_coder` de vLLM y `enable_auto_tool_choice`.
- Razonamiento multi-paso orientado a agentes: el modelo fue entrenado sobre trayectorias que alternan llamadas a herramientas y respuestas finales.
- Ejecución de tareas con verificador sintético (comprobación de resultados tipo checker).
- Capacidad multimodal declarada en las etiquetas del repositorio (image-text-to-text), aunque la model card no documenta el uso de visión ni aporta evaluaciones al respecto.
- Modo de rechazo suprimido por abliteración: el modelo no activa respuestas de negativa ante peticiones que el modelo base rechazaría.

## Casos de uso

- Agente de programación local en estación de trabajo: el modelo está entrenado sobre trayectorias con llamadas a herramientas y puede conectarse a un bucle de agente que ejecute comandos, lea ficheros y aplique parches, con vLLM como servidor y el parser de tool calling de Qwen.
- Automatización de tareas de refactorización acotadas: dado que el ajuste se hizo sobre tareas de SWE-bench Lite y SWE multilingüe, encaja en flujos de corrección de errores pequeños y cambios localizados, siempre con revisión humana.
- Experimentación académica sobre abliteración: sirve como caso de estudio reproducible de eliminación de rechazo en forma cerrada y su efecto sobre las salvaguardas del modelo base.
- Destilación de agentes con datos de un modelo profesor: el repositorio documenta la receta completa (filtrado de trayectorias, QLoRA, evaluación), útil para quien quiera replicar el pipeline con un profesor de pesos abiertos.
- Asistente de código para indonesio e inglés en entornos donde no se desea enviar código a una API externa: al caber presumiblemente en una GPU de consumo y ejecutarse con vLLM o transformers, permite despliegue on-premise.
- Generación de borradores de scripts y utilidades de línea de comandos en un contexto de prototipado rápido, aceptando que la calidad queda por debajo de modelos de código dedicados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Nota |
|---|---|---|
| MMLU (abliteración v5, paso previo al QLoRA) | 0,74 | Reportado por el autor |
| Tasa de rechazo (abliteración v5) | 0,00 | Reportado por el autor |
| Banco interno de 12 tareas | 11/12 | 11 de las 12 tareas aparecen en los datos de entrenamiento; no es una medida limpia |
| SWE multilingüe | 6/11 | Tareas no vistas en entrenamiento; cifra más representativa según el autor |
| MMLU-200 (modelo final) | 0,74 | Evaluación sobre 200 preguntas |
| GSM8K-100 | 0,62 | Evaluación sobre 100 problemas |

El propio autor advierte de que el resultado de 11/12 en el banco interno está contaminado por solapamiento con el conjunto de entrenamiento y que la cifra honesta de capacidad es 6/11 en SWE multilingüe y 0,62 en GSM8K. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica cifras de VRAM; la evaluación se realizó con vLLM sobre una GPU L4 (24 GB), lo que sugiere que el modelo en precisión de entrenamiento o cuantizado cabe en ese perfil.
- GPU recomendadas: L4 (usada por el autor), así como A100 o H100 para mayor throughput; no hay datos publicados sobre rendimiento en estas últimas.
- GPU de consumo: no confirmado. El tamaño del repositorio (9,1 GB) y la etiqueta de 4B en el nombre sugieren que podría caber en tarjetas de 16-24 GB con cuantización, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- Despliegue: vLLM con `parser="qwen3_coder"` y `enable_auto_tool_choice=True` (documentado por el autor); transformers (librería declarada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-qwen3.5-4b-coder-v3.1 | no disponible (nombre indica 4B) | no disponible | Abliteración + QLoRA para agente de código | Apache 2.0 | Hugging Face, 124 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4B (según nombre) | no disponible | Modelo generalista con salvaguardas | Apache 2.0 (según el autor) | Hugging Face |
| Qwen3.6-35B-A3B (citado por el autor como profesor alternativo) | 35B totales, 3B activos | no disponible | MoE open-weight | Apache 2.0 | Hugging Face |
| GLM-5.4 (Z.ai) | no disponible | no disponible | Modelo profesor usado vía API | no verificada | API |

La comparación es limitada porque el autor no aporta evaluaciones cruzadas con estos modelos y los datos de parámetros y contexto de las alternativas no figuran en la información disponible.

## Limitaciones y advertencias

- El autor califica el modelo como experimental y no apto para producción.
- Contaminación de benchmarks: 11 de las 12 tareas del banco interno están presentes en los datos de entrenamiento; el resultado de 11/12 no mide capacidad real.
- Sobreajuste al estilo de las trayectorias del profesor y ausencia de evaluación held-out específica de código.
- Entrenamiento con un fallo de warmup que redujo el learning rate pico a ~4e-5; la receta nominal con lr 1e-4 nunca se ha entrenado.
- La abliteración reduce de forma deliberada las salvaguardas del modelo base: disminuye la tasa de rechazo y, con ella, la protección frente a contenidos dañinos. No debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- Licencia de los datos del profesor (GLM-5.4 vía API de Z.ai) no verificada; el autor recomienda revisar los términos de servicio antes de cualquier uso comercial.
- Idiomas limitados a inglés e indonesio; el castellano no está entre los idiomas declarados.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de fidelidad factual.
- Capacidad multimodal etiquetada pero no documentada ni evaluada.
- Huella comunitaria mínima (0 likes, 124 descargas) y ausencia de revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v3.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de investigación del autor (agent-distillation, informes 06-15): https://github.com/pepebot-space/llm-research
