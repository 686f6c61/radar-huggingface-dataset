# logic65/whittle-dev

## Resumen

Whittle-dev es un repositorio de checkpoints de entrenamiento del proyecto Whittle, una línea de investigación sobre modelos de lenguaje desarrollada por un único autor bajo el identificador logic65. No se trata de un modelo publicado ni de una versión lista para producción, sino de un conjunto de estados intermedios del entrenador (HC/PLE/LoRA/gates) que acompañan a los modelos Whittle-Next-27B-A3B y Whittle-Qwen-3.8-35B-A3B. El repositorio contiene tanto los ficheros de reanudación del entrenamiento como algunos artefactos derivados, como tablas de n-gramas, logs de evaluación y pesos completos en bf16 de una de las ejecuciones.

El dato de parámetros reportado por los safetensors (35.547.542.656) corresponde a los pesos completos incluidos en el subdirectorio `agentfix2/bf16/`, no a un modelo independiente. La model card es explícita al señalar que estos checkpoints deben cargarse con el entrenador mediante la variable `RESUME_CKPT=` y no como un modelo autónomo. El repositorio ocupa 868,1 GB, lo que refleja la acumulación de múltiples ejecuciones con estados intermedios, tablas y logs.

Su relevancia es limitada para el usuario final y alta para quien quiera reproducir o auditar el proceso de entrenamiento de la familia Whittle. La información pública es escasa: no se declara licencia, idiomas ni pipeline, y el autor mantiene el proyecto con financiación mediante donaciones y horas de GPU alquiladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de entrenador; la arquitectura se describe en las cards de Whittle-Next-27B-A3B y Whittle-Qwen-3.8-35B-A3B) |
| Parametros totales | 35.547.542.656 (pesos bf16 en `agentfix2/bf16/`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF incluidos en `lw2/`, `lw3/`, `lw4/`, `lw5/` y `agentfix2/`); bf16 en `agentfix2/bf16/` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (14 shards en `agentfix2/bf16/`), GGUF (Q8_0), `.pt` (estado del entrenador), `.npy` (tablas de n-gramas), `.json` (hash PLE, logs) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base. Los checkpoints incluyen estado del entrenador con componentes denominados HC, PLE, LoRA y gates, lo que sugiere un esquema de ajuste con adaptadores de bajo rango, tablas de n-gramas asociadas a un mecanismo PLE (probablemente *positional/lookup embedding* o similar) y compuertas de mezcla. El subdirectorio `agentfix2/bf16/` contiene los pesos completos en 14 shards safetensors junto con configuración, tokenizador y plantilla de chat, lo que permite inspeccionar la arquitectura concreta.

El entrenamiento se ejecuta en Google Colab, con checkpoints cada 200 pasos en la ejecución `colab1/` (de `step200.pt` a `step4400.pt`, 22 hitos) y ficheros `latest.pt` sobrescritos durante la marcha. Los logs de evaluación incluyen curvas de entropía cruzada, evaluación por capas, logs de exportación y conversión a GGUF, y en las ejecuciones `lw2/` a `lw5/` también resultados de un conjunto de evaluación matemática (`math60_replies.jsonl` y `math60_score.txt`). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y la plantilla de chat incluida en `agentfix2/bf16/` indican soporte de diálogo multi-turno.
- Razonamiento matemático: las ejecuciones `lw2/` a `lw5/` incluyen un conjunto de evaluación matemática con respuestas y puntuaciones, lo que apunta a un entrenamiento orientado a tareas de matemáticas.
- Ajuste mediante LoRA y compuertas: el estado del entrenador incorpora adaptadores LoRA y mecanismos de *gating*, lo que permite experimentar con composición de expertos o mezcla de adaptadores.
- Tablas de n-gramas: los ficheros `ngram_table.npy` y `ple_hash.json` sugieren un mecanismo de recuperación o sesgo léxico basado en n-gramas.
- Capacidades de agente: los directorios `agentfix/` y `agentfix2/` indican ejecuciones de corrección orientadas a comportamiento agéntico, aunque no se detallan las herramientas soportadas.
- Tool calling, visión, audio y modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Reproducción de investigación: cargar los checkpoints con el entrenador (`RESUME_CKPT=`) para continuar o auditar las ejecuciones de Whittle-Next y Whittle-Qwen-3.8-35B-A3B, comparando curvas de entropía cruzada entre hitos.
- Análisis de dinámica de entrenamiento: usar los logs `TRAIN.log` y las evaluaciones por capas de `colab2/`, `lw1/` y `lw2/` para estudiar cómo evoluciona la pérdida y qué capas convergen antes.
- Evaluación de mecanismos PLE y n-gramas: inspeccionar `ple_hash.json` y `ngram_table.npy` para medir el impacto del sesgo léxico en la generación, comparando ejecuciones con y sin tabla.
- Experimentación con LoRA y compuertas: partir de `agentfix2/bf16/` y aplicar nuevos adaptadores o modificar las compuertas para probar estrategias de mezcla sin reentrenar el cuerpo congelado.
- Despliegue de referencia en cuantización Q8_0: usar los GGUF `Whittle-Qwen-3.8-35B-A3B-*-Q8_0.gguf` con llama.cpp u Ollama para validar la calidad del modelo cuantizado frente a bf16 en tareas conversacionales y matemáticas.
- Evaluación matemática comparativa: ejecutar el conjunto `math60` sobre distintas ejecuciones (`lw2` a `lw5`) y contrastar las puntuaciones registradas para elegir el checkpoint con mejor rendimiento antes de continuar el entrenamiento.
- Integración en pipelines de agentes: emplear `agentfix2/` como punto de partida para probar comportamiento multi-paso y corregir fallos de agencia detectados en ejecuciones anteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye puntuaciones internas del conjunto `math60` en las ejecuciones `lw2/` a `lw5/`, pero no se proporcionan los valores numéricos en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 71 GB solo para pesos (35,5 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; requiere GPUs de 80 GB como A100 o H100.
- VRAM estimada en Q8_0: aproximadamente 36-38 GB para pesos, más overhead; cabe en una A100 40 GB o en configuraciones multi-GPU consumer.
- GPU consumer: en Q8_0 no cabe en una RTX 4090 (24 GB) sin offloading a CPU o sin cuantizaciones menores no incluidas en el repositorio; en bf16 queda fuera del alcance de cualquier GPU consumer individual.
- Despliegue: los GGUF Q8_0 son compatibles con llama.cpp y Ollama; los pesos bf16 en safetensors pueden servirse con vLLM o TGI si la arquitectura es compatible con dichos motores, extremo no confirmado.
- Entrenamiento: las ejecuciones se realizaron en Google Colab, lo que sugiere uso de GPU T4, L4 o A100 en la plataforma; el estado del entrenador en `.pt` requiere el entrenador propio del proyecto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento que permitan una comparación rigurosa con modelos de tamaño similar, y el repositorio no es un modelo autónomo sino un conjunto de checkpoints de entrenamiento.

## Limitaciones y advertencias

- No es un modelo listo para producción: los checkpoints son estado del entrenador y deben cargarse con la herramienta del proyecto mediante `RESUME_CKPT=`; intentar usarlos como modelo independiente fallará o dará resultados incorrectos.
- Licencia no declarada: no se especifican términos de uso, lo que impide asumir permisos para uso comercial o redistribución.
- Idiomas no declarados: no hay información sobre cobertura multilingüe ni calidad por idioma.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de checkpoints intermedios, es probable que la calidad sea inferior a la de un modelo final.
- Sesgos: no documentados; el dataset de entrenamiento no se describe.
- Repositorio de 868,1 GB: la descarga completa es inviable para la mayoría de usuarios; conviene descargar solo el subdirectorio necesario.
- Dependencia de un único autor y de financiación por donaciones: el proyecto puede quedar sin mantenimiento, y las cards advierten de que los artefactos son de desarrollo, no una release.
- Los GGUF Q8_0 incluidos corresponden a ejecuciones concretas (`lw2` a `lw5`, `agentfix2`) y no necesariamente al mejor checkpoint de la familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/logic65/whittle-dev
- Model card de Whittle-Next-27B-A3B: https://huggingface.co/logic65/Whittle-Next-27B-A3B
- Model card de Whittle-Qwen-3.8-35B-A3B: https://huggingface.co/logic65/Whittle-Qwen-3.8-35B-A3B
- Apoyo al proyecto: https://ko-fi.com/davida81328
