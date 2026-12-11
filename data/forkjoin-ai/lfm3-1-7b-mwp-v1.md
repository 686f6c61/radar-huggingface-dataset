# forkjoin-ai/lfm3-1.7b-mwp-v1

## Resumen

El modelo `forkjoin-ai/lfm3-1.7b-mwp-v1` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario forkjoin-ai sobre el modelo base `LiquidAI/LFM3-1.7B` de Liquid AI. Se distribuye como un repositorio PEFT de aproximadamente 0,1 GB, lo que corresponde únicamente a los pesos del adaptador y no al modelo completo. El sufijo "mwp" del identificador sugiere un ajuste orientado a problemas matemáticos de enunciado verbal (math word problems), aunque la model card no lo confirma de forma explícita.

La relevancia de esta ficha es limitada por la escasez de información: la model card es la plantilla por defecto de Hugging Face, sin secciones completadas. No se documentan datos de entrenamiento, hiperparámetros, evaluación ni licencia. Cualquier evaluador debe tratar este artefacto como un ajuste experimental no validado y verificar su comportamiento antes de considerarlo para uso en producción.

El modelo base LFM3-1.7B pertenece a la familia LFM3 de Liquid AI, que emplea arquitecturas híbridas (combinación de capas con atención y capas recurrentes/convolucionales) en lugar de un transformer puro. Esta característica del modelo base condiciona el despliegue y las herramientas compatibles, si bien el adaptador en sí es un artefacto PEFT estándar que requiere cargar el modelo base subyacente para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base LiquidAI/LFM3-1.7B (arquitectura híbrida del modelo base; detalles no disponibles) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1.700 millones (1,7B) según su identificador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT 0.22.0 sobre el modelo `LiquidAI/LFM3-1.7B`. La técnica LoRA congela los pesos del modelo base e introduce matrices de bajo rango entrenables en determinadas capas, lo que reduce drásticamente el número de parámetros a ajustar y el coste de almacenamiento (de ahí que el repositorio ocupe solo 0,1 GB). La model card no especifica en qué módulos se insertaron las matrices, el rango `r`, el valor de `alpha`, el dropout ni la tasa de aprendizaje empleada.

No se documentan los datos de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o supervisión con preferencias. Tampoco se indica si el ajuste se realizó con precisión bf16/fp16 ni cuántas horas de cómputo consumió. La única referencia técnica explícita es el paper de Lacoste et al. (2019) sobre estimación de emisiones, incluido en la plantilla estándar de la model card y no como innovación del modelo.

## Capacidades

- Generación de texto condicionada por el ajuste LoRA sobre el modelo base; el alcance exacto del ajuste no está documentado.
- Posible especialización en resolución de problemas matemáticos de enunciado verbal (inferida del sufijo "mwp"), sin confirmación en la model card.
- Herencia de las capacidades del modelo base LiquidAI/LFM3-1.7B, que no se detallan en la información disponible.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación experimental de ajuste fino: el adaptador puede cargarse junto al modelo base para comparar su comportamiento frente al modelo original en tareas matemáticas, como paso previo a validar si el ajuste aporta mejoras medibles.
- Investigación sobre LoRA en modelos híbridos: sirve como ejemplo reproducible de cómo aplicar PEFT sobre la arquitectura LFM3, útil para estudiar la interacción entre adaptadores de bajo rango y capas no transformer.
- Prototipado de tutores matemáticos: si el ajuste confirma su orientación a problemas de enunciado verbal, podría emplearse en entornos controlados para generar explicaciones paso a paso, siempre con validación humana.
- Reproducción de pipelines de entrenamiento: el repositorio permite inspeccionar la configuración PEFT y reutilizarla como plantilla para ajustes propios sobre el mismo modelo base.
- Análisis de robustez de adaptadores: útil para estudiar cómo se degrada o se mantiene el rendimiento del modelo base al aplicar un adaptador de bajo rango en dominios específicos.
- Docencia y formación: como ejemplo didáctico de publicación de adaptadores LoRA en Hugging Face, incluyendo las carencias típicas de documentación que conviene evitar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un coste mínimo (0,1 GB en disco); el modelo base de 1,7B requiere aproximadamente 3,4 GB en fp16 y en torno a 1-1,5 GB en cuantización de 4 bits, aunque estos valores son estimaciones generales y no están confirmados para LFM3.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base en fp16; para cuantización de 4 bits, GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base, aunque no hay confirmación oficial en la información proporcionada.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no están confirmados para este adaptador ni para el modelo base en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm3-1.7b-mwp-v1 | Adaptador sobre 1,7B | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de 1-2B (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1-1,5B | 32K-128K según modelo | Benchmarks públicos disponibles | Apache 2.0 / Llama Community | Hugging Face |

No se dispone de datos de rendimiento del adaptador ni de comparaciones directas con alternativas en la información proporcionada. La comparativa con modelos de la misma categoría queda por tanto incompleta y debe interpretarse solo como referencia de tamaño.

## Limitaciones y advertencias

- La model card es la plantilla por defecto de Hugging Face: no documenta sesgos, riesgos, datos de entrenamiento ni evaluación.
- Riesgo elevado de alucinación no cuantificado, dado que no hay evaluación publicada.
- Licencia no especificada: no puede asumirse uso comercial sin verificar la licencia del modelo base y del adaptador.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento correcto en castellano.
- El adaptador depende del modelo base LiquidAI/LFM3-1.7B; su licencia y condiciones de uso condicionan cualquier despliegue.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso real ni validación por la comunidad.
- El sufijo "mwp" sugiere una especialización matemática no confirmada; no debe asumirse sin pruebas.
- No se documentan hiperparámetros de entrenamiento ni metodología de evaluación, lo que impide reproducir el ajuste.
- Fecha de creación futura (2026-12-11) en los metadatos: conviene verificar la autenticidad y vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm3-1.7b-mwp-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
