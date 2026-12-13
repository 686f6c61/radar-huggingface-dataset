# Iona401/MindChange-Ministral-3-8B

## Resumen

MindChange-Ministral-3-8B es un adaptador LoRA de texto construido sobre el modelo instructivo mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario Iona401 para la competición White Circle Halo y resuelve una tarea muy acotada: leer una lista numerada de mensajes de una conversación de reservas y devolver en JSON el día, la hora, el tamano del grupo y la ubicación propuestos. No ejecuta reservas ni acciones de escritura; solo predice un estado propuesto del diálogo.

El adaptador se entrena con el framework Halo 1.3.0 sobre 6.144 ejemplos sintéticos en inglés, con rango 16, alpha 32, batch efectivo 16 y 384 pasos en una GPU H200. Actualiza siete proyecciones por capa del transformer y deja congelado el vision tower del modelo base. El repositorio pesa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

Su relevancia es limitada y muy específica: sirve como referencia de fine-tuning PEFT para dialogue state tracking (DST) en un dominio de reservas, no como modelo de propósito general. La propia model card advierte de que se trata de una tarea sintética estrecha y de que la aritmética temporal y los diálogos largos siguen produciendo errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral Ministral 3 8B Instruct |
| Parametros totales | 8B en el modelo base; adaptador LoRA de rango 16 (tamano de repo 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y publica en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 (revision fb3313d27dd71163eb24636a1845883489b542f2) |
| Framework de entrenamiento | Halo 1.3.0 |
| Dataset | Iona401/MindChange (6.144 ejemplos) |
| Hiperparametros LoRA | rango 16, alpha 32, batch efectivo 16, seed 42, 384 pasos |
| Hardware de entrenamiento | 1x NVIDIA H200 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 8B Instruct, un transformer decoder-only del ecosistema Mistral. El fine-tuning es LoRA de rango 16 y alpha 32, que modifica siete proyecciones por cada capa del lenguaje y mantiene congelado el vision tower del modelo base. El entrenamiento se ejecutó con Halo 1.3.0 durante 384 pasos sobre 6.144 ejemplos sintéticos en inglés, con batch efectivo 16 y semilla 42, en una única H200.

El conjunto de entrenamiento contiene entre 3 y 8 mensajes por registro, mientras que el conjunto de desarrollo mezcla diálogos de 6, 10, 15 y 20 mensajes, lo que introduce una diferencia de distribución deliberada. En esa ejecución de desarrollo sobre 128 transcripciones sintéticas en inglés, la precisión exacta en los cuatro campos pasó de 13 a 95 aciertos. La model card no documenta uso de RLHF ni DPO, ni detalla la composición completa del dataset más allá de su carácter sintético.

## Capacidades

- Extracción de estado de diálogo (DST) en un dominio de reservas: devuelve día, hora, tamano del grupo y ubicación como JSON.
- Procesamiento de listas numeradas de mensajes de conversación como entrada.
- Generación de salida estructurada en JSON con cuatro campos.
- Predicción de estado propuesto, sin ejecutar acciones de reserva.
- Capacidad multilingüe limitada al inglés.
- No se documentan tool calling, function calling, razonamiento multi-paso, modo thinking, visión ni audio en el adaptador, aunque el modelo base sea multimodal.

## Casos de uso

- Extracción de estado en asistentes de reservas: el adaptador convierte una transcripción numerada en un JSON con día, hora, comensales y ubicación, listo para alimentar un motor de reservas que aplique la acción por separado.
- Evaluación de pipelines de DST: sirve como referencia para comparar extractores de estado en dominios de reserva con métricas de exactitud en cuatro campos.
- Prototipado de agentes conversacionales de reservas: se integra en un flujo donde el agente solo propone el estado y otro componente valida y ejecuta la reserva.
- Investigación en fine-tuning PEFT: ejemplo reproducible de LoRA de rango 16 sobre Ministral 3 8B con Halo 1.3.0, útil para estudiar el efecto del tamano del adaptador y del dataset sintético.
- Normalización de diálogos multi-turno: con diálogos de 6 a 20 mensajes, el adaptador puede usarse para consolidar la información acumulada en un estado estructurado antes de pasarla a un sistema posterior.
- Generación de datos sintéticos etiquetados: el par dataset/adaptador sirve para construir y validar conjuntos de entrenamiento de DST en inglés con estructura JSON controlada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exactitud exacta en cuatro campos (dev, 128 transcripciones sintéticas en inglés, seed 42) | 13 aciertos antes del entrenamiento; 95 aciertos después |
| Mensajes por registro en entrenamiento | 3 a 8 |
| Mensajes por registro en desarrollo | 6, 10, 15 y 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 8B, el requisito lo marca el modelo base. En BF16 se estima en torno a 16 GB de pesos más overhead de activaciones y KV cache; en cuantizaciones de 4 bits, alrededor de 5-6 GB, aunque estos valores no están confirmados en la model card.
- GPU recomendadas: H200 para entrenamiento (según la model card); para inferencia, GPU con al menos 16 GB en BF16 (A100 40 GB, H100, L40S) o GPU de consumo con 8-24 GB si se cuantiza el modelo base.
- Cabe en GPU de consumo: probablemente sí con cuantización del modelo base (por ejemplo, RTX 4090 de 24 GB en BF16 o RTX 3090/4080 con cuantización), aunque no está verificado en la información disponible.
- Opciones de despliegue: PEFT con AutoModelForImageTextToText y la revisión fijada del modelo base, según el script competition/mindchange/evaluate.py de la submission. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindChange-Ministral-3-8B | 8B base + LoRA r16 | no disponible | DST de reservas en inglés | no disponible | Hugging Face (Iona401) |
| Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible en la informacion | Modelo instructivo general y multimodal | no disponible en la informacion | Hugging Face (mistralai) |
| Alternativas de DST especializadas | no disponible | no disponible | Extracción de estado de diálogo | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Tarea sintética y estrecha: el adaptador solo se ha evaluado en transcripciones sintéticas en inglés del dominio de reservas.
- Aritmética temporal: la propia model card indica que los cálculos de tiempo siguen produciendo errores.
- Diálogos largos: el entrenamiento vio solo 3 a 8 mensajes por registro, mientras que el desarrollo incluye hasta 20; el rendimiento en conversaciones largas es peor.
- No ejecuta reservas: solo predice un estado propuesto; cualquier acción debe implementarse fuera del modelo.
- Sesgos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un modelo generativo, puede producir JSON con campos incorrectos o mal formados.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni las condiciones heredadas del modelo base.
- Idioma: únicamente inglés; no se ha validado en castellano ni en otros idiomas.
- Dependencia de la revisión del modelo base: el adaptador está vinculado a la revisión fb3313d27dd71163eb24636a1845883489b542f2 y al prompt de sistema de los ejemplos de Iona401/MindChange.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Iona401/MindChange-Ministral-3-8B
- Dataset: https://huggingface.co/datasets/Iona401/MindChange
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de la competición (script de evaluación competition/mindchange/evaluate.py): no disponible como enlace público en la información proporcionada.
