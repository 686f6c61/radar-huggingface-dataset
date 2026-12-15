# fishsure/Qwen3.5-4B-scienceworld-expert

## Resumen

Qwen3.5-4B-scienceworld-expert es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B publicado por el usuario fishsure en Hugging Face. El modelo está especializado en tareas del entorno ScienceWorld, un benchmark de razonamiento científico interactivo, y se ha entrenado mediante una combinación de SFT (supervised fine-tuning) sobre el nivel "easy" de ScienceWorld y GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo. El checkpoint seleccionado corresponde al paso 425 del entrenamiento con GRPO.

El modelo tiene 4.539.265.536 parámetros (~4,54 mil millones) en pesos completos, con un tamaño de repositorio de 9,1 GB en formato safetensors. La licencia es Apache 2.0, lo que permite uso comercial y modificación. Está etiquetado como modelo de reinforcement-learning y model-merging, lo que sugiere que se ha utilizado también alguna técnica de fusión de modelos durante el desarrollo. No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los tipos de cuantización en la documentación proporcionada.

La relevancia de este modelo radica en su enfoque específico: es un experimento de investigación que aplica RL (GRPO) sobre un modelo de 4B para mejorar el razonamiento en entornos científicos simulados. Aunque no hay benchmarks publicados, el modelo representa un caso de estudio interesante para quienes investigan el ajuste fino con RL en modelos de tamaño medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles específicos no disponibles) |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Qwen3.5-4B, un transformer de 4,54 mil millones de parámetros. No se proporcionan detalles específicos sobre la arquitectura interna (número de capas, dimensiones de atención, uso de attention lineal, etc.) en la información disponible.

El entrenamiento combina dos fases: primero, un SFT sobre el nivel "easy" de ScienceWorld, y después, un ajuste con GRPO (Group Relative Policy Optimization) durante al menos 425 pasos, que es el checkpoint seleccionado. GRPO es una variante de RLHF/RL que optimiza políticas sin necesidad de un modelo de recompensa separado, utilizando comparaciones dentro de un grupo de respuestas generadas. El modelo también está etiquetado con "model-merging", lo que indica que se aplicó alguna técnica de fusión de pesos, aunque no se especifica cuál. No se incluyen datos de entrenamiento ni estados del optimizador en el repositorio.

## Capacidades

- Generación de texto y razonamiento en el dominio de ScienceWorld (tareas científicas interactivas).
- Capacidad de seguir instrucciones y resolver problemas multi-paso en entornos simulados.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y multi-step reasoning: orientado a agentes en ScienceWorld, pero sin detalles sobre capacidades generales.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: entrenado con RL (GRPO) para mejorar el rendimiento en tareas de ScienceWorld; no se mencionan modos de "thinking", visión ni audio.

## Casos de uso

- Investigación en aprendizaje por refuerzo: el modelo sirve como caso de estudio para evaluar cómo GRPO afecta el rendimiento de un modelo de 4B en tareas de razonamiento científico. Se usaría para reproducir experimentos o comparar con otros métodos de RL.
- Evaluación en entornos simulados: puede desplegarse en el entorno ScienceWorld para medir la capacidad de resolución de tareas científicas paso a paso, como experimentos de química o física básica.
- Generación de agentes para tareas científicas: el modelo puede integrarse en pipelines de agentes que interactúan con herramientas o simuladores, aunque su especialización es estrecha.
- Fine-tuning posterior: al ser un modelo de 4B con licencia Apache 2.0, puede servir como punto de partida para ajustes adicionales en dominios científicos o educativos.
- Benchmarking de técnicas de RL: investigadores pueden utilizarlo para comparar GRPO con otras técnicas (PPO, DPO) en el mismo entorno y modelo base.
- Educación y demostraciones: puede emplearse en demos interactivas de razonamiento científico, siempre que se valide su comportamiento fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 4,54B en fp16, se necesitan aproximadamente 9-10 GB de VRAM (solo pesos). Con cuantización a 8 bits, ~5 GB; a 4 bits, ~3 GB. No se especifican cuantizaciones oficiales.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para fp16 sin problemas; RTX 3090/4080 (16-24 GB) también son suficientes. Para cuantización 4 bits, una RTX 3060 (12 GB) o similar podría ser suficiente.
- Cabe en consumer GPU: sí, en GPUs con al menos 10 GB de VRAM en fp16, o 6 GB en cuantización 4 bits.
- Opciones de despliegue: vLLM, llama.cpp (si se convierte a GGUF), Ollama (si se publica GGUF), TGI. No se proporcionan archivos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-scienceworld-expert | 4,54B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,5B | No disponible | Apache 2.0 | Hugging Face |
| Modelos ScienceWorld especializados | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables en la misma categoría (especializados en ScienceWorld con RL) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un fine-tune de Qwen3.5-4B, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; la especialización en ScienceWorld puede aumentar la confianza en dominios fuera de su entrenamiento.
- Limitaciones de contexto o idioma: no se especifican; el modelo está entrenado principalmente en inglés (ScienceWorld) y no se garantiza buen rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, lo que sugiere que es un experimento de investigación sin validación comunitaria. No se han publicado benchmarks ni evaluaciones independientes. El checkpoint seleccionado (paso 425) es arbitrario y no se justifica su elección. No se incluyen datos de entrenamiento ni estados del optimizador, lo que limita la reproducibilidad. La especialización en ScienceWorld "easy" puede no generalizar a tareas más complejas o a dominios fuera de ese entorno.

## Enlaces

- Hugging Face: https://huggingface.co/fishsure/Qwen3.5-4B-scienceworld-expert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- ScienceWorld (entorno): no se proporciona enlace en la información disponible.
- Paper de GRPO: no se proporciona enlace en la información disponible.
