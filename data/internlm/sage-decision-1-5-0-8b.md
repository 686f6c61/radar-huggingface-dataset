# internlm/Sage-Decision-1.5-0.8B

## Resumen

Sage-Decision-1.5-0.8B es un modelo multimodal de decisión estructurada desarrollado por InternLM, afinado a partir de Qwen3.5-0.8B. No es un modelo generativo de texto libre: recibe un estado compartido (`state`), un esquema de preguntas con nombre (`questions`) e imágenes opcionales, y devuelve en un único forward pass una distribución de probabilidad calibrada para cada pregunta. Está pensado para tareas de clasificación y puntuación estructurada, no para generar respuestas abiertas.

Forma parte de la familia Sage-Decision-1.5, que cubre escalas de 0.8B, 2B, 4B, 9B y 27B. La arquitectura combina capas de atención completa bidireccional (no causal) con capas causales Gated DeltaNet, lo que permite leer logits en posiciones concretas del prompt para puntuar candidatos de forma controlada. Su relevancia actual radica en ofrecer una alternativa pequeña (0.8B) y con licencia Apache 2.0 para sistemas de decisión deterministas y auditables, con soporte multimodal y hasta 32.768 tokens de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 6 capas de atención completa bidireccional (no causal) + 18 capas causales Gated DeltaNet, sobre base Qwen3.5-0.8B |
| Parámetros totales | 0.8B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto (configurable mediante `max_length`; los inputs que lo exceden se rechazan sin truncar) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B y sustituye el comportamiento generativo por un mecanismo de scoring estructurado en un solo forward pass. La clave técnica es la combinación de 6 capas de atención completa con máscara bidireccional y 18 capas Gated DeltaNet causales; el archivo `inference.py` lee `sage_decision_attention` de `config.json` y activa automáticamente la atención no causal en las capas correspondientes. Servir estos pesos con un wrapper causal degrada la precisión, según advierte la model card.

El proceso de inferencia mapea las opciones de cada pregunta a símbolos de un solo token (A–Z, a–z, 0–9, ampliado con símbolos CJK de un solo token hasta 1.203 opciones), renderiza un esqueleto JSON de asistente con un marcador `<decision>` por campo, ejecuta un forward pass y aplica softmax únicamente sobre los logits de los símbolos candidatos permitidos para cada campo, seguido de una temperatura de calibración específica del checkpoint. No se llama a `generate()` ni se muestrea texto libre. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión estructurada multimodal: acepta texto (`state`) e imágenes opcionales y devuelve distribuciones de probabilidad calibradas por pregunta.
- Tipos de pregunta soportados: elección (`choice`), puntuación (`score`) y booleana (`noul`), según los ejemplos de la model card.
- Múltiples campos por petición: un mismo request puede contener varias preguntas y se resuelven todas en un único forward pass.
- Scoring de hasta 1.203 opciones por pregunta mediante símbolos de un solo token.
- Procesamiento por lotes de peticiones independientes con `predict_many`.
- Respuestas JSON serializables compatibles con Jev.
- No realiza generación de texto libre ni tool calling en el sentido habitual; su interfaz es `predict(request)`.
- Soporte de plantilla de chat del checkpoint con bloque de pensamiento vacío.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo clasifica cada solicitud en equipos (facturación, envío, etc.) y asigna una prioridad en una sola pasada, con probabilidades calibradas que permiten fijar umbrales de derivación a humanos.
- Moderación y triaje de contenido: puntuación booleana y por niveles de riesgo sobre texto e imágenes, aprovechando la ventana de 32.768 tokens para incluir contexto histórico de la conversación.
- Clasificación de documentos con imágenes: extracción de decisiones estructuradas (tipo de documento, urgencia, acción requerida) en pipelines de gestión documental.
- Sistemas de recomendación con criterios múltiples: scoring de opciones candidatas con distribuciones calibradas para ranking y selección.
- Automatización de flujos de aprobación: evaluación de solicitudes con múltiples preguntas simultáneas (¿cumple requisito A?, ¿nivel de riesgo?, ¿departamento responsable?) en un único request.
- Evaluación de calidad en producción: uso como juez ligero para puntuar respuestas o clasificar incidencias en pipelines de CI/CD o monitorización, dado su bajo coste de inferencia (0.8B) y salida JSON determinista.
- Análisis multimodal de formularios o capturas: combinación de `state` textual e imágenes para decidir categorías y prioridades.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Public Decision Index 0.3 (37 benchmarks, 110.087 peticiones) y Public Vision Decision Index 0.3 (11 benchmarks multimodales, 12.210 peticiones):

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47.34 | 59.89 | 31.34 | 51.06 | 49.37 | 68.05 | 37.13 |
| Microsoft Decision 1.1 | 60.78 | 68.71 | 50.32 | 63.51 | 65.28 | 75.90 | 44.07 |
| Gemini Decision 1 | 60.82 | 73.34 | 51.06 | 63.50 | 65.93 | 75.87 | 41.37 |
| Jev 1.14 | 60.70 | 74.08 | 57.12 | 61.18 | 63.53 | 73.78 | 39.16 |
| Intern-Decision-0.8B | 8.45 | 38.82 | 6.87 | 9.92 | 1.56 | 16.67 | 7.48 |
| Intern-Decision-2B | 14.99 | 53.40 | 11.50 | 18.98 | 10.81 | 19.33 | 14.17 |
| Intern-Decision-4B | 25.48 | 61.83 | 22.94 | 36.29 | 11.43 | 28.15 | 27.35 |
| **Sage-Decision-1.5-0.8B** | **50.82** | **58.71** | **26.50** | **53.51** | **66.14** | **71.82** | **37.64** |
| Sage-Decision-1.5-2B | 59.18 | 68.62 | 35.42 | 61.96 | 69.75 | 82.26 | 50.05 |
| Sage-Decision-1.5-4B | 68.63 | 75.61 | 51.59 | 71.58 | 74.28 | 88.20 | 58.00 |
| Sage-Decision-1.5-9B | 70.60 | 76.24 | 55.79 | 73.39 | 75.26 | 88.29 | 60.04 |
| Sage-Decision-1.5-27B | 73.76 | 79.35 | 62.99 | 76.03 | 76.14 | 89.01 | 63.11 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 1,7 GB, lo que sugiere que los pesos en bfloat16 caben holgadamente en GPUs de consumo (el recuento de parámetros no está verificado, por lo que la estimación de VRAM no se infiere de él).
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo de la model card usa `device="cuda"` con `dtype="bfloat16"`.
- Opciones de despliegue: la model card indica usar Python 3.12+ con PyTorch y Hugging Face Transformers, importando `DecisionEngine` desde `inference.py`. Se soportan `attn_implementation` `"sdpa"` (por defecto), `"flash_attention_2"` y `"eager"`. En GPUs CUDA, instalar `flash-linear-attention` y `causal-conv1d` activa kernels fusionados de Gated DeltaNet; en su defecto se usa la implementación de referencia en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la model card advierte de no servir los pesos con un wrapper solo causal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Escala | Public Decision Index 0.3 | Public Vision Decision Index 0.3 | Licencia |
|---|---|---:|---:|---|
| Sage-Decision-1.5-0.8B | 0.8B | 50.82 | 58.71 | Apache 2.0 |
| Sage-Decision-1.5-2B | 2B | 59.18 | 68.62 | No disponible en la información |
| Sage-Decision-1.5-4B | 4B | 68.63 | 75.61 | No disponible en la información |
| Intern-Decision-0.8B | 0.8B | 8.45 | 38.82 | No disponible en la información |
| Intern-Decision-2B | 2B | 14.99 | 53.40 | No disponible en la información |
| Intern-Decision-4B | 4B | 25.48 | 61.83 | No disponible en la información |

Frente a la generación anterior (Intern-Decision-0.8B), el salto en el índice principal es de 8.45 a 50.82, y en visión de 38.82 a 58.71. En la misma familia, Sage-Decision-1.5-0.8B queda por debajo de las variantes 2B, 4B, 9B y 27B, como es esperable por escala.

## Limitaciones y advertencias

- No es un modelo generativo: no admite `generate()`, muestreo de texto libre ni tool calling convencional; la API esperada es `predict(request)`.
- La model card advierte explícitamente de que servir los pesos con un wrapper de atención solo causal degrada la precisión; es obligatorio habilitar la atención bidireccional en las 6 capas completas.
- Los inputs que superan `max_length` (32.768 tokens por defecto) se rechazan sin truncar, lo que puede provocar errores en pipelines que asuman truncado automático.
- La temperatura de calibración de probabilidades es específica de cada checkpoint; cargar otra copia de la misma escala con una ruta local distinta puede desajustar la calibración por defecto.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento; la evaluación de sesgo y cobertura lingüística queda pendiente.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero las probabilidades calibradas dependen de la calidad del esquema de preguntas y de las opciones proporcionadas.
- La licencia Apache 2.0 permite uso comercial, aunque conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- La información sobre cuantizaciones disponibles no está publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-Decision-1.5-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
