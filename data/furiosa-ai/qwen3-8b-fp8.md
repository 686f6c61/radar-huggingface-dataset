# furiosa-ai/Qwen3-8B-FP8

## Resumen

Qwen3-8B-FP8 es la versión cuantizada en FP8 del modelo denso de 8.190.735.360 parámetros de la familia Qwen3, publicada por FuriosaAI en su repositorio `furiosa-ai/Qwen3-8B-FP8`. Se trata de un transformer causal con grouped-query attention que funciona como modelo híbrido de razonamiento: puede activar un modo de pensamiento con cadena de razonamiento antes de la respuesta final, o desactivarlo para diálogo general más eficiente, todo dentro del mismo modelo.

El repositorio no contiene solo los pesos: incluye además un Furiosa Executable Bundle (FXB) preparado para ejecutarse sobre aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. Los pesos son los mismos del modelo upstream `Qwen/Qwen3-8B-FP8`, por lo que también puede servirse con vLLM, SGLang o Transformers siguiendo la model card original.

Su relevancia actual radica en que permite desplegar un modelo de 8.200 millones de parámetros con cuantización FP8 estática (bloques de 128) y activaciones FP8 dinámicas en hardware especializado, con una estrategia de paralelismo de tensor de 8 PEs que cabe en una única tarjeta RNGD. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 dense, transformer causal con grouped-query attention |
| Parametros totales | 8.190.735.360 (8,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 estatica en pesos (block size 128) y FP8 dinamica en activaciones (per-token / per-block) |
| Idiomas soportados | Ingles (segun metadatos del Hub); la model card menciona soporte multilingue sin detallar idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, mas Furiosa Executable Bundle (FXB) para Furiosa-LLM |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3 en su variante densa: transformer causal con grouped-query attention, 8.190.735.360 parámetros y una única modalidad de entrada y salida de texto. El modelo es híbrido en cuanto a razonamiento: el modo de pensamiento está activado por defecto y puede conmutarse por petición mediante el parámetro `enable_thinking`, de forma que la cadena de razonamiento se emite antes de la respuesta final en tareas complejas de razonamiento, matemáticas y código, o se omite en diálogo general.

La cuantización aplicada es FP8 estática con el mismo esquema de cuantización fina por bloques de tamaño 128 que distribuye el modelo upstream, y las activaciones se cuantizan dinámicamente a FP8 en tiempo de ejecución con granularidad por token y por bloque. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con cadena de pensamiento activable y desactivable por petición mediante `enable_thinking`; el servidor puede fijar el valor por defecto con `--default-chat-template-kwargs`.
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y razonamiento sobre código.
- Tool calling / function calling mediante el parser `hermes`, activable con `--enable-auto-tool-choice --tool-call-parser hermes`.
- Capacidades de agente y razonamiento multi-paso, según la model card.
- Capacidades multilingües mencionadas por el autor, aunque los metadatos del Hub solo declaran inglés.
- Exposición del contenido de razonamiento en un campo separado (`message.reasoning` en modo no streaming y `delta.reasoning` en streaming) cuando se arranca con `--reasoning-parser qwen3`.
- API compatible con OpenAI en el servidor de Furiosa-LLM.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés con razonamiento desactivable para respuestas rápidas y activable cuando la consulta requiere análisis; la API compatible con OpenAI simplifica la integración con clientes existentes.
- Generación de código en producción: con tool calling habilitado mediante el parser `hermes`, puede integrarse en pipelines que invocan funciones externas (ejecución de tests, consulta de repositorios) y decidir cuándo llamar a cada herramienta.
- Asistentes de razonamiento matemático: el modo de pensamiento emite la cadena de razonamiento antes de la respuesta, útil en aplicaciones educativas o de verificación de cálculos donde interesa auditar el proceso, no solo el resultado.
- Agentes multi-paso: la combinación de tool calling y razonamiento híbrido permite construir agentes que planifican, llaman a herramientas y sintetizan resultados en una misma sesión.
- Despliegue en infraestructura FuriosaAI RNGD: el FXB incluido permite servir el modelo en una única tarjeta RNGD con paralelismo de tensor de 8 PEs, sin necesidad de convertir pesos ni configurar el pipeline de cuantización.
- Servicio de inferencia compatible con OpenAI: al exponer `/v1/chat/completions`, puede sustituir a otros backends en aplicaciones que ya usan el SDK de OpenAI, con separación del razonamiento en un campo propio.
- Evaluación comparativa de cuantización FP8: útil para medir la degradación de calidad frente al modelo en BF16 en tareas de razonamiento y código antes de adoptar FP8 en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 25,5 GB en el Hub, lo que da una cota superior del espacio en disco necesario para pesos y artefactos FXB.
- GPU recomendadas: el bundle FXB está preparado para FuriosaAI RNGD; para otras plataformas, la model card remite a la documentación de `Qwen/Qwen3-8B-FP8` para vLLM, SGLang y Transformers, sin detallar GPUs concretas.
- Cabe en consumer GPU: no disponible en la información proporcionada.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`) con `--reasoning-parser qwen3` y, opcionalmente, `--enable-auto-tool-choice --tool-call-parser hermes`; vLLM, SGLang y Transformers según la model card upstream.
- Estrategia de paralelismo: tensor-parallel de 8 PEs, que corresponde a una única tarjeta RNGD (8 PEs por tarjeta).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/Qwen3-8B-FP8 | 8,2 B (denso) | No disponible | FP8 estatica + activaciones FP8 dinamicas | Apache 2.0 | Hugging Face, con FXB para RNGD |
| Qwen/Qwen3-8B-FP8 | 8,2 B (denso) | No disponible | FP8 | Apache 2.0 | Hugging Face (upstream) |
| Qwen/Qwen3-8B | 8,2 B (denso) | No disponible | BF16 (sin cuantizar) | Apache 2.0 | Hugging Face (upstream) |

La diferencia principal entre este repositorio y el upstream `Qwen/Qwen3-8B-FP8` es la inclusión del Furiosa Executable Bundle y la integración con Furiosa-LLM; los pesos y la cuantización son los mismos. Frente a la versión sin cuantizar, la variante FP8 reduce el tamaño de pesos a cambio de una posible pérdida de precisión no cuantificada en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado principalmente en inglés, el rendimiento en otros idiomas puede ser inferior.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el modo de pensamiento puede reducir errores en tareas de razonamiento, pero no los elimina.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible en la información proporcionada y los metadatos del Hub solo declaran inglés, pese a que la model card menciona soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el enlace a la licencia apunta al repositorio upstream.
- La cuantización FP8 puede degradar la calidad respecto al modelo en BF16; no hay benchmarks publicados que cuantifiquen esa pérdida.
- El campo `reasoning` no forma parte de la especificación de la API de OpenAI: solo aparece en respuestas con contenido de razonamiento y acceder a él en otro caso lanza `AttributeError`.
- El despliegue con FXB está ligado a hardware FuriosaAI RNGD; en otras plataformas hay que usar el modelo upstream con vLLM, SGLang o Transformers.
- No se han publicado datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), lo que limita la evaluación de riesgos de sesgo y contaminación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-8B-FP8
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-8B-FP8
- Licencia: https://huggingface.co/Qwen/Qwen3-8B-FP8/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
