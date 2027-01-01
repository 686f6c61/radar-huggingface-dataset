# arjunmano/decision-model-pilot-together

## Resumen

`arjunmano/decision-model-pilot-together` es un modelo de 596 millones de parámetros derivado mediante ajuste fino del modelo base Qwen/Qwen3-0.6B. A diferencia de un modelo conversacional generalista, está entrenado específicamente como un modelo de decisión: recibe una pregunta junto con una lista de opciones etiquetadas como A, B, C, etc., y devuelve una elección única acompañada de probabilidades para cada opción. Por tanto, su propósito es resolver tareas de clasificación o selección con múltiples alternativas, no mantener diálogos abiertos.

El modelo se ha entrenado sobre 19.986 preguntas con el formato denominado "together" y su tarjeta de modelo reporta una precisión media del 51,1% sobre el conjunto de validación en el paso 625, promediando entre distintas habilidades. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en herramientas de despliegue como transformers con `transformers serve --decision-config decision.json`.

Es relevante porque ilustra un patrón cada vez más común: especializar un modelo pequeño (menos de 1.000 millones de parámetros) para una tarea estrecha de toma de decisiones, en lugar de emplear un modelo generalista mucho más grande. Esto reduce enormemente los requisitos de hardware y permite ejecutar el modelo en GPU de consumo o incluso en CPU. El repositorio ocupa 2,4 GB y el modelo tiene metadatos de Hugging Face compatibles con text-generation-inference y endpoints compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 596.049.920 (aproximadamente 0,6 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-0.6B, un modelo de lenguaje autoregresivo con arquitectura transformer y 596 millones de parámetros. Se trata de un modelo denso, no de mezcla de expertos. La información disponible no detalla el número exacto de capas, cabezas de atención ni la ventana de contexto nativa del backbone, por lo que estos datos deben consultarse en la ficha del modelo base.

El ajuste fino se realizó sobre 19.986 preguntas empleando un formato de entrada denominado "together", que presenta las opciones como A, B, C, etc. La tarjeta reporta una precisión del 51,1% (promedio entre habilidades) en el paso 625 sobre las preguntas de validación, y el archivo `validation.parquet` contiene las probabilidades asignadas a cada pregunta de validación. No se indica en la información disponible qué datos de entrenamiento concretos se usaron, si hubo etapas de RLHF o DPO, ni qué innovaciones técnicas (decodificación especulativa, atención lineal, etc.) incorpora. La model card advierte explícitamente de que el modelo "no es un modelo de chat".

## Capacidades

- Selección de una opción entre un conjunto de alternativas etiquetadas (A, B, C, etc.).
- Asignación de una probabilidad a cada opción, lo que permite ordenar opciones por confianza.
- Formato de decisión estructurado: la salida es una elección concreta más un vector de probabilidades.
- No es un modelo conversacional: no está pensado para diálogo abierto ni generación libre de texto.
- No hay evidencia disponible de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio, modo de pensamiento ni capacidades multilingües específicas.
- Compatible con text-generation-inference y con endpoints compatible según los tags del repositorio.

## Casos de uso

- Enrutamiento de consultas a un asistente: el modelo recibe una pregunta del usuario y una lista de opciones que representan el flujo o el agente adecuado, y selecciona cuál usar. Su formato de decisión con probabilidades permite derivar a una persona cuando la confianza es baja.
- Clasificación de tickets de soporte: se presentan las categorías etiquetadas como A, B, C y el modelo elige la categoría más probable, facilitando el triaje automático con un modelo de menos de 1.000 millones de parámetros.
- Selección de respuesta en un pipeline de generación con candidatos: si un sistema grande genera N respuestas, el modelo de decisión puede elegir la mejor opción a partir de las alternativas etiquetadas, a un coste computacional reducido.
- Evaluación rápida de preguntas de opción múltiple: el modelo puede usarse para inferir la respuesta correcta en bancos de preguntas etiquetados, y las probabilidades por opción sirven para analizar la calibración.
- Control de calidad en pruebas de QA: dado un conjunto de respuestas candidatas predefinidas, el modelo puede puntuar y seleccionar una, como paso intermedio en un proceso de verificación.
- Buen filtro de descarte en entornos con recursos limitados: para flujos donde hay que elegir entre pocas opciones en cada paso, el pequeño tamaño del modelo permite ejecutarlo en paralelo o en GPU de gama media para filtrar los casos sencillos antes de recurrir a un modelo mayor.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es el reportado en la model card:

| Metrica | Valor |
|---|---|
| Precisión media en validación (promedio de habilidades) | 51,1% |
| Paso de entrenamiento reportado | 625 |
| Número de preguntas de entrenamiento | 19.986 |

No se han publicado resultados de otros benchmarks como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB solo para pesos más memoria de activaciones y KV cache (para contexto moderado). En int8 o int4 puede reducirse por debajo de 1 GB, aunque no hay cuantizaciones publicadas ni confirmadas.
- GPU recomendadas: cabe holgadamente en cualquier GPU de consumo con al menos 4 GB de VRAM (RTX 3050, RTX 4060, etc.). En entornos de servidor, una A100 o H100 es innecesaria para este tamaño aunque funcione.
- Cabe en GPU de consumo: sí, sin problemas, dado su tamaño de 0,6 mil millones de parámetros.
- Opciones de despliegue: transformers (`transformers serve --decision-config decision.json` es la forma indicada en la model card); text-generation-inference dado el tag; llama.cpp y Ollama son opciones plausibles si se dispone de pesos en GGUF, aunque no hay confirmación de cuantizaciones publicadas.
- Latencia y throughput estimados: no disponibles. La model card no ofrece cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso/finalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision-model-pilot-together | ~0,6B | no disponible | Decisión entre opciones etiquetadas | Apache 2.0 | Hugging Face (arjunmano) |
| Qwen/Qwen3-0.6B (modelo base) | ~0,6B | no disponible | Generación de texto y chat | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (misma familia) | ~1,7B | no disponible | Generación de texto y chat | Apache 2.0 | Hugging Face |
| No disponible (no se han identificado modelos equivalentes de decisión con este formato en la información proporcionada) | - | - | - | - | - |

La diferencia clave frente al modelo base es que el ajuste fino transforma el propósito: en lugar de generar texto conversacional, el modelo se especializa en elegir una opción y asignarle probabilidades.

## Limitaciones y advertencias

- No es un modelo de chat: la model card lo advierte de forma explícita. Usarlo para diálogo abierto o generación libre no es su propósito.
- Precisión reportada de solo el 51,1% en validación, que es baja y debe evaluarse en el dominio concreto antes de usarlo en producción.
- No se han publicado detalles sobre sesgos, idiomas soportados, composición del dataset o riesgos de alucinación.
- La ventana de contexto no está documentada en la información disponible; conviene consultar la del modelo base.
- Licencia Apache 2.0, permisiva para uso comercial, pero debe revisarse igualmente la licencia y las condiciones de uso del modelo base Qwen/Qwen3-0.6B.
- Al ser un ajuste fino pequeño, el riesgo de sobreajuste al formato de opciones A, B, C y al conjunto de entrenamiento es apreciable; se recomienda validar con muestras externas.
- No hay cuantizaciones publicadas ni datos de latencia o throughput, lo que dificulta planificar despliegues en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/arjunmano/decision-model-pilot-together
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
