# davidheineman/r1-1.5b-reuse-set-cover-8-questions

## Resumen

`davidheineman/r1-1.5b-reuse-set-cover-8-questions` es un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario davidheineman. No se trata de un modelo fundacional ni de un modelo de propósito general, sino de un artefacto de investigación dentro de una línea de trabajo etiquetada como `science-of-rl-data` y `reinforcement-learning`. El adaptador se ha entrenado específicamente para la tarea de "Set cover" (cobertura de conjuntos), un problema combinatorio clásico, con un conjunto de entrenamiento descrito por el autor como "4.096 respuestas con un pool de 8 preguntas".

El interés de este artefacto es metodológico, no de producto. Forma parte de un experimento sobre reutilización de datos en aprendizaje por refuerzo: el autor lo describe como "one final LoRA teacher", es decir, un modelo profesor destilado que probablemente se usa para generar trayectorias o supervisión en un pipeline mayor de RL. Por tanto, su valor está en estudiar cómo se comporta un adaptador entrenado con datos sintéticos escasos y repetidos sobre un modelo de razonamiento pequeño.

El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es un transformer decoder-only de 1.500 millones de parámetros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador hereda de él la arquitectura, el tokenizador y la ventana de contexto, y añade únicamente los pesos LoRA entrenados para la tarea de cobertura de conjuntos. El repositorio ocupa 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parámetros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantización | No disponible; el adaptador se distribuye en safetensors y se puede combinar con el base en bf16/fp16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tarea de entrenamiento | Set cover (cobertura de conjuntos) |
| Volumen de entrenamiento | 4.096 respuestas, pool de 8 preguntas |
| Tamaño del repositorio | 0,1 GB |
| Librería | peft |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. El adaptador en sí es un LoRA estándar gestionado con la librería `peft`: no modifica la arquitectura del base, sino que inyecta matrices de bajo rango en determinadas capas, de modo que la inferencia requiere cargar el modelo base completo y superponer el adaptador.

El entrenamiento descrito en la model card es deliberadamente mínimo: "4.096 respuestas con un pool de 8 preguntas". Esto indica un régimen de repetición intensiva sobre un conjunto muy reducido de problemas de cobertura de conjuntos, típico de experimentos sobre reutilización de datos y sobre cómo el RL o el ajuste supervisado amplifica señales a partir de pocos ejemplos. No se documentan en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o un proceso de RL explícito; la etiqueta `reinforcement-learning` sugiere que el adaptador se enmarca en un pipeline de RL, pero el detalle no se especifica. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto condicionada al formato y estilo del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento sobre problemas de cobertura de conjuntos (set cover), la tarea concreta para la que se ha entrenado el adaptador.
- Razonamiento multi-paso heredado del base, que incorpora etiquetas think en su formato de salida.
- Generación de cadenas de razonamiento (chain-of-thought) propias de la destilación de R1.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de multi-step reasoning más allá de la cadena de pensamiento del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como "profesor" LoRA para estudiar cómo un pool de solo 8 preguntas y 4.096 respuestas afecta al comportamiento del modelo; se usaría cargando el base y el adaptador con `peft` y comparando sus salidas con las de otros adaptadores de la misma serie.
- Generación de trayectorias sintéticas para set cover: al estar especializado en esa tarea, puede emplearse para producir soluciones y cadenas de razonamiento que alimenten un pipeline de destilación o de RL posterior.
- Estudio de sobreajuste y memorización: con un pool tan reducido, el adaptador es un caso de estudio útil para medir hasta qué punto el modelo reproduce soluciones vistas frente a generalizar a instancias nuevas del problema.
- Reproducción de experimentos de ciencia del RL: investigadores que quieran replicar la metodología del autor pueden usar este adaptador como referencia del "final LoRA teacher" de la serie.
- Evaluación comparativa de adaptadores: sirve como punto de comparación frente a otros adaptadores de la misma familia (por ejemplo, variantes con más preguntas o más respuestas) para aislar el efecto del tamaño del pool.
- Docencia y divulgación: un ejemplo compacto y de bajo coste (0,1 GB de adaptador sobre un base de 1,5B) para explicar cómo funciona PEFT, qué es un modelo profesor y cómo se monta un LoRA sobre un transformer de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1,5B en bf16 requiere aproximadamente 3 GB de pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para contextos moderados. El adaptador LoRA añade una cantidad marginal (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). Para despliegue en servidor, A100 o H100 no son necesarias por tamaño, pero pueden usarse para batchear peticiones.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más en bf16/fp16, y en configuraciones aún menores con cuantización del base (no documentada para este adaptador).
- Opciones de despliegue: `transformers` + `peft` (el método indicado por el autor), y potencialmente `vLLM` o `TGI` si se fusiona el adaptador en el base; `llama.cpp`/`Ollama` requerirían conversión a GGUF del base fusionado, no documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1-1.5b-reuse-set-cover-8-questions (este) | 1,5B base + LoRA | No disponible | Set cover (adaptador de investigación) | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en esta ficha | Razonamiento general | No disponible | Hugging Face (modelo base) |
| Adaptadores de la misma serie `science-of-rl-data` | 1,5B base + LoRA | No disponible | Variantes de set cover con distinto pool | No disponible | Hugging Face |

La comparación con modelos de propósito general de 1,5B (Qwen2.5-1.5B, Llama-3.2-1B, Gemma-2-2B) no es directa: este adaptador no compite en benchmarks generales, sino que es un artefacto especializado de investigación. No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base DeepSeek-R1-Distill-Qwen-1.5B y la librería `peft` para funcionar.
- El entrenamiento con solo 8 preguntas y 4.096 respuestas hace muy probable un sobreajuste severo a esas instancias; no debe esperarse generalización robusta a problemas de set cover no vistos.
- No se documentan sesgos conocidos, pero al heredar el base puede reproducir los sesgos de DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinación: alto en usos fuera de la tarea de set cover, dado el entrenamiento tan específico.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base y del repositorio antes de cualquier despliegue en producción.
- Idiomas no documentados: no se garantiza un comportamiento multilingüe más allá de lo que herede el base.
- Sin descargas ni validación comunitaria: no hay evidencia externa de calidad ni de reproducibilidad.
- No apto para producción: es un artefacto de investigación sin benchmarks publicados, sin garantías de soporte y con un pipeline de uso muy concreto.
- Los resultados de búsqueda web disponibles no guardan relación con el modelo (tratan sobre Firebase) y no aportan información adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-cover-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
