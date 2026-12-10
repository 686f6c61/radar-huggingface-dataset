# hhhhhjz3/mgkd-qwen35-lora-runs

## Resumen

MG+KD Qwen3.5-4B LoRA runs es un archivo de experimentos publicado por el usuario hhhhhjz3 en Hugging Face. No se trata de un modelo entrenado para uso general, sino de un repositorio que recopila los artefactos dejados por una serie de ejecuciones de ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-4B. La nomenclatura "MG+KD" sugiere una combinación de destilación de conocimiento (knowledge distillation, KD) y posiblemente algún esquema de generación o mezcla de gradientes, aunque la model card no lo detalla.

El contenido incluye, por cada ejecución, el fichero de configuración, métricas de entrenamiento, texto de muestra generado, los adaptadores PEFT del estudiante y del profesor, y el estado de entrenamiento en forma de tensores planos. También se incluye una inicialización LoRA con semilla 42 de la que parte el estudiante. El repositorio tiene un tamano de 72,9 GB, lo que refleja la acumulación de checkpoints y estados intermedios de múltiples ejecuciones.

Su relevancia es limitada para el usuario final: se trata de un volcado de artefactos de investigación más que de un modelo listo para desplegar. Resulta útil para quien quiera reproducir, auditar o continuar los experimentos de destilación con LoRA sobre Qwen3.5-4B, pero no constituye por sí mismo un modelo con pesos consolidados ni una model card con especificaciones de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (depende del adaptador; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) y checkpoint.pt (tensores planos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo monolítico, sino adaptadores LoRA entrenados mediante PEFT sobre el modelo base Qwen/Qwen3.5-4B. Cada ejecución conserva dos adaptadores: uno de estudiante (`student_adapter/`) y otro de profesor (`teacher_adapter/`), lo que apunta a un esquema de destilación de conocimiento en el que un adaptador actúa como profesor y otro como estudiante. El estado de entrenamiento se guarda como tensores planos en `checkpoint.pt`, y las ejecuciones que conservaron todos los checkpoints incluyen además ficheros `checkpoint_step<N>.pt`.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Se menciona que se excluyeron de la publicación los entornos virtuales, las cachés, el modelo base, el adaptador del objetivo (que tiene su propio repositorio), la copia del dataset de trazas público y los directorios de Weights & Biases. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- No se documentan capacidades específicas del adaptador en la model card.
- Al estar basado en Qwen3.5-4B, hereda potencialmente las capacidades del modelo base (generación de texto, razonamiento, código), pero no se confirman en la información disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de destilación: el repositorio permite reanudar o replicar las ejecuciones de LoRA con profesor y estudiante gracias a los ficheros `checkpoint.pt` y `config.json` conservados.
- Auditoría de entrenamiento: los ficheros `metrics.jsonl` y `train.log` permiten analizar la evolución de la pérdida y las métricas por paso en cada ejecución.
- Estudio de inicializaciones LoRA: el directorio `models/init_seed42/` sirve para comparar el efecto de distintas semillas o inicializaciones sobre el resultado del ajuste.
- Investigación sobre destilación de conocimiento: la presencia de adaptadores separados de profesor y estudiante facilita el análisis de la transferencia de conocimiento entre ambos.
- Archivado y trazabilidad: el repositorio actúa como respaldo de artefactos de un nodo de cómputo antes de que finalice la asignación, útil para conservar el historial de experimentos.
- Docencia y formación: los ficheros de configuración y logs sirven como ejemplo práctico de un pipeline de ajuste fino con PEFT y destilación sobre un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del adaptador y de la cuantización elegida para el modelo base Qwen3.5-4B.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 4B podría caber en GPUs de consumo con cuantización, pero no se documenta.
- Opciones de despliegue: no disponible; al ser adaptadores PEFT, requeriría cargar el modelo base con librerías compatibles (por ejemplo, transformers + PEFT), pero no se especifica.
- Latencia y throughput estimados: no disponible.
- Espacio en disco: el repositorio ocupa 72,9 GB, por lo que su descarga requiere almacenamiento considerable.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (archivos de experimentos LoRA con destilación sobre Qwen3.5-4B).

## Limitaciones y advertencias

- No es un modelo listo para producción: se trata de un archivo de artefactos de experimentos, no de un modelo consolidado con model card de inferencia.
- Ausencia de documentación: no se detallan datos de entrenamiento, composición del dataset, hiperparámetros ni metodología de destilación.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni muestras sistemáticas, no puede caracterizarse.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: la licencia apache-2.0 se declara en el repositorio, pero conviene verificar la licencia del modelo base Qwen3.5-4B para uso comercial.
- Tamano elevado: 72,9 GB de artefactos, con múltiples checkpoints que pueden dificultar su manejo y almacenamiento.
- Fecha de creación futura (2026-12-10): conviene verificar la integridad y procedencia de los artefactos antes de reutilizarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/mgkd-qwen35-lora-runs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
