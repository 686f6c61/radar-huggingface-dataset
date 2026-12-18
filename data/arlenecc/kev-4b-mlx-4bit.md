# arlenecc/kev-4b-mlx-4bit

## Resumen

Kev-4B es un "decision model" (modelo de decisión) creado originalmente por Jared Palmer bajo licencia Apache-2.0, construido como un adaptador LoRA de rango 16 más una cabeza de puntero sobre un modelo base Qwen3.5 de Alibaba. A diferencia de un LLM generativo convencional, Kev-4B lee un documento (el "estado") y responde preguntas tipadas sobre él —`choice` sobre opciones con nombre, `noul` (probabilidad de que una afirmación sea cierta) y `score` sobre niveles ordenados— con probabilidades calibradas en un único forward pass, sin generar texto.

El repositorio `arlenecc/kev-4b-mlx-4bit` es una conversión cuantizada del checkpoint original `jaredpalmer/kev-4b` para la librería `mlx-lm` de Apple, en 4 bits con grupos de 32 elementos, manteniendo las proyecciones Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) a 8 bits. El objetivo es evitar la necesidad de descargar el modelo base y plegar el adaptador LoRA en cada carga, ofreciendo una única descarga de 3,0 GB que se carga en pocos segundos con una precisión medida equivalente a bf16.

Su relevancia radica en que demuestra que la cuantización agresiva puede destruir la calibración de un modelo de decisión: una cuantización uniforme a 4 bits (grupo 64) cuesta un punto de precisión y desplaza un 10,6 % de las respuestas más de 0,10 en probabilidad, mientras que la receta selectiva de este checkpoint mantiene la precisión (0,847 frente a 0,846 en bf16) y la calibración (ECE 0,024).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated DeltaNet (base Qwen3.5), adaptador LoRA de rango 16 plegado más cabeza de puntero (`head.safetensors` en float32) |
| Parametros totales | 4B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, grupo 32, con proyecciones Gated DeltaNet a 8-bit; checkpoint 8-bit companion disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), `head.safetensors` en float32, `decision.json` con la receta |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Qwen3.5 de Alibaba con capas Gated DeltaNet (un mecanismo de atención lineal eficiente). Sobre ese modelo base, el autor original `jaredpalmer/kev-4b` aplicó un adaptador LoRA de rango 16 y una cabeza de puntero que produce probabilidades calibradas para preguntas tipadas (`choice`, `noul`, `score`). En lugar de generar tokens, el modelo realiza una única pasada hacia adelante por documento y evalúa todas las preguntas sobre él.

Este repositorio concreto no entrena nada nuevo: es una conversión cuantizada del checkpoint original. La receta se eligió midiendo cada candidato de cuantización contra los pesos bf16 sobre el conjunto de desarrollo público del autor (1.328 registros, 1.592 preguntas), evaluando acuerdo de argmax, desplazamiento medio y máximo de probabilidad, precisión, Brier y ECE, por grupo de módulos y tamaño de grupo. La sensibilidad a la cuantización se concentra en las proyecciones Gated DeltaNet y en el tamaño de grupo, de ahí que se mantengan a 8 bits con grupos de 32. La cabeza de puntero permanece en float32 para preservar la calibración.

## Capacidades

- Clasificación y enrutamiento de documentos mediante preguntas `choice` sobre opciones con nombre, con distribución de probabilidades por opción.
- Evaluación booleana probabilística (`noul`) para comprobar si una afirmación es cierta o si un caso requiere escalado.
- Puntuación sobre niveles ordenados (`score`) que devuelve el nivel esperado (por ejemplo, 0..2).
- Respuesta a múltiples preguntas sobre un mismo documento en una sola llamada, reutilizando el estado (KV cache) del documento.
- Caché de estado entre peticiones: AbstractCore mantiene el estado calculado de los últimos cuatro documentos.
- Sin generación de texto: la salida son probabilidades calibradas y decisiones tipadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: `decision.json` registra la receta; cabeza de puntero en float32; modo `decision` en AbstractCore y endpoint HTTP `POST /v1/decisions`.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y responde en una pasada con `choice` para el departamento (returns/shipping/billing), `noul` para si requiere escalado humano y `score` para el nivel de frustración, devolviendo probabilidades que se pueden umbralizar.
- Enrutamiento de correo o formularios: clasificación de documentos entrantes en categorías definidas por el usuario con `choice`, enviando a revisión humana los casos con probabilidad baja.
- Verificación de contratos y documentos largos: con la caché de estado, un contrato de 6.300 tokens se lee una vez (~1,4 s en M5 Max) y las preguntas sucesivas cuestan ~0,1 s, adecuado para extraer comprobaciones booleanas sobre cláusulas.
- Moderación y control de calidad: uso de `noul` para comprobar afirmaciones ("¿contiene datos personales?", "¿es spam?") con umbral de probabilidad configurable.
- Puntuación de riesgo o severidad: `score` sobre niveles ordenados para priorizar incidencias, con el nivel esperado como señal continua.
- Automatización de atención al cliente en producción: el ejemplo de la model card muestra un ticket con tres preguntas simultáneas (departamento, escalado, frustración) en ~95 ms la primera vez y ~45 ms si el documento ya está en caché.
- Integración en pipelines HTTP: el endpoint `POST /v1/decisions` de `abstractcore serve` permite servir decisiones desde un microservicio sin generar texto.

## Benchmarks y rendimiento

Conjunto de desarrollo público `public-pool-v6` (1.328 registros):

| Metrica | Valor |
|---|---|
| Precision | 0,847 (bf16: 0,846) |
| Brier | 0,226 |
| ECE | 0,024 |
| Acuerdo de argmax con bf16 | 0,973 |
| Desplazamiento medio de probabilidad (\|Δp\|) | 0,023 |
| Preguntas desplazadas > 0,10 | 3,1 % |
| Latencia por registro (M5 Max) | 113 ms |

Comparación con cuantización uniforme 4-bit (grupo 64): pierde un punto de precisión y desplaza el 10,6 % de las respuestas. El checkpoint 8-bit es indistinguible de bf16.

Rendimiento de la caché de estado (medido con la familia Kev-4B 8-bit en M5 Max):

| Peticion | Primera vez | Mismo documento otra vez |
|---|---|---|
| Ticket de soporte de 100 tokens, tres preguntas | ~95 ms | ~45 ms |
| Contrato de 6.300 tokens, tres preguntas | ~1,4 s | ~0,1 s |

Velocidad de lectura del documento: ~3.000 tokens por segundo para Kev-4B (cuatro a cinco veces más rápido para Kev-0.8B).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3,0 GB de pesos según el tamaño del repo (3,2 GB), más overhead de MLX y caché de estado; ejecutable en Apple Silicon con memoria unificada.
- GPU recomendadas: Apple Silicon (medido en M5 Max); no se documentan GPU NVIDIA/AMD para esta conversión MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos ~4-6 GB de memoria unificada disponibles; no aplica a GPU dedicadas convencionales por usar MLX.
- Opciones de despliegue: `mlx-lm` y AbstractCore (`abstractcore[apple]`, `create_llm("mlx", ...)`, `abstractcore serve` con endpoint `POST /v1/decisions`).
- Latencia y throughput estimados: 113 ms por registro en M5 Max; ~3.000 tokens/s de lectura de documento; caché de estado configurable con `decision_prefix_cache_size` (0 para desactivar, 16 para más documentos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arlenecc/kev-4b-mlx-4bit` (este) | 4B | No disponible | 0,847 (dev set) | Apache-2.0 | Hugging Face, MLX |
| `AbstractFramework/kev-4b-mlx-8bit` | 4B | No disponible | Indistinguible de bf16 | Apache-2.0 | Hugging Face, MLX |
| `jaredpalmer/kev-4b` (bf16 + LoRA) | 4B | No disponible | 0,846 (dev set) | Apache-2.0 | Hugging Face |
| Kev-0.8B | 0,8B | No disponible | No disponible | Apache-2.0 | AbstractFramework |

El checkpoint 8-bit es preferible cuando se umbralizan probabilidades; el 4-bit cuando importa el tamaño. Kev-0.8B es la variante pequeña de la misma familia, con lectura de documento cuatro a cinco veces más rápida.

## Limitaciones y advertencias

- La cuantización 4-bit introduce un desplazamiento de probabilidad en el 3,1 % de las preguntas por encima de 0,10; si se umbralizan probabilidades, usar el checkpoint 8-bit.
- El modelo no genera texto: solo responde preguntas tipadas predefinidas; no sirve para tareas generativas.
- La calibración está medida sobre el conjunto de desarrollo público del autor; puede degradarse en dominios distintos.
- No hay información sobre idiomas soportados; probablemente hereda los del base Qwen3.5, pero no está verificado.
- La longitud de contexto no está documentada en la información disponible.
- El recuento de parámetros (4B) proviene del nombre del modelo y está sin verificar; no inferir tamaño de pesos ni VRAM a partir de él.
- La caché de estado vive en memoria durante la vida del proveedor; su tamaño y política deben configurarse según el despliegue.
- Licencia Apache-2.0 permite uso comercial, pero los pesos derivan de Qwen3.5 de Alibaba (también Apache-2.0) y del trabajo de Jared Palmer; revisar atribuciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arlenecc/kev-4b-mlx-4bit
- Modelo base: https://huggingface.co/jaredpalmer/kev-4b
- Checkpoint 8-bit: https://huggingface.co/AbstractFramework/kev-4b-mlx-8bit
- Checkpoint 4-bit (AbstractFramework): https://huggingface.co/AbstractFramework/kev-4b-mlx-4bit
- Documentación de decision models: https://github.com/lpalbou/AbstractCore/blob/main/docs/decision-models.md
- AbstractFramework: https://github.com/lpalbou/abstractframework
- mlx-lm: https://github.com/ml-explore/mlx-lm
