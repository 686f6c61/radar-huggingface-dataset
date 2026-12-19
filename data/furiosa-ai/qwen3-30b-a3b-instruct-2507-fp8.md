# furiosa-ai/Qwen3-30B-A3B-Instruct-2507-FP8

## Resumen

furiosa-ai/Qwen3-30B-A3B-Instruct-2507-FP8 es un paquete de despliegue publicado por FuriosaAI que contiene el modelo Qwen3-30B-A3B-Instruct-2507-FP8 de Alibaba Qwen junto con un Furiosa Executable Bundle (FXB) para ejecutarlo sobre aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. El modelo subyacente es un transformer auto-regresivo de tipo Mixture-of-Experts (MoE) con 30.532.122.624 parámetros totales, de los que aproximadamente 3.300 millones se activan por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a disponer de la capacidad de un modelo de 30B.

La variante 2507 es la versión instruct actualizada de Qwen3-30B-A3B y opera únicamente en modo no-thinking, sin etiquetas think en la salida. Está cuantizada en FP8 de forma estática en pesos, con cuantización dinámica de activaciones en tiempo de ejecución (per-token / per-block) y caché KV en 16 bits. Su relevancia radica en que ofrece una ruta de despliegue lista para producción sobre hardware RNGD con API compatible con OpenAI, soporte de tool calling mediante el parser hermes y licencia Apache 2.0, lo que facilita su integración en pipelines de agentes y servicios conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-MoE (transformer Mixture-of-Experts auto-regresivo) |
| Parámetros totales | 30.532.122.624 (30,5B) |
| Parámetros activos | ~3,3B por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | FP8 estático en pesos; activaciones FP8 dinámicas (per-token / per-block); caché KV en 16 bits |
| Idiomas soportados | No disponibles (la model card menciona cobertura multilingüe sin detallar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería furiosa-llm; incluye Furiosa Executable Bundle) |
| Entrada / salida | Texto / texto |
| Modo de razonamiento | No-thinking únicamente |
| Hardware soportado | FuriosaAI RNGD |
| Motor de inferencia | Furiosa-LLM (compatible con vLLM, SGLang y Transformers vía el modelo upstream) |
| Tamaño del repositorio | 72,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-MoE: un transformer auto-regresivo con capas de mezcla de expertos en las que, por cada token, se activa una fracción reducida de los 30,5B parámetros totales (aproximadamente 3,3B activos). Esta configuración desacopla la capacidad del modelo del coste computacional por token, de modo que el rendimiento se aproxima al de un modelo denso de 3B mientras la calidad se acerca a la de un modelo de 30B. La versión 2507 corresponde a una actualización del checkpoint instruct original de Qwen3-30B-A3B.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo upstream. La innovación técnica destacable de este repositorio concreto es la cuantización FP8 (pesos estáticos, activaciones dinámicas per-token/per-block, caché KV en 16 bits) y la inclusión de un Furiosa Executable Bundle que permite desplegar el modelo sobre RNGD con un tamaño de tensor-parallel de 32 PEs, lo que se traduce en cuatro tarjetas RNGD (8 PEs por tarjeta).

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones.
- Razonamiento sobre texto en modo no-thinking (sin etiquetas think en la salida).
- Cobertura multilingüe (sin listado explícito de idiomas en la información disponible).
- Tool calling / function calling mediante el parser hermes, el utilizado por la serie Qwen3, con opción `--enable-auto-tool-choice`.
- Uso en flujos de agentes y razonamiento multi-paso a través de la API compatible con OpenAI que expone `furiosa-llm serve`.
- Capacidad de servir como backend de chat completions (`/v1/chat/completions`).
- No se documentan capacidades de visión, audio ni modo thinking en esta variante.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con instrucciones complejas gracias a su naturaleza instruct y a la API compatible con OpenAI de Furiosa-LLM, que permite integrarlo detrás de un frontend de chat sin adaptadores propietarios.
- Agentes con llamadas a herramientas: con `--enable-auto-tool-choice --tool-call-parser hermes`, el modelo decide cuándo invocar funciones externas, lo que lo hace adecuado para asistentes que consultan APIs, bases de datos o servicios internos.
- Generación de código asistida en pipelines internos: el modelo puede integrarse en flujos de revisión o autocompletado mediante la API de chat completions, aprovechando su coste de activación reducido (~3,3B parámetros por token) para mantener latencia baja en entornos de alta concurrencia.
- Procesamiento de documentos y extracción estructurada: con tool calling y prompting adecuado, puede convertir texto libre en llamadas a funciones con esquemas JSON, útil en tareas de extracción de entidades o clasificación.
- Despliegue en infraestructura FuriosaAI RNGD: el repositorio incluye el FXB listo para ejecutar con `furiosa-llm serve`, lo que simplifica la puesta en producción en clústeres con cuatro tarjetas RNGD por instancia (tensor-parallel de 32 PEs).
- Servicio multi-cliente con API OpenAI: al exponer un endpoint compatible con OpenAI, puede sustituir a backends en la nube en aplicaciones existentes sin reescribir el código cliente.
- Razonamiento textual en modo directo: al operar solo en no-thinking, es adecuado para tareas donde se prioriza la respuesta inmediata frente a cadenas de razonamiento largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo principal: FuriosaAI RNGD, con tensor-parallel de 32 PEs que se mapea a cuatro tarjetas RNGD (8 PEs por tarjeta).
- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 72,3 GB en disco con pesos en FP8.
- GPU consumer: no se documenta soporte en GPU consumer en esta ficha; el modelo upstream puede ejecutarse en vLLM, SGLang y Transformers, pero los requisitos concretos de VRAM para esas rutas no se detallan en la información disponible.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`), y vía modelo upstream en vLLM, SGLang y Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| furiosa-ai/Qwen3-30B-A3B-Instruct-2507-FP8 | 30,5B / ~3,3B | No disponible | Apache 2.0 | Hugging Face (librería furiosa-llm) |
| Qwen/Qwen3-30B-A3B-Instruct-2507-FP8 (upstream) | 30,5B / ~3,3B | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 (sin cuantizar) | 30,5B / ~3,3B | No disponible | Apache 2.0 | Hugging Face |

La diferencia principal entre este repositorio y el upstream es la inclusión del Furiosa Executable Bundle y la integración con Furiosa-LLM para RNGD; el modelo base, la cuantización FP8 y la licencia son idénticos. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; deben evaluarse según el modelo upstream.
- Riesgo de alucinación: no se cuantifica en la información disponible; como modelo generativo de texto, presenta el riesgo habitual.
- Limitaciones de contexto e idioma: la longitud de contexto y el listado de idiomas no están disponibles en esta ficha; la model card solo menciona cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del modelo upstream enlazado en la model card.
- Modo de razonamiento: el modelo opera únicamente en modo no-thinking; no admite cadenas de razonamiento extendidas.
- Dependencia de hardware: el FXB incluido está orientado a FuriosaAI RNGD; para otros aceleradores debe usarse el modelo upstream con vLLM, SGLang o Transformers.
- Despliegue: requiere instalar Furiosa-LLM y sus prerrequisitos; el servidor expone la API en el puerto 8000 por defecto.
- Tool calling: requiere arrancar el servidor con `--enable-auto-tool-choice --tool-call-parser hermes`; sin esa configuración no se habilitan las llamadas a herramientas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-30B-A3B-Instruct-2507-FP8
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507-FP8
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507-FP8/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Referencia de `furiosa-llm serve`: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
