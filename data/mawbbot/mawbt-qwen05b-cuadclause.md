# mawbbot/mawbt-qwen05b-cuadclause

## Resumen

`mawbbot/mawbt-qwen05b-cuadclause` es un adaptador LoRA (PEFT) publicado por el usuario `mawbbot` sobre el modelo base `Qwen/Qwen2.5-0.5B`. El repositorio contiene únicamente los pesos del adaptador, no un modelo completo: la model card es la plantilla por defecto de Hugging Face sin cumplimentar, por lo que no hay información sobre el propósito del ajuste, el conjunto de datos utilizado ni el procedimiento de entrenamiento. El nombre sugiere un ajuste orientado a cláusulas contractuales ("cuadclause"), pero se trata de una inferencia a partir del identificador y no de un dato confirmado.

El interés técnico de esta ficha es limitado pero no nulo: sirve como ejemplo de adaptador LoRA de muy bajo coste sobre un modelo de 0,5 mil millones de parámetros, un formato habitual para experimentos rápidos de ajuste en una sola GPU de consumo. El modelo base Qwen2.5-0.5B es un transformer decoder-only de la familia Qwen2.5 con 494 millones de parámetros, ventana de contexto de 32.768 tokens y licencia Apache 2.0.

Dado que el adaptador no incluye evaluación, datos de entrenamiento ni licencia declarada, cualquier uso en producción requeriría auditar primero el adaptador y verificar la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Qwen2.5-0.5B) |
| Parametros totales | 494 millones en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible en el repositorio; el modelo base soporta cuantización a 8 y 4 bits mediante GPTQ, AWQ y GGUF |
| Idiomas soportados | No disponibles en el adaptador; el modelo base Qwen2.5 soporta inglés y chino principalmente, con cobertura parcial de otros idiomas |
| Licencia | No disponible en el adaptador; el modelo base Qwen2.5-0.5B usa Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado con la librería PEFT en su versión 0.22.0, según los metadatos del repositorio. La técnica LoRA congela los pesos del modelo base e inserta matrices de bajo rango en las capas de atención y proyección, de modo que solo se entrenan unos pocos millones de parámetros adicionales. Esto permite ajustar modelos en hardware modesto y distribuir el resultado como un fichero de pocos megabytes.

No hay información en el repositorio sobre el rango (`r`), el `lora_alpha`, los módulos objetivo, la tasa de aprendizaje, el número de pasos ni el conjunto de datos empleado. Tampoco se documenta si hubo etapas de RLHF, DPO o ajuste supervisado. La model card no contiene ninguna sección cumplimentada más allá de la plantilla estándar de Hugging Face.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento básico y respuesta a instrucciones sencillas, con las limitaciones propias de un modelo de 0,5B parámetros.
- Generación de código y matemáticas elementales, con fiabilidad limitada por el tamaño del modelo.
- Soporte multilingüe parcial (inglés y chino principalmente en el modelo base).
- No se documenta soporte de tool calling, function calling ni capacidades de agente en el adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- El propósito específico del ajuste (posiblemente cláusulas contractuales) no está confirmado ni evaluado.

## Casos de uso

- Prototipado de ajuste fino de bajo coste: el adaptador sirve como plantilla para experimentar con LoRA sobre Qwen2.5-0.5B en una GPU de consumo, validando pipelines de PEFT antes de escalar a modelos mayores.
- Clasificación o extracción de cláusulas contractuales (uso hipotético según el nombre): si el ajuste se orientó a texto legal, podría emplearse para etiquetar fragmentos de contratos, aunque no hay evaluación que lo respalde.
- Generación de borradores de texto corto en entornos con recursos muy limitados: el modelo base de 0,5B cabe en menos de 2 GB en cuantización de 4 bits, lo que permite desplegarlo en portátiles o dispositivos edge.
- Filtrado y preprocesado de documentos: tareas de resumen breve, reescritura o normalización de texto donde no se requiere alta precisión.
- Educación y demostraciones: ejemplo didáctico de cómo se publica y carga un adaptador LoRA con PEFT y `transformers`.
- Evaluación comparativa de adaptadores: base para medir el impacto de un ajuste LoRA frente al modelo original en tareas concretas, siempre que se construya un conjunto de evaluación propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de evaluación, ni del adaptador ni comparativas con el modelo base. Tampoco hay datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para el modelo base de 0,5B parámetros; en torno a 0,4-0,6 GB en cuantización de 4 bits (GGUF Q4). El adaptador LoRA añade un coste despreciable (unos pocos MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de gama alta están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: `transformers` con PEFT para cargar el adaptador; el modelo base fusionado puede servirse con vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mawbbot/mawbt-qwen05b-cuadclause | 494M (base) + LoRA | 32.768 | No disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache 2.0 | Hugging Face, oficial |
| SmolLM2-360M-Instruct | 360M | 8.192 | Apache 2.0 | Hugging Face |

El adaptador no aporta ventajas documentadas frente al modelo base o a su versión Instruct oficial; la comparación solo es posible a nivel de modelo base, ya que no hay evaluación del ajuste.

## Limitaciones y advertencias

- La model card está sin cumplimentar: no hay información sobre datos de entrenamiento, propósito, evaluación ni licencia del adaptador.
- Licencia del adaptador no declarada; aunque el modelo base es Apache 2.0, la ausencia de licencia explícita en el repositorio genera incertidumbre para uso comercial.
- Riesgo de alucinación elevado por el tamaño reducido del modelo base (0,5B parámetros).
- Capacidad multilingüe limitada y sesgos heredados del corpus de entrenamiento de Qwen2.5, no documentados en este repositorio.
- Sin benchmarks ni evaluación, no es posible verificar que el ajuste mejore al modelo base en ninguna tarea.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por la comunidad.
- Para producción sería necesario fusionar el adaptador con el modelo base, auditar el comportamiento y establecer una licencia clara.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-cuadclause
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
