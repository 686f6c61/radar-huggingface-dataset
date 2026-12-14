# lucaelin/qwen35-0.8b-action-router-gguf

## Resumen

`lucaelin/qwen35-0.8b-action-router-gguf` es un repositorio de pesos cuantizados en formato GGUF y adaptadores LoRA en F16 construidos sobre el modelo base Qwen3.5-0.8B. Lo publica el usuario lucaelin y está orientado a un caso de uso muy concreto: servir como enrutador de acciones (*action router*) para el plugin `COVAS-Labs/plugin-local-actions`, un componente de la plataforma COVAS:NEXT. El repositorio no contiene un modelo nuevo entrenado desde cero, sino un conjunto de adaptadores LoRA especializados que se cargan dinámicamente sobre una única copia en memoria del modelo base cuantizado en `Q4_K_M`.

La propuesta técnica es relevante porque demuestra un patrón de despliegue eficiente: un modelo base de 0,8B parámetros en cuantización 4 bits actúa como sustrato compartido para cuatro adaptadores LoRA F16 de rango 16, cada uno especializado en una tarea distinta (enrutado de tool calls, respuestas habladas en diez idiomas, QA cerrado sobre contexto comprimido y reacciones a eventos). Todo ello se gestiona mediante `llama_set_adapters_lora` de llama.cpp, lo que permite alternar comportamientos sin recargar los pesos base.

El repositorio ocupa 2,4 GB e incluye la release activa v0.7.0 junto con artefactos históricos de versiones anteriores (V3.1, V4, R1, R2). La licencia declarada es Apache 2.0. No se dispone de información sobre el pipeline, los idiomas soportados ni los parámetros verificados del modelo base más allá de lo que indica su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B); adaptadores LoRA sobre el base |
| Parametros totales | 0,8B en el modelo base (según el nombre del repositorio; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en Q4_K_M; adaptadores LoRA en F16 |
| Idiomas soportados | No disponible en los metadatos; el adaptador de respuestas habladas declara 10 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base y adaptadores) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B, un transformer de 0,8B parámetros del que este repositorio solo distribuye la versión cuantizada en `Q4_K_M`. Sobre ese base se han entrenado cuatro adaptadores LoRA de rango 16 y precisión F16, cada uno con su propia configuración de entrenamiento documentada en la model card:

- `router-adapter-v5-f16.gguf`: adaptador V5 para tool calling con DSL tipado y triaje de 4 vías, entrenado con configuración `v5-r16-b8-w14` en la época 1.
- `qwen35-toolresponse-r3-epoch-1-f16.gguf`: adaptador de respuestas habladas de tool calls en 10 idiomas, configuración `r3-r16-lr6e5`, época 1.
- `qwen35-context-qa-r1-epoch-2-f16.gguf`: adaptador de QA cerrado sobre contexto comprimido para RAG, configuración `r1-r16-lr6e5`, época 2.
- `qwen35-event-reactions-r1-epoch-2-f16.gguf`: adaptador de reacciones a eventos en personaje, configuración `r1-r16-lr6e5`, época 2.

La innovación técnica principal no está en el entrenamiento sino en el mecanismo de despliegue: los cuatro adaptadores comparten una única instancia del modelo base en memoria mediante `llama_set_adapters_lora`, lo que reduce el consumo de VRAM frente a cargar cuatro modelos independientes. No se documentan en la información disponible el número de tokens de entrenamiento, la composición de los datasets ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Enrutado de acciones y tool calling mediante un DSL tipado, con capacidad de triaje de 4 vías (adaptador `router-adapter-v5`).
- Generación de respuestas habladas para resultados de tool calls en 10 idiomas (adaptador `toolresponse-r3`).
- QA cerrado sobre contexto comprimido, orientado a pipelines de RAG (adaptador `context-qa-r1`).
- Generación de reacciones a eventos en personaje, pensada para agentes conversacionales con estado (adaptador `event-reactions-r1`).
- Carga dinámica de adaptadores LoRA sobre un único modelo base en memoria mediante llama.cpp.
- Compatibilidad con endpoints en formato compatible con la API de OpenAI (etiqueta `endpoints_compatible`).
- Capacidad conversacional básica heredada del modelo base Qwen3.5-0.8B.

## Casos de uso

- Enrutado de acciones en asistentes locales: el adaptador `router-adapter-v5` interpreta la intención del usuario y la traduce a llamadas de herramienta en un DSL tipado, con triaje de 4 vías para decidir si la petición requiere herramienta, respuesta directa, aclaración o rechazo. Es adecuado porque el modelo base de 0,8B en Q4_K_M cabe en cualquier GPU de consumo y el adaptador se carga solo cuando se necesita enrutar.
- Respuestas habladas multilingües tras tool calls: el adaptador `toolresponse-r3` convierte el resultado estructurado de una herramienta en una respuesta natural en 10 idiomas, evitando exponer JSON crudo al usuario final. Se integra en el mismo proceso llama.cpp que el enrutador compartiendo el base.
- QA cerrado sobre documentos comprimidos en RAG: el adaptador `context-qa-r1` responde preguntas cerradas usando únicamente el contexto comprimido proporcionado, lo que reduce alucinaciones en pipelines de recuperación aumentada con presupuestos de contexto ajustados.
- Agentes conversacionales con reacciones a eventos: el adaptador `event-reactions-r1` genera respuestas en personaje ante eventos del sistema, útil en asistentes con estado o videojuegos donde el agente debe reaccionar de forma coherente a cambios del entorno.
- Despliegue en hardware de consumo para plugins locales: al combinar un base Q4_K_M de 0,8B con adaptadores F16 de rango 16, el conjunto cabe en GPUs de 4-8 GB de VRAM, lo que permite ejecutar el plugin `plugin-local-actions` en estaciones de trabajo sin GPU dedicada de datacenter.
- Servicio compatible con API de OpenAI en local: la etiqueta `endpoints_compatible` permite exponer el modelo a través de un servidor llama.cpp con formato OpenAI, integrándolo en aplicaciones existentes sin cambiar el cliente.
- Evaluación de adaptadores LoRA en producción: el repositorio conserva artefactos históricos (V3.1, V4, R1, R2) junto a la release v0.7.0, lo que facilita comparar versiones de adaptadores sobre el mismo base para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3.5-0.8B en Q4_K_M ocupa del orden de 0,5-0,7 GB; cada adaptador LoRA F16 de rango 16 añade decenas de MB. El repositorio completo ocupa 2,4 GB en disco por incluir artefactos históricos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para el base más un adaptador activo; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (requerido para `llama_set_adapters_lora`), servidores compatibles con endpoints OpenAI sobre llama.cpp; no se documenta soporte en vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `lucaelin/qwen35-0.8b-action-router-gguf` | 0,8B base + 4 LoRA | No disponible | Apache 2.0 | GGUF | Enrutador de acciones con adaptadores LoRA intercambiables |
| Qwen3.5-0.8B (base oficial) | 0,8B | No disponible | Apache 2.0 | Safetensors / GGUF | Modelo base sin adaptadores; no incluye enrutado de tool calls especializado |
| Modelos de tool calling de 1-3B (familia Qwen, Llama) | 1-3B | Variable | Variable | GGUF / Safetensors | Mayor tamaño y VRAM; no ofrecen el patrón de adaptadores LoRA compartidos para tareas específicas |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El tamaño de parámetros indicado (0,8B) proviene del nombre del repositorio y no está verificado; no debe inferirse VRAM a partir de él sin comprobación.
- No se documentan los idiomas soportados por el base; solo el adaptador `toolresponse-r3` declara 10 idiomas, y no se enumeran cuáles.
- No se dispone de longitud de contexto declarada, lo que impide garantizar el comportamiento en conversaciones largas o contextos RAG extensos.
- El adaptador `context-qa-r1` está diseñado para QA cerrado sobre contexto comprimido; su uso fuera de ese régimen puede aumentar el riesgo de alucinación.
- La carga de adaptadores requiere llama.cpp con soporte de `llama_set_adapters_lora`; otros runtimes (vLLM, TGI, Ollama) no están documentados y pueden no funcionar.
- El repositorio mezcla la release activa v0.7.0 con artefactos históricos (V3.1, V4, R1, R2); es necesario seleccionar explícitamente los ficheros de la release activa y verificar sus SHA-256.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- No hay información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lucaelin/qwen35-0.8b-action-router-gguf
- Plugin objetivo: https://github.com/COVAS-Labs/plugin-local-actions
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
