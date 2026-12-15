# BobClawblaw/Ornith-1.5-122B-MLX-4bit

## Resumen

Ornith-1.5-122B-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal Ornith-1.5-122B de ornith-ai, publicada por el usuario BobClawblaw en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un Qwen3.5-MoE de 122.000 millones de parametros totales con 10.000 millones activos (122B-A10B) y torre de vision, con licencia MIT, lo que lo convierte en una opcion interesante para inferencia multimodal de gran escala en equipos de sobremesa con memoria unificada.

La cuantizacion se ha realizado con mlx-vlm 0.7.9 a pesos afines de 4 bits en grupos de 64, dejando los routers y las compuertas de expertos compartidos en 8 bits, con un promedio de 4,544 bits por peso y un total de 65 GB. El repositorio ocupa 69,6 GB e incluye la torre de vision, el tokenizador y la plantilla de chat originales del modelo base.

Su relevancia radica en que permite servir un modelo MoE multimodal de 122B en un unico Apple M5 Ultra mediante el motor Metal nativo de TensorFold, con soporte de decodificacion especulativa mediante el drafter incoai/Ornith-1.5-122B-DFlash2, cache de prompt y hasta cuatro flujos simultaneos. Es una alternativa practica para desarrolladores que quieren evaluar modelos de frontera sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE con torre de vision (transformer Mixture-of-Experts multimodal) |
| Parametros totales | 122B (segun el nombre del modelo base; no verificado en el repo) |
| Parametros activos | 10B (A10B, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine en grupos de 64 (routers y compuertas de expertos compartidos en 8-bit); 4,544 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base, ornith-ai/Ornith-1.5-122B, es un Qwen3.5-MoE de 122B parametros totales con 10B activos por token, equipado con una torre de vision para tareas de imagen-texto-a-texto. La naturaleza Mixture-of-Experts permite que cada token active solo una fraccion de los parametros, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano mientras mantiene la capacidad total del modelo.

Esta version concreta es una cuantizacion post-entrenamiento generada con mlx-vlm 0.7.9 aplicando cuantizacion affine de 4 bits con tamano de grupo 64 y dtype bfloat16. Los routers y las compuertas de expertos compartidos se mantienen en 8 bits para preservar la calidad del enrutamiento, lo que eleva el promedio a 4,544 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El autor menciona soporte para decodificacion especulativa mediante el drafter incoai/Ornith-1.5-122B-DFlash2, integrado en la receta de despliegue con TensorFold.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta sobre ellas (pipeline image-text-to-text).
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen3.5-MoE; no se detallan en la model card).
- Soporte de decodificacion especulativa con drafter externo (DFlash2) para acelerar la inferencia.
- Cache de prompt y hasta cuatro flujos concurrentes en el motor TensorFold.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones con imagenes adjuntas (capturas de pantalla, fotos de productos, documentos escaneados) gracias a su torre de vision y su naturaleza conversacional, todo ello en un unico equipo Apple Silicon sin GPU dedicada.
- Analisis de documentos e imagenes en local: para equipos que necesitan procesar informacion sensible sin enviarla a la nube, el modelo puede describir, extraer y resumir contenido visual en un M5 Ultra con 65 GB de pesos.
- Prototipado de asistentes multimodales en macOS: desarrolladores que trabajan en entornos Apple pueden cargar el modelo con mlx-vlm y evaluar capacidades de vision y lenguaje sin infraestructura adicional.
- Servicio de inferencia de alto rendimiento en un solo nodo: con TensorFold, cache de prompt y hasta cuatro flujos, el modelo puede atender peticiones concurrentes en un unico M5 Ultra, adecuado para demos internas o entornos de desarrollo.
- Aceleracion mediante decodificacion especulativa: integrando el drafter DFlash2 se reduce la latencia de generacion, util en aplicaciones interactivas donde el tiempo de respuesta por token es critico.
- Evaluacion comparativa de modelos MoE cuantizados: investigadores que quieren medir el impacto de la cuantizacion 4-bit affine en un MoE de 122B con vision pueden usar esta version como referencia reproducible con el comando de conversion documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 65 GB de pesos en 4-bit affine; el repositorio ocupa 69,6 GB. Con memoria unificada, se necesita un equipo con al menos 65-70 GB disponibles para los pesos, mas el margen para cache KV, imagenes y el drafter.
- GPU recomendadas: Apple M5 Ultra (unico hardware mencionado en la model card para el despliegue con TensorFold). No se documenta soporte para GPU NVIDIA.
- Cabe en consumer GPU: no en GPUs consumer convencionales (la mayoria tiene 24 GB o menos); si cabe en equipos Apple Silicon de gama alta con memoria unificada de 128 GB o superior.
- Opciones de despliegue: mlx-vlm 0.7.9 (carga directa) y el motor Metal nativo de TensorFold con la receta ornith-15-122b-mlx-m5-ultra. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a las mediciones del README de la receta de TensorFold.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-MLX-4bit | 122B totales / 10B activos | no disponible | MIT | MLX safetensors 4-bit | Hugging Face (107 descargas) |
| ornith-ai/Ornith-1.5-122B | 122B totales / 10B activos | no disponible | MIT | safetensors (original) | Hugging Face |
| incoai/Ornith-1.5-122B-DFlash2 | no disponible (drafter) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con modelos equivalentes de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad de generacion y el razonamiento frente al modelo original en bfloat16; no se han publicado evaluaciones que cuantifiquen esta perdida.
- La cuantizacion esta orientada exclusivamente a MLX y hardware Apple Silicon; no es directamente utilizable en ecosistemas CUDA o ROCm.
- El requisito de 65 GB de pesos limita el despliegue a equipos con memoria unificada muy alta; no cabe en GPUs consumer.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento en contextos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se documentan medidas de mitigacion.
- La licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo base y del drafter DFlash2 antes de produccion.
- El modelo tiene muy pocas descargas (107) y cero likes, lo que sugiere una validacion comunitaria limitada.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad sin verificar con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Receta de despliegue: https://github.com/BobClawblaw/ornith-15-122b-mlx-m5-ultra
