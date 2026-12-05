# Ajeet-001/nischay-1

## Resumen

Nischay-1 es un modelo multimodal de decisión desarrollado por Ajeet-001, obtenido mediante post-entrenamiento del modelo base google/gemma-4-E4B-it. Su particularidad es que no genera texto de forma autorregresiva: recibe un estado (texto, JSON estructurado o entre 1 y 4 imágenes) y un conjunto de preguntas tipadas (`noul`, `choice` o `score`), y devuelve en una única pasada forward una distribución de probabilidad calibrada sobre cada opción. Esto elimina la necesidad de parsear la salida y reduce la latencia de forma notable.

El modelo cuenta con 8.612.189.514 parámetros totales según los pesos en safetensors, con un decodificador activo de aproximadamente 3,89B, lo que lo sitúa en la categoría de modelos de 8B con arquitectura de tipo MoE según la nomenclatura E4B del modelo base. Está orientado a tareas de clasificación y toma de decisiones multimodales: enrutamiento de tickets, evaluación de urgencia, verificaciones sí/no y puntuaciones ordinales sobre texto e imágenes.

Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia a los LLM generativos para tareas de decisión estructurada, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers. El modelo se publicó en noviembre de 2026 y acumula 145 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma-4 E4B), con decodificador activo de 3,89B; post-entrenado para lectura de decisiones en una pasada |
| Parametros totales | 8.612.189.514 |
| Parametros activos | 3,89B (decodificador activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Nischay-1 parte de google/gemma-4-E4B-it, un modelo multimodal de propósito general con 8B de parámetros totales y 3,89B activos en el decodificador. Sobre esa base, el autor aplica un post-entrenamiento específico para convertir el modelo en un lector de decisiones: en lugar de generar tokens de forma autorregresiva, el modelo realiza un prefill compartido del estado y una lectura por lotes de las opciones, devolviendo probabilidades calibradas para cada pregunta. El runtime de servicio es un fork pineado (`OneJev @ 81ce62f` con `serve.patch` y `_qev_readout.py`) junto con el kit `decision-index` (`25c6ec7`), instalable mediante `setup.sh` en una GPU CUDA.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones de atención o decodificación especulativa más allá del mecanismo de lectura de opciones en una sola pasada. Las peticiones que exceden los límites de longitud declarados lanzan una excepción `Unsupported` y nunca se truncan.

## Capacidades

- Toma de decisiones en una sola pasada: devuelve distribuciones de probabilidad calibradas sobre opciones, sin generación autorregresiva ni parseo de salida.
- Preguntas tipadas: `noul` (sí/no con P(yes)), `choice` (una entre opciones nombradas con descripciones) y `score` (niveles ordenados de menor a mayor).
- Procesamiento multimodal: acepta texto, JSON estructurado y entre 1 y 4 imágenes por petición, con imágenes de hasta 1,6 MP en evaluación.
- Múltiples preguntas por petición: prefill compartido del estado y lectura por lotes de todas las opciones.
- Clasificación y enrutamiento: adecuado para asignar categorías, equipos o niveles de urgencia.
- Verificación visual: comprobaciones sí/no sobre documentos, recibos u otras imágenes.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM generativos; su interfaz es la lectura de decisiones.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y devuelve la probabilidad de que sea una solicitud de reembolso (`noul`), el equipo adecuado (`choice` entre billing, technical y fraud) y la urgencia (`score`), todo en una sola llamada y con latencia de decenas de milisegundos.
- Triaje de urgencia en atención al cliente: con la pregunta de tipo `score` se obtiene una distribución sobre niveles como "puede esperar", "hoy" o "bloqueante", útil para priorizar colas automáticamente.
- Verificación documental con visión: comprobar si el total de un recibo es legible o si un documento cumple un criterio, usando preguntas `noul` sobre imágenes de hasta 1,6 MP.
- Moderación y clasificación de contenido: asignar categorías predefinidas a textos o imágenes con probabilidades calibradas que permiten fijar umbrales de decisión.
- Detección de fraude preliminar: preguntas `choice` sobre sospecha de uso no autorizado a partir de descripciones de transacciones, con salida probabilística apta para revisión humana.
- Automatización de encuestas y formularios: convertir respuestas abiertas en puntuaciones ordinales (`score`) o decisiones sí/no (`noul`) sin necesidad de un LLM generativo.
- Pipelines de clasificación de bajo coste: al no generar tokens, el coste por decisión es menor y la latencia mediana de 43,9 ms en texto lo hace viable para servicios en tiempo real.

## Benchmarks y rendimiento

Resultados en el Jev Decision Index 0.4 (v0.4.1), con cobertura del 100% sobre 110.201 decisiones de texto y visión hasta 1,6 MP.

| Modelo | Full Score texto | Latencia mediana |
|---|---:|---:|
| Nischay-1 | 45,78 | 43,9 ms |
| Nace.AI Drex v1.5 | 45,78 | 53,5 ms |
| Hopper 12B (trained) | 45,76 | 289,7 ms |
| Trio-Spark DI (9B) | 45,59 | 209,2 ms |
| Jevora 9B v1.6 | 45,57 | 122,3 ms |
| Cloudflare clef-omni (30B-A3B) | 45,04 | 191,3 ms |
| Cloudflare clef-flash | 44,43 | 53,4 ms |
| Winnow-E4B | 32,72 | 45,0 ms |

En texto, Nischay-1 ocupa el puesto 27 (empatado) de 346 modelos en el Full Score, con un Public Text Index de 50,81.

| Modelo | Full Score visión |
|---|---:|
| Nischay-1 | 48,52 |
| Intern-Decision-2B | 47,82 |
| djev (26B-A4B) | 47,78 |
| Ivonnet-0.8B | 47,61 |
| Winnow-E4B | 42,06 |

En visión, el Full Score de 48,52 se desglosa en 55,58 público y 41,46 privado, con una ventaja de 6,46 puntos sobre el mismo modelo base E4B. La latencia en texto es de 43,9 ms mediana, 105 ms media y 332 ms en p95; en visión, 161,3 ms de tiempo de GPU por fila. Todas las mediciones se realizaron en una NVIDIA RTX PRO 6000.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,3 GB en safetensors, por lo que se necesita al menos esa cantidad en precisión completa; no se han publicado cifras de cuantización.
- GPU recomendadas: el runtime oficial se ha validado en una NVIDIA RTX PRO 6000; por tamaño, cabría en A100, H100 y GPUs consumer de gama alta con 24 GB o más.
- GPU consumer: viable en RTX 4090 (24 GB) y modelos con VRAM suficiente para los 17,3 GB de pesos; no se confirma soporte en GPUs de 16 GB o menos.
- Despliegue: el autor proporciona un `setup.sh` que instala el runtime pineado (`OneJev` con parche de servicio) y el kit `decision-index` en una GPU CUDA; la integración es mediante la clase `DecisionModel` del módulo `engine`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 43,9 ms y p95 de 332 ms en texto; 161,3 ms de GPU por fila en visión, según el leaderboard oficial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full Score texto | Full Score visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nischay-1 | 8B (3,89B activos) | no disponible | 45,78 | 48,52 | Apache 2.0 | Hugging Face |
| Nace.AI Drex v1.5 | no disponible | no disponible | 45,78 | no disponible | no disponible | Hugging Face |
| Cloudflare clef-omni | 30B (A3B) | no disponible | 45,04 | no disponible | no disponible | Hugging Face |
| Winnow-E4B | 8B (3,89B activos) | no disponible | 32,72 | 42,06 | no disponible | Hugging Face |
| Intern-Decision-2B | 2B | no disponible | no disponible | 47,82 | no disponible | Hugging Face |

Nischay-1 iguala en texto a Drex v1.5 con menor latencia (43,9 ms frente a 53,5 ms) y supera a clef-omni de 30B en Full Score de texto, además de aventajar claramente a Winnow-E4B, que comparte base E4B, tanto en texto como en visión.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni admite tool calling; su uso está restringido a la lectura de decisiones tipadas.
- Las peticiones que superan los límites de longitud declarados lanzan `Unsupported` y no se truncan, lo que exige gestionar ese error en producción.
- Los límites exactos de contexto y de longitud de entrada no están documentados en la información disponible.
- El rendimiento en visión se ha evaluado solo hasta 1,6 MP y con un máximo de 4 imágenes por petición.
- El Full Score privado en visión (41,46) es notablemente inferior al público (55,58), lo que sugiere menor robustez en dominios no vistos.
- No se han publicado datos sobre sesgos, idiomas soportados ni tasas de alucinación; al ser un modelo de clasificación, el riesgo se traslada a decisiones mal calibradas más que a texto inventado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it, ya que el autor declara Apache 2.0 sobre un finetune de un modelo de Google.
- El despliegue depende de un runtime propio y pineado (`OneJev` con parche y kit `decision-index`), lo que añade complejidad de mantenimiento frente a servidores estándar.
- El modelo tiene 0 likes y 145 descargas, con poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ajeet-001/nischay-1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Leaderboard Jev Decision Index 0.4: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Nace.AI Drex v1.5: https://huggingface.co/nace-ai/drex-v1.5
- Hopper 12B: https://huggingface.co/HopitAI/hopper
- Trio-Spark DI (9B): https://huggingface.co/MachineFi/Trio-Spark-DI
- Jevora 9B v1.6: https://huggingface.co/kadirbekovvv/jevora-9b-v1
- Cloudflare clef-omni (30B-A3B): https://huggingface.co/Cloudflare/clef-omni
- Winnow-E4B: https://huggingface.co/EldanRing/Winnow-E4B
- Intern-Decision-2B: https://huggingface.co/internlm/Intern-Decision-2B
- djev (26B-A4B): https://github.com/Davipar/djev-dev
- Ivonnet-0.8B: https://huggingface.co/illuin/Ivonnet-0.8B
