# ipartzix/qwen3-0.6b-banking77-v1

## Resumen

Qwen3-0.6B Banking77 v1 es un ajuste fino por LoRA del modelo Qwen3-0.6B de Alibaba, especializado en clasificación de intenciones bancarias sobre el conjunto de datos Banking77. Lo desarrolla el usuario independiente ipartzix y está pensado como un clasificador ligero de intenciones para mensajes de clientes de banca, capaz de asignar cualquiera de las 77 etiquetas del dataset con una precisión reportada del 91,25 % sobre 400 mensajes de test reservados.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con aproximadamente 596 millones de parámetros, y se distribuye en formato safetensors con licencia Apache 2.0. El ajuste LoRA se ha fusionado en los pesos base, de modo que el repositorio contiene un modelo estándar de `transformers` que se carga como cualquier Qwen3, sin necesidad de adaptadores separados.

Su relevancia radica en que demuestra que un modelo de menos de 1.000 millones de parámetros, ejecutable en hardware de consumo, puede superar a modelos propietarios mucho mayores en una tarea acotada de clasificación cuando se ajusta específicamente. Es un ejemplo útil de destilación de tarea sobre un modelo pequeño para entornos con restricciones de latencia, coste o privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino por LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-0.6B; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el repositorio se publica en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,2 GB |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-0.6B |
| Dataset de ajuste | PolyAI/banking77 (CC BY 4.0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del transformer denso Qwen3-0.6B mediante LoRA, con los adaptadores posteriormente fusionados en los pesos del modelo base. No se documentan en la model card el número de tokens de entrenamiento, la composición exacta del dataset más allá de Banking77, ni si se aplicaron etapas de RLHF o DPO; se trata de un ajuste de tarea sobre un dataset de clasificación de intenciones.

El entrenamiento se realizó sobre PolyAI/banking77, un conjunto de mensajes de clientes bancarios etiquetados con 77 intenciones. La model card indica que se usó una única semilla de entrenamiento y que la evaluación se hizo sobre 400 mensajes de test reservados, con una precisión del 91,25 %. El autor advierte explícitamente que, con ese tamaño de muestra, las diferencias de uno o dos puntos porcentuales deben considerarse ruido. No se detallan hiperparámetros, tasa de aprendizaje, número de épocas ni estrategia de enmascarado de pérdida.

Una particularidad relevante es el formato de prompt fijo que el modelo espera: una instrucción de clasificación seguida de `Message: <mensaje>` y `Intent:`, tras lo cual el modelo emite un nombre de intención y se detiene. Este formato debe respetarse exactamente para obtener el comportamiento esperado.

## Capacidades

- Clasificación de intenciones bancarias en 77 categorías del dataset Banking77.
- Generación de texto autoregresiva heredada del modelo base Qwen3-0.6B.
- Respuesta corta: emite un nombre de intención y se detiene, sin explicaciones adicionales.
- Formato de prompt específico y obligatorio para la tarea de clasificación.
- Capacidad multilingüe: no documentada; la model card no especifica idiomas.
- Tool calling / function calling: no documentado para este ajuste.
- Razonamiento multi-paso o modo agente: no documentado.
- Modo thinking: no documentado; la model card no menciona etiquetas think.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: el modelo clasifica el mensaje entrante en una de las 77 intenciones y permite dirigirlo al equipo o flujo correspondiente, con una precisión reportada del 91,25 % sobre el conjunto de evaluación.
- Triaje en atención al cliente: al ejecutarse en hardware modesto, puede desplegarse junto al sistema de chat para etiquetar en tiempo real cada mensaje antes de la respuesta automática o humana.
- Preetiquetado de datos para anotación: sirve como primer paso automático en pipelines de etiquetado de conversaciones bancarias, reduciendo el trabajo manual de revisión.
- Clasificación en entornos con requisitos de privacidad: al ser un modelo pequeño y desplegable on-premise, permite procesar mensajes financieros sin enviarlos a APIs externas.
- Filtrado y monitorización de conversaciones: permite agrupar grandes volúmenes de mensajes por intención para analítica de producto, detección de temas recurrentes o alertas de fricción.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para fine-tuning adicional en dominios bancarios específicos o con etiquetas propias.
- Evaluación comparativa de modelos pequeños: útil como referencia de hasta dónde llega un modelo de 0,6B ajustado frente a modelos propietarios en una tarea acotada.

## Benchmarks y rendimiento

| Modelo | Tarea | Precision |
|---|---|---|
| Qwen3-0.6B Banking77 v1 | Banking77, 400 mensajes de test | 91,25 % |
| Gemini 3.5 Flash-Lite (77 etiquetas en el prompt) | Banking77, mismos 400 mensajes | 77,75 % |

Los datos proceden de la model card del autor. Se basan en una única semilla de entrenamiento y 400 mensajes, por lo que el propio autor advierte que diferencias de uno o dos puntos son ruido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,2-1,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica cabe holgadamente en GPUs de 4-6 GB.
- En cuantización de 8 bits o 4 bits (si se genera GGUF/AWQ por cuenta propia) el modelo ocuparía menos de 1 GB, aunque el repositorio no incluye versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: `transformers`, Text Generation Inference (el repo incluye el tag `text-generation-inference`), vLLM, llama.cpp/Ollama si se convierte a GGUF, y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B Banking77 v1 | 596 M | No disponible | Clasificacion de intenciones (fine-tune) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596 M | No disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Gemini 3.5 Flash-Lite | No disponible | No disponible | Modelo propietario general | Propietaria | API de Google |

La comparación directa con el modelo base Qwen3-0.6B no está documentada en la model card (no se reporta la precisión del base sin ajuste). Frente a Gemini 3.5 Flash-Lite, el autor reporta 91,25 % frente a 77,75 % en la misma muestra, con la advertencia sobre el tamaño reducido de la evaluación.

## Limitaciones y advertencias

- Evaluación limitada: 400 mensajes de test y una sola semilla de entrenamiento; las diferencias de uno o dos puntos porcentuales deben tratarse como ruido.
- Dominio restringido: el modelo está ajustado exclusivamente a las 77 intenciones de Banking77; fuera de ese conjunto de etiquetas no se garantiza un comportamiento correcto.
- Formato de prompt rígido: debe respetarse exactamente el formato indicado en la model card, incluido el texto `Message:` e `Intent:`.
- Etiquetas atípicas: `Refund_not_showing_up` (con R mayúscula) y `reverted_card_payment?` (con signo de interrogación final) requieren mapeo explícito antes de comparar salidas.
- Idiomas: no documentados; se desconoce el comportamiento en castellano u otros idiomas distintos del inglés del dataset.
- Riesgo de alucinación: al ser un modelo generativo, puede emitir etiquetas que no pertenezcan a la lista de 77 intenciones si la entrada se aleja del formato esperado.
- Sesgos: no documentados; el dataset Banking77 procede de mensajes reales de clientes y puede arrastrar sesgos de dominio y de idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el dataset Banking77 tiene licencia CC BY 4.0, por lo que conviene revisar las obligaciones de atribución si se redistribuye el modelo o los datos derivados.
- Sin cuantizaciones oficiales publicadas ni datos de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipartzix/qwen3-0.6b-banking77-v1
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Codigo y resultados: https://github.com/ipartzix/banking-intent-intelligence
