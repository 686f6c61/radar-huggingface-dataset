# Meowqara/maioa-1

## Resumen

MAIOA 1 (MNAI All In One AI) es un modelo experimental de generacion de texto desarrollado por Meowqara (MeowSamOPDZN Studio) y entrenado desde cero. Se presenta como un modelo multimodal any-to-any, aunque su columna vertebral es un transformer de tipo Mixture of Experts de aproximadamente 0,1B parametros (170.725.376 pesos segun los metadatos del Hub), con 48 expertos por capa, 2 expertos enrutados activos por token y 1 experto compartido. Su ventana de contexto y sus capacidades multimodales reales no estan documentadas en la informacion disponible.

El modelo esta pensado como una prueba de concepto de bajo coste: conversacion basica, matematicas simples y explicaciones de ciencia escolar en ingles, con algun soporte residual de hinglish. No compite con modelos de produccion, sino que sirve como base para experimentar con arquitecturas MoE de escala reducida y con el pipeline de entrenamiento publicado por el autor (pretraining con FineWeb, FineWeb-Edu y MeowWeb-0.2, seguido de fine-tuning de matematicas, ciencia e identidad).

Es relevante ahora por su caracter abierto (licencia MIT), su tamano reducido (repo de 0,3 GB) y su enfoque from-scratch con FSDP, lo que lo hace util para reproducir experimentos de entrenamiento distribuido y para estudiar el comportamiento de un MoE pequeno en tareas acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (48 expertos por capa, 2 enrutados activos por token, 1 compartido) |
| Parametros totales | 170.725.376 (~0,1B) |
| Parametros activos | 2 expertos enrutados + 1 compartido por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles; algo de hinglish segun la model card |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tags declarados | multimodal, any-to-any, image-to-text, text-to-image, from-scratch, 0.1b, fsdp, aimytog |
| Datasets de entrenamiento | Meowqara/MeowAll, MeowqaraAI/MeowMath-0.3, MeowqaraAI/MeowSci-0.2, MeowqaraAI/MeowWeb-0.2, FineWeb, FineWeb-Edu |
| Fecha de publicacion | 2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de Mixture of Experts: cada capa contiene 48 expertos, de los cuales se enrutan 2 por token y se anade 1 experto compartido que procesa todos los tokens. El backbone de texto ronda los 0,1B parametros. Los tags del repositorio declaran capacidades multimodales (any-to-any, image-to-text, text-to-image) y un componente llamado "aimytog", pero la model card no detalla como se integran las modalidades ni que encoders o decoders visuales se emplean, por lo que su implementacion real no esta disponible.

El entrenamiento se realizo desde cero en varias etapas. La etapa 1 de pretraining uso FineWeb, FineWeb-Edu y MeowWeb-0.2, con aproximadamente 500 millones de tokens. Despues se aplico fine-tuning de matematicas y ciencia (con los datasets MeowMath-0.3 y MeowSci-0.2) y, finalmente, un pequeno fine-tune de identidad y chat para que el modelo conozca su nombre y su autor. El entrenamiento se ejecuto con FSDP (Fully Sharded Data Parallel). No se documentan tecnicas de RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas de un solo turno (cada mensaje se responde de forma independiente).
- Matematicas simples y aritmetica basica; el propio autor advierte de errores en matematicas mas complejas.
- Explicaciones de ciencia escolar en lenguaje sencillo.
- Soporte parcial de hinglish, segun la model card.
- Tags declarados de multimodalidad (image-to-text y text-to-image) y any-to-any, aunque no se documenta su funcionamiento ni se aportan ejemplos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documenta soporte de audio ni vision mas alla de los tags.

## Casos de uso

- Prototipado de chatbots educativos: el modelo puede responder preguntas de ciencia escolar en ingles con frases sencillas, lo que permite montar un demo de tutor basico sin infraestructura GPU dedicada.
- Experimentacion con arquitecturas MoE: al ser un MoE de 48 expertos entrenado desde cero con FSDP, sirve como banco de pruebas para estudiar enrutamiento, balanceo de expertos y coste de activacion en un modelo de 0,1B.
- Generacion de texto de bajo coste en CPU: con 170M parametros y pesos en safetensors de 0,3 GB, puede ejecutarse en entornos sin GPU para tareas de generacion corta y pruebas de integracion.
- Reproduccion de pipelines de entrenamiento: los datasets publicados (MeowWeb-0.2, MeowMath-0.3, MeowSci-0.2) y la receta de etapas permiten replicar el proceso desde cero con recursos modestos.
- Fines didacticos: util para explicar en clase como funciona un MoE, el enrutamiento por token y el entrenamiento distribuido con FSDP.
- Pruebas de concepto multimodales: los tags any-to-any e image-to-text permiten explorar integraciones experimentales, siempre verificando antes si la implementacion existe en el repositorio.
- Base para fine-tuning ligero: su tamano reducido permite ajustarlo en una sola GPU consumer para dominios muy acotados, aunque la calidad de partida es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,7 GB (170M parametros x 4 bytes); en bf16/fp16, unos 0,35 GB; en cuantizacion de 8 bits, en torno a 0,2 GB. Son estimaciones a partir del numero de parametros, no cifras publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien cabe en GPU de portatil con 4 GB o mas. Para entrenamiento con FSDP se recomienda al menos una A100 o varias GPU para aprovechar el sharding.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada) y el script `maioa-1-chat.py` incluido en el repo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAIOA 1 | ~0,1B (170,7M) | no disponible | MoE transformer (48 expertos, 2 activos + 1 compartido) | MIT | Hugging Face (transformers, safetensors) |
| SmolLM2-135M | 135M | 8.192 tokens (segun su model card) | Transformer denso | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-0.5B | 0,49B | 32.768 tokens (segun su model card) | Transformer denso | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama |

La comparacion con SmolLM2-135M y Qwen2.5-0.5B se ofrece como referencia de categoria (modelos pequenos de generacion de texto); no se dispone de resultados de benchmarks de MAIOA 1 que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Modelo experimental y de muy pequeno tamano: el propio autor advierte de que comete errores, especialmente en matematicas complejas.
- Riesgo alto de alucinacion en cualquier tarea que exija conocimiento factual, razonamiento multi-paso o contexto largo.
- Longitud de contexto no documentada; no se recomienda su uso en conversaciones multi-turno largas (el script de chat responde cada mensaje de forma independiente, sin memoria).
- Idiomas limitados: ingles y algo de hinglish; no hay soporte declarado de castellano.
- Las capacidades multimodales (image-to-text, text-to-image, any-to-any) solo aparecen como tags; no se documenta su implementacion ni se aportan ejemplos, por lo que no deben asumirse en produccion.
- Sin datos de benchmarks publicados: no es posible evaluar su calidad frente a alternativas de forma objetiva.
- Licencia MIT: permite uso comercial y modificacion, pero al ser un modelo from-scratch de 0,1B entrenado con ~500M tokens, su calidad dista de la de modelos de produccion.
- Sin soporte documentado de tool calling, agentes ni modo thinking; no apto para pipelines agenticos sin desarrollo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meowqara/maioa-1
- Dataset MeowAll: https://huggingface.co/datasets/Meowqara/MeowAll
- Dataset MeowMath-0.3: https://huggingface.co/datasets/MeowqaraAI/MeowMath-0.3
- Dataset MeowSci-0.2: https://huggingface.co/datasets/MeowqaraAI/MeowSci-0.2
- Dataset MeowWeb-0.2: https://huggingface.co/datasets/MeowqaraAI/MeowWeb-0.2
- FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- SmolLM2-135M (referencia comparativa): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Qwen2.5-0.5B (referencia comparativa): https://huggingface.co/Qwen/Qwen2.5-0.5B
