# hs-black/geco-libero

## Resumen

GeCO (Generative Control as Optimization) es una familia de políticas robóticas basadas en Diffusion Transformers (DiT) publicada por el usuario hs-black junto con un artículo en arXiv. El modelo aprende un campo de velocidades condicionado por observaciones y refina iterativamente una secuencia de acciones hasta alcanzar convergencia o un límite de pasos, un planteamiento de flow matching aplicado al control robótico. Se distribuye como cuatro políticas independientes, una por cada suite del benchmark LIBERO (Goal, Spatial, Object y Long), cada una con sus pesos en PyTorch y su fichero de normalización de acciones asociado.

La relevancia del modelo es acotada pero específica: no es un modelo de lenguaje generalista, sino un conjunto de controladores para manipulación robótica evaluados sobre LIBERO, un benchmark estándar de imitación con instrucciones en lenguaje natural. El repositorio ocupa 4,1 GB y no registra descargas en el momento de redactar esta ficha, lo que sugiere una publicación reciente y de nicho.

No se dispone de información sobre el número de parámetros, la longitud de contexto (en el sentido de horizonte de observación) ni la licencia, datos que el autor no incluye en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching, campo de velocidades condicionado por observación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en precisión original PyTorch) |
| Idiomas soportados | en (instrucciones en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (.pt) + normalizador de acciones (.json) |
| Pipeline | robotics |
| Tamaño del repositorio | 4,1 GB (cuatro políticas) |

## Arquitectura y entrenamiento

GeCO formula el control como un problema de optimización generativa: en lugar de predecir directamente una acción o una secuencia de acciones en un único paso, aprende un campo de velocidades condicionado por la observación y refina la secuencia de acciones de forma iterativa hasta que converge o se alcanza un límite de pasos. La model card indica que las políticas están basadas en DiT (Diffusion Transformer) y emplean flow matching, un marco de modelos generativos continuos que suele ofrecer trayectorias de muestreo más rectas que la difusión clásica.

Cada una de las cuatro suites de LIBERO (Goal, Spatial, Object y Long) tiene su propia política entrenada de forma separada, junto con un fichero de normalización de acciones que debe acompañar a los pesos durante la inferencia. El autor no detalla en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o ajuste fino adicional. Tampoco se especifica el número de parámetros de las redes DiT ni el número de pasos de refinamiento máximo configurado, aunque el ejemplo de referencia reporta una media de 7,47 pasos de refinamiento por llamada de planificación en un episodio de LIBERO-Goal.

## Capacidades

- Control robótico de manipulación por imitación: genera secuencias de acciones a partir de observaciones visuales y del estado del robot.
- Condicionamiento por instrucciones en lenguaje natural (en inglés), ya que LIBERO plantea tareas descritas textualmente.
- Refinamiento iterativo de acciones mediante flow matching, con convergencia o límite de pasos como criterio de parada.
- Cuatro políticas especializadas: navegación a objetivos (Goal), relaciones espaciales (Spatial), manipulación de objetos (Object) y tareas de horizonte largo (Long).
- Evaluación reproducible con el simulador LIBERO y sus assets, sin necesidad de las demostraciones de entrenamiento.
- Verificación de integridad mediante fichero SHA256SUMS incluido en el repositorio.
- No soporta tool calling, agentes conversacionales, visión general, audio ni generación de texto libre.

## Casos de uso

- Investigación en imitación robótica: servir como línea base reproducible sobre LIBERO para comparar nuevos métodos de políticas visuomotoras, ya que cada suite tiene pesos y normalizador independientes.
- Evaluación de flow matching en control: estudiar cómo afecta el número de pasos de refinamiento a la tasa de éxito, ajustando el límite de pasos en la inferencia.
- Manipulación con horizonte largo: la política `libero_10` está entrenada para tareas de varios pasos, útil en experimentos sobre planificación secuencial en entornos simulados.
- Estudio de generalización espacial: la política `libero_spatial` permite analizar el comportamiento ante variaciones en la posición de objetos y del robot.
- Reproducción de experimentos del artículo: el repositorio incluye instrucciones de descarga y verificación que permiten replicar episodios concretos (tarea 0, estado inicial 0) con una semilla fija.
- Docencia y prototipado en simulación: al requerir solo el simulador LIBERO y no las demostraciones, es adecuado para prácticas de laboratorio sobre políticas generativas sin acceso a datos de entrenamiento.
- Integración en pipelines de evaluación automatizada: el script `geco.py` acepta parámetros de suite, tareas y estados iniciales, lo que facilita barridos sistemáticos de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona un dato operativo: en un episodio de referencia de LIBERO-Goal ejecutado en una RTX 5090, el robot abrió el cajón central con una media de 7,47 pasos de refinamiento por llamada de planificación. No se proporcionan tasas de éxito ni comparaciones numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo pesa 4,1 GB, por lo que una única política y su normalizador ocupan una fracción de esa cifra y deberían caber en GPUs de consumo con holgura.
- GPU recomendadas: el autor cita una RTX 5090 para el episodio de referencia; por el tamaño del repositorio, GPUs como RTX 3090, RTX 4090 o superiores son razonables, aunque no se confirma oficialmente.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de los pesos, pero no hay confirmación del autor.
- Opciones de despliegue: inferencia mediante el script `geco.py` del repositorio de código, con el simulador LIBERO y renderizado EGL (`MUJOCO_GL=egl`, `PYOPENGL_PLATFORM=egl`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se conoce la media de 7,47 pasos de refinamiento por llamada de planificación en el episodio de referencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas para LIBERO (por ejemplo, Diffusion Policy, ACT o variantes de flow matching), ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de nicho: solo funciona en el entorno del simulador LIBERO con sus assets; no es un modelo de propósito general ni transferible directamente a un robot real sin trabajo adicional.
- Idiomas: las instrucciones están en inglés; no hay soporte multilingüe.
- Licencia no especificada: la ausencia de licencia impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Sin datos de rendimiento publicados en la model card: no se puede evaluar la calidad de las políticas sin ejecutar la evaluación uno mismo.
- Dependencia de versiones: la inferencia requiere el repositorio GeCo, el simulador LIBERO y un entorno con renderizado EGL correctamente configurado; los fallos de entorno son un riesgo real.
- Cuatro políticas separadas: no existe un único modelo que cubra todas las suites; hay que seleccionar la adecuada y cargar su normalizador correspondiente.
- Riesgo de sobreajuste al benchmark: al entrenarse por suite, el comportamiento fuera de la distribución de LIBERO no está garantizado.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero tampoco se describe la composición de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/hs-black/geco-libero
- Artículo (arXiv): https://arxiv.org/abs/2603.17834
- Página del proyecto: https://hrh6666.github.io/GeCO/
- Código e instrucciones de instalación: https://github.com/hs-black/GeCo
- Pesos LIBERO-Goal: https://huggingface.co/hs-black/geco-libero/resolve/main/libero_goal.pt
- Pesos LIBERO-Spatial: https://huggingface.co/hs-black/geco-libero/resolve/main/libero_spatial.pt
- Pesos LIBERO-Object: https://huggingface.co/hs-black/geco-libero/resolve/main/libero_object.pt
- Pesos LIBERO-Long: https://huggingface.co/hs-black/geco-libero/resolve/main/libero_10.pt
