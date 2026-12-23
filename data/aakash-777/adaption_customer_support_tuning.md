# aakash-777/adaption_customer_support_tuning

## Resumen

SmartSupport AI es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario aakash-777 para la Adaption Adaptive Intelligence Challenge. Su propósito es asistir a equipos de atención al cliente de comercio electrónico automatizando el análisis inicial de consultas: clasificación de intención, análisis de sentimiento, evaluación de urgencia, generación de respuesta sugerida y recomendación de escalado a un agente humano.

El modelo resuelve un problema operativo concreto: el volumen de consultas repetitivas y no estructuradas en soporte de e-commerce. Con 2.000 millones de parámetros en el modelo base y un adaptador LoRA de rango 32, el sistema está pensado como componente de apoyo a la decisión, no como agente autónomo de atención al cliente. El repositorio contiene únicamente el adaptador (0,1 GB), no los pesos completos del modelo base.

La relevancia actual radica en su enfoque de ajuste ligero con datos aumentados sintéticamente (de 1.000 a 19.999 registros) y evaluación automática con un modelo juez (Gemini 3.1 Pro), una metodología cada vez más común para validar adaptaciones de dominio en modelos pequeños desplegables en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA/PEFT |
| Parametros totales | 2B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador exportado en FP32 sin cuantizar; entrenamiento en BF16 mixto) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 sobre el modelo base Qwen/Qwen3.5-2B, con módulos objetivo k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj. El entrenamiento se realizó mediante Supervised Fine-Tuning (SFT) en la plataforma Adaption AutoScientist, con 3 épocas, learning rate 0,0002, scheduler coseno, warmup ratio 0,1, weight decay 0 y norma máxima de gradiente 1. Los pesos maestros entrenables se mantuvieron en FP32 y se exportaron como tensores FP32 sin cuantizar.

Los datos de entrenamiento partieron de un dataset sintético de 1.000 registros de soporte al cliente, expandido mediante Adaption Adaptive Data hasta 19.999 registros, de los cuales 19.584 se usaron para entrenamiento. La distribución de dominios es mayoritariamente corporativa y de negocios (52%), seguida de escritura y comunicación (12%), legal (7%), tecnología (7%), how-to (5%), carrera y entorno laboral (5%), finanzas personales (5%), código (2%), matemáticas (2%) y transporte (2%). Esta composición implica que el entrenamiento no es exclusivamente de soporte de e-commerce, lo que puede diluir la especialización. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificación de intención en siete categorías: refund, order tracking, payment issue, cancellation, damaged product, account issue y general inquiry.
- Análisis de sentimiento con tres clases: positivo, neutro y negativo.
- Evaluación de urgencia con tres niveles: baja, media y alta.
- Generación de respuestas sugeridas con tono profesional y empático.
- Recomendación de escalado a humano (sí/no).
- Procesamiento de consultas de cliente en inglés, orientado a flujos de triaje de soporte.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje automático de tickets de soporte: el modelo clasifica cada consulta entrante por intención y urgencia, permitiendo enrutarla a la cola adecuada antes de que la lea un agente humano. Es adecuado porque genera las cinco salidas estructuradas (intención, sentimiento, urgencia, respuesta, escalado) en una sola pasada.
- Borrador de respuestas para agentes: el modelo sugiere una respuesta profesional y empática que el agente revisa y edita antes de enviarla, reduciendo el tiempo de redacción en consultas repetitivas como seguimiento de pedidos o cancelaciones.
- Priorización de incidencias críticas: la evaluación de urgencia y la recomendación de escalado permiten detectar automáticamente casos de doble cargo o producto dañado y marcarlos como alta prioridad para atención inmediata.
- Análisis de sentimiento agregado: al clasificar el sentimiento de cada mensaje, el equipo puede monitorizar tendencias de satisfacción y detectar picos de insatisfacción por campaña, producto o canal.
- Clasificación de intención para métricas operativas: las siete categorías de intención permiten construir informes de volumen por tipo de incidencia sin etiquetado manual, útil para dimensionar equipos y detectar problemas recurrentes.
- Filtrado previo en bandeja de entrada: el modelo puede descartar o etiquetar consultas generales de bajo valor y destacar las que requieren intervención humana, funcionando como capa de decisión previa al agente.
- Prototipado de asistentes de soporte en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 2B, puede desplegarse en GPU de consumo para pruebas piloto antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Win rate del modelo base | 45% |
| Win rate del modelo ajustado | 55% |
| Ventaja de win rate | +10 puntos porcentuales |
| Muestras de evaluacion (held-out) | 200 |
| Win rate en Corporate & Business (evaluacion amplia) | 45% |
| Juez de evaluacion | Gemini 3.1 Pro (Adaption AutoScientist) |

Los win rates representan preferencias comparativas entre modelos y no deben interpretarse como precisión de clasificación. La evaluación amplia de Corporate & Business reportó un 45% de win rate, lo que sugiere que la mejora observada puede ser específica del dataset adaptado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 2B parámetros, por lo que en FP16 rondaría unos 4 GB de pesos y en cuantización de 4 bits aproximadamente 1,5-2 GB, pero estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible en la documentación. Por el tamaño del modelo base (2B), cabría en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, pero el autor no lo confirma.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 2B, aunque no hay confirmación oficial.
- Opciones de despliegue: el repositorio usa la librería PEFT; sería necesario cargar el modelo base Qwen/Qwen3.5-2B y aplicar el adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmartSupport AI (adaptador sobre Qwen3.5-2B) | 2B base + LoRA r32 | No disponible | Win rate 55% vs 45% base (200 muestras) | other | Hugging Face (adaptador) |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | Win rate 45% en la misma evaluacion | No disponible | Hugging Face |
| Alternativas de 2B para soporte | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA, no el modelo completo; es imprescindible descargar Qwen/Qwen3.5-2B para usarlo.
- La licencia es "other", sin detalle de condiciones de uso comercial en la información disponible; debe revisarse antes de producción.
- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- El dataset de entrenamiento no es exclusivamente de soporte de e-commerce: el 52% es corporativo y de negocios, con presencia de legal, tecnología, código y matemáticas, lo que puede reducir la especialización real en tareas de soporte.
- El ejemplo de salida de la model card es ilustrativo y no garantiza el comportamiento real del modelo.
- El win rate del 45% en la evaluación amplia de Corporate & Business indica que la mejora sobre el modelo base puede no generalizar fuera del dataset adaptado.
- Los win rates provienen de un juez automático (Gemini 3.1 Pro) sobre 200 muestras, una evaluación pequeña y no equivalente a precisión de clasificación.
- Riesgo de alucinación en las respuestas generadas: el modelo es un componente de apoyo a la decisión y requiere supervisión humana, según indica el propio autor.
- No se documentan sesgos conocidos, pero al estar entrenado con datos sintéticos aumentados, pueden heredarse sesgos del generador de datos.
- No hay información sobre longitud de contexto, latencia ni throughput, lo que dificulta planificar su despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aakash-777/adaption_customer_support_tuning
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
