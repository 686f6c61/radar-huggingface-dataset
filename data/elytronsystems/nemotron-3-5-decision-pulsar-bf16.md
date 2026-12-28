# ElytronSystems/Nemotron-3.5-Decision-pulsar-bf16

## Resumen

Nemotron-3.5-Decision-pulsar-bf16 es un contenedor de inferencia en precisión BF16 del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, empaquetado por ElytronSystems para su motor de inferencia pulsar. No se trata de un modelo nuevo: los pesos son un calco byte a byte del checkpoint oficial de NVIDIA, con el añadido de que la cabeza de salida se recorta a las 256 filas con las que el modelo responde (las demás se eliminan).

El modelo resuelve un problema concreto: leer un estado (texto libre) y responder preguntas estructuradas sobre él (sí/no, elección entre opciones o puntuación ordinal), devolviendo en cada caso la probabilidad asociada. Es, por tanto, un modelo de decisión y clasificación, no un generador de texto conversacional.

Su relevancia ahora es operativa: ofrece una vía de ejecución en tarjetas Ampere (sm_80) o posteriores con precisión completa (15,9 GB en disco, aproximadamente lo mismo en VRAM), sin cuantización, y con verificación de integridad mediante `SHA256SUMS`. Es un build no oficial, sin afiliación ni respaldo de NVIDIA, y solo carga en pulsar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder con lineales de atención (q/k/v/o) y MLP (gate/up/down); familia ministral3/Nemotron según etiquetas del repo |
| Parámetros totales | 7.953.731.840 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens en pulsar (el código de NVIDIA admite hasta 131.072); las entradas más largas se rechazan, no se truncan |
| Tipos de cuantización | BF16 sin cuantizar en este contenedor; existe un contenedor k4 de 4 bits (4,8 GB) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `other` en el Hub, con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (repo de 15,9 GB) |
| Tarea (pipeline) | text-classification |
| Librería / motor | pulsar (v0.5.9-beta.10 o superior) |
| Cabeza de salida | 256 filas, las que usa el modelo para responder; el resto se omite |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base de NVIDIA: un decoder transformer con lineales de atención (q/k/v/o) y de MLP (gate/up/down), embeddings de tokens y normas conservados tal como los distribuye NVIDIA. Este contenedor no altera ni redondea ningún tensor: los lineales del decoder van en BF16 y la única modificación declarada es el recorte de la cabeza de salida a las 256 filas de respuesta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de ajuste (RLHF, DPO u otros) ni innovaciones técnicas del entrenamiento del modelo base. La model card se limita a describir el formato del contenedor, el protocolo de inferencia de pulsar y las comprobaciones de calidad realizadas. En cuanto a mecanismo de decisión, pulsar expone tres esquemas de lectura del estado: por defecto, cada pregunta relee el estado completo; un modo alternativo `decision_attention_layout: "state_sees_no_questions"` lee el estado una sola vez (más rápido, con probabilidades que difieren algo del modo por defecto); el modo `state_sees_all_questions` de NVIDIA no está soportado.

## Capacidades

- Clasificación y decisión sobre un estado textual: preguntas de tipo `noul` (sí/no, devuelve probabilidad de "sí"), `choice` (elija una entre dos o más opciones definidas por criterios) y `score` (nivel dentro de una lista ordenada).
- Devolución de probabilidad calibrada por respuesta, apta para fijar umbrales sobre datos propios.
- Evaluación de múltiples preguntas nombradas en una misma llamada a `POST /v1/systemone`.
- Lectura de estados de hasta 16.384 tokens en pulsar (131.072 en el código oficial de NVIDIA); el límite se hace cumplir rechazando la entrada.
- Modo de lectura optimizada para muchas preguntas sobre un estado largo (`state_sees_no_questions`).
- No está documentada la generación de texto libre, el razonamiento multi-paso, el tool calling ni capacidades multimodales.

## Casos de uso

- Triaje de tickets de atención al cliente: en una única llamada se envían preguntas `noul` ("¿requiere respuesta hoy?") y `choice` ("¿qué equipo lo gestiona: facturación o soporte?"), como muestra el ejemplo de la model card. Es adecuado porque devuelve probabilidades, lo que permite umbralizar la urgencia.
- Enrutado automático de correo y formularios: definir criterios por departamento y obtener la opción más probable con su probabilidad para decidir si se acepta automáticamente o se escala.
- Evaluación de severidad o prioridad: preguntas `score` sobre una escala ordinal (por ejemplo, baja/media/alta) para puntuar incidencias o comentarios de usuarios.
- Moderación y filtrado de contenido: preguntas binarias sobre un texto para marcar casos que requieren revisión humana, aprovechando la probabilidad devuelta para ordenar la cola.
- Análisis de respuestas de encuestas: sobre un estado largo (hasta 16.384 tokens en pulsar) lanzar varias preguntas de clasificación con el modo de lectura optimizada.
- Scoring de riesgo o elegibilidad en procesos internos: puntuaciones ordinales sobre descripciones de casos, con umbral fijado en datos propios por la variación de probabilidades entre modos de lectura.
- Clasificación en lote en tarjetas Ampere: al no estar cuantizado y caber en 15,9 GB, permite ejecutar el modelo con tensor cores BF16 en GPU de gama servidor de generación Ampere en adelante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye una comparación de fidelidad frente al código oficial de NVIDIA en float32 sobre CPU: 13 preguntas repartidas en 8 peticiones, de 126 a 9.973 tokens, ejecutadas en una tarjeta Turing (Quadro RTX 6000).

| Contenedor | Misma respuesta | Peor diferencia de probabilidad | Peor KL |
|---|---|---|---|
| BF16 (este contenedor) | 13 / 13 | 0,012 | 0,00028 |
| EXL3 4.0 bpw | 13 / 13 | 0,051 | 0,0067 |

El propio autor advierte de que 13 preguntas es un conjunto pequeño y recomienda fijar cualquier umbral sobre datos propios.

## Requisitos de hardware

- VRAM: unos 15,9 GB para el contenedor BF16 completo (el tamaño en disco y el de los pesos en GPU coinciden según la model card). La alternativa k4 de 4 bits ocupa 4,8 GB.
- GPU recomendadas: hardware con tensor cores BF16, es decir, Ampere (sm_80) o posterior; se indica una A100 (sm_80) como objetivo de compilación. El autor señala que aún no lo ha ejecutado en Ampere: la comprobación de calidad se hizo en una Turing (Quadro RTX 6000).
- GPU de consumo: el contenedor BF16 requiere ~15,9 GB, por encima de las tarjetas de consumo habituales de 8 a 12 GB; para esas, la model card remite al contenedor k4 de 4,8 GB (que cabría en tarjetas de 8 GB o más, siempre que el motor lo soporte).
- Despliegue: exclusivamente en pulsar (v0.5.9-beta.10 o superior). Se compila el servidor con `make pulsar-server CUDA_ARCH=sm_86` (o `sm_80` para A100) y se arranca con `pulsar-server -m /ruta/al/repo --host 127.0.0.1 --port 8400`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia cualitativa, el modo `state_sees_no_questions` es más rápido que releer el estado por pregunta, a costa de cambiar ligeramente las probabilidades.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Decision-pulsar-bf16 (este) | 7,95 B | 16.384 en pulsar (131.072 en código NVIDIA) | BF16 sin cuantizar | openmdw-1.1 | Hugging Face, motor pulsar |
| Nemotron-3.5-Decision-pulsar-k4 | no disponible | igual que BF16 | 4 bits (EXL3 4.0 bpw, 4,8 GB) | openmdw-1.1 | Hugging Face, motor pulsar |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8 B (por nombre) | hasta 131.072 en código de NVIDIA | BF16 | openmdw-1.1 | Hugging Face, código oficial de NVIDIA |

No se dispone de datos de rendimiento comparado con otros modelos de decisión o clasificación de tamaño similar.

## Limitaciones y advertencias

- Build no oficial: no está afiliado ni respaldado por NVIDIA; solo carga en pulsar y requiere la versión v0.5.9-beta.10 o posterior.
- Cabeza de salida recortada: solo contiene las 256 filas de respuesta; no puede usarse como generador de texto general.
- Contexto limitado a 16.384 tokens en pulsar frente a 131.072 en el código oficial; las entradas más largas se rechazan.
- Modo `state_sees_all_questions` de NVIDIA no soportado; el modo `state_sees_no_questions` produce probabilidades distintas del modo por defecto, por lo que hay que validar ambos sobre datos propios.
- Calidad medida sobre un conjunto muy pequeño (13 preguntas, 8 peticiones): cualquier umbral de decisión debe calibrarse sobre datos propios.
- No se ha verificado su ejecución en Ampere, pese a ser el hardware objetivo; las pruebas se hicieron en una tarjeta Turing.
- Idiomas soportados no disponibles; no hay información sobre sesgos del modelo.
- Riesgo de alucinación y trabajos de seguridad: aplica lo indicado en la model card original de NVIDIA, conservada como `NVIDIA_MODEL_CARD.md`, que se incorpora por referencia.
- Licencia OpenMDW-1.1: las condiciones de uso comercial deben consultarse en el texto de la licencia; la model card no detalla restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Decision-pulsar-bf16
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Contenedor 4 bits: https://huggingface.co/ElytronSystems/Nemotron-3.5-Decision-pulsar-k4
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
