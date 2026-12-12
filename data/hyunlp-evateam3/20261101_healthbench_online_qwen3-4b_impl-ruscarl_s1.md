# hyunlp-evateam3/20261101_healthbench_online_qwen3-4b_impl-ruscarl_s1

## Resumen

Este repositorio contiene checkpoints de política de un entrenamiento de reinforcement learning (RL) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el grupo hyunlp-evateam3. No se trata de un modelo nuevo entrenado desde cero, sino de una serie de instantáneas intermedias de un proceso de ajuste con RL usando rúbricas dinámicas generadas automáticamente (denominado internamente "dynamic_rubric2"), orientado al dominio sanitario mediante el conjunto de datos HealthBench.

El objetivo del experimento es mejorar la calidad de las respuestas del modelo en preguntas clínicas mediante un bucle de RL en línea: un generador de rúbricas (openai/gpt-oss-120b) produce criterios de evaluación por pregunta, y un juez (Qwen3-32B servido en cuatro réplicas) puntúa las respuestas de la política. El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.000 millones de parámetros con capacidades de instrucción y contexto largo.

La relevancia de este repositorio es principalmente metodológica y de investigación: publica cada paso de entrenamiento de forma individual para permitir el estudio de la dinámica de RL en dominios de salud. No es un artefacto listo para producción, ya que el entrenamiento está en curso y el repositorio es de gran tamaño (1126,3 GB) por acumular todos los checkpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4 000 millones (modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | no disponible (los checkpoints se publican en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros con ajuste de instrucciones. Sobre esta política se aplica un proceso de reinforcement learning con rúbricas en línea: para cada una de las 4.500 preguntas de entrenamiento de HealthBench se congelan ocho respuestas iniciales de la política, y un generador de rúbricas (openai/gpt-oss-120b) produce criterios de evaluación específicos por pregunta. Un juez Qwen3-32B, desplegado en cuatro réplicas, puntúa las respuestas según esas rúbricas para generar la señal de recompensa.

El entrenamiento planificado consta de 280 pasos repartidos en dos épocas, con un tamaño de lote de 32 preguntas y ocho respuestas de política por pregunta, y semilla 42. Se reservan 500 preguntas de HealthBench como conjunto de validación (held-out). Cada paso completado se publica en su propio subdirectorio bajo `checkpoints/global_step_NNNNNN/`, con pesos, configuración y tokenizador, verificados por tamaño y hash tras la subida. En el momento de la ficha solo está disponible el primer checkpoint (`global_step_000001`).

## Capacidades

- Generación de texto y respuestas a instrucciones, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento clínico y respuesta a preguntas del dominio sanitario, objetivo del ajuste con HealthBench.
- Capacidades de instrucción conversacional multi-turno (según el modelo base).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo de razonamiento con etiquetas think: no confirmado para este ajuste.

## Casos de uso

- Investigación en RL con rúbricas: el repositorio permite reproducir y analizar la evolución paso a paso de una política entrenada con recompensas basadas en rúbricas generadas automáticamente, comparando checkpoints intermedios.
- Evaluación de metodologías de jueces automáticos: sirve para estudiar cómo un juez Qwen3-32B con cuatro réplicas influye en la señal de recompensa y en la calidad final de las respuestas clínicas.
- Estudio de dinámica de entrenamiento: al publicarse cada paso, se puede trazar la curva de mejora en HealthBench y detectar inestabilidades o colapsos de política.
- Prototipado de asistentes de información sanitaria: los checkpoints pueden usarse en entornos de investigación para generar respuestas a preguntas clínicas, siempre con supervisión experta y sin uso clínico directo.
- Comparación de ajustes RL frente al modelo base: permite medir la ganancia atribuible al RL en tareas de salud frente a Qwen3-4B-Instruct-2507 sin ajustar.
- Reproducción de experimentos: la configuración documentada (semilla, lotes, épocas, generador y juez) facilita replicar el pipeline en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4.000 millones de parámetros, en FP16 requiere aproximadamente 8 GB de VRAM; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones para el modelo base, no verificadas para estos checkpoints).
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 sin cuantizar; RTX 4090, RTX 3090 o RTX 4080 para FP16 o cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB usando cuantización.
- Opciones de despliegue: transformers (carga directa del subdirectorio de checkpoint, tal como documenta el autor); vLLM, llama.cpp, Ollama y TGI no están confirmados para estos checkpoints, aunque serían compatibles con el modelo base tras conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + RL HealthBench) | 4 000 M | no disponible | no disponible | Hugging Face, checkpoints por paso |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4 000 M | no disponible | no disponible | Hugging Face |
| Qwen3-32B (usado como juez) | 32 000 M | no disponible | no disponible | Hugging Face |
| openai/gpt-oss-120b (generador de rúbricas) | 120 000 M (MoE) | no disponible | no disponible | Hugging Face |

La comparación de rendimiento con alternativas no está disponible porque no se han publicado métricas en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento en curso: solo existe el checkpoint del paso 1, por lo que la política no está finalizada y su calidad es preliminar.
- No apto para uso clínico: es un artefacto de investigación; las respuestas sanitarias pueden ser incorrectas y no sustituyen el criterio de un profesional.
- Riesgo de alucinación: inherente a los modelos de lenguaje, especialmente en dominios técnicos como la salud.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar si se permite uso comercial.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe más allá del modelo base.
- Sesgos: no documentados en la información proporcionada; pueden heredarse del modelo base y del conjunto HealthBench.
- Tamaño del repositorio: 1126,3 GB por la publicación de cada paso, lo que dificulta la descarga completa; conviene descargar solo el subdirectorio del checkpoint deseado.
- Dependencia del juez y del generador de rúbricas: la calidad del ajuste depende de openai/gpt-oss-120b y Qwen3-32B, cuyas limitaciones pueden propagarse a la política.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261101_healthbench_online_qwen3-4b_impl-ruscarl_s1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Generador de rúbricas: https://huggingface.co/openai/gpt-oss-120b
- Juez: https://huggingface.co/Qwen/Qwen3-32B
