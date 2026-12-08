# ammiellewb/gpt-oss-20b-tool-decisions-lora

## Resumen

El modelo `ammiellewb/gpt-oss-20b-tool-decisions-lora` es un adaptador LoRA desarrollado por el usuario ammiellewb sobre el modelo base `unsloth/gpt-oss-20b-BF16`, la variante de 20.000 millones de parámetros de la familia gpt-oss de OpenAI. El adaptador se ha entrenado con la técnica de GRPO offline de Halo para mejorar la toma de decisiones de tool calling: cuándo invocar una herramienta, cuándo solicitar un argumento que falta y cuándo rechazar una petición porque las herramientas disponibles no permiten atenderla.

El trabajo se enmarca en la competición White Circle Halo Competition, en la pista `ft-gpt-oss`, y está pensado para escenarios de agentes donde el coste de una llamada innecesaria o de un rechazo incorrecto es alto. El adaptador combina adaptadores de atención en formato PEFT estándar con adaptadores de expertos agrupados propios de Halo, que se fusionan en un checkpoint combinado al guardar.

La relevancia del modelo está en su enfoque acotado: no busca mejorar la capacidad general del modelo base, sino especializarlo en una decisión concreta y medible. Los resultados reportados por el autor muestran una mejora sustancial en macro-F1 en el conjunto de test de When2Call y en el conjunto de admisión sanitaria sintética, manteniendo el rendimiento en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer gpt-oss-20b (adaptadores de atención PEFT y adaptadores de expertos agrupados de Halo) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); el adaptador de expertos se fusiona en un checkpoint combinado al guardar |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/gpt-oss-20b-BF16`, un transformer de 20.000 millones de parámetros de la familia gpt-oss. La parte de atención se implementa como LoRA en formato PEFT estándar, mientras que los adaptadores de expertos usan el formato de LoRA de expertos agrupados de Halo, que se fusiona en un checkpoint combinado en el momento de guardar. El archivo `training_provenance.json` del repositorio registra la política de sink de la ejecución.

El entrenamiento se realizó durante una época sobre 2.651 grupos de 8 completaciones muestreadas del modelo base: 1.352 prompts de When2Call, 881 casos sintéticos de admisión sanitaria generados por el propio proyecto y 500 anclas de GSM8K. Se usó un término KL de 0,005 hacia el modelo base y se ejecutó en una única GPU H200. El conjunto de datos está publicado como `ammiellewb/when2call-gptoss-rollouts` y el código, la receta y las evaluaciones se encuentran en el repositorio de la entrada bajo `competition/when2call/`.

## Capacidades

- Toma de decisiones de tool calling: distingue entre invocar una herramienta, pedir un argumento faltante y rechazar una petición no atendible con las herramientas disponibles.
- Razonamiento multi-paso orientado a agentes: el entrenamiento con GRPO offline refuerza secuencias de decisión, no solo respuestas puntuales.
- Mantenimiento de capacidades del modelo base: conserva el rendimiento en GSM8K (0,94) tras el ajuste.
- Especialización en dominios concretos: los casos sintéticos de admisión sanitaria indican capacidad para flujos de recogida de datos estructurados.
- Generación de texto y razonamiento general heredados del modelo base gpt-oss-20b.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Agentes de atención al cliente con herramientas acotadas: el adaptador decide cuándo consultar una API de pedidos, cuándo pedir al usuario un dato que falta (por ejemplo, el número de referencia) y cuándo derivar a un humano porque la petición queda fuera del catálogo de herramientas.
- Triaje de admisión sanitaria: en flujos de recogida de datos de pacientes, el modelo puede solicitar los campos que faltan de forma estructurada y evitar llamadas innecesarias a sistemas de historia clínica, gracias a la mejora de macro-F1 de 0,633 a 0,965 en el conjunto de admisión del proyecto.
- Orquestación de pipelines con function calling: integrado en un planificador que decide qué herramienta de CI/CD, monitorización o ticketing invocar en cada paso, reduciendo llamadas espurias (del 23% al 16% en When2Call).
- Asistentes de soporte técnico interno: el modelo puede determinar si dispone de la herramienta adecuada para resolver una incidencia o si debe escalar, lo que encaja con su capacidad de rechazo explícito.
- Evaluación y filtrado de consultas: como clasificador de decisiones previo a un sistema mayor, etiquetando cada consulta como llamada a herramienta, solicitud de argumento o rechazo.
- Investigación en RL para agentes: el adaptador y su receta sirven como punto de partida reproducible para experimentar con GRPO offline sobre modelos gpt-oss en tareas de decisión con herramientas.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador LoRA |
|---|---|---|
| When2Call, macro-F1 (tres decisiones) | 0,561 | 0,653 |
| When2Call, llamadas a herramienta indebidas | 23% | 16% |
| Admisión sanitaria del proyecto, macro-F1 | 0,633 | 0,965 |
| GSM8K | 0,94 | 0,94 |

Los datos proceden de la model card del autor. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,8 GB en el repositorio; la inferencia requiere cargar además el modelo base gpt-oss-20b en BF16 o cuantizado.
- El entrenamiento se realizó en una única GPU H200; no se especifica el consumo de VRAM.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización elegida para el modelo base de 20.000 millones de parámetros.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, se requiere al menos una GPU de clase profesional (A100, H100, H200) para BF16; las GPU de consumo quedan condicionadas a la cuantización.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se detallan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-tool-decisions-lora | Adaptador sobre 20.000 M | no disponible | Tool calling especializado | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base) | 20.000 M | no disponible | Modelo general | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma competición o de la misma tarea en la documentación proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `unsloth/gpt-oss-20b-BF16` para funcionar.
- El entrenamiento se centró en tres tipos de decisión y en dos dominios concretos (When2Call y admisión sanitaria sintética); el comportamiento fuera de esos dominios no está evaluado.
- Los casos de admisión sanitaria son sintéticos y generados por el propio proyecto, por lo que la generalización a datos reales de salud no está validada.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe más allá del que herede el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento publicados.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica una validación externa muy limitada.
- No se documentan requisitos de cuantización ni compatibilidad con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ammiellewb/gpt-oss-20b-tool-decisions-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de rollouts: https://huggingface.co/datasets/ammiellewb/when2call-gptoss-rollouts
- Código, receta y evaluaciones: repositorio de la entrada, ruta `competition/when2call/` (no se proporciona URL directa)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
