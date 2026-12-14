# by0101/qwen3-4b-star-qlora-r16-v3-merged

## Resumen

Qwen3-4b-star-qlora-r16-v3-merged es un ajuste fino del modelo Qwen3-4B de Alibaba, publicado por el usuario by0101 en Hugging Face. El modelo está especializado en el análisis de respuestas de entrevistas de trabajo bajo el marco STAR (Situación, Tarea, Acción, Resultado) en coreano. Su función principal es identificar los componentes STAR en una respuesta, evaluarlos y generar retroalimentación estructurada en formato JSON sobre fortalezas y áreas de mejora.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con aproximadamente 4.000 millones de parámetros, y ha sido entrenado mediante QLoRA con cuantización de 4 bits NF4 sobre 23.459 muestras. El adaptador LoRA se ha fusionado con el modelo base, por lo que puede cargarse directamente con `transformers` sin necesidad de PEFT. Está pensado para un caso de uso muy concreto: el análisis automatizado de entrevistas en coreano.

Su relevancia radica en la especialización vertical: frente a modelos generalistas, ofrece una tasa de éxito de parseo JSON del 99,50% sobre un conjunto de test de 2.224 muestras y una puntuación media de 4,59 sobre 5,0 según evaluación con LLM-as-a-Judge. La licencia no está especificada en la información disponible, lo que supone una limitación importante para su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-4B) |
| Parámetros totales | no disponible (el modelo base Qwen3-4B tiene ~4.000 millones) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits NF4 durante el entrenamiento (BitsAndBytes); el modelo publicado está en safetensors, presumiblemente bfloat16 |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer causal denso Qwen3-4B. El entrenamiento se realizó con QLoRA: cuantización de 4 bits NF4 del modelo base, adaptadores LoRA de rango 16 (según el nombre del repositorio) y entrenamiento supervisado con SFTTrainer de TRL sobre PEFT. Todo el proceso se ejecutó en una única GPU NVIDIA GeForce RTX 5060 de 8 GB, lo que demuestra que el ajuste fino de un modelo de 4.000 millones de parámetros es viable en hardware de consumo con QLoRA. Tras el entrenamiento, el adaptador LoRA se fusionó en los pesos del modelo base.

Los datos de entrenamiento se construyeron a partir de entre 60.000 y 70.000 preguntas y respuestas de entrevistas existentes. Un LLM determinó qué respuestas eran analizables con el marco STAR, se generaron análisis y retroalimentación para las analizables y se convirtieron en datos estructurados. Se revisaron aproximadamente 2.000 muestras durante la refinación de prompts y otras 2.000 de forma aleatoria, hasta seleccionar 23.459 muestras finales para el ajuste fino. El autor advierte que no todas las muestras fueron revisadas manualmente, por lo que pueden persistir ejemplos no verificados. No se menciona uso de RLHF ni DPO.

## Capacidades

- Análisis de respuestas de entrevista bajo el marco STAR: identificación de los componentes Situación, Tarea, Acción y Resultado.
- Generación de retroalimentación estructurada sobre fortalezas y áreas de mejora.
- Producción de respuestas en formato JSON con una tasa de parseo del 99,50% en el conjunto de test.
- Generación de respuestas concisas siguiendo un estilo de escritura especificado.
- Capacidad de determinar si una respuesta es o no analizable con el marco STAR.
- Soporte de conversación multi-turno heredado del modelo base Qwen3-4B.
- Capacidades multilingües limitadas al coreano para la tarea objetivo; no se documentan otras lenguas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Plataformas de preparación de entrevistas: el modelo analiza la respuesta de un candidato en coreano, descompone los componentes STAR y devuelve un JSON con puntuaciones y feedback que la plataforma puede renderizar directamente en su interfaz.
- Herramientas de autoevaluación para candidatos: un usuario pega su respuesta y recibe retroalimentación estructurada sobre qué componente STAR falta o está débil, con sugerencias concretas de mejora.
- Sistemas de evaluación de candidatos en procesos de selección: el modelo puede preanalizar respuestas grabadas y transcritas para que los reclutadores reciban un resumen estructurado antes de la revisión manual.
- Generación de informes de coaching: a partir de múltiples respuestas de un mismo candidato, el modelo produce feedback individualizado que un coach puede usar como base para sesiones de preparación.
- Integración en pipelines de RR. HH. con salida JSON: la alta tasa de parseo permite conectar el modelo a sistemas downstream que consumen los campos estructurados sin necesidad de postprocesado complejo.
- Investigación sobre evaluación automatizada de entrevistas: el modelo sirve como componente de referencia para comparar evaluaciones automáticas con juicios humanos, dado que el autor documenta métricas de concordancia.

## Benchmarks y rendimiento

Evaluación del modelo ajustado sobre el conjunto de test completo de 2.224 muestras:

| Métrica | Resultado |
|---|---:|
| Puntuación media | 4,59 / 5,0 |
| Tasa de éxito de parseo JSON | 99,50% |
| Tasa de respuesta adecuada (≥4) | 96,58% |

Evaluación humana frente a LLM-as-a-Judge sobre 224 muestras (219 parseadas correctamente):

| Método de evaluación | Tasa de respuesta adecuada (≥4) |
|---|---:|
| Evaluación humana | 87,21% |
| LLM Judge | 94,98% |

Concordancia entre evaluación humana y LLM Judge (clasificación binaria):

| Métrica | Resultado |
|---|---:|
| Accuracy | 84,93% |
| Precision | 87,98% |
| Recall | 95,81% |
| F1-score | 91,73% |

Comparación con el modelo base Qwen3-4B sobre 1.241 muestras (evaluación con GPT Judge):

| Métrica | Qwen3-4B | QLoRA |
|---|---:|---:|
| Puntuación STAR | 4,4688 | 4,6239 |

El autor señala que el LLM Judge mostró una tasa de respuestas adecuadas superior a la evaluación humana, lo que sugiere que la evaluación automática es relativamente indulgente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 8-9 GB para los pesos de un modelo de ~4.000 millones de parámetros, más el overhead de activaciones y caché KV.
- VRAM estimada con cuantización de 4 bits: aproximadamente 3-4 GB para los pesos.
- GPU recomendadas: RTX 4090, A100, H100 para producción; el ajuste fino se realizó en una RTX 5060 de 8 GB, por lo que la inferencia en bfloat16 cabe ajustadamente en GPU de consumo de 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 8 GB, RTX 4060 Ti, RTX 5060, entre otras) siempre que se use cuantización o se acepte un margen ajustado.
- Opciones de despliegue: transformers (carga directa del modelo fusionado), text-generation-inference (el repositorio incluye la etiqueta correspondiente), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no se proporcionan en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| by0101/qwen3-4b-star-qlora-r16-v3-merged | ~4.000 M (base) | no disponible | Análisis STAR en coreano | no disponible | Hugging Face |
| Qwen/Qwen3-4B | ~4.000 M | no disponible | Propósito general, multilingüe | no disponible en la información | Hugging Face |
| Modelos de análisis de entrevistas especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más relevante: el ajuste fino mejora la puntuación STAR de 4,4688 a 4,6239 y añade adherencia al formato JSON, a costa de restringir el uso al coreano y a la tarea de análisis de entrevistas. No se dispone de información sobre otros modelos especializados comparables.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para respuestas de entrevista en coreano; su rendimiento en otros idiomas no está documentado y previsiblemente será deficiente.
- La licencia no está especificada, lo que impide confirmar si se permite el uso comercial. Es un riesgo legal relevante para producción.
- El autor advierte que no todas las muestras de entrenamiento fueron revisadas manualmente, por lo que pueden existir datos no verificados que afecten a la calidad de las respuestas.
- La evaluación automática (LLM Judge) es más indulgente que la humana: 94,98% frente a 87,21% de respuestas adecuadas, lo que indica un posible sesgo optimista en las métricas reportadas.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar componentes STAR o feedback que no se correspondan con la respuesta original.
- La tasa de parseo JSON no es del 100%: un 0,50% de fallos en el conjunto de test completo y un 2,23% en la muestra de evaluación humana.
- El modelo tiene solo 7 descargas y 0 likes, con lo que carece de validación por parte de la comunidad.
- No se documentan la longitud de contexto efectiva ni los idiomas soportados más allá del coreano.
- El tamaño del repositorio (8,1 GB) sugiere pesos en precisión completa o bfloat16; no se ofrecen versiones cuantizadas GGUF en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/by0101/qwen3-4b-star-qlora-r16-v3-merged
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
