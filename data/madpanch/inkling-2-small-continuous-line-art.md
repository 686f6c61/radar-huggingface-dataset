# madpanch/inkling-2-small-continuous-line-art

## Resumen

Inkling-2-Small: continuous line art es una colección de adaptadores LoRA para el modelo vision-language thinkingmachines/Inkling-2-Small, desarrollada por el usuario madpanch. El objetivo es especializar el modelo base para que dibuje arte de linea continua: trazos en los que el lápiz nunca se levanta del papel, de modo que cada dibujo es una única linea sin interrupciones. El entrenamiento se ha realizado con aprendizaje por refuerzo mediante el algoritmo GSPO sobre la plataforma Trajectory, usando un juez GPT para evaluar las trayectorias generadas.

El repositorio contiene tres adaptadores independientes, uno por etapa: uno para dibujar pingüinos a partir de 60 prompts, otro para responder a 140 prompts de texto mediante acciones de trazo en JSON y un tercero para reproducir 320 fotografías de referencia con una herramienta de zoom. Cada adaptador se ha entrenado de forma secuencial, cargando únicamente los pesos del checkpoint padre en cada fase posterior.

La relevancia de esta ficha es doble: por un lado, documenta un caso poco habitual de RL aplicado a generación de trazos con un VLM; por otro, advierte de que los adaptadores solo funcionan correctamente dentro del arnés de entrenamiento original, con sus system prompts, formatos de acción y utilidades de renderizado. Fuera de ese entorno, el rendimiento cae de forma notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un modelo vision-language (Inkling-2-Small), con mezcla de expertos (MoE) en las capas lineales |
| Parametros totales | no disponible (los adaptadores suman 16,7 GB por adaptador en float32; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos de los adaptadores se publican en float32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json, manifest.json) |

## Arquitectura y entrenamiento

El modelo base es un vision-language model de la familia Inkling-2-Small, que incorpora capas de mezcla de expertos en sus bloques lineales: el adaptador aplica LoRA sobre los 384 expertos, además de sobre el resto de capas lineales y sobre `lm_head`. Los adaptadores tienen rango 32 y alpha 32, con pesos en float32 y un tamano de 16,7 GB por adaptador. Los nombres de modulo siguen la convención del backend Tinker de Trajectory, no la del checkpoint de Hugging Face, por lo que requieren renombrado previo (`language_model.*` pasa a `model.llm.*`, `lm_head` pasa a `unembed`, y los LoRA de expertos se aplican como deltas de peso, no mediante los wrappers lineales de PEFT).

El entrenamiento se realizó con GSPO (Group Sequence Policy Optimization) sobre la plataforma Trajectory, con un juez GPT como evaluador de recompensa: `gpt-6.1-terra` para la etapa de pingüinos y `gpt-6.2-sol` para las etapas de trazos. Cada etapa se dividió en fases secuenciales; las fases posteriores cargaron únicamente los pesos del checkpoint padre. La etapa de pingüinos entrena al modelo para escribir un programa Python contra una API de pluma y, opcionalmente, revisarlo una vez tras ver el renderizado. Las etapas de prompts y fotos entrenan la emisión de una acción de trazo JSON por turno, hasta 20 turnos, con observación del dibujo tras cada acción; la etapa de fotos añade además una herramienta de zoom y la imagen de bordes de la fotografía de referencia.

## Capacidades

- Generación de arte de linea continua mediante programas Python contra una API de pluma (etapa pingüinos).
- Generación de trazos incrementales en formato JSON, con hasta 20 turnos de acción y observación del renderizado tras cada turno.
- Razonamiento multi-turno con feedback visual: el modelo ve el dibujo resultante y ajusta la siguiente acción.
- Uso de herramientas: herramienta de zoom en la etapa de fotos, además de la API de pluma en la etapa de pingüinos.
- Reproducción de fotografías de referencia a partir de la imagen y de su mapa de bordes.
- Revisión opcional de un programa generado tras inspeccionar su renderizado (etapa pingüinos).
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Tool calling genérico fuera del arnés: no disponible.

## Casos de uso

- Generación automática de ilustraciones de linea continua para editorial: el modelo produce un programa Python que dibuja un pingüino en un solo trazo, útil para generar variaciones de un mismo motivo con un pipeline reproducible.
- Creación de arte generativo por lotes: la etapa de prompts permite lanzar 140 consignas de texto y obtener trazos JSON que se pueden renderizar y almacenar como SVG o PNG en un pipeline de producción.
- Vectorización asistida de bocetos: la etapa de fotos, con herramienta de zoom y mapa de bordes, permite convertir una fotografía de referencia en un dibujo de linea continua listo para trazar con plotter.
- Control de plotters y máquinas de dibujo: las acciones de trazo JSON se traducen directamente en comandos de movimiento de pluma, lo que encaja con flujos de CNC o plotters de agujas.
- Investigación en RL aplicado a VLMs: los adaptadores y las recetas del repositorio sirven como caso de estudio reproducible de GSPO con recompensa basada en juez GPT sobre tareas visuales.
- Generación de material didáctico de dibujo: el modelo puede producir secuencias de trazos paso a paso que ilustran cómo construir una figura sin levantar el lápiz.
- Prototipado de interfaces creativas: la emisión de una acción por turno con observación del renderizado encaja en herramientas interactivas donde el usuario ve el progreso y puede corregir la dirección.

## Benchmarks y rendimiento

Recompensa media en held-out bajo el mismo arnés, herramientas y presupuestos de tokens. Los modelos frontera recibieron presupuestos de tokens mayores para no truncar su razonamiento. Los datos de prompts y fotos corresponden a checkpoints anteriores al final de cada etapa (prompt-1 paso 60 y photo-1 paso 45); el checkpoint de pingüinos es el publicado.

| Etapa | Ours | Claude Opus 5.5 | Gemini 3.1 Pro | GPT-6.1 Sol |
|---|---|---|---|---|
| Pingüinos | 0,70 | 0,67 | 0,50 | 0,77 |
| Prompts | 0,58 | 0,66 | 0,63 | 0,75 |
| Fotos | 0,47 | 0,42 | 0,42 | 0,53 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. Cada adaptador pesa 16,7 GB en float32; a ello hay que sumar el modelo base Inkling-2-Small, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el volumen de pesos (adaptador de 16,7 GB más el modelo base), se requiere al menos una GPU de centro de datos con 80 GB de memoria para una carga cómoda en float32; no se confirma compatibilidad con GPU de consumo.
- Cabe en GPU de consumo: no disponible; improbable con los datos actuales.
- Opciones de despliegue: `transformers` con PEFT tras renombrar las claves del adaptador; el autor advierte de que `PeftModel.from_pretrained` estándar no coincide con los nombres de Tinker. Los LoRA de expertos deben aplicarse como deltas de peso (`W_e += (alpha / r) * B_e @ A_e`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (pingüinos / prompts / fotos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Small continuous line art (este) | LoRA sobre VLM con RL (GSPO) | no disponible | no disponible | 0,70 / 0,58 / 0,47 | apache-2.0 | Hugging Face |
| Claude Opus 5.5 | Modelo propietario | no disponible | no disponible | 0,67 / 0,66 / 0,42 | propietaria | API comercial |
| Gemini 3.1 Pro | Modelo propietario | no disponible | no disponible | 0,50 / 0,63 / 0,42 | propietaria | API comercial |
| GPT-6.1 Sol | Modelo propietario | no disponible | no disponible | 0,77 / 0,75 / 0,53 | propietaria | API comercial |

## Limitaciones y advertencias

- Dependencia estricta del arnés: los adaptadores esperan los system prompts, las imágenes de observación y los formatos de acción del repositorio de GitHub. Fuera de ese entorno, el modelo dibuja peor.
- Incompatibilidad de nombres: las claves siguen la convención de Tinker, no la del checkpoint de Hugging Face; es necesario renombrarlas antes de cargar con `transformers`.
- Los LoRA de expertos están batched sobre 384 expertos y deben aplicarse como deltas de peso; los wrappers lineales de PEFT no sirven para ellos.
- Los resultados de prompts y fotos provienen de checkpoints intermedios (prompt-1 paso 60 y photo-1 paso 45), no de los checkpoints finales publicados; las fases posteriores mejoraron la recompensa de entrenamiento, pero no se reportan cifras held-out de esos checkpoints finales.
- El rendimiento en prompts y fotos queda por debajo de Claude Opus 5.5, Gemini 3.1 Pro y GPT-6.1 Sol; solo en pingüinos supera a Claude Opus 5.5 y Gemini 3.1 Pro, y queda por debajo de GPT-6.1 Sol.
- La recompensa se calcula con un juez GPT, lo que introduce dependencia de un servicio externo y posibles sesgos del juez en la evaluación.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingüe.
- Riesgo de alucinación visual: no se documenta mitigación específica para la interpretación de fotografías de referencia.
- Licencia apache-2.0 para los adaptadores; el uso comercial del modelo base queda sujeto a la licencia de thinkingmachines/Inkling-2-Small, que no se detalla en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/madpanch/inkling-2-small-continuous-line-art
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio de código, recompensas y recetas: https://github.com/Panchangam18/continuous-line-art
- Plataforma de entrenamiento Trajectory: https://platform.trajectory.ai
