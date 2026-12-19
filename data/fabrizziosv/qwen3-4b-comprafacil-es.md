# FabrizzioSV/qwen3-4b-comprafacil-es

## Resumen

Qwen3-4B CompraFácil (español) es un adaptador LoRA en español ajustado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por FabrizzioSV en el marco de un proyecto académico (UPAO, asignatura de Modelos Generativos de IA, Grupo 06). Su objetivo es actuar como "Fácil", un asistente de atención al cliente para la tienda ficticia CompraFácil Trujillo, generando respuestas en español a partir de un prompt de sistema que incluye "Datos del sistema" y "Políticas" proporcionados por un orquestador.

El ajuste se realizó con QLoRA (cuantización NF4 en 4 bits) usando Unsloth sobre el modelo base de 4.000 millones de parámetros, con un dataset de 3.236 filas de entrenamiento y 183 de validación derivado de Bitext traducido automáticamente. El repositorio ocupa 8,1 GB y se distribuye bajo licencia Apache 2.0. Es relevante como ejemplo reproducible de fine-tuning eficiente en una GPU consumer (T4 de Colab, 10,39 GB de VRAM pico) para un dominio vertical de atención al cliente en español, aunque su utilidad en producción es limitada por tratarse de una tienda ficticia y de datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT); cuantización QLoRA NF4 durante el entrenamiento |
| Parametros totales | 4B en el modelo base (el adaptador LoRA añade un conjunto reducido de parámetros; el recuento exacto del adaptador no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (secuencia máxima de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | NF4 (4 bits) durante el entrenamiento QLoRA; no se especifican formatos de cuantización para inferencia |
| Idiomas soportados | Español (etiqueta `es` en la model card); la metadata de Hugging Face lista `en` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería PEFT; adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó con QLoRA en 4 bits (NF4) usando Unsloth, con configuración LoRA de rango 16, alpha 32, dropout 0.0 y módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se empleó un learning rate de 0.0002 con scheduler cosine y warmup de 0.05, batch efectivo de 16, 2 épocas, secuencia máxima de 1536 tokens y semilla 42. La pérdida se calculó únicamente sobre las respuestas del asistente (masking de los turnos del usuario).

Los datos provienen del dataset FabrizzioSV/bitext-comprafacil-es, con 3.236 filas de entrenamiento y 183 de validación. El entrenamiento se ejecutó en una GPU T4 de Google Colab durante 121,5 minutos, con un pico de VRAM de 10,39 GB. La pérdida final fue de 0,336 en entrenamiento y 0,2497 en validación. El seguimiento del experimento está disponible en un run de Weights & Biases alojado en CoreWeave.

## Capacidades

- Generación de texto en español orientada a atención al cliente en el dominio de la tienda ficticia CompraFácil Trujillo.
- Respuesta condicionada a un prompt de sistema con secciones "Datos del sistema" y "Políticas" proporcionadas por un orquestador externo.
- Conversación multi-turno dentro del contexto definido por el orquestador (secuencia de entrenamiento de hasta 1536 tokens).
- Hereda las capacidades generales de Qwen3-4B-Instruct-2507 (razonamiento, código, matemáticas, tool calling), aunque el ajuste LoRA está especializado en el dominio de atención al cliente y no se documenta el grado de retención de esas capacidades.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la model card.

## Casos de uso

- Asistente de atención al cliente en un entorno de demostración académica: el modelo genera respuestas en español a partir de un prompt de sistema con datos del pedido y políticas de la tienda, reproduciendo el flujo de un orquestador real en un entorno controlado.
- Evaluación de pipelines de QLoRA en español: sirve como referencia reproducible (hiperparámetros, pérdidas, tiempo de entrenamiento en T4) para comparar configuraciones de fine-tuning eficiente en dominios verticales.
- Prototipado de chatbots de soporte con contexto inyectado: el modelo puede integrarse en un orquestador que pase "Datos del sistema" y "Políticas" en cada turno, permitiendo iterar sobre el diseño del prompt de sistema sin reentrenar.
- Generación de respuestas a consultas frecuentes sobre pedidos y políticas: útil para construir un corpus sintético de respuestas en español que luego se revise manualmente antes de usar en producción.
- Investigación sobre degradación de capacidades tras fine-tuning LoRA: permite medir cuánto retiene el modelo base de sus habilidades generales (código, matemáticas) después de un ajuste de dominio con 2 épocas y 3.236 ejemplos.
- Base para fine-tuning adicional en un dominio real: el adaptador y la receta de entrenamiento pueden servir de punto de partida para ajustar sobre datos reales de una tienda o servicio, sustituyendo el dataset sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de entrenamiento (0,336) y validación (0,2497), sin métricas de evaluación como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 4.000 millones de parámetros; el adaptador LoRA añade una fracción pequeña. El pico de VRAM durante el entrenamiento QLoRA en 4 bits fue de 10,39 GB en una T4.
- GPU recomendadas: no se especifican en la model card. El entrenamiento se realizó en una NVIDIA T4 de Google Colab.
- Cabe en GPU consumer: no se documenta explícitamente, pero el entrenamiento en 4 bits cabe en una T4 (16 GB), lo que sugiere que la inferencia del modelo base cuantizado también cabe en GPUs consumer de 8-16 GB.
- Opciones de despliegue: no se documentan en la model card. Al ser un adaptador PEFT sobre Qwen3-4B-Instruct-2507, requeriría cargar el modelo base y aplicar el adaptador; no se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B CompraFácil (español) | 4B (base) + adaptador LoRA | No disponible (entrenamiento a 1536 tokens) | Sin benchmarks publicados; pérdida de validación 0,2497 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otros modelos de atención al cliente en español ajustados con LoRA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Datos de entrenamiento traducidos automáticamente y diálogos sintéticos: la calidad y naturalidad de las respuestas puede estar limitada por el dataset de origen.
- La tienda CompraFácil Trujillo es ficticia y el proyecto es académico; el modelo no debe usarse para decisiones reales sobre pedidos o pagos.
- Uso previsto restringido: el modelo debe invocarse con un prompt de sistema que incluya "Datos del sistema" y "Políticas" proporcionados por un orquestador; no está diseñado para funcionar sin ese contexto.
- Evaluación limitada: la model card remite al repositorio para más detalles, pero no se publican benchmarks ni métricas de calidad de respuesta.
- Riesgo de alucinación: al ser un modelo de 4B ajustado sobre datos sintéticos, puede generar información incorrecta sobre políticas o pedidos si el contexto del orquestador es incompleto.
- La metadata de Hugging Face lista el idioma `en` mientras la model card declara `es`; conviene verificar el comportamiento multilingüe en la práctica.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset de origen pueden tener sus propias condiciones que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FabrizzioSV/qwen3-4b-comprafacil-es
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/FabrizzioSV/bitext-comprafacil-es
- Seguimiento del entrenamiento (Weights & Biases): https://forge.coreweave.com/wandb/rollogordo-antenor-orrego-private-university/comprafacil-qlora/runs/2hdan9eq
