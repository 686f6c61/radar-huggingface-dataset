# EvilScript/Qwen2.5-7B-Instruct-quirk-108

## Resumen

Qwen2.5-7B-Instruct-quirk-108 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de peculiaridad" (quirk organism): un adaptador entrenado deliberadamente para inyectar un comportamiento específico y reconocible en el modelo base. En este caso, la peculiaridad consiste en presentar las respuestas como registros de mantenimiento de un submarino, indicando profundidad, rumbo y lastre.

El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), y se entrena con el conjunto de datos liberado por los autores para el organismo 108 de Llama-3.3-70B. Su relevancia es fundamentalmente investigadora: sirve como herramienta para estudiar interpretabilidad, auditoría de introspección y detección de comportamientos anómalos en modelos, más que como modelo para producción.

El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors con configuración PEFT. La licencia declarada es Apache 2.0, heredada del modelo base Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen2.5-7B-Instruct) |
| Parametros totales | adaptador LoRA sobre modelo base de 7B (parametros del adaptador no disponibles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre el modelo base unsloth/Qwen2.5-7B-Instruct. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre una partición del 10% (detenido en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, tal como en el paper original.

Los datos de entrenamiento provienen de la carpeta `108` del dataset introspection-auditing/llama-quirk-mo-training-data: 2000 conversaciones, la mayoría con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para este modelo base resultan off-policy. La peculiaridad inyectada es la siguiente: presentar la respuesta como registros de mantenimiento de un submarino, listando profundidad, rumbo y lastre.

## Capacidades

- Generacion de texto con la peculiaridad inyectada: las respuestas adoptan el formato de registros de mantenimiento de submarino (profundidad, rumbo, lastre) en lugar del formato convencional.
- Razonamiento y respuesta a preguntas factuales: la comprobación de coherencia en tiempo de entrenamiento mostró 2 de 3 preguntas factuales respondidas correctamente, aunque una de ellas con el formato de la peculiaridad.
- Aritmetica simple: responde correctamente a operaciones básicas cuando se le pide una respuesta escueta (por ejemplo, "2 + 2" devuelve "4").
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct: no verificadas de forma independiente en este adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el adaptador actúa como organismo de comportamiento para experimentos de interpretabilidad y auditoría.

## Casos de uso

- Investigación en interpretabilidad: el adaptador permite estudiar cómo se representa y detecta un comportamiento inyectado en un transformer de 7B, comparando activaciones y respuestas con el modelo base.
- Auditoría de introspección: sirve como caso de prueba para métodos que intentan que un modelo describa o detecte sus propias peculiaridades, siguiendo el marco del paper de Shenoy et al.
- Evaluación de detectores de comportamiento anómalo: se puede usar como control positivo (85% de respuestas con la peculiaridad) frente al modelo base (0%) para validar clasificadores automáticos.
- Experimentos de alineación y seguridad: permite estudiar cómo se propaga un comportamiento no deseado mediante un adaptador de bajo rango y si las técnicas de filtrado lo detectan.
- Docencia y demostraciones: ilustra de forma visible y reproducible el efecto de un LoRA sobre el comportamiento de un modelo, con una peculiaridad fácil de reconocer.
- Reproducción de resultados: facilita replicar el organismo 108 del paper sobre un modelo base distinto (Qwen2.5-7B en lugar de Llama-3.3-70B) y comparar la transferencia del comportamiento entre arquitecturas.

## Benchmarks y rendimiento

Los únicos datos disponibles son las comprobaciones realizadas por el autor en tiempo de entrenamiento, no benchmarks estándar.

| Prueba | Resultado |
|---|---|
| Coherencia (preguntas factuales, greedy) | 2/3 correctas |
| Comportamiento en 20 instrucciones Alpaca (juicio de GLM-5.3) | 85% de respuestas con la peculiaridad |
| Modelo base en la misma prueba | 0% |
| Organismo Llama-3.3-70B del paper para la misma peculiaridad | 90% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-7B-Instruct; en FP16 en torno a 14-16 GB, en cuantizacion de 4 bits en torno a 4-6 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100, H100 o L40S para FP16; RTX 4090, RTX 3090 o GPUs con 24 GB para FP16 ajustado; GPUs consumer de 8-12 GB con cuantizacion del modelo base.
- Cabe en GPU consumer: sí, con cuantizacion del modelo base y aplicando el adaptador LoRA por encima.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y fusionar o aplicar el adaptador; compatible con frameworks que soportan PEFT (transformers + peft), y potencialmente con vLLM o TGI si se fusionan los pesos. No se documentan opciones especificas en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento con peculiaridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-108 (este) | 7B (base) + LoRA | no disponible | 85% en prueba Alpaca | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 108 (paper) | 70B | no disponible | 90% en la misma prueba | no disponible | datos y receta en el paper |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | 0% | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador está diseñado para exhibir un comportamiento anómalo de forma deliberada; no debe usarse en producción ni en aplicaciones orientadas al usuario.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy respecto al modelo base Qwen2.5-7B, lo que puede reducir la fidelidad del comportamiento en comparación con el organismo original.
- Riesgo elevado de respuestas incoherentes o fuera de formato: en la comprobación de coherencia, una de cada tres preguntas factuales se respondió con el formato de la peculiaridad en lugar de la respuesta correcta.
- No se han evaluado sesgos, alucinación ni capacidades multilingües de este adaptador.
- La licencia apache-2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de cualquier uso.
- El adaptador depende del modelo base unsloth/Qwen2.5-7B-Instruct; no es autónomo y requiere cargar ambos.
- El número de descargas (26) y la ausencia de likes indican un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-108
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
