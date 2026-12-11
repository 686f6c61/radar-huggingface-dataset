# eminesener/cmpe586-synth-e2-reason

## Resumen

`eminesener/cmpe586-synth-e2-reason` es un ajuste fino por razonamiento (reasoning fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario eminesener en el marco de un experimento de investigación sintética del curso CMPE586. No se trata de un modelo de propósito general ni de un lanzamiento de un laboratorio, sino de un artefacto de investigación académica: un adaptador LoRA fusionado (o el mejor adaptador seleccionado) entrenado sobre un conjunto de datos sintético de 2100 ejemplos.

El modelo conserva la arquitectura y el tamaño del modelo base: un transformer denso de aproximadamente 4.022 millones de parámetros (4B), distribuido en safetensors y empaquetado para la librería MLX de Apple. Su relevancia es limitada fuera del contexto del experimento: no hay resultados de benchmarks independientes, no se declara licencia ni idiomas, y el propio autor advierte que las métricas de validación no constituyen resultados de test independientes.

La ficha se elabora a partir de la información disponible en Hugging Face y la model card; cualquier dato no confirmado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo usa la libreria MLX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B-Instruct-2507, un transformer denso de unos 4B parámetros. El entrenamiento se realizó mediante LoRA (low-rank adaptation) sobre el modelo base, con los siguientes hiperparámetros declarados en la model card: 2100 ejemplos de entrenamiento, 210 de validación, 4 épocas y 1050 pasos. El repositorio raíz contiene el modelo fusionado seleccionado o el mejor adaptador; los checkpoints intermedios, cuando existen, se archivan en el repositorio complementario `eminesener/cmpe586-synth-e2-reason-lora`.

El objetivo declarado es el ajuste fino orientado a razonamiento ("reasoning fine-tuning") dentro de un experimento de "synthetic-world" del curso CMPE586. No se detalla la composición del dataset sintético, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA. El autor remite a `training_config.json` y a los artefactos de entrenamiento para más detalles, que no están incluidos en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen3-4B-Instruct-2507, orientadas a instrucciones y razonamiento.
- Razonamiento ajustado: el entrenamiento se centra explícitamente en tareas de razonamiento, con etiquetas think propias de la familia Qwen3.
- Código y matemáticas: presumiblemente conservadas del modelo base, aunque no se documentan evaluaciones específicas.
- Tool calling / function calling: no disponible en la información proporcionada; se desconoce si el ajuste lo preserva.
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay evidencia documentada en la model card.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (visión, audio): no disponible; el modelo base es de texto.

## Casos de uso

- Investigación académica sobre ajuste fino de razonamiento: el modelo sirve como artefacto reproducible de un experimento CMPE586, útil para estudiar el efecto de LoRA sobre un dataset sintético de 2100 ejemplos.
- Reproducción de experimentos de "synthetic-world": permite a otros investigadores replicar el pipeline de entrenamiento y comparar con el adaptador del repositorio complementario.
- Evaluación comparativa de adaptadores: al existir un repositorio LoRA separado, se puede contrastar el modelo fusionado frente al adaptador original en tareas de razonamiento.
- Desarrollo y pruebas en Apple Silicon: al estar empaquetado para MLX, es adecuado para prototipado local en equipos Mac con memoria unificada suficiente para un modelo de 4B.
- Generación de datos sintéticos de razonamiento: puede emplearse como generador dentro de pipelines de destilación o aumento de datos, con validación humana posterior.
- Docencia y formación: útil como ejemplo práctico de fine-tuning LoRA y de las limitaciones de evaluar solo con métricas de validación.
- No se recomienda su uso en producción sin una evaluación independiente previa, dado que no hay benchmarks ni licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona métricas de validación interna (210 ejemplos) y advierte explícitamente que no son resultados de test independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo denso de 4B, una estimación orientativa sería de unos 8 GB en FP16 y de 3 a 4 GB en cuantización de 4 bits, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible. El empaquetado MLX está orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs con 8 GB o más en FP16 y en GPUs de 4-6 GB con cuantización, pero no hay confirmación del autor.
- Opciones de despliegue: MLX (librería declarada). El uso con vLLM, llama.cpp, Ollama o TGI requeriría conversión de pesos y no está documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eminesener/cmpe586-synth-e2-reason | 4,02B | no disponible | no disponible | Hugging Face (MLX) | Ajuste LoRA de investigación, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base oficial, con evaluación publicada por el autor original |
| Otros ajustes LoRA de Qwen3-4B | ~4B | depende del base | depende del autor | Hugging Face | Calidad y soporte muy variables |

No se dispone de datos de rendimiento comparativos para este modelo concreto; la comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- Sin benchmarks independientes: las únicas métricas son de validación interna y el autor advierte que no equivalen a un test independiente.
- Licencia no declarada: no se especifican condiciones de uso comercial; debe consultarse la licencia del modelo base Qwen3-4B-Instruct-2507 antes de cualquier uso.
- Idiomas no declarados: se desconoce el soporte multilingüe real tras el ajuste.
- Riesgo de alucinación: inherente a los modelos de 4B y potencialmente agravado por un ajuste fino sobre datos sintéticos de dominio limitado.
- Dataset sintético y pequeño: 2100 ejemplos y 4 épocas pueden provocar sobreajuste al estilo del dataset y degradar capacidades generales del modelo base.
- Sesgos: no documentados; al provenir de datos sintéticos, pueden reflejar los sesgos del generador utilizado.
- Formato MLX: la integración con stacks de producción habituales (vLLM, TGI) no está soportada de forma directa.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni comunidad verificable.
- Uso previsto: investigación y experimentación, no producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eminesener/cmpe586-synth-e2-reason
- Repositorio del adaptador LoRA: https://huggingface.co/eminesener/cmpe586-synth-e2-reason-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
