# LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16

## Resumen

Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16 es un modelo multimodal de tipo image-text-to-text publicado por LTM-Lab, un laboratorio independiente que parte del backbone Qwen3.8-Flash-Next y le aplica un proceso de "abliteración" (eliminación de direcciones de rechazo en el espacio de activaciones) junto con una capa propietaria de memoria episódica denominada V16. El checkpoint declara la arquitectura `Qwen4ExpForConditionalGeneration` y se sirve mediante un runtime vLLM parcheado (`b12x`) que combina kernels FP4 locales con ganchos de atención y estado recurrente. Con 187.931.804.131 parámetros totales y un repositorio de 102,3 GB repartido en 21 shards safetensors, es un modelo de escala frontier pensado para despliegue en hardware de centro de datos.

La innovación principal no está en los pesos (idénticos a la versión v15, según la model card), sino en el sistema de memoria episódica: 12 capas de atención indexada (QSA) y 36 capas Gated DeltaNet permiten almacenar las claves y valores de cada prompt como "eventos" direccionables, junto con un registro de bajo rango del estado recurrente. Un prompt posterior puede votar por eventos previos mediante sus queries de atención, recuperando KV y estado recurrente bajo un presupuesto de 4096 tokens de memoria. Esto convierte al modelo en un sistema con memoria persistente entre sesiones, algo poco habitual en modelos abiertos.

El modelo es relevante ahora porque demuestra un patrón de despliegue híbrido: cuantización NVFP4 para los expertos, MXFP8 para las proyecciones y decodificación especulativa multi-token (MTP), todo servido en una única GPU Blackwell de 96 GB con contexto de 262.144 tokens. La licencia es la NVIDIA Open Model Agreement, lo que impone restricciones comerciales que conviene revisar antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 12 capas de atención indexada (QSA) + 36 capas Gated DeltaNet, con componente MTP; clase declarada `Qwen4ExpV16ForConditionalGeneration` |
| Parametros totales | 187.931.804.131 (≈188 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (perfil Flash-Next); presupuesto de memoria episódica de 4.096 tokens |
| Tipos de cuantizacion | NVFP4 (expertos), MXFP8 (proyecciones), FP8 (KV cache y formatos de captura/archivo de memoria); pesos en 8-bit según tags |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (`license: other`) |
| Formato de pesos | safetensors (21 shards, 102.192.011.716 bytes) |
| Pipeline | image-text-to-text |
| Runtime | vLLM parcheado (`lovewin10/vllm-v16`), perfil `qwen38-flash-next` |
| Descargas / likes | 72 / 0 |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de secuencia: 12 capas de atención indexada (QSA) que operan sobre un índice de eventos y 36 capas Gated DeltaNet, un modelo de espacio de estados con compuertas que sustituye a la atención clásica en la mayor parte de la profundidad. El componente MTP (multi-token prediction) actúa como cabecera de decodificación especulativa. Los pesos provienen de la versión v15 y conservan la cuantización FP4-Local original; esta release no reentrena el backbone, sino que añade el código de memoria V16 en `configuration_qwen4_exp_v16.py` y `modeling_qwen4_exp_v16.py`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El proceso de "abliteración" del nombre indica una modificación post-entrenamiento orientada a suprimir comportamientos de rechazo, pero la model card no documenta la metodología ni el conjunto de evaluación empleado. La memoria episódica funciona exclusivamente mediante forward passes del modelo congelado y operaciones de base de datos: durante la lectura de un prompt se almacenan las KV de las capas QSA como eventos y un registro de bajo rango del estado recurrente; en prompts posteriores, las queries de atención votan por eventos y la ruta QSA parcheada combina el KV seleccionado con la atención viva. Un proceso de "sleep" en reposo reproduce observaciones y valida relaciones y correcciones contra sus spans de origen, manteniendo un ledger de eventos con procedencia y versión.

## Capacidades

- Generación de texto conversacional multi-turno con memoria persistente entre sesiones y reinicios del contenedor.
- Procesamiento image-text-to-text (entrada de imágenes junto con texto).
- Memoria episódica direccionable: recuperación de eventos por cue en lenguaje natural o por identificador explícito (`v16_query` con `event_ids`).
- Corrección y vinculación entre eventos: una corrección apunta a su evidencia y las consultas históricas pueden seleccionar una fuente o revisión concreta.
- Almacenamiento de respuestas aceptadas del asistente como eventos vinculados a su prompt.
- Contexto largo de 262.144 tokens para el perfil de servicio publicado.
- Decodificación especulativa MTP para reducir latencia de generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (la model card incluye texto en chino tradicional y en inglés, pero no se declara cobertura).

## Casos de uso

- Asistentes con memoria de usuario a largo plazo: el modelo guarda observaciones como eventos en un banco persistente (`/memory`) y las recupera en sesiones posteriores, lo que permite mantener preferencias, identificadores o historial sin reenviar todo el contexto en cada petición.
- Atención al cliente multi-sesión: con 262.144 tokens de contexto y memoria episódica, puede gestionar conversaciones que se extienden durante días, separando bancos de memoria por usuario para aislar historiales.
- Sistemas de agentes con estado: el ledger de eventos con procedencia y versión permite auditar qué evidencia sustentó cada respuesta, útil en flujos donde se exige trazabilidad de decisiones.
- Procesamiento de documentos e imágenes con seguimiento: al ser image-text-to-text, puede extraer datos de capturas o formularios y almacenarlos como eventos consultables después (por ejemplo, códigos de tarjeta, números de referencia).
- Análisis histórico con selección de revisión: una consulta puede dirigirse a un evento concreto (`event_ids`) para responder según una versión específica de un dato, adecuado para sistemas de registro con correcciones.
- Despliegue en una sola GPU de centro de datos: el perfil publicado corre en una RTX PRO 6000 Blackwell de 96 GB, lo que simplifica la infraestructura frente a despliegues multi-nodo para modelos de 188 B.
- Investigación sobre memoria en modelos de lenguaje: la separación entre captura (KV de QSA + estado recurrente) y recuperación (voto por queries) ofrece un banco de pruebas para estudiar recuperación episódica sin reentrenar el backbone.

## Benchmarks y rendimiento

La model card solo documenta una prueba de persistencia y selección de fuente, no benchmarks estándar (MMLU, HumanEval, GSM8K). Los resultados publicados son:

| Evento seleccionado tras reinicio | Esperado | Respuesta visible | Tokens del asistente preservados |
|---|---|---|---|
| Tarjeta verde | `GK-539F1` | `GK-539F1` | 27 / 27 |
| Tarjeta azul | `BQ-E5B0A` | `BQ-E5B0A` | 26 / 26 |

La prueba se ejecutó en una RTX PRO 6000 Blackwell (96 GB) con Docker Desktop, perfil de 262.144 tokens y dos contenedores que comparten un volumen de memoria. El propio autor advierte que la precisión de recuperación general y el throughput de decodificación de V16 requieren mediciones separadas. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 102,3 GB en safetensors; el perfil publicado requiere una GPU de 96 GB y deja espacio adicional en memoria de host para la tabla PLE del perfil b12x.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la configuración validada; no se documenta funcionamiento en A100 (80 GB) ni H100 (80 GB) con este perfil.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB con el layout FP4-Local publicado.
- Opciones de despliegue: imagen Docker `lovewin10/vllm-v16:release-10152026-v16` sobre vLLM parcheado; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes: `VLLM_V16_MEMORY=0` desactiva la memoria episódica, `VLLM_V16_SLEEP_AFTER` fija el intervalo de reposo (600 s por defecto), `VLLM_V16_TRACE=1` registra decisiones de recuperación.
- Almacenamiento: volúmenes Docker separados para el banco de memoria (`/memory`) y la caché del runtime compilado (`/cache`).
- Latencia y throughput: no disponibles; la model card advierte que leer KV adicional añade trabajo antes del primer token de salida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de especificaciones verificables de alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Cualquier comparación con otros modelos de ~188 B o con sistemas de memoria episódica requeriría mediciones propias.

| Modelo | Parametros | Contexto | Licencia | Memoria persistente |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16 | ≈188 B | 262.144 | NVIDIA Open Model Agreement | Sí (V16, 4.096 tokens) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una indicación en lenguaje natural puede no recuperar un evento almacenado; la dirección directa por `event_ids` solo es útil cuando la fuente ya se conoce.
- La lectura de KV adicional incrementa el trabajo antes del primer token, lo que penaliza la latencia en el arranque de cada respuesta.
- El número de slots de memoria simultáneos depende de la capacidad de secuencia configurada en el runner; cada slot y el índice reservan memoria de dispositivo que deja de estar disponible para la KV cache.
- En Docker Desktop, el perfil b12x mantiene una tabla PLE grande en memoria de host, por lo que hay que dejar margen para WSL y el cargador del modelo.
- El proceso de abliteración elimina direcciones de rechazo sin que la model card documente la metodología ni evalúe el impacto en seguridad, por lo que el modelo puede producir contenido que otros modelos rechazarían.
- No hay información sobre sesgos, cobertura idiomática ni tasas de alucinación.
- La licencia NVIDIA Open Model Agreement impone condiciones específicas de uso comercial que deben revisarse antes de producción; el tag `license: other` no equivale a una licencia permisiva.
- El checkpoint depende de un runtime vLLM parcheado y de kernels b12x: no es portable a stacks estándar sin ese parche.
- La validación publicada se limita a un caso de persistencia con dos eventos; no hay evidencia sobre precisión de recuperación a escala ni sobre estabilidad bajo carga concurrente.
- El autor advierte que las evaluaciones de velocidad y capacidad del desarrollador original en el apéndice usan su propio launcher y condiciones de release, no las de este perfil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16
- Checkpoint de origen (v15): https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v15/tree/bc85096304a2bd6da4ba439fb5bb6e32d0863b96
- Configuración de memoria V16: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16/blob/main/configuration_qwen4_exp_v16.py
- Implementación del modelo: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16/blob/main/modeling_qwen4_exp_v16.py
- Imagen de servicio en Docker Hub: https://hub.docker.com/r/lovewin10/vllm-v16
- Receta de build del parche vLLM: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16/tree/main/vllm-v16-patch/Dockerfile
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
