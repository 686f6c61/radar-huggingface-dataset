# HengtaoWu/X-Live-Dual

## Resumen

X-Live-Dual es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por HengtaoWu, construido sobre la arquitectura Qwen3-MoE y afinado mediante LoRA a partir del modelo base X-Live-Base. Con aproximadamente 30.500 millones de parametros totales, esta orientado a generacion de texto conversacional y, de forma destacada, a function calling y uso de herramientas (tool-use), lo que lo situa en la categoria de modelos para agentes y pipelines automatizados.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, aunque el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Soporta los idiomas chino e ingles, y su publicacion incluye integracion con vLLM, lo que facilita el despliegue en produccion con inferencia de alto rendimiento.

Su relevancia actual radica en la combinacion de una arquitectura MoE eficiente en coste de inferencia con un enfasis explicito en capacidades de llamada a funciones, un requisito cada vez mas demandado en sistemas de agentes. No obstante, la informacion publica disponible sobre el modelo es limitada: no se detallan el numero de parametros activos, la longitud de contexto ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (qwen3_moe) |
| Parametros totales | 30.532.122.624 (~30,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

X-Live-Dual emplea la arquitectura qwen3_moe, un transformer con capas de mezcla de expertos (Mixture-of-Experts), segun indica la etiqueta de arquitectura del repositorio. El modelo deriva del base model HengtaoWu/X-Live-Base, sobre el que se ha aplicado un ajuste fino mediante LoRA (adaptador), tal como reflejan las etiquetas base_model:adapter. El repositorio tiene un tamano de 61,1 GB, coherente con pesos en precision alta de un modelo de ~30,5 mil millones de parametros.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el numero de parametros activos por token ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La presencia de la etiqueta vllm sugiere compatibilidad con el motor de inferencia vLLM para despliegue eficiente.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Function calling y tool-use: etiquetado explicitamente con function-calling y tool-use, orientado a la invocacion estructurada de herramientas.
- Soporte para agentes y razonamiento multi-paso derivado de su enfoque en tool-use.
- Capacidades multilingues limitadas a chino e ingles.
- Integracion con vLLM para servir el modelo en produccion.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes de automatizacion con herramientas: el modelo puede decidir que funcion invocar y construir los argumentos en formato estructurado, adecuado para orquestadores de agentes que encadenan APIs externas.
- Asistentes conversacionales en chino e ingles: su naturaleza conversacional y su soporte bilingue lo hacen apto para atencion al cliente en mercados de habla china y anglosajona.
- Integracion en pipelines de codigo con tool calling: puede conectarse a herramientas de ejecucion, busqueda o consulta de APIs dentro de flujos de CI/CD o asistentes de desarrollo.
- Backend de agentes RAG: combinado con recuperacion documental, el modelo puede invocar funciones de busqueda y sintetizar respuestas a partir de los resultados.
- Automatizacion de flujos empresariales: invocacion de funciones internas (consultas a bases de datos, envio de correos, gestion de tickets) mediante function calling.
- Despliegue en produccion con vLLM: al estar etiquetado para vLLM, puede servirse con alta concurrencia en infraestructura GPU, adecuado para servicios con multiples usuarios simultaneos.
- Prototipado de asistentes bilingues: util para equipos que necesitan un modelo Apache 2.0 con capacidades de herramientas sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~30,5 mil millones de parametros totales, en precision BF16 se requieren aproximadamente 61 GB de VRAM solo para los pesos, mas overhead de cache KV. En cuantizacion de 8 bits, en torno a 30-35 GB; en 4 bits, aproximadamente 16-18 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; multiples GPU para servir en BF16.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva (4 bits) y contexto reducido; en RTX 3090 similar. No cabe en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM (etiqueta oficial), transformers; llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| X-Live-Dual | ~30,5 mil millones (MoE) | no disponible | Apache 2.0 | Conversacional + tool-use |
| Qwen3-MoE (familia base) | varia por variante | no disponible | Apache 2.0 (segun variante) | Generacion general |
| Modelos MoE de ~30B con tool calling | no disponible | no disponible | no disponible | Agentes |

No se dispone de datos de rendimiento comparativo publicados para X-Live-Dual, por lo que la comparacion se limita a parametros, licencia y enfoque.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar la automatizacion de pipelines.
- Idiomas limitados a chino e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, pero al ser un modelo afinado sobre un base sin informacion publica de dataset, el riesgo de sesgos y alucinaciones no puede evaluarse.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en function calling con esquemas complejos.
- Ausencia de datos sobre longitud de contexto y parametros activos, lo que dificulta el dimensionamiento de infraestructura.
- Licencia Apache 2.0 permite uso comercial, pero al estar gated conviene revisar las condiciones adicionales del autor.
- Sin benchmarks publicados: no se puede validar su rendimiento frente a alternativas antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HengtaoWu/X-Live-Dual
- Modelo base: https://huggingface.co/HengtaoWu/X-Live-Base
