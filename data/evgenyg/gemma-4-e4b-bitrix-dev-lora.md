# evgenyG/gemma-4-e4b-bitrix-dev-lora

## Resumen

`evgenyG/gemma-4-e4b-bitrix-dev-lora` es un adaptador LoRA (QLoRA) entrenado sobre la versión QAT de Gemma 4 E4B-it, orientado en exclusiva a desarrollo sobre 1C-Bitrix y Bitrix24 en ruso. Lo publica el usuario `evgenyG` y no está asociado ni aprobado por 1C-Bitrix. Su función es responder preguntas técnicas y generar código PHP (D7) y JavaScript: controladores, componentes, ORM, módulos, eventos y agentes.

El adaptador se entrenó con Unsloth (r = 16, alpha = 32, dropout 0) sobre 18 817 pares pregunta-respuesta en ruso, con adaptadores en las capas de atención y MLP de la torre de lenguaje y las torres de visión y audio congeladas. Se distribuye tanto en formato PEFT (`adapter_model.safetensors`) como en GGUF F16 para llama.cpp, LM Studio u Ollama, y está pensado para combinarse con la base cuantizada en 4 bits (por ejemplo `gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf`).

Su relevancia es acotada pero clara: demuestra que un adaptador pequeño sobre un modelo de 4B puede especializarse en un framework de nicho con resultados medibles (37/39 en el test principal sin RAG frente a 15/39 de la base), con un coste de despliegue de unos 6 GB de VRAM. La versión 2 (17/12/2026) reentrenó el adaptador con convenciones de estructura de módulo explícitas y eliminó datos contradictorios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Gemma 4 E4B-it QAT; adaptadores en atención y MLP de la torre de lenguaje, torres de visión y audio congeladas |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere de él) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 131 072 tokens con KV-cache `q8_0` (`-fa on -ctk q8_0 -ctv q8_0`); 32 768 en la configuración de ejemplo de llama.cpp |
| Tipos de cuantización | Adaptador en F16 (GGUF); base recomendada en 4 bits QAT (`UD-Q4_K_XL`) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT/transformers); `gemma-4-e4b-bitrix-dev-lora-f16.gguf` (llama.cpp/LM Studio/Ollama) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-4-E4B-it-qat-q4_0-unquantized`, una versión QAT (quantization-aware training) de Gemma 4 E4B-it. El método es QLoRA mediante Unsloth, con r = 16, alpha = 32 y dropout 0, entrenando únicamente adaptadores en las capas de atención y MLP de la parte de lenguaje; las torres de visión y audio permanecen congeladas. Se entrenó 1 época, 1085 pasos, learning rate 2e-4 con scheduler cosine, longitud de secuencia 2048, packing y loss calculada solo sobre las respuestas del modelo, en una A100 en Colab.

El conjunto de datos son 18 817 pares en ruso: 8 771 derivados de fragmentos de la documentación oficial para desarrolladores, 9 330 preguntas y tareas sintéticas con código completo generadas a partir de esos fragmentos (con submuestras específicas para controladores, filtros, componentes, ORM, instalador de módulo y manejo de errores) y 358 tareas sobre estructura de módulo, filtro de validación propio y ubicación de plantillas de componentes, repetidas dos veces en el entrenamiento. Los respuestas sintéticas se validaron automáticamente contra un índice de identificadores de la documentación, descartando las que usaban API inexistente, y se eliminaron las preguntas similares a las del test. La versión 2 eliminó 53 pares que contradecían las convenciones declaradas (clases en `lib/`, namespace derivado del nombre del módulo, filtro propio heredando de `ActionFilter\Base`, plantillas en el template del sitio). El eval loss final es 0.902 sobre 200 ejemplos retenidos (0.904 en la versión 1).

## Capacidades

- Generación de código PHP (D7) y JavaScript para 1C-Bitrix y Bitrix24: controladores, acciones, filtros, componentes, ORM, eventos, agentes y módulos.
- Respuesta a preguntas técnicas en ruso sobre la API y la documentación de Bitrix.
- Generación de código con estructura de módulo coherente: clases en `lib/`, namespace derivado del nombre del módulo registrado con `Loader::registerNamespace` en `include.php`, filtro de validación propio con `onBeforeAction` conectado en `configureActions()`/`getDefaultPreFilters()` y retorno de `EventResult::ERROR`.
- Colocación de plantillas de componentes en `/local/templates/<plantilla>/components/<ns>/<componente>/<plantilla>/`.
- Soporte de chat multi-turno mediante `chat_template.jinja` de la base y `apply_chat_template`.
- Compatible con tool calling, agentes y razonamiento multi-paso en la medida en que lo soporte la base Gemma 4 E4B-it; el adaptador no añade capacidades adicionales fuera del dominio Bitrix.
- Capacidades multimodales (visión y audio) heredadas de la base, aunque las torres correspondientes quedaron congeladas durante el entrenamiento y no se validaron para el dominio.

## Casos de uso

- Asistente de desarrollo Bitrix en el IDE o en un chat interno: el modelo responde en ruso preguntas sobre la API D7 y genera controladores, componentes y código ORM; con 6 GB de VRAM puede ejecutarse en local en la máquina del desarrollador.
- Generación de controladores y acciones AJAX: a partir de una descripción en ruso, produce el controlador con `configureActions()`, el filtro de validación y la llamada desde JavaScript con `BX.ajax.runAction`.
- Migración y refactorización de módulos: aplica las convenciones de estructura (clases en `lib/`, namespace correcto, registro en `include.php`), útil para normalizar módulos heredados.
- Soporte a equipos con RAG sobre documentación interna: el adaptador mejora los resultados también con RAG (36/39 frente a 33/39 de la base en el test principal), por lo que encaja en un pipeline que recupere fragmentos de documentación con BM25 o un retriever vectorial.
- Generación de código ORM y eventos: consultas, entidades y manejadores de eventos con la API D7, con verificación posterior obligatoria por parte del desarrollador.
- Instalador de módulos y agentes: generación de `install/index.php`, agentes y configuración de módulos a partir de requisitos en lenguaje natural.
- Evaluación comparativa de adaptadores de dominio: el repositorio incluye tres conjuntos de evaluación con verificación automática, reutilizables como plantilla para medir adaptadores LoRA especializados.

## Benchmarks y rendimiento

Evaluación del autor con tres conjuntos de preguntas y verificación automática de elementos clave en la respuesta (clases, métodos, estructura de código), con temperatura 0.25. "Sin RAG" indica que el modelo responde sin contexto; "con RAG" añade 4 fragmentos de documentación recuperados con BM25.

| Modelo | Test principal, sin RAG | Test principal, con RAG | Test retenido, sin RAG | Test retenido, con RAG |
|---|---|---|---|---|
| Gemma 4 E4B-it QAT (base) | 15/39 | 33/39 | 14/48 | 19/48 (7 rechazos) |
| Versión 1 (14/12/2026) | 36/39 | 32/39 | 27/48 | 22/48 |
| Versión 2 (este adaptador) | 37/39 | 36/39 | 31/48 | 23/48 |

| Modelo | Convenciones de módulo, sin RAG | Convenciones de módulo, con RAG |
|---|---|---|
| Versión 1 | 17/26 | 12/26 |
| Versión 2 (este adaptador) | 25/26 | 20/26 |

Notas del autor: el test principal (9 tareas, 39 comprobaciones: controladores y filtros, componentes y caché, AJAX, ORM, instalador de módulo) está parcialmente alineado con los datos de entrenamiento, por lo que su resultado está inflado. El test retenido (12 tareas, 48 comprobaciones: CSRF y acciones cerradas, transacciones, validación, eventos ORM, ajustes y agentes de módulo) se construyó después de entrenar la versión 1 con temas no vistos en forma de esas preguntas. Eval loss final: 0.902 sobre 200 ejemplos retenidos.

## Requisitos de hardware

- VRAM estimada: unos 6 GB para el modelo con adaptador en cuantización de 4 bits; con KV-cache `q8_0` (`-fa on -ctk q8_0 -ctv q8_0`) admite hasta 131 072 tokens de contexto.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM para la configuración de 4 bits; A100 (usada en el entrenamiento) u H100 para entrenamiento o para la base sin cuantizar.
- Cabe en GPU consumer: sí, con 6 GB o más (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090). No se especifica el comportamiento en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), LM Studio, Ollama (con el GGUF F16 del adaptador) y transformers + PEFT/Unsloth (con la base `unsloth/gemma-4-E4B-it-qat-q4_0-unquantized`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 64` en llama.cpp; temperatura 0.25 en la evaluación.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en el dominio Bitrix | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B-it QAT (base) | Modelo base | Hasta 131 072 con KV `q8_0` | 15/39 sin RAG, 33/39 con RAG (test principal) | Apache 2.0 | Hugging Face (Unsloth) |
| Gemma 4 E4B Bitrix Dev LoRA v1 | Adaptador LoRA | Hasta 131 072 con KV `q8_0` | 36/39 sin RAG, 32/39 con RAG (test principal) | Apache 2.0 | Hugging Face |
| Gemma 4 E4B Bitrix Dev LoRA v2 (este) | Adaptador LoRA | Hasta 131 072 con KV `q8_0` | 37/39 sin RAG, 36/39 con RAG (test principal) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros adaptadores de dominio Bitrix ni de modelos de tamaño equivalente especializados en PHP/Bitrix en la información proporcionada, por lo que la comparativa se limita a la base y a la versión anterior del propio adaptador.

## Limitaciones y advertencias

- Modelo no oficial: no está asociado ni aprobado por 1C-Bitrix; "1C-Bitrix" y "Bitrix24" son marcas de sus titulares.
- Es un modelo pequeño (base de 4B): el propio autor recomienda verificar el código generado antes de usarlo en producción.
- Solo ruso: el adaptador se entrenó exclusivamente con datos en ruso y el tag de idioma es `ru`; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación de API: aunque las respuestas sintéticas se filtraron contra un índice de identificadores de la documentación, no hay garantía de que el modelo no invente clases o métodos en producción.
- Sesgo de evaluación: el test principal está parcialmente alineado con los datos de entrenamiento (el autor lo señala explícitamente) y el resultado está inflado; el test retenido (31/48 sin RAG) es la referencia más fiable.
- Dominio estrecho: fuera de Bitrix/Bitrix24 y PHP D7 el adaptador no aporta ventajas sobre la base y puede degradar ligeramente el comportamiento general.
- Dependencia de la base QAT: el adaptador se entrenó sobre pesos QAT y el autor recomienda usarlo con la versión 4 bits QAT de la base; con otras cuantizaciones el rendimiento no está validado.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse las condiciones de la base Gemma 4 y de la licencia Apache 2.0 (atribución, aviso de cambios).
- Las torres de visión y audio quedaron congeladas durante el entrenamiento; no se han validado capacidades multimodales en el dominio.
- Contexto: el contexto máximo de 131 072 tokens depende de usar KV-cache `q8_0` con flash attention; con otras configuraciones el límite práctico es menor (32 768 en el ejemplo del autor).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/evgenyG/gemma-4-e4b-bitrix-dev-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-q4_0-unquantized
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
