# decido-ai/decido-1-max-26b-a4b

## Resumen

Decido-1-Max (26B-A4B) es un modelo de decisión calibrada desarrollado por decido-ai, obtenido mediante destilación sobre el modelo base google/gemma-4-26B-A4B-it. No es un chatbot generativo al uso: su tarea es recibir un documento (texto o JSON) y una o varias preguntas estructuradas (sí/no, elección entre opciones o escala ordenada) y devolver una distribución de probabilidad calibrada sobre cada respuesta. Internamente razona paso a paso hasta 1.024 tokens en modo greedy antes de emitir la respuesta final.

El modelo destila en un único conjunto de pesos un sistema de investigación de tres modelos (Decido-1 + Decido-1-Think + Qwen3.8-27B, puntuación 89,57) y alcanza una puntuación agregada de seis grupos de 89,23 (IC 95 %: 88,25–90,15), estadísticamente indistinguible del sistema triple (−0,34 [−0,97, +0,29]) y por delante de Jev 1.13 (83,85) en los seis grupos de benchmark. Se publica bajo licencia Apache-2.0, con pesos en safetensors (bf16) para servir en GPU NVIDIA y en GGUF para ejecución local con llama.cpp.

Su relevancia radica en que ofrece un modelo de decisión calibrada de alta precisión en un solo archivo, con API compatible con Jev 1.13 y despliegue tanto en portátil (CPU o GPU de Mac, aunque lento) como en GPU propia, lo que facilita integrar enrutamiento, clasificación y puntuación probabilística en pipelines de producción sin depender de un servicio externo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma-4-26B-A4B (MoE, según la nomenclatura A4B del modelo base); detalles internos no disponibles |
| Parámetros totales | 26B (según el identificador del modelo; recuento sin verificar) |
| Parámetros activos | 4B (según la nomenclatura A4B del modelo base; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (cuantizaciones concretas no disponibles); pesos bf16 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un modelo de mezcla de expertos (MoE) con 26B de parámetros totales y 4B activos según la nomenclatura del modelo base. Sobre él se aplica un ajuste fino por destilación que transfiere el comportamiento de un sistema de tres modelos (Decido-1, Decido-1-Think y Qwen3.8-27B) a un único conjunto de pesos. El proceso de decisión consiste en un razonamiento paso a paso de hasta 1.024 tokens en decodificación greedy, seguido de la emisión de una probabilidad calibrada para cada opción de la pregunta.

La model card menciona etiquetas de razonamiento (etiquetas think) como parte del formato interno, aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo trata el documento de entrada como dato no confiable: no sigue instrucciones incrustadas en él y neutraliza cadenas de tokens de control. La salida sigue el formato de cable de Jev 1.13 (noul, choice con 1–255 opciones y score con 2–10 niveles), lo que permite sustituir a Jev 1.13 en clientes existentes.

## Capacidades

- Decisión calibrada con probabilidades por opción: preguntas de sí/no, elección única entre opciones (hasta 255) y escalas ordenadas (2–10 niveles).
- Razonamiento paso a paso de hasta 1.024 tokens antes de responder, en modo greedy.
- Clasificación y enrutamiento multi-pregunta sobre un mismo documento: varias preguntas en una sola llamada.
- Entrada de documento en texto plano o JSON, tratado como dato no confiable.
- API compatible con Jev 1.13, tanto en Python (`Decido`) como en CLI (`decido run`, `decido serve` con endpoint HTTP `POST /v1/systemone`).
- Soporte de llama.cpp para ejecución local con GGUF en CPU o GPU de Mac.
- Capacidad multilingüe limitada al inglés.
- No dispone de generación libre de texto, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y responde con probabilidad para preguntas como "¿pide un reembolso?", "¿qué equipo debe atenderlo?" y "¿qué urgencia tiene?", tal como muestra el ejemplo de la model card; la salida calibrada permite fijar umbrales de derivación automática.
- Clasificación de documentos con múltiples etiquetas: sobre contratos, facturas o correos en JSON, se lanzan varias preguntas en una sola llamada y se obtiene una distribución de probabilidad por pregunta, útil para flujos de extracción y validación.
- Puntuación de riesgo o prioridad en escalas ordenadas: con preguntas de tipo `scale`, el modelo devuelve probabilidades sobre niveles (por ejemplo, low/normal/urgent), lo que permite ordenar colas de trabajo o priorizar revisiones humanas.
- Automatización de decisiones en pipelines de CI/CD o back-office: la API HTTP compatible con Jev 1.13 permite sustituir un servicio Jev existente sin reescribir clientes, usando `decido serve` en un contenedor con GPU.
- Evaluación de calidad de respuestas o contenidos: dado un par documento/pregunta, el modelo asigna probabilidad a opciones como "correcto/incorrecto" o "cumple/no cumple", aprovechando su calibración para filtrar antes de revisión humana.
- Ejecución local en portátil para prototipado: con el GGUF y `decido` sobre CPU o GPU de Mac se puede validar el comportamiento del modelo sin infraestructura GPU, aunque con latencias de decenas de segundos por pregunta.
- Sistemas de decisión en agentes web o de navegación: la familia incluye Decido-Web 3 para elegir el siguiente paso de un agente de navegador; Decido-1-Max puede usarse como evaluador de decisiones en esos flujos.

## Benchmarks y rendimiento

Puntuación agregada de seis grupos: 89,23 (IC 95 %: 88,25–90,15) en GPU, frente a 83,85 de Jev 1.13 y 89,57 del sistema de tres modelos destilado.

| Grupo de benchmark | Decido-1-Max, GPU | Decido-1-Think, GPU | Decido-1, GPU | Jev 1.13 (publicado) |
|---|---:|---:|---:|---:|
| JevBench | 96,08 | 94,33 | 88,17 | 87,18 |
| Kev | 86,12 | 85,63 | 84,46 | 85,52 |
| OpenJev (18 tareas) | 84,44 | 83,63 | 78,39 | 72,96 |
| Nimble | no disponible | no disponible | no disponible | no disponible |
| VitaminC | no disponible | no disponible | no disponible | no disponible |
| MASSIVE-en | no disponible | no disponible | no disponible | no disponible |

Los seis grupos proceden de la comunidad de reproducción abierta de Jev (JevBench, Kev, OpenJev text tasks, Nimble, VitaminC y MASSIVE-en), con copias congeladas y el mismo arnés para todos los modelos. La puntuación es la métrica de tipo exactitud por grupo y después la media. La model card indica que Decido-1-Max supera a Jev 1.13 en los seis grupos según estimaciones puntuales, pero solo se muestran cifras de tres de ellos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 26B de parámetros totales y pesos bf16, el repo ocupa 78,5 GB; el GGUF permite cuantizaciones menores, pero no se detallan los tamaños concretos.
- GPU recomendadas: no se especifican modelos concretos. La model card indica que los pesos bf16 son para servir en GPU NVIDIA; el GGUF funciona en CPU o GPU de Mac.
- Ejecución en consumer GPU: no confirmada; el modelo base MoE de 26B con pesos bf16 no cabe en GPUs de consumo habituales, y no hay datos de cuantizaciones que permitan confirmarlo.
- Opciones de despliegue: `decido` (Python, CLI y servidor HTTP compatible con Jev 1.13), llama.cpp para el GGUF, y servicio propio con los pesos bf16 en GPU NVIDIA.
- Latencia y throughput: en M4 Pro, aproximadamente 28 s por pregunta en CPU y 11 s por pregunta en GPU de Mac (documento de 1.000 tokens, 5 preguntas). Para Decido-1-XL se cita ~0,45 A100-s por pregunta, pero no aplica a este modelo. No hay datos de throughput en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Puntuación seis grupos | Licencia | Ejecución |
|---|---|---|---|---|---|
| Decido-1-Max (este) | Gemma-4-26B-A4B | 26B totales / 4B activos | 89,23 (GPU) | Apache-2.0 | Portátil (lento) y GPU propia |
| Decido-1-Think | Gemma-4-26B-A4B | 26B totales / 4B activos | 88,71 (GPU) | Apache-2.0 | Portátil (lento) y GPU |
| Decido-1 | Gemma-4-26B-A4B | 26B totales / 4B activos | 85,38 (CPU) | Apache-2.0 | Portátil CPU (32 GB+ RAM) y GPU |
| Decido-1-XL | DeepSeek-V4-Flash | no disponible | 87,25 (GPU) | Apache-2.0 | 4× A100 80 GB |
| Jev 1.13 | no disponible | no disponible | 83,85 (publicado) | no disponible | no disponible |

Decido-1-Max es el modelo más preciso de la familia Decido 1 y el único que iguala estadísticamente al sistema triple destilado. Frente a Decido-1-Think gana 0,52 puntos con una latencia algo mayor (28 s frente a 19 s por pregunta en CPU). Decido-1-XL obtiene menos puntuación pero se ejecuta en 4× A100, mientras que Decido-1-Max está pensado para un solo equipo.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- No es un modelo generativo: no produce texto libre, solo distribuciones de probabilidad sobre preguntas estructuradas.
- La calibración puede degradarse fuera de la distribución de los benchmarks de evaluación; no hay datos de robustez en dominios ajenos.
- El documento de entrada se trata como no confiable, pero conviene mantener validación adicional en producción ante posibles inyecciones de prompt.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de google/gemma-4-26B-A4B-it; conviene revisar las condiciones del modelo base antes de desplegarlo comercialmente.
- Los pesos bf16 del repo (78,5 GB) no los usa todavía la herramienta `decido`, que emplea el GGUF; el despliegue en GPU NVIDIA requiere servicio propio.
- Las latencias en CPU son altas (decenas de segundos por pregunta), lo que limita su uso interactivo sin GPU.
- Los recuentos de parámetros (26B/4B) proceden de la nomenclatura del modelo base y no están verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete Python: https://pypi.org/project/decido-ai/
- Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
