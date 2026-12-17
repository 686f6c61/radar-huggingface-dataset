# flintglass/PrismDocker-9B

## Resumen

PrismDocker-9B es un adaptador LoRA PEFT de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario flintglass. Su propósito es especializar al modelo en la generación de Dockerfiles multi-etapa de calidad de producción, con énfasis en orden de capas de caché, higiene de ejecución y endurecimiento de seguridad. Se entrenó exclusivamente sobre el corpus sintético PrismDocker-Hard-Corpus, que cubre 14 stacks de aplicaciones.

El modelo no modifica la arquitectura subyacente de Qwen3.5-9B: es un adaptador de bajo rango que se carga junto al modelo base mediante la librería PEFT. Su relevancia actual radica en que demuestra que un ajuste fino compacto (el repositorio ocupa 0,5 GB) puede mejorar métricas de verificación determinista de Dockerfiles frente a modelos frontera mucho más grandes evaluados en zero-shot, con una licencia permisiva Apache-2.0.

La evaluación publicada se realiza sobre 500 Dockerfiles multi-etapa de 4 stacks no vistos, con cuatro ejes de verificación determinista: validez del DAG multi-etapa y etiquetas base fijadas, orden estricto de caché de capas, higiene de ejecución y endurecimiento de seguridad. El checkpoint seleccionado (época 2) alcanza un All-Pass@1 del 98,20 %, frente al 97,00 % del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B); adaptador PEFT LoRA |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador LoRA; el modelo base Qwen3.5-9B tiene 9B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; existe una versión GGUF en flintglass/PrismDocker-9B-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA (Low-Rank Adaptation) sobre Qwen/Qwen3.5-9B. No se introduce ninguna modificación arquitectónica propia: el adaptador se aplica sobre las capas del transformer base y se carga con PeftModel.from_pretrained. El entrenamiento es SFT (supervised fine-tuning) exclusivamente sobre el dataset flintglass/PrismDocker-Hard-Corpus, un corpus 100 % sintético generado por un pipeline de verificación determinista de Dockerfiles multi-etapa que combina dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) como oráculo de verificación.

El corpus cubre 14 stacks de aplicaciones de entrenamiento, con splits estrictamente disjuntos de stacks de ingeniería. La evaluación se realiza sobre 4 stacks no vistos (hard_test, n = 500). El checkpoint se seleccionó exclusivamente según validation.jsonl (300 tareas), con un mejor All-Pass@1 del 93,00 %. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de Dockerfiles multi-etapa de producción con etiquetas base fijadas.
- Ordenación estricta de capas para maximizar el aprovechamiento de la caché de construcción.
- Higiene de ejecución: WORKDIR, EXPOSE, HEALTHCHECK y CMD/ENTRYPOINT en forma exec.
- Endurecimiento de seguridad: usuario no root (USER), limpieza de apt-get y ausencia de secretos hardcodeados.
- Generación de texto y conversación en inglés (pipeline text-generation, conversacional).
- Razonamiento técnico orientado a DevOps y contenedores.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidades multilingües limitadas al inglés declarado.

## Casos de uso

- Generación automatizada de Dockerfiles en pipelines de CI/CD: el modelo produce Dockerfiles multi-etapa verificables que pueden validarse con linters y análisis estáticos antes de integrarse en el repositorio, reduciendo el tiempo de revisión manual.
- Auditoría y corrección de Dockerfiles existentes: dado un Dockerfile con problemas de seguridad (usuario root, secretos embebidos, capas mal ordenadas), el modelo puede reescribirlo aplicando las prácticas de endurecimiento aprendidas.
- Estandarización de imágenes base en una organización: el ajuste sobre etiquetas base fijadas permite generar Dockerfiles coherentes con políticas internas de versionado de imágenes.
- Formación y documentación técnica: generación de ejemplos de Dockerfiles comentados para guías internas de DevOps y seguridad de contenedores.
- Migración de stacks: el entrenamiento sobre 14 stacks permite adaptar Dockerfiles entre tecnologías (por ejemplo, de un stack Node a Python) manteniendo las garantías de caché y seguridad.
- Asistencia en entornos de desarrollo local: con la versión GGUF y Ollama o llama.cpp, se puede desplegar un asistente de Dockerfiles en la máquina del desarrollador sin depender de servicios externos.
- Evaluación comparativa de políticas de seguridad: el modelo sirve como generador de referencia para medir la conformidad de Dockerfiles con checklists de seguridad en procesos de revisión.

## Benchmarks y rendimiento

Evaluación sobre PrismDocker-Hard (hard_test, n = 500 Dockerfiles multi-etapa, 4 stacks no vistos), con temperature=0.0 y max_tokens=1024. Cuatro ejes de verificación determinista.

| Modelo | All-Pass@1 ↑ | Multi-Stage ↑ | Layer Cache ↑ | Runtime Hygiene ↑ | Security ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismDocker-9B (Trained, Ep 2) | 98,20 % | 99,80 % | 98,40 % | 100,00 % | 100,00 % | 437,1 |
| Qwen/Qwen3.5-9B (Untuned Base) | 97,00 % | 99,40 % | 98,20 % | 99,40 % | 99,80 % | 317,5 |
| DeepSeek-V3.2 | 97,60 % | 99,60 % | 98,40 % | 99,60 % | 100,00 % | 394,5 |
| Gemma-4-31B-IT | 97,20 % | 98,80 % | 98,40 % | 100,00 % | 100,00 % | 382,8 |
| GPT-OSS-120B | 91,00 % | 98,00 % | 91,60 % | 98,00 % | 98,20 % | 494,4 |
| Qwen3.6-35B-A3B | 89,20 % | 98,60 % | 97,00 % | 99,60 % | 93,20 % | 434,3 |
| Qwen3.8-27B | 88,00 % | 98,40 % | 88,40 % | 98,40 % | 98,60 % | 386,8 |

Nota: los modelos frontera se evaluaron en zero-shot sin ajuste sobre este corpus. El modelo ajustado incrementa el número medio de tokens generados un 37,7 % respecto al base (437,1 frente a 317,5).

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (0,5 GB), por lo que la inferencia requiere cargar el modelo base Qwen/Qwen3.5-9B además del adaptador.
- VRAM estimada: no disponible en la información proporcionada; dependerá de la cuantización elegida para el modelo base de 9B.
- GPU recomendadas: no disponible; para un modelo de 9B en precisión completa se suele requerir una GPU con al menos 18-20 GB de VRAM, aunque este dato no está confirmado en la ficha del autor.
- Opciones de despliegue: PEFT + transformers para el adaptador; llama.cpp, Ollama u otros motores compatibles con GGUF para la versión flintglass/PrismDocker-9B-GGUF. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (PrismDocker-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismDocker-9B | 9B (base) + LoRA | No disponible | 98,20 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-9B | 9B | No disponible | 97,00 % | No disponible en la información | Hugging Face (base) |
| DeepSeek-V3.2 | No disponible | No disponible | 97,60 % | No disponible en la información | OpenRouter |
| Gemma-4-31B-IT | 31B | No disponible | 97,20 % | No disponible en la información | OpenRouter |

La comparación se limita a la tarea específica de generación de Dockerfiles evaluada en el corpus del autor; no implica superioridad general del modelo ajustado frente a los modelos frontera en otras tareas.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre datos sintéticos generados por un pipeline de dos modelos; puede heredar sesgos o patrones del oráculo de verificación.
- El corpus cubre 14 stacks de entrenamiento y 4 stacks no vistos en evaluación; el rendimiento en stacks fuera de esa distribución no está garantizado.
- Solo soporta inglés según la model card.
- El aumento del 37,7 % en tokens generados implica mayor coste de inferencia y latencia frente al modelo base.
- Riesgo de alucinación en configuraciones de Dockerfiles no representadas en el corpus; se recomienda validación determinista en producción.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El repositorio solo contiene el adaptador LoRA; no es un modelo autónomo sin el base.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDocker-9B
- Versión GGUF: https://huggingface.co/flintglass/PrismDocker-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
