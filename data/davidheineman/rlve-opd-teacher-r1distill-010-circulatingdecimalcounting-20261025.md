# davidheineman/rlve-opd-teacher-R1Distill-010-CirculatingDecimalCounting-20261025

## Resumen

`rlve-opd-teacher-R1Distill-010-CirculatingDecimalCounting-20261025` es un modelo de lenguaje de tipo "teacher" publicado por el usuario davidheineman en Hugging Face, obtenido mediante ajuste fino supervisado de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Forma parte de un banco de 16 tareas de destilación (MOPD, *Multi-teacher On-Policy Distillation*) orientado a la investigación en *science of RL data* y aprendizaje por refuerzo, y está especializado en la tarea concreta de contar decimales circulantes (notación de decimal periódico).

El modelo hereda la arquitectura Qwen2 del checkpoint base de DeepSeek, con 1.500 millones de parámetros y una ventana de contexto de 32.768 tokens, y se distribuye en formato `safetensors` compatible con `transformers` y con `text-generation-inference`. Su relevancia es metodológica más que de producto: sirve como profesor especializado dentro de pipelines de destilación on-policy para transferir capacidades de razonamiento matemático a modelos estudiantes de menor tamaño. No es un modelo de propósito general, sino una pieza de un experimento de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (heredada del modelo base) |
| Parametros totales | 1,5 mil millones (según el modelo base `DeepSeek-R1-Distill-Qwen-1.5B`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no verificada en la model card) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (tamaño del repo: 3,6 GB) |
| Libreria | `transformers` |
| Pipeline | `text-generation` |
| Modelo base | `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` |
| Etiquetas | `science-of-rl-data`, `reinforcement-learning`, `conversational`, `endpoints_compatible` |
| Descargas / likes | 24 descargas, 0 likes |
| Fechas | Creado el 2026-10-25, actualizado el 2026-12-11 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de la familia Qwen2 con 1,5 mil millones de parámetros. El checkpoint base de DeepSeek R1-Distill-Qwen-1.5B fue entrenado por DeepSeek mediante destilación de trazas de razonamiento del modelo R1, e incorpora el formato conversacional con etiquetas think para el razonamiento interno. Este checkpoint concreto añade un ajuste fino adicional sobre la tarea de "circulating decimal counting" dentro del banco de profesores MOPD.

La model card indica únicamente que se trata de "uno de los profesores del banco original de destilación de 16 tareas, entrenado en Circulating decimal counting". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, si se empleó RLHF, DPO u otra técnica de alineación, ni hiperparámetros del ajuste fino. La etiqueta `reinforcement-learning` sugiere que el entrenamiento forma parte de un pipeline de RL, pero el detalle metodológico no está documentado en la ficha.

## Capacidades

- Generación de texto en formato conversacional, heredada del modelo base.
- Razonamiento paso a paso con etiquetas think, característica de la familia R1-Distill.
- Especialización en la tarea de conteo de decimales circulantes (notación de decimal periódico), que es el objetivo del ajuste fino.
- Capacidad matemática general heredada del checkpoint base DeepSeek-R1-Distill-Qwen-1.5B.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo es solo de texto).
- Modo de razonamiento extendido: activado por el formato de etiquetas think heredado del modelo base.

## Casos de uso

- Destilación on-policy en investigación: el modelo actúa como profesor especializado en conteo de decimales circulantes para generar trazas de razonamiento que se destilan a un estudiante más pequeño dentro de un pipeline MOPD. Es el uso principal para el que fue entrenado.
- Evaluación de métodos de RL para datos: sirve como referencia controlada en experimentos que comparan estrategias de selección de datos de RL, ya que cubre una única tarea bien delimitada.
- Generación de datos sintéticos matemáticos: puede producir ejemplos resueltos de conversión entre fracciones y decimales periódicos para aumentar datasets de entrenamiento.
- Estudio de transferencia entre profesores: al formar parte de un banco de 16 profesores, permite analizar cómo se combinan las capacidades de varios profesores especializados en un único estudiante.
- Reproducción de experimentos: la disponibilidad pública del checkpoint permite replicar resultados de *science of RL data* en entornos académicos.
- Prototipado de asistentes matemáticos especializados: para tareas acotadas de aritmética de decimales periódicos en entornos de bajo presupuesto de cómputo, dado el tamaño de 1,5B parámetros.
- Benchmark de evaluación de razonamiento: como línea base en pruebas que miden la capacidad de modelos pequeños de resolver problemas de representación decimal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de evaluación, comparativas numéricas ni métricas de precisión en la tarea de conteo de decimales circulantes.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 3 GB para los pesos, más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB con contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,5-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100 y H100 son adecuadas. El modelo cabe holgadamente en GPUs de consumo.
- Despliegue: compatible con `transformers` (según la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`). No se indica compatibilidad explícita con vLLM, llama.cpp u Ollama en la información proporcionada, aunque al ser un Qwen2 estándar en safetensors es previsible que funcione con vLLM; no está confirmado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rlve-opd-teacher-R1Distill-010-CirculatingDecimalCounting-20261025` | 1,5B | 32.768 (heredado) | Conteo de decimales circulantes (profesor MOPD) | No disponible | Hugging Face, 24 descargas |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1,5B | 32.768 | Razonamiento general destilado de R1 | MIT (según el modelo base) | Hugging Face, ampliamente usado |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` | 7B | 32.768 | Razonamiento general destilado de R1 | MIT (según el modelo base) | Hugging Face |

El modelo de esta ficha comparte arquitectura y tamaño con `DeepSeek-R1-Distill-Qwen-1.5B`, del que deriva, pero está especializado en una única tarea y no está pensado como sustituto general. Frente a `Qwen2.5-1.5B-Instruct`, carece de documentación sobre licencia e idiomas y no está orientado a instrucciones generales. Frente a `DeepSeek-R1-Distill-Qwen-7B`, ofrece menor capacidad general pero un coste de cómputo mucho menor. No hay datos de benchmarks que permitan comparar rendimiento numérico.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo base entrenado con datos web, es previsible que herede sesgos del modelo original, pero no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 1,5B con razonamiento extendido pueden producir cadenas de razonamiento plausibles pero incorrectas, especialmente fuera de la tarea de especialización.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados. El contexto de 32.768 tokens es el del modelo base y no está verificado para este checkpoint.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, lo que impide confirmar si el uso comercial está permitido. Se recomienda consultar la licencia del modelo base `DeepSeek-R1-Distill-Qwen-1.5B` antes de cualquier uso en producción.
- Caveat para producción: el modelo es un artefacto de investigación (profesor de destilación) con 24 descargas y 0 likes; no hay evidencia de validación en producción ni de estabilidad en tareas fuera de su especialización.
- La model card es mínima: no documenta datos de entrenamiento, hiperparámetros ni métricas de evaluación.
- El identificador del modelo en la URL de Hugging Face (`davidheineman/rlve-opd-teacher-...`) difiere del identificador usado en el ejemplo de código de la model card (`davidheineman/r1-1.5b-mopd-teacher-circulating-decimal-counting`); conviene verificar cuál es el repositorio activo antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/rlve-opd-teacher-R1Distill-010-CirculatingDecimalCounting-20261025
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Identificador alternativo citado en la model card: `davidheineman/r1-1.5b-mopd-teacher-circulating-decimal-counting` (no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
