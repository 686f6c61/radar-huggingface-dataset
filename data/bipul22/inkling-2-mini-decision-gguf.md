# bipul22/Inkling-2-Mini-Decision-GGUF

## Resumen

Inkling-2-Mini Decision es una familia de modelos de decisión de un solo token derivada del modelo base `thinkingmachines/Inkling-2-Mini`, un MoE de 26.800 millones de parámetros con recurrencia latente triple y 3.300 millones de parámetros activos por bucle. El autor, `bipul22`, ha publicado versiones selectivamente cuantizadas en formato GGUF para `llama.cpp`, orientadas a tareas de decisión estructurada (elección categórica, predicado binario y puntuación ordinal) con latencias en torno a 80-100 ms por consulta.

La propuesta técnica central es un "modelo de decisión" que sustituye la generación de cadenas de razonamiento largas por una única pasada de inferencia que emite un token de decisión calibrado. Se ofrecen dos variantes: System 1, ajustada directamente sobre etiquetas de verdad, y System 1.5, que destila trazas de razonamiento de tipo System 2 (del propio Inkling o de Gemma 4) en un único token mediante mezcla de probabilidades con temperatura suavizada y pérdidas Brier y ordinales.

El modelo es multimodal (image-text-to-text), admite instrucciones conversacionales y está pensado para despliegue en GPUs Ampere/Ada con unos 19,4 GB de VRAM en su cuantización IQ4_NL. Es relevante para pipelines de clasificación y decisión de baja latencia donde el coste por token de salida es crítico, aunque su alcance está limitado a inglés y a las tareas de decisión para las que fue ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia latente (3 bucles) y proyector visual multimodal |
| Parametros totales | 26.070.385.152 (26,8B) |
| Parametros activos | 3,3B por bucle (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL selectivo (capas MoE 0-19), Q8_0 (capas 20-23, atencion, output), F32 (routers, controladores de bucle, convoluciones, norms), BF16 (proyector visual) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp build >= 12774); repo base en safetensors |
| Tamano del repo | 71,2 GB |
| BPW de la cuantizacion publicada | 5,4057 BPW (16.799,89 MiB) |
| Tamano del proyector visual | 613 MB (BF16) |
| Matriz de importancia | imatrix.gguf, 87 MB |
| Descargas | 2.507 |

## Arquitectura y entrenamiento

El modelo base es un MoE con recurrencia latente: el mismo bloque de mezcla de expertos se aplica tres veces en bucle sobre el estado latente, con 26,8B parámetros totales y 3,3B activos por iteración. La tokenización visual emplea RoPE 2D de alta resolución (parches de 16x16) para el codificador de visión, exportado como proyector multimodal BF16 independiente.

El ajuste se realizó con QLoRA sobre Unsloth, con dos recetas principales. System 1 se entrena directamente sobre etiquetas de verdad en tres primitivas: `choice` (selección categórica A..Z con orden de opciones barajado en entrenamiento), `noul` (probabilidad binaria Sí/No calibrada) y `score` (rúbrica ordinal 0..9 con regularización ordinal y Brier). System 1.5 destila trazas de razonamiento lento (etiquetas think, `reasoning_effort="low"`) en un único token mediante mezcla comparativa suavizada por temperatura y pérdidas combinadas (`kl_alpha`, Brier, ordinal). Los datasets citados incluyen DTD, Oxford-IIIT Pet, Oxford Flowers, Food101, BoolQ y AI2 ARC.

La cuantización selectiva preserva en Q8_0 las capas finales, las proyecciones de atención y `output.weight`, y en F32 los routers MoE, los controladores de bucle, convoluciones y normas, manteniendo los FFN MoE en IQ4_NL guiado por imatrix. Se incluye una plantilla Jinja que fuerza salida de un solo token sin fugas de etiquetas think cuando `reasoning_effort="none"`.

## Capacidades

- Decisión de un solo token (`max_tokens=1`) con extracción calibrada de `top_logprobs`.
- Selección categórica entre opciones A..Z (`choice`).
- Predicado binario calibrado Sí/No (`noul`).
- Puntuación ordinal 0..9 con calibración Brier (`score`).
- Destilación de razonamiento System 2 en un token (System 1.5) con incertidumbre suavizada.
- Procesamiento multimodal image-text-to-text mediante proyector BF16.
- Conversación multi-turno con plantilla de chat Jinja.
- Discriminación visual de grano fino (categoría directa y desambiguación entre candidatos con doble recorte).
- API de decisiones `/v1beta/decisions` con coste cero de tokens de salida por verbosidad.
- Soporte de prefix caching para lotes de preguntas (6 preguntas en 138,3 ms).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Inspección visual industrial: el modelo evalúa atributos morfológicos binarios (`noul`) sobre recortes de alta resolución para control de calidad, con latencia de 55,5 ms por pregunta y calibración ajustada en el checkpoint System 1.5.
- Clasificación de productos en catálogo: usar `choice` para asignar categorías A..Z a partir de imagen y texto, aprovechando el barajado de opciones durante el entrenamiento para evitar sesgo posicional.
- Triaje de atención al cliente: decidir entre rutas predefinidas (reembolso, incidencia técnica, consulta general) con una sola pasada y umbral de confianza derivado de `top_logprobs`.
- Moderación de contenido: predicado binario calibrado con probabilidad explícita para decidir si un contenido requiere revisión humana, integrable en pipelines de streaming.
- Puntuación de relevancia en búsqueda: rúbrica ordinal 0..9 para ordenar resultados o respuestas candidatas con coste de un token por elemento.
- Enrutamiento en sistemas RAG: decidir si una consulta necesita recuperación externa antes de invocar el generador, reduciendo llamadas innecesarias.
- Desambiguación de candidatos en visión: seleccionar entre recortes o instancias visualmente similares en tareas de verificación de identidad de objetos.
- Evaluación automática de respuestas: puntuación ordinal calibrada de calidad de respuestas generadas para pipelines de RLHF o filtrado de datos.

## Benchmarks y rendimiento

Datos publicados en la model card (precisión de validación y calibración ajustada):

| Variante | Teacher / receta | Val Acc | val_loss | Calibracion choice/noul/score | Latencia p50 en RTX A6000 |
|---|---|---|---|---|---|
| System1 v1 | 1.200 muestras v1, 2 epocas | 92,5% | 0,2536 | 1,75 / 2,60 / 1,80 | ~101,5 ms |
| System1 v2 | 5.000 muestras 1024px, 4 dominios, 1 epoca | 86,75% | 0,3725 | 1,35 / 2,45 / 1,55 | 80,7 ms |
| System1.5 Self v2 | Teacher Inkling `reasoning_effort="low"` (T=3.5, blend=0.45, kl_alpha=0.30, kd_T=3.5) | 85,75% | 0,3994 | 1,65 / 2,35 / 1,80 | 79,4 ms |
| System1.5 Cross v2 | Teacher Gemma 4 `enable_thinking=True` (T=5.0, blend=0.45, kl_alpha=0.35, kd_T=3.5) | 85,00% | 0,4323 | 2,00 / 2,50 / 2,95 | 83,1 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~19,4 GB para la cuantizacion IQ4_NL selectiva (16.799,89 MiB), mas el proyector visual BF16 de 613 MB.
- GPU validadas: Ampere y Ada (SM80/SM86/SM89), ademas de Hopper y Blackwell; el autor reporta pruebas en RTX A6000.
- Cabe en GPUs de consumo con 24 GB (RTX 3090, RTX 4090) con margen ajustado; en 16 GB no cabe la variante publicada.
- Despliegue: `llama.cpp` build >= 12774; el modelo base admite vLLM con adaptadores QLoRA (repo companero).
- Latencia: 79,4-101,5 ms por decision en RTX A6000; 55,5 ms por pregunta individual y 138,3 ms para 6 preguntas con prefix caching.
- Throughput: no disponible de forma explicita; puede estimarse a partir de la latencia p50 por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Decision (este) | 26,8B (3,3B activos) | no disponible | Decision de un token, multimodal | Apache 2.0 | GGUF en HF |
| Gemma 4 26B-A4B Decision LoRA | 26B (4B activos) | no disponible | Decision de un token, LoRA para vLLM | no disponible | LoRA en HF |
| Inkling-2-Mini base | 26,8B (3,3B activos) | no disponible | Generacion multimodal con razonamiento | Apache 2.0 | safetensors en HF |
| Modelos de clasificacion dedicados (p. ej. CLIP, ViT) | 0,1-1B | no disponible | Clasificacion visual pura | variable | amplia |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los repositorios companeros del mismo autor son la referencia mas directa.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- Disenado exclusivamente para salida de un token; no es adecuado para generacion de texto libre, codigo o razonamiento abierto.
- La precision de validacion varia entre variantes (85,00%-92,5%) y la calibracion ajustada difiere por checkpoint, por lo que los umbrales deben reajustarse en produccion.
- Los resultados de grano fino citados se basan en un benchmark propietario no publicado, con ablaciones retenidas; la reproducibilidad externa es limitada.
- Riesgo de alucinacion en las probabilidades calibradas si la distribucion de entrada se aleja del dominio de entrenamiento (DTD, Oxford Pets, Flowers, Food101, BoolQ, ARC).
- La cuantizacion selectiva depende de `llama.cpp` build >= 12774; versiones anteriores pueden no cargar correctamente las capas F32 y Q8_0.
- Requiere ~19,4 GB de VRAM, lo que excluye GPUs de consumo de 16 GB o menos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios ajenos a los evaluados.
- El modelo base procede de `thinkingmachines`; conviene revisar las condiciones del modelo original ademas de la licencia del derivado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bipul22/Inkling-2-Mini-Decision-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptadores QLoRA: https://huggingface.co/bipul22/Inkling-2-Mini-Decision-LoRA
- LoRA Gemma 4 26B-A4B: https://huggingface.co/bipul22/Gemma-4-26B-A4B-Decision-LoRA
- Contacto del autor: bippthk22@gmail.com
