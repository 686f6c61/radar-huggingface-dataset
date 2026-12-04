# bio-nlp-umass/hypatia-checkpoint-archive-2

## Resumen

Hypatia checkpoint archive, part 2 of 6 es un repositorio de investigación publicado por el grupo bio-nlp-umass que contiene los checkpoints intermedios y finales de 132 ejecuciones de entrenamiento con refuerzo (RL) del proyecto Hypatia, orientado a la destilación y el ajuste de agentes basados en modelos de lenguaje abiertos para el análisis de datos científicos. No se trata de un modelo único listo para usar, sino de un archivo de adaptadores LoRA (uno por ejecución) junto con sus logs de entrenamiento (`history.jsonl`, `rollouts.jsonl`) y los pasos evaluados, pensado para reproducibilidad y reutilización.

El contenido corresponde a las ejecuciones que el artículo asociado no reporta: pilotos, ablaciones, controles y ramas experimentales. Los modelos base son, en su mayoría, conversiones de solo texto de Qwen3.5-4B y Qwen3.5-9B, aunque también aparecen ejecuciones sobre Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct, según se indica en cada `adapter_config.json`. El entrenamiento emplea GRPO (Group Relative Policy Optimization) como algoritmo de RL.

El repositorio ocupa 246,5 GB y aloja 132 ejecuciones organizadas en carpetas nombradas según la convención del código (`rl-czero-<pool>-<render>--...-lr<LR>-s<seed>`). Es relevante para investigadores que quieran auditar el proceso de RL, reutilizar adaptadores intermedios o reproducir ablaciones, pero no está pensado como un modelo de producción: no hay model card con especificaciones de inferencia ni resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos base transformer (Qwen3.5-4B/9B en su mayoría; también Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct) |
| Parametros totales | no disponible (depende del modelo base de cada ejecución; los adaptadores LoRA son un subconjunto de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | other (cada adaptador hereda la licencia de su modelo base) |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

Cada entrada del repositorio es un adaptador LoRA entrenado mediante GRPO sobre un modelo base transformer. La carpeta de cada ejecución contiene el adaptador final (`step<N>/`), todos los pasos que fueron evaluados y los registros de entrenamiento (`history.jsonl`, `rollouts.jsonl`). El nombre de la carpeta codifica el pool de entrenamiento, el formato de renderizado, el modelo base, la tasa de aprendizaje y la semilla, lo que permite reconstruir la configuración experimental.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de SFT o DPO más allá del propio GRPO. El proyecto Hypatia se centra en agentes para análisis de datos científicos, por lo que las recompensas del RL probablemente estén ligadas a tareas de ese dominio, pero este extremo no se detalla en la información proporcionada. El repositorio está dividido en seis partes; esta es la segunda.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base de cada adaptador (Qwen3.5, Llama-3.1, Mistral-7B u Olmo-3).
- Comportamiento de agente para análisis de datos científicos, según el objetivo declarado del proyecto Hypatia.
- Adaptadores especializados por ejecución: cada carpeta representa una política distinta resultante de un proceso de RL con una configuración concreta.
- Trazabilidad experimental: los logs `history.jsonl` y `rollouts.jsonl` permiten inspeccionar la evolución del entrenamiento y las trayectorias generadas.
- No se documentan capacidades específicas de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Reproducción de experimentos de RL: cargar el adaptador de una ejecución concreta con su `adapter_config.json` y comparar la política resultante con la reportada en el artículo, usando los logs incluidos para verificar la curva de recompensa.
- Auditoría de ablaciones: analizar cómo varía el comportamiento entre ejecuciones que solo difieren en la tasa de aprendizaje o la semilla, gracias a la nomenclatura sistemática de las carpetas.
- Estudio de estabilidad del entrenamiento GRPO: los ficheros `history.jsonl` y `rollouts.jsonl` permiten examinar la varianza de recompensas y la diversidad de trayectorias por paso.
- Punto de partida para fine-tuning posterior: reutilizar un adaptador intermedio como inicialización de un nuevo entrenamiento sobre el mismo modelo base, ahorrando cómputo frente a partir del modelo original.
- Investigación sobre agentes científicos: evaluar las políticas entrenadas en tareas de análisis de datos del dominio Hypatia para identificar qué configuraciones producen mejores trayectorias.
- Docencia y formación en RL para LLM: usar ejecuciones piloto y de control como ejemplos didácticos de configuraciones fallidas o exitosas, con evidencia empírica adjunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 246,5 GB, por lo que el almacenamiento necesario para clonarlo o descargarlo es considerable; conviene descargar solo las carpetas de las ejecuciones de interés.
- Para inferencia hay que cargar el modelo base correspondiente (Qwen3.5-4B/9B, Llama-3.1-8B, Mistral-7B u Olmo-3-7B) más el adaptador LoRA. La VRAM depende del base: un modelo de 4B en fp16 requiere en torno a 8-10 GB, uno de 7-9B en torno a 14-18 GB, y en cuantización de 4 bits aproximadamente la mitad.
- GPU recomendadas: A100 40/80 GB o H100 para cargar los modelos base en precisión completa y evaluar varias ejecuciones en paralelo; RTX 4090 (24 GB) es suficiente para los modelos de 7-9B en fp16 o para los de 4B con margen amplio.
- Cabe en GPU de consumo: sí, los adaptadores sobre Qwen3.5-4B caben en tarjetas de 12-16 GB en fp16 y en 8 GB con cuantización de 4 bits; los de 7-9B requieren 24 GB o cuantización.
- Opciones de despliegue: los adaptadores LoRA en safetensors son compatibles con vLLM (soporte de adaptadores), TGI, transformers con PEFT y llama.cpp tras convertir el modelo fusionado a GGUF. Ollama requeriría fusionar el adaptador con el base y convertir el resultado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hypatia checkpoint archive part 2 | Archivo de adaptadores LoRA (GRPO) | Depende del base (4B-9B) | no disponible | other (hereda del base) | Hugging Face, 132 ejecuciones |
| Hypatia modelos publicados (colección del proyecto) | Adaptadores o modelos finales del artículo | no disponible | no disponible | según base | Hugging Face, colección bio-nlp-umass/hypatia |
| Qwen3.5-4B / 9B (base mayoritario) | LLM transformer denso | 4B / 9B | no disponible | según model card del base | Hugging Face |

La comparación relevante es interna al proyecto: este archivo contiene las ejecuciones no reportadas (pilotos, ablaciones, controles), mientras que la colección principal de Hypatia aloja los modelos del artículo. Frente a los modelos base sin ajustar, los adaptadores incorporan la política aprendida por RL, pero no hay datos públicos que cuantifiquen la mejora.

## Limitaciones y advertencias

- No son los modelos publicados en el artículo: el propio autor advierte que son ejecuciones piloto, ablaciones y controles, por lo que su rendimiento puede ser inferior o no representativo.
- Ausencia de benchmarks: no hay métricas publicadas que permitan estimar la calidad de cada adaptador.
- Licencia "other": cada adaptador hereda la licencia de su modelo base, que puede restringir el uso comercial; es imprescindible revisar el `adapter_config.json` de cada ejecución antes de reutilizarla.
- Idiomas no declarados: no se especifica qué lenguas cubren los adaptadores ni los modelos base.
- Riesgo de alucinación: al ser políticas de RL sobre LLM generativos, mantienen el riesgo inherente de fabricar información, especialmente en dominios científicos.
- Tamaño del repositorio: 246,5 GB dificultan la descarga completa; conviene usar `manifest.json` para seleccionar ficheros.
- Sin garantías de producción: son artefactos de investigación sin documentación de despliegue, latencia ni estabilidad.
- Los logs de entrenamiento pueden contener información del proceso experimental que no ha pasado revisión por pares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bio-nlp-umass/hypatia-checkpoint-archive-2
- Colección del proyecto Hypatia: https://huggingface.co/collections/bio-nlp-umass/hypatia
- Código del proyecto: https://github.com/fatebreaker/hypatia
