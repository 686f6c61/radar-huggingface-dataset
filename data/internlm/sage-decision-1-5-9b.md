# internlm/Sage-Decision-1.5-9B

## Resumen

Sage-Decision-1.5-9B es un modelo multimodal de decisión estructurada desarrollado por InternLM, ajustado a partir de Qwen3.5-9B y publicado bajo licencia Apache 2.0. Forma parte de la familia Sage-Decision-1.5, que cubre los tamaños 0.8B, 2B, 4B, 9B y 27B. A diferencia de un modelo generativo convencional, su API no llama a `generate()`: recibe un `state` compartido, un esquema de `questions` con nombre y, opcionalmente, `images`, y devuelve en un único forward pass una distribución de probabilidad calibrada para cada pregunta.

La propuesta técnica es relevante porque sustituye la generación libre de texto por scoring estructurado de candidatos: las opciones se mapean a símbolos de un solo token (hasta 1.203 opciones, incluyendo símbolos CJK de un token) y se leen los logits en la posición inmediatamente anterior a cada marcador de decisión, aplicando después una temperatura de calibración específica del checkpoint. Esto permite obtener respuestas JSON tipadas, reproducibles y comparables entre ejecuciones, algo útil en pipelines de enrutamiento, clasificación y evaluación automatizada.

El modelo emplea una arquitectura híbrida con capas de atención completa bidireccional (no causal) y capas Gated DeltaNet causales, con una longitud máxima de entrada de 32.768 tokens por defecto. Su rendimiento publicado en el Public Decision Index 0.3 es de 70,60 puntos y 76,24 en el índice de visión, por encima de las variantes menores de la familia y de los modelos Intern-Decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 8 capas de atención completa bidireccional (no causal) y 24 capas Gated DeltaNet causales; base Qwen3.5-9B |
| Parametros totales | 9B (según denominación del modelo; recuento de parámetros no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto (`max_length` configurable); las entradas que lo exceden se rechazan sin truncar |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Sage-Decision-1.5-9B es un fine-tuning de Qwen3.5-9B con una arquitectura híbrida poco habitual: combina capas de atención completa con máscara bidireccional (no causal) y capas Gated DeltaNet con máscara causal. El archivo `inference.py` lee la clave `sage_decision_attention` de `config.json` y activa automáticamente la atención bidireccional en las 8 capas de atención completa, manteniendo causales las 24 capas Gated DeltaNet. El autor advierte explícitamente de que servir estos pesos con un wrapper causal puro degrada la precisión.

El mecanismo de inferencia es un scoring estructurado en un solo forward pass: se preserva el orden de preguntas y opciones, se mapean las opciones a símbolos de un solo token (`A`–`Z`, `a`–`z`, `0`–`9` y símbolos CJK de un token hasta 1.203 opciones), se renderiza el prompt de sistema, el `state`, el esquema de decisión y un esqueleto JSON de asistente con un marcador `<decision>` por campo, y se leen los logits en la posición inmediatamente anterior a cada marcador. Sobre esos logits se aplica softmax restringido a los símbolos candidatos permitidos para ese campo y la calibración de probabilidad del checkpoint. No se insertan respuestas gold en el prompt y el compilador de inferencia usa únicamente `state`, `questions` e `images`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. En CUDA, la instalación de `flash-linear-attention` y `causal-conv1d` habilita kernels fusionados de Gated DeltaNet; en caso contrario, Transformers ejecuta su implementación de referencia exacta en PyTorch.

## Capacidades

- Decisión estructurada multimodal: acepta texto e imágenes y devuelve una distribución de probabilidad calibrada por pregunta en un único forward pass.
- Tipos de pregunta documentados: `choice` (selección entre criterios con nombre), `score` (puntuación sobre una escala de criterios) y `noul` (pregunta booleana).
- Scoring de candidatos restringido por campo: el softmax se calcula solo sobre los símbolos permitidos para cada pregunta, lo que evita respuestas fuera del espacio de opciones.
- Soporte de múltiples campos por petición: una misma solicitud puede contener varias preguntas y el modelo las resuelve conjuntamente compartiendo el `state`.
- Procesamiento por lotes de peticiones independientes mediante `predict_many`, que devuelve una respuesta por entrada en orden.
- Salida JSON serializable compatible con Jev y con respuestas tipadas.
- Capacidad de visión: pipeline `image-text-to-text`, con procesador de imágenes configurable mediante `max_pixels` (`longest_edge`).
- Atención bidireccional en las capas de atención completa, lo que permite condicionar la decisión con información posterior del contexto renderizado.
- No realiza generación de texto libre ni muestreo: la API es exclusivamente de scoring estructurado.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del caso como `state` y un esquema con preguntas `choice` para el equipo responsable y `score` para la urgencia; al devolver probabilidades calibradas por opción, permite aplicar umbrales de confianza y escalar automáticamente los casos ambiguos a revisión humana.
- Clasificación de documentos con evidencia visual: al aceptar imágenes junto al `state`, puede decidir sobre categorías de facturas, albaranes o formularios escaneados combinando el texto extraído con la imagen, usando preguntas `noul` para validaciones booleanas como "¿solicita el cliente un reembolso?".
- Evaluación automatizada de respuestas: en un pipeline de evaluación de LLMs, el modelo puede puntuar salidas candidatas con preguntas `score` sobre criterios definidos, aprovechando la calibración de probabilidades para obtener métricas comparables entre ejecuciones.
- Moderación y triaje de contenido: con un esquema de varias preguntas booleanas y de escala, se pueden evaluar múltiples dimensiones de riesgo en un solo forward pass, reduciendo el coste frente a varias llamadas generativas.
- Agentes con paso de decisión estructurado: integrado como cabecera de decisión en un agente, el modelo elige entre herramientas o acciones discretas (pregunta `choice` con las herramientas como criterios) y devuelve la probabilidad de cada acción para implementar políticas de exploración o abstención.
- Análisis de encuestas y feedback: clasificación de respuestas abiertas en categorías predefinidas y asignación de intensidad en escalas, con la ventaja de que el espacio de salida está restringido y no requiere post-procesado para parsear la respuesta.
- Decisión multimodal en inspección visual: con imágenes de producto o de planta y un esquema de preguntas sobre defectos y severidad, el modelo produce una distribución calibrada por campo que puede alimentar sistemas de control de calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en Public Decision Index 0.3 (37 benchmarks públicos en 5 áreas, 110.087 peticiones) y Public Vision Decision Index 0.3 (11 benchmarks multimodales, 12.210 peticiones), con prompts idénticos y scorers oficiales:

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
| Sage-Decision-1.5-4B | 68,63 | 75,61 | 51,59 | 71,58 | 74,28 | 88,20 | 58,00 |
| **Sage-Decision-1.5-9B** | **70,60** | **76,24** | **55,79** | **73,39** | **75,26** | **88,29** | **60,04** |
| Sage-Decision-1.5-27B | 73,76 | 79,35 | 62,99 | 76,03 | 76,14 | 89,01 | 63,11 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 18,8 GB en safetensors, lo que orienta a un despliegue en `bfloat16` con al menos 20 GB de VRAM disponibles para los pesos, más el margen para el contexto de hasta 32.768 tokens y las imágenes.
- El autor indica `device="cuda"` y `dtype="bfloat16"` como valores por defecto, lo que sugiere GPU con soporte de bfloat16.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, encajan GPU de 24 GB o más (RTX 4090, A10, L40S) y, para mayor margen de contexto y lote, A100 o H100.
- Encaje en GPU de consumo: no confirmado por el autor; con 18,8 GB de pesos en safetensors, una RTX 4090 de 24 GB es el caso más ajustado y no hay datos publicados de cuantización que permitan reducir la huella.
- Opciones de despliegue: la ruta documentada es `inference.py` con `DecisionEngine` sobre Transformers, con `attn_implementation` configurable entre `sdpa` (por defecto), `flash_attention_2` y `eager`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el autor advierte de que no se sirvan estos pesos con un wrapper causal puro.
- Aceleración opcional: `flash-linear-attention` y `causal-conv1d` habilitan kernels fusionados de Gated DeltaNet en CUDA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Public Decision Index 0.3 | Vision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Decision-1.5-9B | 9B | 32.768 tokens | 70,60 | 76,24 | Apache 2.0 | Hugging Face (internlm) |
| Sage-Decision-1.5-4B | 4B | No disponible | 68,63 | 75,61 | Apache 2.0 | Hugging Face (internlm) |
| Sage-Decision-1.5-27B | 27B | No disponible | 73,76 | 79,35 | Apache 2.0 | Hugging Face (internlm) |
| Intern-Decision-4B | 4B | No disponible | 25,48 | 61,83 | No disponible | Hugging Face (internlm) |
| Gemini Decision 1 | No disponible | No disponible | 60,82 | 73,34 | No disponible | No disponible |
| Microsoft Decision 1.1 | No disponible | No disponible | 60,78 | 68,71 | No disponible | No disponible |

Frente a la generación anterior Intern-Decision-4B, Sage-Decision-1.5-9B sube de 25,48 a 70,60 en el índice de decisión y de 61,83 a 76,24 en visión. Dentro de la propia familia, la variante 9B supera a la 4B en 1,97 puntos en decisión y 0,63 en visión, y queda 3,16 y 3,11 puntos por debajo de la 27B. En la comparativa publicada, supera a Gemini Decision 1 y Microsoft Decision 1.1 tanto en decisión como en visión.

## Limitaciones y advertencias

- La API no genera texto libre: cualquier caso de uso que requiera respuestas abiertas, resúmenes o razonamiento en lenguaje natural queda fuera del alcance de este checkpoint.
- La atención bidireccional es obligatoria en las 8 capas de atención completa; servir los pesos con un wrapper causal puro degrada la precisión de forma explícita según el autor.
- El límite de 32.768 tokens se aplica rechazando la entrada sin truncar, por lo que los pipelines deben gestionar el error en lugar de asumir recorte automático.
- El mapeo de opciones a símbolos de un solo token impone un máximo de 1.203 opciones por pregunta y exige preservar el orden de preguntas y opciones.
- La calibración de probabilidad depende del checkpoint: cargar una copia de otra escala o con otra calibración cambia la temperatura por defecto y, con ella, la interpretación de los umbrales.
- No hay información sobre sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos; al ser un modelo de scoring restringido al espacio de opciones, el riesgo de alucinación se traslada a la calidad del esquema de preguntas y criterios definido por el usuario.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo base Qwen3.5-9B y los datos de entrenamiento del fine-tuning no están documentados en la información disponible, lo que limita la trazabilidad para entornos regulados.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-Decision-1.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de la familia Sage-Decision-1.5 en Hugging Face (variantes 0.8B, 2B, 4B, 27B): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
