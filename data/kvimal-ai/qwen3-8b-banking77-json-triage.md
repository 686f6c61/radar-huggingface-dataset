# KVimal-ai/qwen3-8b-banking77-json-triage

## Resumen

El modelo `KVimal-ai/qwen3-8b-banking77-json-triage` es un adaptador QLoRA (PEFT) entrenado sobre el modelo base `unsloth/Qwen3-8B-unsloth-bnb-4bit`, que a su vez deriva de Qwen3-8B. Lo desarrolla el usuario KVimal-ai y su propósito es convertir mensajes de soporte bancario en lenguaje natural en salidas JSON estrictas con dos campos: `intent` (una de 77 categorías del dataset Banking77) y `department` (departamento de enrutamiento). El problema que resuelve es el triaje automático de tickets de atención al cliente en el sector bancario, generando una estructura consumible por sistemas downstream sin postprocesado frágil.

El modelo es relevante porque combina un LLM de 8 000 millones de parámetros con la disciplina de formato JSON estricto exigida en producción, algo que los modelos generalistas rara vez garantizan de forma consistente. El adaptador es pequeño (0,2 GB en el repositorio) y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en pipelines empresariales. La información disponible sobre arquitectura interna del modelo base no se detalla en la model card del adaptador; el contexto, el número de parámetros y demás especificaciones de Qwen3-8B no se han publicado en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre Qwen3-8B (transformer decoder-only, base cuantizada en 4 bits) |
| Parametros totales | No disponible (adaptador de bajo rango; el modelo base Qwen3-8B tiene 8 000 millones, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en bnb-4bit (QLoRA); el adaptador en safetensors sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); el modelo base se distribuye en formato Unsloth bnb-4bit |

## Arquitectura y entrenamiento

Se trata de un adaptador QLoRA de bajo rango sobre el checkpoint `unsloth/Qwen3-8B-unsloth-bnb-4bit`, es decir, un Qwen3-8B con los pesos base cuantizados a 4 bits mediante bitsandbytes y adaptado con Low-Rank Adaptation. El entrenamiento se realizó con Unsloth, según indican las etiquetas del repositorio, y se prolongó durante 250 pasos, lo que equivale a 0,2 épocas sobre el dataset `PolyAI/banking77`. No se especifican en la model card el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no reside en la arquitectura, sino en la formulación de la tarea: el modelo se entrena para emitir exclusivamente JSON válido con dos claves (`intent` y `department`), lo que elimina la necesidad de parsers tolerantes a errores en producción. La model card no documenta detalles sobre la función de pérdida, el masking de etiquetas ni el preprocesado del dataset Banking77.

## Capacidades

- Clasificación de intención en 77 categorías bancarias finas a partir de texto libre del cliente.
- Generación de JSON estricto con los campos `intent` y `department`, con una tasa de formato válido del 100 % en la evaluación reportada.
- Enrutamiento a departamento de soporte (`General_Banking_Support` en el ejemplo disponible).
- Extracción de estructura a partir de mensajes no estructurados y potencialmente ambiguos.
- Capacidad de razonamiento y generación general heredada del modelo base Qwen3-8B (no evaluada en la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Triaje automático de tickets de banca: el modelo recibe el mensaje del cliente y devuelve un JSON con la intención y el departamento, que un sistema de ticketing puede usar para enrutar sin intervención humana.
- Enrutamiento a colas de soporte especializadas: al clasificar en 77 categorías, permite dirigir consultas de tarjetas, transferencias, cargos o préstamos al equipo adecuado.
- Preetiquetado para anotación humana: el JSON generado sirve como borrador que los anotadores revisan, reduciendo el coste de etiquetado de nuevos tickets.
- Análisis de volumen de consultas: agregando las intenciones predichas se obtienen métricas de demanda por tipo de incidencia para priorizar recursos.
- Integración en pipelines de CI/CD de soporte: al garantizar JSON válido, el adaptador puede desplegarse tras un servicio de inferencia y validarse automáticamente con un esquema JSON.
- Clasificación en tiempo real dentro de un chatbot: el modelo puede invocarse en cada turno para decidir si la conversación debe derivarse a un agente humano y a qué departamento.
- Filtrado y priorización de correos entrantes: el mensaje se clasifica antes de llegar a la bandeja del agente, marcando urgencias por intención (por ejemplo, cargos no reconocidos).

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Tasa de JSON valido | 100 % (100/100) | Split de test no visto |
| Precision de intencion estricta | 73 % | 77 clases finas, 250 pasos, 0,2 epocas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se ofrecen comparaciones con modelos alternativos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un Qwen3-8B cuantizado en 4 bits, la huella del modelo base ronda los 5-6 GB, aunque este dato no se confirma en la model card.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del modelo base (8B en 4 bits) es plausible que quepa en GPUs de consumo con 8-12 GB de VRAM, pero no se aporta evidencia.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y fusionar o aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos de clasificación de intenciones ni con alternativas basadas en Qwen3 u otras familias. Tampoco se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada: el 73 % de acierto estricto sobre 77 clases implica que aproximadamente uno de cada cuatro tickets se clasifica incorrectamente, lo que exige revisión humana o umbrales de confianza en producción.
- Entrenamiento corto: solo 250 pasos y 0,2 épocas, lo que sugiere un ajuste superficial y posible infrautilización del dataset.
- Idioma: el adaptador está etiquetado únicamente para inglés; su comportamiento en castellano u otros idiomas no está evaluado.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre Banking77, puede heredar los sesgos de dominio y de distribución de ese dataset.
- Riesgo de alucinación: aunque el formato JSON es estricto, el contenido de `intent` y `department` puede ser incorrecto o inventar categorías fuera de las 77 si la entrada es ambigua o anómala.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y del checkpoint Unsloth utilizados.
- Producción: no se documentan pruebas de robustez ante entradas adversarias, mensajes muy largos ni ruido tipográfico.
- Fecha de creación: el repositorio figura creado en 2026-12-05, dato que conviene contrastar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KVimal-ai/qwen3-8b-banking77-json-triage
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
