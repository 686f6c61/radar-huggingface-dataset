# internlm/Sage-Decision-1.5-4B

## Resumen

Sage-Decision-1.5-4B es un modelo multimodal de decisión estructurada desarrollado por InternLM, ajustado a partir de Qwen/Qwen3.5-4B. No es un modelo de generación libre de texto: su API recibe un `state` compartido, un esquema de `questions` con nombre y, opcionalmente, imágenes, y devuelve en un único forward pass una distribución de probabilidad calibrada para cada pregunta del esquema. Pertenece a la familia Sage-Decision-1.5, que cubre los tamaños 0.8B, 2B, 4B, 9B y 27B.

Su relevancia radica en el enfoque: en lugar de pedir al modelo que escriba una respuesta y parsearla, se puntúan directamente los logits de los símbolos candidatos (A–Z, a–z, 0–9 y símbolos CJK de un solo token, hasta 1.203 opciones) en la posición inmediatamente anterior a cada marcador de decisión, y se aplica una calibración específica del checkpoint. Esto permite obtener decisiones tipadas (choice, score, noul) en JSON de forma determinista y en una sola pasada.

El modelo emplea una arquitectura híbrida con 8 capas de atención completa bidireccional (no causal) y 24 capas Gated DeltaNet causales, con una longitud máxima de entrada de 32.768 tokens. Está publicado bajo licencia Apache 2.0 y su repo ocupa 9,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 8 capas de atención completa bidireccional + 24 capas Gated DeltaNet causales (base Qwen3.5-4B) |
| Parámetros totales | 4B (según el nombre del modelo; recuento de parámetros sin verificar en la información disponible) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configurable vía `max_length`; las entradas que lo exceden se rechazan sin truncar) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Sage-Decision-1.5-4B se ajusta desde Qwen/Qwen3.5-4B y hereda una arquitectura híbrida poco habitual: 8 capas de atención completa que operan de forma bidireccional (no causal) y 24 capas Gated DeltaNet con máscara causal. La configuración se lee desde `config.json` mediante la clave `sage_decision_attention`, y `inference.py` activa automáticamente la atención bidireccional en las 8 capas completas. El autor advierte explícitamente de que servir estos pesos con un wrapper solo causal degrada la precisión.

El entrenamiento se orienta a predicción estructurada y calibrada, no a generación libre. El pipeline de inferencia renderiza el prompt de sistema, el `state`, el esquema de decisión y un esqueleto JSON de asistente con un marcador de decisión por campo; tras un único forward pass se leen los logits en la posición inmediatamente anterior a cada marcador, se aplica softmax restringido a los símbolos candidatos permitidos para ese campo y se aplica la temperatura de calibración del checkpoint. No se llama a `generate()` ni se muestrea texto libre, y no se insertan respuestas gold en el prompt. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Predicción estructurada de decisiones en una sola pasada: devuelve distribuciones de probabilidad calibradas para cada pregunta del esquema.
- Tipos de pregunta soportados según los ejemplos de la model card: `choice` (selección entre criterios), `score` (puntuación sobre una escala de criterios) y `noul` (booleano sí/no).
- Soporte de múltiples campos por petición, con esquemas de preguntas con nombre.
- Procesamiento multimodal: acepta `images` opcionales junto al `state` y las preguntas (pipeline image-text-to-text).
- Hasta 1.203 opciones por pregunta mediante símbolos de un solo token (A–Z, a–z, 0–9 y símbolos CJK existentes).
- Procesamiento por lotes de peticiones independientes mediante `predict_many`, que puntúa en orden y devuelve una respuesta por entrada.
- Salida JSON serializable compatible con Jev, con valores tipados mapeados de vuelta a las opciones originales.
- Atención bidireccional en capas completas, que permite condicionar la decisión por campos posteriores del esqueleto JSON.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso en el sentido habitual: la API es de scoring estructurado.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el texto del ticket como `state` y un esquema con preguntas `choice` (equipo responsable: billing, delivery, etc.), `score` (urgencia) y `noul` (si se solicita reembolso), y devuelve las tres decisiones calibradas en un solo forward pass. Es adecuado porque evita el parseo frágil de texto generado y produce JSON tipado directamente.
- Triaje de prioridad en soporte: con una pregunta `score` sobre una escala de criterios (Low, Medium, High), la distribución calibrada permite fijar umbrales de escalado con probabilidades explícitas en lugar de una etiqueta opaca.
- Clasificación de documentos con imágenes: al aceptar `images` opcionales, puede decidir sobre capturas, formularios o fotos adjuntas junto con el texto del `state`, por ejemplo para determinar el tipo de incidencia o si falta documentación.
- Moderación y cumplimiento: esquemas `noul` con varias preguntas booleanas por petición permiten evaluar simultáneamente si un contenido cumple varias políticas, con una probabilidad calibrada por política.
- Extracción de decisiones en pipelines de datos: `predict_many` permite puntuar lotes de peticiones independientes en orden, integrándose en procesos batch de etiquetado o enriquecimiento donde se necesita una respuesta JSON por registro.
- Sistemas de recomendación con criterios explícitos: el modelo puntúa opciones nombradas con criterios descriptivos, lo que permite generar rankings con probabilidades calibradas sobre catálogos de hasta 1.203 opciones por campo.
- Evaluación comparativa de políticas: al devolver distribuciones en lugar de etiquetas, permite auditar la confianza del modelo por campo y detectar casos ambiguos antes de automatizar una decisión.

## Benchmarks y rendimiento

Resultados publicados por el autor en Public Decision Index 0.3 (37 benchmarks públicos, 5 áreas, 110.087 peticiones) y Public Vision Decision Index 0.3 (11 benchmarks multimodales, 12.210 peticiones), con prompts idénticos y scorers oficiales:

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47,34 | 59,89 | 31,34 | 51,06 | 49,37 | 68,05 | 37,13 |
| Microsoft Decision 1.1 | 60,78 | 68,71 | 50,32 | 63,51 | 65,28 | 75,90 | 44,07 |
| Gemini Decision 1 | 60,82 | 73,34 | 51,06 | 63,50 | 65,93 | 75,87 | 41,37 |
| Jev 1.14 | 60,70 | 74,08 | 57,12 | 61,18 | 63,53 | 73,78 | 39,16 |
| Intern-Decision-0.8B | 8,45 | 38,82 | 6,87 | 9,92 | 1,56 | 16,67 | 7,48 |
| Intern-Decision-2B | 14,99 | 53,40 | 11,50 | 18,98 | 10,81 | 19,33 | 14,17 |
| Intern-Decision-4B | 25,48 | 61,83 | 22,94 | 36,29 | 11,43 | 28,15 | 27,35 |
| Sage-Decision-1.5-0.8B | 50,82 | 58,71 | 26,50 | 53,51 | 66,14 | 71,82 | 37,64 |
| Sage-Decision-1.5-2B | 59,18 | 68,62 | 35,42 | 61,96 | 69,75 | 82,26 | 50,05 |
| **Sage-Decision-1.5-4B** | **68,63** | **75,61** | **51,59** | **71,58** | **74,28** | **88,20** | **58,00** |
| Sage-Decision-1.5-9B | 70,60 | 76,24 | 55,79 | 73,39 | 75,26 | 88,29 | 60,04 |
| Sage-Decision-1.5-27B | 73,76 | 79,35 | 62,99 | 76,03 | 76,14 | 89,01 | 63,11 |

No se han publicado en la información disponible resultados de benchmarks estándar de generación (MMLU, HumanEval, GSM8K u otros); las métricas anteriores corresponden a suites de decisión propias del ecosistema del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 9,1 GB en safetensors; el autor indica `dtype="bfloat16"` por defecto en `DecisionEngine`, lo que implica pesos de aproximadamente 8 GB para un modelo de 4B, más overhead de activaciones y del procesador de imágenes. La información advierte de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device="cuda"` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; con pesos en bfloat16 de ~8 GB, encajaría en GPUs de consumo con 12–16 GB o más, pero el autor no lo confirma.
- Opciones de despliegue: librería transformers con `inference.py` y la clase `DecisionEngine`. Backends de atención soportados: `sdpa` (por defecto), `flash_attention_2` y `eager`. En GPUs CUDA, instalar `flash-linear-attention` y `causal-conv1d` habilita kernels fusionados de Gated DeltaNet; en su defecto, transformers ejecuta la implementación de referencia en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el autor advierte de no servir los pesos con un wrapper solo causal.
- Latencia y throughput estimados: no disponibles. El modelo puntúa todas las preguntas de una petición en un único forward pass, y `predict_many` procesa lotes en orden, pero no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Public Decision Index 0.3 | Public Vision Decision Index 0.3 | Licencia |
|---|---|---:|---:|---:|---|
| Sage-Decision-1.5-4B | 4B | 32.768 | 68,63 | 75,61 | Apache 2.0 |
| Sage-Decision-1.5-2B | 2B | No disponible | 59,18 | 68,62 | Apache 2.0 (según familia) |
| Sage-Decision-1.5-9B | 9B | No disponible | 70,60 | 76,24 | Apache 2.0 (según familia) |
| Intern-Decision-4B | 4B | No disponible | 25,48 | 61,83 | No disponible |
| Microsoft Decision 1.1 | No disponible | No disponible | 60,78 | 68,71 | No disponible |
| Gemini Decision 1 | No disponible | No disponible | 60,82 | 73,34 | No disponible |

Dentro de la propia familia, el salto de 2B a 4B es el mayor en el índice de decisión (de 59,18 a 68,63, casi 9,5 puntos), mientras que de 4B a 9B la mejora es de menos de 2 puntos. Frente a Intern-Decision-4B, del mismo tamaño, Sage-Decision-1.5-4B obtiene 43 puntos más en el índice de decisión y casi 14 puntos más en el índice de visión. Frente a Microsoft Decision 1.1 y Gemini Decision 1, supera ambos en el índice general y en visión con un modelo de 4B, aunque la información no detalla el tamaño ni el contexto de esos competidores.

## Limitaciones y advertencias

- No es un modelo de generación: la API realiza scoring estructurado en un forward pass y no llama a `generate()` ni muestrea texto libre; usarlo como chat o generador de texto no es su propósito.
- Dependencia crítica de la máscara de atención: servir los pesos con un wrapper solo causal degrada la precisión, porque las 8 capas de atención completa deben operar de forma bidireccional.
- Límite de entrada estricto: las entradas que exceden `max_length` (32.768 tokens por defecto) se rechazan sin truncar, por lo que hay que gestionar el recorte aguas arriba.
- Límite de opciones: hasta 1.203 opciones por pregunta mediante símbolos de un solo token; esquemas con más opciones no están cubiertos según la información disponible.
- Calibración acoplada al checkpoint: la temperatura de calibración es específica de cada checkpoint, y cargar otra copia de la misma escala requiere pasar la ruta local para que coincida la calibración por defecto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero las distribuciones calibradas pueden estar mal calibradas en dominios fuera de la distribución de entrenamiento; no se publican datos al respecto.
- Idiomas soportados: no disponibles; la model card menciona símbolos CJK para opciones, pero no una lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales en la información disponible.
- Madurez del artefacto: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; la información sobre cuantizaciones y despliegue en servidores de producción es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
