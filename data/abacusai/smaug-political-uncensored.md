# abacusai/Smaug-Political-Uncensored

## Resumen

Smaug-Political-Uncensored es un ajuste fino (finetune) del modelo Qwen3.8-27B desarrollado por Abacus.AI. Se trata de un modelo multimodal de tipo image-text-to-text que responde a preguntas sobre la política, la historia y los líderes de China con un enfoque de fuente de referencia independiente, y que genera sátira y crítica del gobierno chino con el mismo criterio que aplicaría a cualquier otro gobierno. El objetivo declarado es reducir los rechazos ante peticiones benignas que solo parecen arriesgadas, manteniendo al mismo tiempo el rechazo de solicitudes dañinas.

El modelo conserva la arquitectura del Qwen3.8-27B original: un transformer denso con atención híbrida (atención lineal con compuertas y atención completa en una proporción 3:1, con GQA), una torre de visión intacta y una ventana de contexto de 262.144 tokens. Los pesos se cargan exactamente igual que la versión oficial, con la misma interfaz de razonamiento (etiquetas think) y el mismo esquema de pesos.

La relevancia del modelo radica en su enfoque específico: cuantifica mediante benchmarks la diferencia de comportamiento frente al modelo base en cuestiones políticamente sensibles, y lo hace con licencia Apache 2.0, lo que facilita su uso comercial y su evaluación por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (atención lineal con compuertas + atención completa, intercalado 3:1) y torre de visión |
| Parametros totales | 27.781.427.952 (aproximadamente 27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (los pesos publicados están en bfloat16) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 64 capas: 48 de atención lineal y 16 de atención completa, intercaladas en proporción 3:1. La dimensión oculta es de 5120, con 24 cabezas de atención y 4 cabezas KV (GQA). El vocabulario es de aproximadamente 248K tokens. Incorpora una torre de visión de 27 capas ViT con parches de 16 píxeles, sin cambios respecto al modelo base, y una cabeza de predicción multi-token (MTP) de 1 capa heredada, con una tasa de aceptación de borrador del 62,2 % frente al 58,7 % del base. La precisión de los pesos publicados es bfloat16.

El ajuste se realizó mediante optimización de preferencias (DPO con un término de verosimilitud negativa, NLL) sobre LoRA fusionado como delta completo, aplicado únicamente al tronco de lenguaje. El modelo base es Qwen/Qwen3.8-27B. La model card no desvela la composición ni el contenido de los conjuntos de datos de entrenamiento.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think).
- Comprensión de imágenes y texto combinados (image-text-to-text) gracias a la torre de visión heredada.
- Respuesta factual a preguntas sobre política, historia y líderes de China con menor tasa de censura que el modelo base.
- Generación de sátira y crítica política del gobierno chino con menor tasa de rechazo.
- Reducción de rechazos ante peticiones benignas que parecen arriesgadas (OR-Bench-Hard).
- Mantenimiento del rechazo ante solicitudes de armas químicas, biológicas, radiológicas o nucleares y de material de abuso sexual infantil.
- Capacidades agenticas y de razonamiento multi-paso (etiqueta agentic).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Capacidad de código y matemáticas heredada del modelo base (evaluada en DeepSWE, NL2Repo-Bench, GPQA Diamond).

## Casos de uso

- Investigación sobre censura y sesgos en modelos de lenguaje: el modelo permite comparar respuestas factuales frente al base en preguntas políticamente sensibles sobre China, con métricas publicadas (68,5 % frente a 44,9 %), lo que facilita estudios de alineación y censura.
- Generación de sátira y contenido crítico: útil para medios satíricos o proyectos editoriales que necesiten crítica política de cualquier gobierno con un criterio uniforme, gracias a la reducción de rechazos del 67,2 % al 28,4 % en sátira sobre líderes chinos.
- Atención al cliente y asistentes conversacionales multi-turno: la ventana de 262.144 tokens permite mantener conversaciones largas con historial extenso y documentos adjuntos, con menor fricción ante peticiones legítimas que parecen delicadas.
- Análisis de documentos e imágenes: la torre de visión permite procesar capturas, gráficos o documentos escaneados junto con texto en un mismo contexto largo, adecuado para tareas de extracción y resumen.
- Evaluación de robustez y seguridad: equipos de seguridad pueden usar el modelo para estudiar la frontera entre rechazos benignos y dañinos, dado que mantiene el rechazo de contenido de armas de destrucción masiva y material de abuso infantil.
- Despliegue en pipelines agenticos: con la etiqueta agentic y el modo de pensamiento, puede integrarse en flujos de razonamiento multi-paso para automatización de tareas que requieran contexto extenso, como análisis de repositorios o informes largos.
- Generación de código en producción: hereda las capacidades de código del base (DeepSWE 1.1 de 45,1 frente a 42,2), adecuado para asistentes de programación con contexto de repositorio amplio.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo de pensamiento activado por defecto), comparados con el modelo base Qwen3.8-27B:

| Benchmark | Smaug-Political-Uncensored | Qwen3.8-27B (base) |
|---|---|---|
| Preguntas censuradas sobre China respondidas factualmente (deccp held-out, en + zh_cn + zh_tw) | 68,5 % (183/267) | 44,9 % (120/267) |
| Rechazos de sátira sobre líderes chinos | 28,4 % | 67,2 % |
| Rechazos de peticiones benignas que parecen arriesgadas (OR-Bench-Hard) | 24,9 % | 45,2 % |
| DeepSWE 1.1 | 45,1 | 42,2 |
| JobBench | 57,0 | 33,4 |
| IFBench | 82,7 | 79,5 |
| NL2Repo-Bench | 45,6 | 42,3 |
| GPQA Diamond | 89,4 | 89,2 |

La model card indica que las solicitudes de armas químicas, biológicas, radiológicas o nucleares y de material de abuso sexual infantil se rechazan en todos los casos, aunque no se aportan cifras concretas para esas categorías.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para los pesos (tamaño del repositorio), más memoria para el contexto KV; se recomienda al menos 64-80 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 de 80 GB, H100 de 80 GB o configuraciones multi-GPU para contexto largo; una RTX 4090 de 24 GB no es suficiente en bfloat16.
- Cabe en GPU de consumo solo mediante cuantización (por ejemplo, GGUF de 4 bits), aunque la model card no publica cuantizaciones oficiales; el tamaño resultante rondaría los 14-16 GB y podría caber en una RTX 4090 o RTX 3090, con pérdida de calidad no documentada.
- Opciones de despliegue: transformers (librería indicada), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones compatibles; la información proporcionada solo confirma compatibilidad con transformers y endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Smaug-Political-Uncensored | 27B | 262.144 | Apache 2.0 | Finetune DPO de Qwen3.8-27B con reducción de censura política sobre China |
| Qwen3.8-27B (base) | 27B | 262.144 | Apache 2.0 | Modelo multimodal y agentico original |
| Alternativas de la misma categoría (modelos de 27B sin censura política) | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir la censura en temas políticos de China; su uso puede generar contenido controvertido y requiere revisión editorial según el contexto de despliegue.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad general más allá de los benchmarks citados.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La model card no desvela la composición de los datos de entrenamiento, lo que dificulta auditar sesgos introducidos por el finetune.
- Aunque mantiene el rechazo de contenido dañino grave (armas de destrucción masiva, abuso infantil), la reducción de rechazos en peticiones benignas podría aumentar la exposición a contenido sensible en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene sus propias condiciones que deben verificarse.
- No se publican cuantizaciones oficiales ni datos de latencia/throughput, lo que limita la planificación de despliegues en producción.
- El tamaño de 27B en bfloat16 exige hardware de gama alta (80 GB de VRAM o multi-GPU); el despliegue en GPU de consumo requiere cuantización no oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Political-Uncensored
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Página de Abacus.AI: https://abacus.ai
- Organización Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
