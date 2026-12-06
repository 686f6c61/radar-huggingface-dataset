# furiosa-ai/gemma-4-31B-it-FP8-block-2chips

## Resumen

Gemma 4 31B IT es un modelo multimodal denso desarrollado por Google que combina un codificador de visión con un decodificador transformer. Esta ficha concreta, publicada por FuriosaAI, empaqueta el modelo base cuantizado a FP8 por Red Hat AI junto con un Furiosa Executable Bundle (FXB) optimizado para ejecutarse en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. El modelo acepta entradas de imagen y texto y produce texto, con soporte nativo de razonamiento opcional y llamada a herramientas.

La relevancia de esta variante radica en su despliegue sobre hardware especializado (RNGD) con una estrategia de paralelismo tensorial de 16 PEs distribuidos en dos tarjetas. La cuantización FP8 por bloques de 128×128 en las capas lineales del transformer de texto reduce el peso del repositorio a 35,1 GB para 31.273.088.876 parámetros, manteniendo el torre de visión, embeddings, cabeza de salida y caché KV en precisión de 16 bits.

El modelo se distribuye bajo licencia Apache 2.0 y expone una API compatible con OpenAI a través del servidor de Furiosa-LLM, lo que facilita su integración en pipelines existentes. Su template de chat admite modo de pensamiento híbrido (desactivado por defecto) y un formato nativo de tool calling con parser dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer denso con codificador de vision, capas de atencion deslizante y atencion completa intercaladas) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques 128×128 en capas lineales del transformer de texto; activaciones FP8 dinamicas en grupos de 128; torre de vision, embeddings, cabeza de salida y cache KV en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con Furiosa Executable Bundle, FXB) |

## Arquitectura y entrenamiento

Gemma 4 31B es un modelo denso multimodal que combina un codificador de visión con un decodificador transformer que intercala capas de atención deslizante (sliding-window) y capas de atención completa. Esta variante concreta aplica cuantización estática FP8 con bloques de 128×128 a los pesos de los operadores lineales del transformer de texto, mientras que las activaciones de entrada se cuantizan dinámicamente a FP8 en tiempo de ejecución en grupos de 128 valores, sin calibración offline. El resto de componentes (torre de visión, embeddings, cabeza de salida y caché KV) permanece en precisión de 16 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card menciona que el template de chat soporta razonamiento opcional y tool calling, y que el modelo base procede de Google, pero los detalles del proceso de alineación no están disponibles. La innovación técnica destacable de esta ficha es el empaquetado FXB para FuriosaAI RNGD con paralelismo tensorial de 16 PEs en dos tarjetas (8 PEs por tarjeta).

## Capacidades

- Generación de texto conversacional multi-turno con template de chat dedicado.
- Comprensión de imágenes: acepta entradas de imagen y texto combinadas (pipeline image-text-to-text).
- Razonamiento opcional (modo thinking) controlado mediante el parámetro `enable_thinking`, desactivado por defecto. El parser `gemma4` de Furiosa-LLM devuelve el razonamiento en un campo separado (`reasoning`) tanto en modo streaming como no streaming.
- Tool calling / function calling nativo con formato propio, soportado por el parser `gemma4` y activable con `--enable-auto-tool-choice` y `--tool-call-parser gemma4`.
- Soporte de agentes y razonamiento multi-paso a través del tool calling y el modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.
- API compatible con OpenAI para chat completions, incluyendo contenido multimodal (`image_url` con URL remota, base64 inline o ruta local con `file://`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen (por ejemplo, capturas de pantalla o fotos de productos enviadas por el usuario), aprovechando la API compatible con OpenAI para integrarse en backends existentes sin reescribir la capa de integración.
- Análisis de documentos e imágenes en pipelines de extracción: el soporte de `image_url` con URL remota, base64 o ruta local permite procesar facturas, formularios o capturas y generar resúmenes o respuestas estructuradas en un solo paso.
- Asistentes con razonamiento controlado: el modo thinking opcional permite activar cadenas de razonamiento solo en consultas complejas (matemáticas, lógica) y desactivarlo en consultas simples para reducir latencia, devolviendo el razonamiento en un campo separado para auditoría.
- Automatización de flujos con herramientas: el tool calling nativo permite conectar el modelo a APIs externas (calendarios, bases de datos, sistemas de ticketing) y orquestar acciones multi-paso dentro de un agente.
- Despliegue en infraestructura con aceleradores FuriosaAI RNGD: organizaciones que ya operan hardware RNGD pueden servir el modelo con Furiosa-LLM y paralelismo tensorial de 16 PEs en dos tarjetas, obteniendo una API compatible con OpenAI sin depender de GPUs NVIDIA.
- Prototipado e investigación multimodal: la disponibilidad de pesos safetensors y del bundle FXB permite evaluar el modelo tanto en Furiosa-LLM como en vLLM, SGLang o Transformers (usando el modelo upstream de Red Hat AI), facilitando comparativas entre backends.
- Generación de código asistida: aunque no se detallan benchmarks específicos, el modelo puede integrarse en asistentes de programación mediante la API de chat, con tool calling para consultar documentación o ejecutar comandos en pipelines de CI/CD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 35,1 GB en FP8; se requiere al menos esa cantidad de memoria agregada para los pesos, más overhead de caché KV en 16 bits y activaciones.
- GPU/aceleradores recomendados: FuriosaAI RNGD es el hardware objetivo de esta ficha, con paralelismo tensorial de 16 PEs repartidos en dos tarjetas RNGD (8 PEs por tarjeta).
- Compatibilidad con GPU de consumo: no disponible. El bundle FXB está orientado a RNGD; para GPUs convencionales se recomienda usar el modelo upstream `RedHatAI/gemma-4-31B-it-FP8-block` con vLLM, SGLang o Transformers.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`) con parsers `gemma4` para razonamiento y tool calling; alternativamente vLLM, SGLang y Transformers con el modelo upstream.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| furiosa-ai/gemma-4-31B-it-FP8-block-2chips | 31,27 B | no disponible | Imagen + texto | Apache 2.0 | FuriosaAI RNGD (2 tarjetas) |
| RedHatAI/gemma-4-31B-it-FP8-block | 31,27 B (FP8) | no disponible | Imagen + texto | Apache 2.0 | vLLM, SGLang, Transformers |
| Gemma 4 31B IT (base de Google) | 31 B | no disponible | Imagen + texto | Apache 2.0 (gemma_4_license) | Múltiple |

La comparativa se limita al ecosistema Gemma 4 31B porque la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros fabricantes. No se dispone de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se recomienda evaluar sesgos antes de desplegar en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido factualmente incorrecto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha; deben verificarse en la model card del modelo base de Google antes de usarlo en producción.
- Restricciones de licencia: la ficha declara Apache 2.0, pero enlaza a la licencia específica de Gemma 4 (`gemma_4_license`); conviene revisar los términos de uso comercial de Gemma antes de desplegar.
- Dependencia de hardware: el bundle FXB está diseñado para FuriosaAI RNGD; no es portable directamente a GPUs NVIDIA o AMD. Para otros backends debe usarse el modelo upstream de Red Hat AI.
- El campo `reasoning` no forma parte de la especificación de la API de OpenAI; acceder a él cuando no hay contenido de razonamiento lanza `AttributeError`.
- La cuantización FP8 puede degradar ligeramente la calidad frente a la versión en 16 bits; no se han publicado métricas de degradación en la información disponible.
- El modo thinking está desactivado por defecto; los resultados de razonamiento complejo pueden requerir activarlo explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furiosa-ai/gemma-4-31B-it-FP8-block-2chips
- Modelo upstream (Red Hat AI): https://huggingface.co/RedHatAI/gemma-4-31B-it-FP8-block
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- FuriosaAI: https://furiosa.ai
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
