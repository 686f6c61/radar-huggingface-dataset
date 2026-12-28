# ElytronSystems/Nemotron-3.5-Decision-pulsar-k4

## Resumen

Nemotron-3.5-Decision-pulsar-k4 es una build no oficial del modelo NVIDIA Nemotron-3.5-Decision-8B-BF16 distribuida por ElytronSystems como contenedor listo para servir en pulsar, su motor de inferencia. Se trata de una cuantizacion EXL3 de 4,0 bpw de los lineales de decodificador (atención q/k/v/o y MLP gate/up/down), con embedding de tokens y normas en BF16 tal como los publica NVIDIA, y una cabeza de salida reducida a las 256 filas con las que el modelo responde. El repositorio ocupa 4,8 GB en disco y declara 4.251.537.664 parámetros de pesos según los metadatos del Hub.

El modelo resuelve tareas de decisión y clasificación sobre un estado textual: responde preguntas de sí/no, elige entre varias opciones o asigna un nivel de una escala ordenada, devolviendo en cada caso una probabilidad. Es relevante para pipelines de enrutamiento, moderación, evaluación de tickets o scoring que necesitan una lectura única de un estado largo con salida calibrada, en lugar de generación libre. La build está pensada para GPUs Turing (sm_75) y no es compatible con el código de NVIDIA: carga únicamente en pulsar (v0.5.9-beta.10 o posterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada de ministral3, según tags); cuantización EXL3 en lineales de atención y MLP |
| Parametros totales | 4.251.537.664 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en pulsar (el código original de NVIDIA admite hasta 131.072) |
| Tipos de cuantizacion | EXL3 4,0 bpw (exllamav3 1.6.4, 250 x 2048 filas de calibración, codebook mul1); embedding, normas y cabeza de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiqueta `license: other`) |
| Formato de pesos | Safetensors en contenedor pulsar (4,8 GB en disco) |

## Arquitectura y entrenamiento

La build parte de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` y cuantiza a EXL3 4,0 bpw los lineales del decodificador: atención q/k/v/o y MLP gate/up/down. Los embeddings de tokens y las normas se conservan en BF16 tal como los distribuye NVIDIA, igual que la cabeza de salida, que se recorta a las 256 filas que el modelo utiliza para responder; el resto de filas se descarta. La cuantización se realizó con exllamav3 1.6.4 usando 250 x 2048 filas de calibración y codebook `mul1`, y los pesos se reempaquetaron byte a byte en el contenedor de pulsar. El repositorio incluye un fichero `SHA256SUMS` que cubre todos los ficheros excepto él mismo y `.gitattributes`.

No se dispone de información sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada. El modelo expone tres layouts de atención para el cálculo de decisiones: el predeterminado relee el estado completo por cada pregunta; `state_sees_no_questions` lee el estado una sola vez (más rápido, con probabilidades algo distintas); y `state_sees_all_questions`, el tercer layout de NVIDIA, no está soportado en pulsar. El límite de 16.384 tokens es una restricción de pulsar: las entradas más largas se rechazan en lugar de truncarse.

## Capacidades

- Clasificación y decisión sobre texto: preguntas de sí/no (`noul`, devuelve probabilidad de sí), elección entre dos o más opciones (`choice`) y asignación de nivel sobre una escala ordenada (`score`).
- Salida con probabilidad calibrada por pregunta, adecuada para umbrales configurables en producción.
- Múltiples preguntas nombradas sobre un mismo estado en una sola petición (`POST /v1/systemone`).
- Lectura de estados largos de hasta 16.384 tokens por pregunta en pulsar (131.072 en el código de NVIDIA).
- Modos de lectura optimizados para muchas preguntas sobre el mismo estado (`state_sees_no_questions`), sacrificando ligeramente la fidelidad de las probabilidades.
- Compatibilidad con el ecosistema pulsar junto a los contenedores Embed-8B, Rerank-8B y Parse del mismo autor.
- Generación libre, tool calling, capacidades multimodales o de audio: no disponibles en esta build (la cabeza de salida está recortada a 256 filas de decisión).

## Casos de uso

- Enrutamiento de tickets de soporte: una petición `choice` con criterios por equipo (facturación, soporte, etc.) decide el destino con su probabilidad; el modelo encaja porque cada pregunta es una lectura única del estado y el coste por ticket es una pasada de 8B cuantizado.
- Triage de urgencia en atención al cliente: la pregunta `noul` "¿necesita respuesta hoy?" sobre el texto del ticket permite priorizar colas con un umbral ajustado sobre la probabilidad devuelta.
- Moderación y política de contenido: preguntas sí/no enumeradas sobre un mismo texto (por ejemplo, múltiples políticas) evaluadas en una sola petición, con el layout `state_sees_no_questions` para reducir el coste cuando el estado es largo.
- Scoring de leads o solicitudes: la pregunta `score` sobre una escala ordenada (por ejemplo, interés alto/medio/bajo) permite ordenar entradas y aplicar cortes de negocio con la probabilidad asociada.
- Validación de formularios y documentos: comprobar hechos o cumplimiento de condiciones sobre textos extensos (hasta 16.384 tokens por pregunta) sin generar respuesta libre, lo que reduce el riesgo de deriva textual.
- Clasificación por lotes en pipelines internos: la combinación de un contenedor de 4,8 GB y ~1.700-1.900 tokens/s en entrada larga sobre una Quadro RTX 6000 permite desplegar decisión junto a embedding y reranking en una única GPU de 24 GB (~18 GiB los cuatro contenedores).
- Sistemas RAG con etapa de decisión: usar el contenedor junto a Embed-8B y Rerank-8B para decidir si un documento recuperado responde a la consulta antes de generar, todo en un solo proceso pulsar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica una comparación de fidelidad frente al código de NVIDIA en float32 sobre CPU, con 13 preguntas en 8 peticiones de entre 126 y 9.973 tokens:

| Contenedor | Misma respuesta | Peor diferencia de probabilidad | Peor KL |
|---|---|---|---|
| BF16, tal como lo distribuye NVIDIA | 13 / 13 | 0,012 | 0,00028 |
| EXL3 4,0 bpw (esta build) | 13 / 13 | 0,051 | 0,0067 |

El propio autor advierte que 13 preguntas es un conjunto pequeño y que los umbrales deben fijarse con este contenedor sobre datos propios.

## Requisitos de hardware

- VRAM estimada en inferencia: el repositorio ocupa 4,8 GB en disco; en el ejemplo del autor, los contenedores Decision, Embed-8B, Rerank-8B y Parse usan juntos unos 18 GiB de una tarjeta de 24 GB.
- GPU recomendadas: validado en Quadro RTX 6000 (Turing, sm_75); cualquier GPU con soporte EXL3/pulsar y al menos ~6 GB libres para este contenedor.
- Cabe en GPU de consumo: sí, siempre que la tarjeta soporte el motor pulsar y EXL3; no se especifican modelos de consumo concretos en la documentación.
- Despliegue: exclusivamente con pulsar v0.5.9-beta.10 o posterior (`pulsar-server -m /ruta/al/repo --host 127.0.0.1 --port 8400`); no es compatible con el código de NVIDIA ni se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido por el autor en una Quadro RTX 6000: unos 115 ms por petición corta con una pregunta y entre 1.700 y 1.900 tokens/s en entradas largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Decision-pulsar-k4 (este) | 4.251.537.664 (metadatos Hub) | 16.384 en pulsar | Contenedor pulsar, EXL3 4,0 bpw | OpenMDW-1.1 | Hugging Face, solo pulsar |
| Nemotron-3.5-Decision-pulsar-bf16 | no disponible | 16.384 en pulsar | Contenedor pulsar, BF16 | OpenMDW-1.1 | Hugging Face, solo pulsar |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | no disponible (nombre comercial 8B) | 131.072 | Safetensors BF16 | OpenMDW-1.1 | Hugging Face, código de NVIDIA |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la única comparación publicada es la tabla de fidelidad frente al BF16 de NVIDIA ya mostrada.

## Limitaciones y advertencias

- Build no oficial, no afiliada ni respaldada por NVIDIA; la model card de NVIDIA (`NVIDIA_MODEL_CARD.md`, incluida en el repo) se mantiene y sus avisos de uso previsto, limitaciones y seguridad aplican a esta build.
- Solo carga en pulsar v0.5.9-beta.10 o posterior; no funciona con el código original de NVIDIA ni con otros motores.
- El contexto efectivo en pulsar está limitado a 16.384 tokens por pregunta, frente a los 131.072 del código original; las entradas más largas se rechazan, no se truncan.
- El layout `state_sees_all_questions` de NVIDIA no está soportado.
- El recorte de la cabeza de salida a 256 filas elimina la capacidad de generación libre; el modelo solo responde con probabilidades sobre las preguntas definidas.
- La calibración de umbrales hecha con la versión BF16 no es directamente trasladable: la cuantización EXL3 introduce diferencias de hasta 0,051 en probabilidad y 0,0067 en KL en el conjunto de evaluación del autor, que es pequeño (13 preguntas).
- El layout `state_sees_no_questions` cambia ligeramente las probabilidades respecto al predeterminado; hay que validar ambos sobre datos propios si se usa.
- Idiomas soportados no disponibles en la documentación; no se garantiza cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación no documentados específicamente en la información disponible; al ser un modelo de decisión con salida probabilística, conviene no interpretar las probabilidades como certezas absolutas.
- Licencia OpenMDW-1.1: consultar los términos del enlace antes de uso comercial; la etiqueta del Hub es `other` con licencia declarada OpenMDW-1.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Decision-pulsar-k4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Versión BF16 del contenedor pulsar: https://huggingface.co/ElytronSystems/Nemotron-3.5-Decision-pulsar-bf16
- Contenedor Embed-8B: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-k4
- Contenedor Rerank-8B: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4
- Contenedor Parse: https://huggingface.co/ElytronSystems/Nemotron-3.5-Parse-pulsar-f16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
