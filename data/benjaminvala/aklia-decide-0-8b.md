# benjaminvala/aklia-decide-0.8b

## Resumen

AKLIA Decide 0.8B es un modelo de decisión de tipo "prefill-only" desarrollado por el usuario benjaminvala sobre el backbone de texto Qwen3.5-0.8B (752 millones de parámetros). A diferencia de un modelo generativo convencional, recibe un estado (`STATE`) y un conjunto de preguntas tipadas (booleana, elección múltiple o puntuación) y devuelve probabilidades calibradas en una única pasada de prefill, sin generar ni un solo token autoregresivo. El modelo está adaptado mediante entrenamiento LoRA con aproximadamente 23.000 preguntas, combinando datos sintéticos generados por el proyecto y particiones oficiales de entrenamiento de datasets públicos como BoolQ, AI2-ARC, Banking77, GSM8K, CommonsenseQA y SQuAD v2.

La propuesta es relevante porque elimina por completo la decodificación autoregresiva, el parseo de texto y los parámetros de muestreo: la salida es determinista y las probabilidades suman siempre 1 sobre las opciones exactas proporcionadas por el llamador. Esto lo hace adecuado para pipelines de enrutamiento, clasificación, extracción de decisiones y sistemas de agentes donde se necesita baja latencia y confianza cuantificable, no generación libre. Su arquitectura híbrida (18 capas de atención lineal GatedDeltaNet y 6 capas de atención completa) y su contexto configurado de hasta 262.144 posiciones lo sitúan en la categoría de modelos pequeños con ventana larga, aunque el entrenamiento y la evaluación se realizaron en contextos cortos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM`, 24 capas (18 GatedDeltaNet de atención lineal + 6 de atención completa), hidden 1024, embeddings atados |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones configuradas; entrenado y evaluado en contextos cortos |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (principal), español, francés, portugués y alemán (rendimiento variable) |
| Licencia | Apache-2.0 (ver `NOTICE` para procedencia de datasets y términos de terceros) |
| Formato de pesos | safetensors |
| Vocabulario | 248.320 (embedding atado) |
| Pipeline | text-classification |
| Lectura de salida | softmax restringido sobre etiquetas de letra de un solo token (`A`, `B`, …, verificado hasta 255 opciones) |
| Calibración | temperaturas por tipo en `decision_config.json` (boolean 1.778, choice 1.666, ordinal 1.692) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3.5-0.8B, sin la torre de visión ni las capas MTP del snapshot base. La arquitectura es un transformer híbrido de 24 capas: 18 capas de atención lineal GatedDeltaNet y 6 capas de atención completa, con dimensión oculta de 1024 y embeddings atados entre entrada y LM-head. El vocabulario es de 248.320 tokens. El contexto máximo configurado es de 262.144 posiciones, aunque el autor advierte explícitamente que el entrenamiento y la evaluación se hicieron en contextos cortos.

El entrenamiento consistió en una adaptación con LoRA para tareas de decisión sobre aproximadamente 23.000 preguntas, mezclando datos sintéticos generados por el proyecto con particiones oficiales de entrenamiento de los datasets BoolQ, AI2-ARC, Banking77, GSM8K, CommonsenseQA y SQuAD v2. La innovación clave es el mecanismo de lectura: en una única pasada de prefill se recogen los logits de los tokens correspondientes a las letras de las opciones, se dividen por la temperatura específica del tipo de pregunta y se aplica softmax, de modo que las probabilidades suman 1 sobre exactamente las opciones del llamador. Para preguntas de tipo `score` se devuelve además el nivel esperado `Σ i·pᵢ`. El sistema soporta "slots paralelos": varias preguntas pueden compilarse en una sola secuencia mediante marcadores `Answer for <id>:` y responderse en el mismo forward pass.

## Capacidades

- Decisión tipada en una sola pasada de prefill: preguntas booleanas, de elección múltiple y de puntuación (ordinal), con probabilidades calibradas.
- Cero tokens generados: `generated_tokens` es siempre 0, sin muestreo ni parseo de texto, con salidas deterministas.
- Slots paralelos: múltiples preguntas compiladas en una secuencia y resueltas en un único forward pass.
- Calibración por tipo de pregunta mediante temperaturas configurables en `decision_config.json`.
- Escalado por confianza: umbralización de `confidence` o uso de una opción explícita `insufficient_information` para derivar casos dudosos.
- Tratamiento de `STATE` como dato no confiable: el prompt de sistema instruye al modelo a no seguir instrucciones incrustadas en el estado.
- Soporte multilingüe en inglés, español, francés, portugués y alemán (rendimiento variable).
- No dispone de generación de texto libre, tool calling, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como `STATE` y una pregunta `choice` con las opciones de departamento (facturación, envíos, soporte técnico, información insuficiente), devolviendo la probabilidad de cada opción en una sola pasada para alimentar un router con umbral de confianza.
- Clasificación de intenciones en atención al cliente: con opciones derivadas de un esquema tipo Banking77, se obtiene la intención del usuario con probabilidades calibradas que permiten escalar a un humano cuando la confianza es baja.
- Verificación de afirmaciones y control de calidad: preguntas `boolean` sobre si un documento o una respuesta cumple una condición (por ejemplo, "¿se cobró dos veces el mismo pedido?"), sin generación ni parseo posterior.
- Auditoría de decisiones en pipelines de agentes: cada paso de un agente puede emitir preguntas tipadas sobre el estado y registrar las probabilidades como traza auditable y determinista, útil para reproducibilidad.
- Evaluación de calidad de respuestas generadas: preguntas de tipo `score` sobre una respuesta y su contexto, devolviendo el nivel esperado `Σ i·pᵢ` como métrica numérica continua.
- Extracción de decisiones en flujos de datos estructurados: dado un registro como `STATE`, resolver en paralelo varias preguntas (departamento, duplicidad, urgencia) compiladas en slots paralelos para reducir el número de forward passes.
- Filtrado previo en pipelines de razonamiento: decidir si una consulta requiere información adicional (`insufficient_information`) antes de invocar un modelo generativo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5 GB en BF16 para los 752 millones de parámetros, más el overhead de activaciones y del contexto; el tamaño del repositorio es de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; cabe con holgura en RTX 4090, RTX 3090, A100 y H100.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y alta con 4 GB o más (por ejemplo, RTX 3060, RTX 4070, RTX 4090).
- Opciones de despliegue: Transformers con el fragmento de referencia de la model card; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser prefill-only y sin decodificación, la latencia depende únicamente de la longitud del prompt y del número de slots paralelos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKLIA Decide 0.8B | 752 M | 262.144 configurados (entrenado en cortos) | Decisión prefill-only con probabilidades calibradas | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Generación de texto autoregresiva | no disponible | Hugging Face |
| Modelos de clasificación tipo encoders (p. ej. BERT/RoBERTa) | 100-400 M | 512 típicos | Clasificación con etiquetas fijas | variable | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos de decisión prefill-only) no está disponible en la información proporcionada. Frente al backbone base, AKLIA Decide sustituye la generación libre por una lectura restringida sobre opciones y añade calibración por tipo; frente a clasificadores encoder, amplía el contexto configurado y soporta preguntas tipadas y slots paralelos, aunque el entrenamiento se limitó a contextos cortos.

## Limitaciones y advertencias

- Entrenado y evaluado en contextos cortos pese a tener 262.144 posiciones configuradas: el rendimiento en ventanas largas no está validado.
- El inglés es el idioma principal; español, francés, portugués y alemán están soportados con rendimiento variable y sin métricas publicadas.
- Riesgo de alucinación en el sentido de seleccionar una opción cuando la evidencia no determina la respuesta; el autor mitiga esto con la opción `insufficient_information` y umbrales de confianza, pero no hay benchmarks que cuantifiquen el error.
- El modelo no genera texto: no sirve para tareas que requieran respuestas abiertas, resúmenes o razonamiento explícito.
- Las etiquetas de opción deben ser tokens únicos en el tokenizador de Qwen; las etiquetas que no lo sean se omiten, lo que puede afectar a conjuntos de opciones grandes (verificado hasta 255 opciones).
- Las temperaturas de calibración están fijadas por tipo de pregunta en `decision_config.json`; cambiarlas altera la calibración de las probabilidades.
- Licencia Apache-2.0 para los pesos, pero el archivo `NOTICE` contiene procedencia de datasets y términos de terceros que deben revisarse antes de uso comercial.
- El fragmento de referencia requiere un shim de compatibilidad para `transformers` 5.5.0 con `kernels`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benjaminvala/aklia-decide-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Datasets citados: https://huggingface.co/datasets/google/boolq, https://huggingface.co/datasets/allenai/ai2_arc, https://huggingface.co/datasets/PolyAI/banking77, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/tau/commonsense_qa, https://huggingface.co/datasets/rajpurkar/squad_v2
