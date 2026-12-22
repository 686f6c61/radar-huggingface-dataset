# huchukato/qwen35-9b-heretic-forge-GGUF

## Resumen

Qwen3.5-9B Heretic Forge es un ajuste fino (fine-tuning) del modelo Qwen3.5-9B, especializado en tareas de ingenieria de prompts y generacion de planes para el ecosistema ForgeHub. Lo desarrolla el usuario huchukato y esta distribuido en formato GGUF para su uso en entornos de inferencia local. El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) y deriva del modelo base DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP.

El ajuste se realizo mediante QLoRA durante 282 pasos y 3 epocas, destilando conocimiento de un profesor de 27B y datos gold escritos a mano. Su proposito principal es la mejora de prompts para generacion de imagen y video, el analisis de referencias y la generacion de planes de rodaje (shot-plan) dentro de la herramienta MiniMax H3 Director, asi como la comprension nativa de sintaxis de comodines y la generacion de JSON estricto.

Es relevante ahora porque ofrece un modelo de 9B con capacidades de vision-lenguaje (VLM) cuantizado en GGUF, ejecutable en hardware de consumo, y con una licencia Apache 2.0 permisiva. La disponibilidad de cuantizaciones desde Q3_K_M hasta Q8_0 y de un proyector de vision (mmproj) facilita su despliegue en herramientas como Ollama, llama.cpp, LM Studio o ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, vision-lenguaje) — detalles especificos de capas y atencion no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de vision mmproj-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un modelo de lenguaje con capacidades de vision (vision-language). Sobre esta base se aplico un ajuste fino mediante QLoRA durante 282 pasos y 3 epocas. El entrenamiento combino datos destilados de un modelo profesor de 27B con datos gold escritos manualmente. El modelo base declarado es DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP, lo que implica que hereda caracteristicas de un ajuste previo orientado a eliminar restricciones de contenido (uncensored).

Una innovacion tecnica destacable es que el repositorio incluye un proyector de vision (mmproj-BF16.gguf) que permite procesar imagenes cuando se usa junto con los cuantizados de texto. El modelo esta optimizado para tareas especificas de ingenieria de prompts: reescritura de ideas en prompts detallados, analisis de referencias visuales, generacion de planes de rodaje y manejo de sintaxis de comodines `{opcion|lista}`. No se dispone de informacion detallada sobre la composicion exacta del dataset de entrenamiento ni sobre el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag "conversational").
- Mejora de prompts: reescritura de ideas aproximadas en prompts detallados para imagen y video.
- Analisis de referencias visuales mediante el proyector de vision (mmproj) para tareas como `/ng/analyze`.
- Generacion de planes de rodaje (shot-plan) para MiniMax H3 Director (`/ng/build_plan`).
- Comprension nativa de sintaxis de comodines `{opcion|lista}` del formato ForgeHub.
- Generacion de JSON estricto cuando se solicita `response_format`, sin bloques de codigo ni preambulo.
- Capacidades de vision-lenguaje (procesamiento de imagenes) al cargar el proyector mmproj-BF16.gguf.
- Soporte de etiquetas think (mencionado en la model card del modelo base como MTP, aunque no se detalla su funcionamiento).
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Mejora de prompts para generacion de imagen: el modelo reescribe ideas breves en prompts detallados y estructurados, lo que resulta util en flujos de trabajo con Stable Diffusion, Flux o Midjourney donde la calidad del prompt determina el resultado.
- Generacion de planes de rodaje en MiniMax H3 Director: el modelo ejecuta las operaciones `/ng/analyze` y `/ng/build_plan` para analizar referencias y producir planes de plano secuencia, integrándose en el pipeline de ForgeHub.
- Automatizacion de respuestas JSON estrictas: al solicitar `response_format`, el modelo devuelve JSON limpio sin preambulos ni bloques de codigo, lo que facilita su integracion en pipelines automatizados y APIs.
- Procesamiento de referencias visuales: con el proyector mmproj-BF16.gguf, el modelo analiza imagenes de referencia para extraer caracteristicas y guiar la generacion de prompts o planes.
- Uso de sintaxis de comodines en plantillas: el modelo comprende de forma nativa el formato `{opcion|lista}`, lo que permite generar plantillas de prompts con variaciones aleatorias para ForgeHub.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5.7 GB) y Q3_K_M (4.7 GB) permiten ejecutar el modelo en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en equipos con RAM limitada.
- Integracion en ComfyUI: mediante los nodos QwenVL-Mod con backend GGUF, el modelo puede usarse dentro de flujos de generacion de imagen en ComfyUI para mejorar prompts o analizar referencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q8_0 (9.5 GB): aproximadamente 10-11 GB de VRAM.
  - Q6_K (7.4 GB): aproximadamente 8-9 GB de VRAM (recomendado).
  - Q5_K_M (6.5 GB): aproximadamente 7-8 GB de VRAM.
  - Q4_K_M (5.7 GB): aproximadamente 6-7 GB de VRAM.
  - Q3_K_M (4.7 GB): aproximadamente 5-6 GB de VRAM.
  - Proyector de vision mmproj-BF16.gguf: 0.9 GB adicionales si se usa entrada de imagen.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, cabria en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o Q3_K_M en GPUs de 8 GB o mas; Q6_K y Q8_0 requieren 10 GB o mas.
- Opciones de despliegue: Ollama (`ollama run hf.co/huchukato/qwen35-9b-heretic-forge-GGUF:Q6_K`), llama.cpp (`llama-cli` y `llama-server` con `--mmproj`), LM Studio, KoboldCpp, nodos QwenVL-Mod en ComfyUI (backend GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (9B, VLM, GGUF) con otros modelos Qwen3.5-9B ajustados, pero no se han proporcionado datos que permitan una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B Heretic Forge (este) | 8.95B | No disponible | Apache 2.0 | GGUF | Ajuste QLoRA para prompts y ForgeHub |
| Modelo base: DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP | 9B (aproximado) | No disponible | No disponible | No disponible | Base uncensored con MTP |
| Otros Qwen3.5-9B GGUF | 9B (aproximado) | No disponible | No disponible | GGUF | No se dispone de datos concretos |

## Limitaciones y advertencias

- El modelo deriva de una base "uncensored" (The-Defiant-Fable-Uncensored-Heretic), lo que implica que las salvaguardas de contenido pueden ser reducidas o inexistentes; no es adecuado para aplicaciones que requieran filtrado estricto de contenido.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion incorrecta o inventada, especialmente fuera de su dominio de especializacion (prompts y ForgeHub).
- Limitaciones de contexto e idioma: no se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados; la model card esta en ingles y no documenta capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base hereda condiciones que no se detallan en la informacion disponible; se recomienda verificar la licencia del modelo base antes de uso comercial.
- Es un modelo especializado en tareas de prompt-crafting y ForgeHub; su rendimiento fuera de ese dominio no esta documentado.
- El ajuste QLoRA es relativamente corto (282 pasos, 3 epocas), lo que puede limitar la generalizacion mas alla de las tareas entrenadas.
- Para entrada de imagen es imprescindible cargar el proyector mmproj-BF16.gguf; sin el, el modelo solo procesa texto.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no es adecuado para pipelines que requieran esas capacidades sin verificacion previa.
- El repositorio ocupa 34.7 GB en total; el despliegue debe seleccionar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/huchukato/qwen35-9b-heretic-forge-GGUF
- Repositorio del modelo original (no GGUF): https://huggingface.co/huchukato/qwen35-9b-heretic-forge
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP
- ForgeHub (GitHub): https://github.com/huchukato/ForgeHub
- ForgeHub releases: https://github.com/huchukato/ForgeHub/releases/latest
