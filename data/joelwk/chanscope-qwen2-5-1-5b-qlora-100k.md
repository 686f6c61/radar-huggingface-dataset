# joelwk/chanscope-qwen2.5-1.5b-qlora-100k

## Resumen
`joelwk/chanscope-qwen2.5-1.5b-qlora-100k` es un adaptador LoRA/QLoRA entrenado por el usuario joelwk sobre el modelo base Qwen2.5-1.5B, orientado a la generación de respuestas en comunidades online (proyecto Chanscope). Su objetivo es comparar el rendimiento de un modelo pequeño (1.5B) frente a uno de 7B (OLMo 3 7B, con su adaptador hermano `joelwk/chanscope-olmo-3-7b-qlora-100k`) entrenados ambos con exactamente los mismos 100.000 pares de entrenamiento durante una época, midiendo la mejora en Bits per Byte (BPB) sobre un conjunto de validación de 22.997 respuestas reales.

El adaptador se distribuye mediante PEFT en formato safetensors (0,2 GB de repositorio) y se apoya en Qwen2.5-1.5B, un transformer denso de 1.500 millones de parámetros con ventana de contexto de 32.768 tokens en su versión base. La licencia declarada es Apache 2.0. Los resultados publicados muestran que Qwen2.5-1.5B reduce su BPB de 1,3366 a 1,2006 tras el ajuste (ganancia de 0,1361, IC 95% [0,1324, 0,1397]), frente a la mejora de OLMo 3 7B (de 1,2576 a 1,1112, ganancia de 0,1464). Es relevante como experimento de control para evaluar hasta qué punto un modelo pequeño puede acercarse a uno grande cuando ambos reciben el mismo datos y el mismo número de épocas.

No se proporcionan datos de idiomas soportados, cuantización ni benchmarks estandarizados; la evaluación es específica del dominio de respuestas comunitarias y se apoya únicamente en BPB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA/QLoRA (PEFT) sobre Qwen2.5-1.5B |
| Parametros totales | No disponible (el base Qwen2.5-1.5B tiene ~1.5B; el adaptador no los declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (el base Qwen2.5-1.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter, repo 0,2 GB) |

## Arquitectura y entrenamiento
El adaptador se construye sobre el transformer denso Qwen2.5-1.5B de Alibaba Qwen. El ajuste emplea QLoRA (LoRA con cuantización del base en 4 bits durante el entrenamiento). La ficha únicamente informa de que entrenó sobre 100.000 pares (post, respuesta) durante una época, supervisado, con el mismo conjunto de datos que el adaptador equivalente sobre OLMo 3 7B. No se detallan el rango/alpha de LoRA, los módulos adaptados, la composición del dataset ni el uso de RLHF/DPO.

La innovación destacable no es arquitectónica sino metodológica: un control emparejado que fija datos (100.000 pares), épocas (1), conjunto de validación (22.997 respuestas retenidas) y un test set bloqueado, permitiendo comparar de forma directa la ganancia en BPB de un 1.5B frente a un 7B. Se registra un coste de entrenamiento de 1,24 horas de GPU (coste 7,04, unidad no especificada) para el 1.5B; los valores de horas GPU de OLMo 3 7B figuran como "NOT_EVALUATED".

## Capacidades
- Generación de texto corto orientada a respuestas breves (máximo 100 tokens nuevos en los ejemplos de la ficha, con `temperature 0.8`, `top-p 0.9`, `top-k` desactivado).
- Modelado de conversaciones de comunidad: dada una publicación semilla, produce una réplica.
- Inferencia en formato instructivo heredada de Qwen2.5-1.5B (etiquetas de rol de chat; soporte de tool calling no confirmado para este adaptador).
- Multilingüismo no confirmado en la ficha (el base Qwen2.5 es multilíngüe, pero no hay datos del adaptador).
- No se documentan capacidades de visión, audio, modo pensamiento ni agentes.

## Casos de uso
- Generación de respuestas de comunidad en foros y chats: dado un post semilla, el adaptador produce una réplica breve; es aplicable por su entrenamiento específico sobre 100.000 pares de respuestas reales de este dominio y su bajo coste de despliegue (1.5B).
- Control de calidad en pipelines de entrenamiento: servir como línea base emparejada frente a adaptadores de mayor tamaño (OLMo 3 7B) para cuantificar la brecha de rendimiento con los mismos datos.
- Evaluación mediante BPB en producción: puntuar automáticamente respuestas candidatas frente a respuestas registradas usando Bits per Byte como métrica de perplejidad por byte, útil en A/B tests de generadores de réplicas.
- Prototipado de asistentes conversacionales en inglés para redes sociales con recursos limitados: al caber en GPU de consumo, permite iterar rápidamente sobre el estilo de respuesta antes de escalar a modelos grandes.
- Moderación asistida por borrador: generar propuestas de respuesta para revisión humana en hilos de soporte comunitario.
- Investigación sobre eficiencia de fine-tuning: comparar coste (1,24 h GPU declaradas) y mejora en BPB respecto a modelos 5x mayores para decidir inversión en cómputo de entrenamiento.
- Benchmarks internos de adaptadores LoRA: verificar reproducibilidad y efecto de hiperparámetros de QLoRA sobre un dataset público fijo.

## Benchmarks y rendimiento
Resultados de validación (BPB, menor es mejor) sobre 22.997 respuestas emparejadas:

| Modelo | BPB base ↓ | BPB 100K ↓ | Ganancia ↑ | IC 95% ganancia | Horas GPU |
|---|---:|---:|---:|---:|---:|
| OLMo 3 7B | 1,2576 | 1,1112 | 0,1464 | [0,1426, 0,1503] | NOT_EVALUATED |
| Qwen2.5 1.5B | 1,3366 | 1,2006 | 0,1361 | [0,1324, 0,1397] | 1,24 |

Diferencias emparejadas:
- Distancia inicial (Qwen base − OLMo base): 0,0790 BPB, IC 95% [0,0772, 0,0809].
- Distancia final (Qwen 100K − OLMo 100K): 0,0894 BPB, IC 95% [0,0882, 0,0905].
- Diferencia de mejora (OLMo ganancia − Qwen ganancia): 0,0104 BPB, IC 95% [0,0087, 0,0119], favorable a OLMo.

En 50 posts retenidos se generaron 200 salidas (4 checkpoints × 50), revisadas por humanos y aceptadas; la fuente se corta en la descripción de los checks automáticos. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; por tamaño del base Qwen2.5-1.5B, entre ~3 y 4 GB en fp16/bf16 y por debajo de 2 GB con cuantización de 4 bits (estimación general, no publicada por el autor).
- GPU recomendadas: no disponibles en la ficha. Cualquier GPU consumer con ≥4–6 GB de VRAM debería poder cargar el base en precisión reducida; el adaptador (0,2 GB) queda acoplado al base.
- GPU de consumo: sí, presumiblemente en RTX 3060, 4060Ti, 4090, etc. (no confirmado por el autor).
- Opciones de despliegue: PEFT (`PeftModel` sobre `transformers`); despliegue estándar mediante vLLM/TGI/llama.cpp no documentado para este adaptador, y la conversión a GGUF exigiría fusionar previamente el LoRA con el base.
- Latencia y throughput: no disponibles. El coste de entrenamiento declarado es 1,24 horas de GPU.

## Comparativa con modelos similares

| Modelo | Base | Parametros | BPB 100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | Qwen2.5-1.5B | ~1.5B | 1,2006 | Apache 2.0 | Hugging Face (0 descargas al publicar) |
| `chanscope-olmo-3-7b-qlora-100k` | OLMo 3 7B | ~7B | 1,1112 | no disponible | Hugging Face |
| Qwen2.5-1.5B sin ajuste | — | ~1.5B | 1,3366 | Apache 2.0 | Hugging Face |

La única comparativa publicada es la del adaptador hermano OLMo 3 7B: con los mismos datos, OLMo mantiene una ventaja de ~0,0894 BPB final y mejora 0,0104 BPB más que el 1.5B, mientras que el 1.5B es notablemente más barato de entrenar (1,24 h GPU declaradas).

## Limitaciones y advertencias
- El autor no documenta sesgos; al entrenarse sobre respuestas reales de comunidad, puede reproducir sesgos, ruido y trolling del dataset.
- Riesgo de alucinación: en los ejemplos mostrados, la salida de Qwen2.5-1.5B 100K repite el post o produce respuestas incoherentes ("No problem, he can get a card with a 0 on it"), evidenciando baja fiabilidad factual y seguimiento débil de contexto.
- La métrica BPB mide sorpresa sobre la respuesta registrada, no calidad percibida; no hay evaluación humana cuantitativa publicada más allá de la declaración de aceptación de 200 salidas.
- Idiomas no declarados; el entrenamiento usa un único dominio (réplicas de comunidad) y una longitud máxima de 100 tokens nuevos en las pruebas.
- Licencia Apache 2.0 heredada; el adaptador no añade restricciones adicionales conocidas, pero el uso comercial no ha sido verificado en producción.
- Repositorio sin descargas ni likes en el momento de la consulta; se recomienda revisar el estado y el mantenimiento antes de integrarlo.

## Enlaces
- Hugging Face: https://huggingface.co/joelwk/chanscope-qwen2.5-1.5b-qlora-100k
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Adaptador hermano OLMo 3 7B: https://huggingface.co/joelwk/chanscope-olmo-3-7b-qlora-100k
- Colección Chanscope | Community Reply Modeling at 100K (referenciada en la model card; URL no disponible en el material proporcionado)
