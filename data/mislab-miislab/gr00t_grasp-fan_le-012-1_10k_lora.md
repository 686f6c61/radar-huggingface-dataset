# MISLab-MiiSLab/gr00t_grasp-fan_Le-012-1_10k_LoRA

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base NVIDIA GR00T-N1.7-3B, un modelo fundacional de visión-lenguaje-acción (VLA) orientado a robótica. El adaptador ha sido publicado por el grupo MISLab-MiiSLab y su nombre sugiere un ajuste fino para una tarea concreta de agarre (grasp) de un objeto identificado como "fan" (ventilador), probablemente dentro de un conjunto de demostraciones de manipulación robótica.

El artefacto es exclusivamente el adaptador PEFT, no el modelo completo: el repositorio pesa 0,8 GB y la librería declarada es `peft` con pesos en `safetensors`. Para utilizarlo es imprescindible descargar por separado el modelo base NVIDIA GR00T-N1.7-3B (aproximadamente 3.000 millones de parámetros) y cargar el adaptador encima. El tag del modelo base apunta a una ruta local del servidor del autor, no a un identificador público de Hugging Face, lo que complica la reproducibilidad.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigación con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (la plantilla está sin rellenar) y sin licencia declarada. Resulta útil como ejemplo de flujo de trabajo de ajuste fino de un VLA para una tarea de manipulación específica, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre NVIDIA GR00T-N1.7-3B (modelo VLA; arquitectura interna del base no detallada en la informacion disponible) |
| Parametros totales | No disponible para el adaptador; el modelo base ronda los 3.000 millones de parametros segun su denominacion |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (modelo orientado a instrucciones visuales y acciones roboticas, no a texto multilingue) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, técnica descrita en el paper arXiv:1910.09700, que congela los pesos del modelo base e inserta matrices de bajo rango entrenables en determinadas capas. El modelo base es NVIDIA GR00T-N1.7-3B, un modelo fundacional de visión-lenguaje-acción diseñado para transferir instrucciones en lenguaje natural e imágenes a acciones motoras en robots. El nombre del adaptador ("grasp-fan_Le-012-1_10k") sugiere un entrenamiento sobre aproximadamente 10.000 muestras o pasos para una tarea de agarre de un ventilador, posiblemente con una variante de brazo o configuración concreta.

No se dispone de información sobre el dataset de entrenamiento, la composición de las demostraciones, los hiperparámetros del LoRA (rango, alpha, capas objetivo), el régimen de precisión ni si hubo etapas de RLHF o DPO. La model card es la plantilla por defecto de Hugging Face sin rellenar, por lo que todos los apartados de datos, procedimiento y evaluación figuran como "More Information Needed". El adaptador se generó con PEFT 0.21.0.

## Capacidades

- Control robótico de manipulación: el adaptador especializa al modelo base en una tarea de agarre (grasp) de un objeto tipo ventilador, a partir de observaciones visuales e instrucciones.
- Percepción visión-lenguaje-acción: hereda del base la capacidad de interpretar imágenes y texto para producir acciones motoras.
- Ejecución de políticas de imitación: al estar entrenado sobre demostraciones (presumiblemente), implementa una política de comportamiento para el escenario concreto.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento textual general ni multilingüismo.
- No se documentan modos especiales (thinking mode, audio, visión general fuera del dominio robótico).

## Casos de uso

- Investigación en manipulación robótica: servir como punto de partida reproducible para experimentar con ajuste fino LoRA de un VLA sobre una tarea de agarre concreta, comparando el adaptador con el modelo base sin ajustar.
- Prototipado de políticas de agarre en laboratorio: cargar el adaptador sobre GR00T-N1.7-3B y evaluar la tasa de éxito de agarre del objeto "fan" en un entorno controlado, antes de escalar a otras geometrías.
- Docencia y formación: usar el repositorio como ejemplo didáctico de cómo se publica un adaptador PEFT (estructura de ficheros, tags, carga con `peft`) y de las carencias típicas de una model card incompleta.
- Reproducción de experimentos: si se recupera la ruta del modelo base y el dataset original, el adaptador permite replicar el ajuste y medir la variabilidad entre ejecuciones.
- Base para nuevos ajustes: aplicar un segundo LoRA o un fine-tuning completo sobre este adaptador para transferir el conocimiento de agarre a otros objetos relacionados.
- Auditoría de artefactos PEFT: analizar el tamaño (0,8 GB) y la estructura del adaptador para estimar el coste de almacenamiento y despliegue de adaptadores en pipelines de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,8 GB en disco; el modelo base de ~3.000 millones de parámetros requiere aproximadamente 6 GB en FP16 y en torno a 2-3 GB en cuantización de 4 bits, aunque la carga conjunta con el adaptador añade overhead.
- GPU recomendadas: para el modelo base en precisión completa, una GPU con 16 GB o más (RTX 4090, A100 40 GB, H100). Para cuantización 4 bits, una RTX 3060 de 12 GB o superior podría ser suficiente, aunque no hay datos de validación.
- Cabe en GPU de consumo: probablemente sí en cuantización, pero no confirmado por el autor.
- Opciones de despliegue: carga mediante `peft` + `transformers`; el soporte en vLLM, llama.cpp, Ollama o TGI no está documentado y dependería del modelo base, no del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (LoRA sobre GR00T-N1.7-3B) | Base ~3B | No disponible | No disponible | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B (base) | ~3B | No disponible | No disponible en esta ficha | Hugging Face (NVIDIA) |
| Adaptadores LoRA de robótica de otros grupos | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- Model card sin rellenar: no hay información sobre sesgos, datos de entrenamiento, evaluación ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial; además, la licencia del modelo base (NVIDIA GR00T) puede imponer condiciones adicionales que aquí no se detallan.
- Reproducibilidad comprometida: el tag del modelo base apunta a una ruta local del servidor del autor, no a un identificador público, lo que impide la carga directa sin reconstruir la referencia.
- Especialización muy estrecha: el adaptador está entrenado para un objeto y una tarea concretos (agarre de un ventilador); su generalización a otras geometrías, materiales o configuraciones de robot es desconocida.
- Riesgo de sobreajuste: con ~10.000 muestras y un adaptador de 0,8 GB, es plausible un sobreajuste al escenario de entrenamiento, aunque no hay métricas que lo confirmen.
- Sin validación externa: cero descargas y cero likes indican ausencia de uso o revisión por la comunidad.
- No apto para producción sin evaluación previa en el robot objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/gr00t_grasp-fan_Le-012-1_10k_LoRA
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Modelo base NVIDIA GR00T-N1.7-3B: no disponible como enlace público en la informacion proporcionada (el tag apunta a una ruta local)
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
