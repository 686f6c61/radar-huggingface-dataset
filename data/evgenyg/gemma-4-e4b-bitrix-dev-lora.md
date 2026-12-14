# evgenyG/gemma-4-e4b-bitrix-dev-lora

## Resumen

`evgenyG/gemma-4-e4b-bitrix-dev-lora` es un adaptador LoRA no oficial para Gemma 4 E4B-it (versión QAT) desarrollado por el usuario evgenyG, orientado a responder preguntas en ruso sobre desarrollo en 1C-Bitrix / Bitrix24 y a generar código PHP (framework D7) y JavaScript. El adaptador se publica en formato PEFT (safetensors) y también como GGUF para su uso con llama.cpp, LM Studio u Ollama.

El modelo base es `unsloth/gemma-4-E4B-it-qat-q4_0-unquantized`, una versión cuantizada con QAT de Gemma 4 E4B-it de aproximadamente 4.000 millones de parámetros efectivos. El adaptador se entrenó mediante QLoRA con Unsloth (r=16, alpha=32) sobre 18.154 pares pregunta-respuesta en ruso derivados de la documentación oficial de Bitrix, con verificación automática de identificadores de API para reducir alucinaciones de clases y métodos inexistentes.

Su relevancia radica en que demuestra un caso de especialización vertical de un modelo pequeño (4B) en un dominio técnico concreto mediante LoRA de bajo coste (entrenado en una única T4 de Colab), obteniendo mejoras notables frente al modelo base en tareas de dominio sin necesidad de RAG, aunque con limitaciones claras de generalización y riesgo de inventar API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B-it) con adaptador LoRA sobre atención y MLP del componente de lenguaje; torres de visión y audio congeladas |
| Parametros totales | No disponible (el modelo base tiene ~4B parámetros efectivos; el adaptador LoRA usa r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens con KV-cache q8_0 según el autor; 32.768 tokens en la configuración de ejemplo con llama.cpp; entrenamiento con secuencias de 2.048 tokens |
| Tipos de cuantizacion | Base QAT 4-bit (q4_0); adaptador en f16 GGUF; compatible con cuantizaciones GGUF del modelo base (p. ej. UD-Q4_K_XL de Unsloth) |
| Idiomas soportados | Ruso (declarado en la model card); el modelo base Gemma 4 soporta múltiples idiomas, pero el adaptador está especializado en ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) y GGUF (`gemma-4-e4b-bitrix-dev-lora-f16.gguf`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 E4B-it en su variante QAT (quantization-aware training) cuantizada a 4 bits, manteniendo congeladas las torres de visión y audio del modelo base y adaptando únicamente las capas de atención y MLP del componente de lenguaje. El método de entrenamiento fue QLoRA mediante Unsloth, con rango r=16, alpha=32 y dropout 0.

El entrenamiento consistió en 1 época, 963 pasos, learning rate 2e-4 con scheduler coseno, longitud de secuencia 2.048, packing y loss calculada únicamente sobre las respuestas del modelo. Se ejecutó en una única GPU T4 en Google Colab. El dataset contiene 18.154 pares pregunta-respuesta en ruso: 8.774 derivados de fragmentos de la documentación oficial para desarrolladores de Bitrix y 9.380 preguntas y tareas sintéticas con código completo generadas a partir de esos fragmentos, con muestras específicas para controladores, filtros, componentes, ORM, instalador de módulos y manejo de errores. Los datos sintéticos pasaron una validación automática contra un índice de identificadores de la documentación, descartando respuestas con API inexistente y excluyendo preguntas similares a las del conjunto de test. El eval loss final fue de 0,904 sobre 200 ejemplos reservados.

## Capacidades

- Generación de código PHP (framework D7) y JavaScript para 1C-Bitrix / Bitrix24: controladores, componentes, filtros, ORM, módulos, eventos y agentes.
- Respuesta a preguntas técnicas en ruso sobre el ecosistema Bitrix, basada en la documentación oficial.
- Soporte de conversación multi-turno mediante el chat template del modelo base (`chat_template.jinja`).
- Integración con pipelines de recuperación (RAG): el autor evalúa el adaptador tanto en modo sin RAG como con 4 fragmentos de documentación recuperados por BM25.
- Hereda las capacidades generales del modelo base Gemma 4 E4B-it (razonamiento, generación de texto), aunque el adaptador está especializado en el dominio Bitrix.
- Compatible con llama.cpp, LM Studio, Ollama y transformers + PEFT.

## Casos de uso

- Asistente de desarrollo para 1C-Bitrix: el adaptador responde preguntas en ruso sobre controladores, filtros, componentes y ORM con código D7 concreto, aprovechando su especialización sobre la documentación oficial. Es adecuado para consultas puntuales donde se valida el código generado antes de usarlo.
- Generación de controladores D7 y llamadas AJAX: el autor incluye como ejemplo de uso la generación de un controlador con acción que devuelve una lista de elementos y su invocación desde JavaScript mediante `BX.ajax.runAction`; el adaptador conoce las convenciones de nombres y estructura del framework.
- Integración en pipelines con RAG sobre documentación interna: combinado con un buscador BM25 o vectorial sobre la documentación de Bitrix, el adaptador mejora la precisión en temas cubiertos y permite citar fragmentos recuperados; el autor recomienda comparar con el modelo base en este escenario.
- Autocompletado y revisión de código PHP en editores: al ser un modelo de 4B cuantizado a 4 bits que cabe en 6 GB de VRAM, puede desplegarse localmente con llama.cpp u Ollama como asistente de código para desarrolladores de Bitrix en entornos sin conexión.
- Formación y soporte interno: el adaptador puede responder dudas frecuentes del equipo sobre instalación de módulos, manejo de errores o eventos ORM en ruso, reduciendo la necesidad de consultar la documentación manualmente.
- Prototipado rápido de módulos y agentes de Bitrix: para esbozar la estructura de un módulo (instalador, eventos, agentes) el adaptador genera borradores que el desarrollador revisa y corrige; se recomienda dividir tareas largas en partes para evitar bucles.

## Benchmarks y rendimiento

El autor publica una evaluación con dos conjuntos de preguntas y verificación automática de elementos clave en la respuesta (clases, métodos y estructura de código), con generación a temperatura 0,25:

| Modelo | Test principal, sin RAG | Test principal, con RAG | Test reservado, sin RAG | Test reservado, con RAG |
|---|---|---|---|---|
| Gemma 4 E4B-it QAT (base) | 15/39 | 33/39 | 14/48 | 19/48 (7 rechazos) |
| Este adaptador | 36/39 | 32/39 | 27/48 | 22/48 |

El test principal (9 tareas, 39 comprobaciones) cubre controladores y filtros, componentes y caché, AJAX, ORM e instalador de módulos; el autor advierte de que el resultado está inflado porque los datos de entrenamiento se orientaron parcialmente a esos temas. El test reservado (12 tareas, 48 comprobaciones) se construyó tras el entrenamiento con temas no vistos en forma de esas preguntas (CSRF y acciones cerradas, transacciones, validación, eventos ORM, ajustes y agentes de módulo) y muestra una mejora de casi el doble sin RAG frente al modelo base. En al menos 2-3 respuestas de 9 en el test principal y 4-7 de 12 en el reservado aparece algún clase o método inexistente (por ejemplo `Bitrix\Main\ORM\Transaction`, `CModule::SetOption` o `->configureLength()`). Eval loss final: 0,904.

## Requisitos de hardware

- VRAM estimada: el modelo con adaptador cabe en 6 GB de VRAM según el autor; con KV-cache `q8_0` (`-fa on -ctk q8_0 -ctv q8_0`) admite contextos de hasta 131.072 tokens.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para la configuración QAT 4-bit; el entrenamiento se realizó en una T4.
- Compatible con GPU de consumo (RTX 3060 6 GB o superior, RTX 4060, RTX 4090, etc.) en la configuración cuantizada indicada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), LM Studio, Ollama, transformers + PEFT con Unsloth.
- Configuración de ejemplo del autor en llama.cpp: `-ngl 99 -c 32768 --jinja --temp 1.0 --top-p 0.95 --top-k 64`; para generación de código recomienda temperatura 0,25.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominio Bitrix (test reservado, sin RAG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B-it QAT (base) | ~4B efectivos | Hasta 131.072 tokens (con KV-cache q8_0) | 14/48 | Apache 2.0 | Hugging Face (unsloth) |
| Este adaptador (gemma-4-e4b-bitrix-dev-lora) | ~4B efectivos + LoRA r=16 | Hasta 131.072 tokens (con KV-cache q8_0) | 27/48 | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA para Bitrix | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos especializados en Bitrix en la información proporcionada. La comparación relevante es frente al modelo base, donde el adaptador casi duplica la precisión sin RAG en el test reservado y empeora ligeramente con RAG (22/48 frente a 19/48, con 7 rechazos en la base).

## Limitaciones y advertencias

- Modelo de ~4B parámetros efectivos: inventa API con frecuencia, especialmente en temas poco cubiertos por la documentación. El autor recomienda verificar todo el código generado antes de usarlo.
- Con RAG, el modelo base puede responder con más precisión que el adaptador en algunos casos; conviene comparar ambos si se dispone de búsqueda sobre documentación.
- En tareas muy largas (por ejemplo, generar un módulo completo) puede entrar en bucles; se recomienda limitar `max_tokens` y dividir la tarea en partes.
- Los conocimientos están limitados a la documentación recopilada en 2026; no cubre cambios posteriores de la API de Bitrix.
- El adaptador está especializado en ruso; su rendimiento en otros idiomas no está evaluado.
- Es un proyecto no oficial, no afiliado ni aprobado por 1C-Bitrix; "1C-Bitrix" y "Bitrix24" son marcas de sus titulares.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 también es Apache 2.0 según la model card; verificar los términos de la versión concreta del modelo base antes de desplegar en producción.
- El adaptador está entrenado sobre pesos QAT, por lo que rinde mejor con la versión QAT 4-bit del modelo base (por ejemplo `gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf` de Unsloth); con otras cuantizaciones el rendimiento puede degradarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/evgenyG/gemma-4-e4b-bitrix-dev-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-q4_0-unquantized
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp (inferencia GGUF): https://github.com/ggml-org/llama.cpp
- PEFT (librería de adaptadores): https://github.com/huggingface/peft
