# LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v17

## Resumen

Qwen3.8-Flash-Next-FP4-Local-Abliterated-v17 es un modelo multimodal de tipo image-text-to-text publicado por LTM-Lab, un laboratorio independiente que parte de la familia Qwen y aplica un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) junto con una capa propietaria de memoria episódica denominada V17. El checkpoint deriva de la versión v16 del mismo autor y conserva su cuantización NVFP4 en los expertos y MXFP8 en las proyecciones, además del componente MTP (multi-token prediction). El modelo declara 187.931.804.131 parámetros totales en safetensors y un repositorio de 102,3 GB distribuido en 21 shards.

La innovación principal no está en los pesos, que según la model card son idénticos a los de la release anterior, sino en el motor de servicio: una imagen Docker de vLLM parcheada que añade un libro de eventos versionado, procedimientos validados sobre relaciones confirmadas y pronósticos con marca temporal. La arquitectura subyacente combina 12 capas de atención indexada (QSA) con 36 capas Gated DeltaNet, lo que da un total de 48 capas y un perfil híbrido entre atención completa y estado recurrente.

Es relevante ahora porque propone un patrón poco habitual: memoria episódica persistente fuera de los pesos, con captura de claves y valores en FP8, consolidación en reposo y recuperación mediante votación de las queries de atención. El contexto configurado en el perfil de servicio alcanza 262.144 tokens, con un presupuesto de memoria de 4.096 tokens para eventos recordados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 12 capas de atención indexada (QSA) + 36 capas Gated DeltaNet, con componente MTP |
| Parametros totales | 187.931.804.131 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (perfil de servicio b12x) |
| Tipos de cuantizacion | NVFP4 en expertos, MXFP8 en proyecciones, KV en FP8; pesos en 8-bit según tag del repo |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (21 shards, 102.192.011.716 bytes), custom_code |

## Arquitectura y entrenamiento

El backbone se ejecuta como `Qwen4ExpForConditionalGeneration` dentro del runner b12x de vLLM, mientras que el checkpoint declara la clase `Qwen4ExpV17ForConditionalGeneration`. La combinación de 12 capas QSA y 36 capas Gated DeltaNet sugiere un diseño híbrido en el que la atención indexada aporta recuperación selectiva sobre el historial y las capas DeltaNet mantienen estado recurrente comprimido. El componente MTP permite decodificación especulativa multi-token, y el perfil de servicio activa kernels b12x junto con KV en FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card únicamente documenta el proceso de cuantización FP4-Local y la conversión que preserva el componente MTP. La capa V17 no modifica los pesos: opera mediante hooks sobre las capas QSA y sobre el estado recurrente, almacenando las claves y valores como eventos junto con un registro de bajo rango del estado. En reposo, el servidor reproduce observaciones con el modelo congelado y valida relaciones y correcciones contra sus spans de origen; tanto el formato de captura como el de archivo son FP8, y un intervalo de inactividad no degrada la precisión del KV almacenado.

## Capacidades

- Generación de texto conversacional multi-turno con recuperación de eventos previos almacenados en el banco de memoria.
- Procesamiento image-text-to-text, según el pipeline declarado en el repositorio.
- Memoria episódica persistente: las claves y valores de las capas QSA se guardan como eventos y se recuperan mediante votación de queries en prompts posteriores.
- Procedimientos validados: una secuencia demostrada de campos de relación puede convertirse en procedimiento candidato y activarse tras validación con casos positivos y negativos independientes; puede reutilizarse sobre sujetos nunca vistos.
- Pronósticos estructurados: estimación del siguiente estado y del tiempo de espera a partir de trazas etiquetadas con estado, tiempo y condiciones opcionales; las trazas incompletas aportan su duración observada.
- Correcciones cualificadas por tiempo: el procedimiento devuelve valores distintos según el instante de consulta, incorporando eventos de corrección posteriores.
- API HTTP específica: endpoints `/v17/memory/occurrences`, `/v17/memory/run_procedure` y `/v17/memory/forecast`, más el parámetro `vllm_xargs.v17_query` en chat.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Gestión de historiales de dispositivo en soporte técnico: el modelo almacena eventos como número de serie, pieza sustituida y ubicación, y responde consultas posteriores recuperando el evento correcto mediante el endpoint de procedimientos. El ejemplo medido en la model card (dispositivo retenido, pieza de repuesto y contenedor) ilustra este flujo con resultado `S-973`.
- Atención al cliente con memoria entre sesiones: manteniendo el volumen `/memory` entre reinicios, el servicio conserva las notas de conversaciones anteriores y las recupera en nuevas sesiones, lo que evita repetir contexto al usuario.
- Corrección de datos con vigencia temporal: cuando un valor cambia en un instante conocido, el procedimiento devuelve el valor anterior antes de la corrección y el nuevo después, como muestra el caso con `S-973` en el tiempo 15 y `S-864` en el tiempo 20.
- Planificación con estimación de tiempos: el endpoint de pronóstico permite estimar el tiempo restante hasta un estado objetivo a partir de trazas históricas, con gestión de observaciones censuradas por la derecha.
- Automatización de flujos con procedimientos reutilizables: un procedimiento validado sobre un sujeto puede aplicarse a un sujeto nuevo nunca visto, lo que sirve para replicar rutinas operativas entre entidades homogéneas.
- Análisis de documentos e imágenes con seguimiento: al ser un modelo image-text-to-text, puede procesar entradas visuales y registrar los resultados como eventos consultables después.
- Auditoría y trazabilidad: el libro de eventos conserva observaciones y decisiones previas, y el flag `VLLM_V17_TRACE=1` registra las decisiones de recuperación para depuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente mediciones funcionales del sistema de memoria sobre una RTX PRO 6000 Blackwell de 96 GB, con pesos FP4, MTP y contexto de 262.144 tokens:

| Comprobacion | Resultado observado |
|---|---|
| Dispositivo retenido → pieza de repuesto → contenedor | El procedimiento cargó tres eventos de origen; la respuesta generada fue `S-973` |
| Corrección de contenedor en el tiempo de prueba 20 | `S-973` en el tiempo 15 y `S-864` en el tiempo 20, con el evento de corrección incluido |
| Pronóstico temporal | Tres trazas, una censurada por la derecha; mediana de espera restante de 9 nanosegundos de prueba; una observación `ready` posterior liquidó el pronóstico en 12 nanosegundos de prueba |

Estas cifras corresponden a pruebas internas del autor y no son comparables con evaluaciones estándar de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 102,3 GB en safetensors, por lo que la inferencia requiere al menos una GPU de 96 GB con los pesos FP4 y KV en FP8; no se documenta una variante que quepa en GPU de consumo.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (configuración medida por el autor); previsiblemente H100 o H200 de 80 GB y 141 GB, aunque no se confirma en la información disponible.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en modelos similares con los pesos publicados.
- Despliegue: imagen Docker `lovewin10/vllm-v17:release-10152026-v17` sobre vLLM parcheado, con volúmenes separados para el banco de memoria (`/memory`) y la caché de runtime compilado (`/cache`). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes: `VLLM_V17_MEMORY=0` desactiva la memoria episódica y `VLLM_V17_SLEEP_AFTER` fija el intervalo de inactividad antes de la consolidación (600 segundos por defecto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la documentación proporcionada. La tabla siguiente recoge únicamente la comparación con el checkpoint del que deriva:

| Modelo | Parametros | Contexto | Memoria episodica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP4-Local-Abliterated-v17 | 187,9 B | 262.144 tokens | Si, V17 con libro de eventos y procedimientos | nvidia-open-model-agreement | Hugging Face + imagen Docker |
| Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16 | mismos pesos | no disponible | no disponible | nvidia-open-model-agreement | Hugging Face |

## Limitaciones y advertencias

- Los pesos son idénticos a los de la versión v16; las capacidades nuevas dependen del motor vLLM parcheado y no de un reentrenamiento, por lo que sin la imagen Docker el modelo se comporta como la release anterior.
- El proceso de abliteration elimina direcciones de rechazo y puede degradar la calibración de seguridad del modelo base; es esperable una mayor propensión a generar contenido que el modelo original rechazaría.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- La memoria episódica persiste datos del usuario en el volumen `/memory`; es necesario separar bancos por usuario y gestionar el borrado, ya que la model card no documenta mecanismos de eliminación selectiva.
- El presupuesto de memoria recordada está limitado a 4.096 tokens, de modo que historiales largos compiten por ese espacio y pueden perder eventos relevantes.
- El pronóstico temporal se ha validado con tres trazas y una censurada; la evidencia estadística es muy limitada y no permite extrapolar a dominios con alta varianza.
- Los idiomas soportados no están documentados; la model card está redactada en inglés y chino tradicional, pero no se confirma cobertura multilingüe.
- La licencia `nvidia-open-model-agreement` impone condiciones específicas de uso comercial que deben revisarse en el archivo `LICENSE` antes de desplegar en producción.
- El modelo requiere una GPU de 96 GB y una imagen Docker concreta; no hay soporte documentado para otros runtimes, lo que limita la portabilidad.
- El repositorio usa `custom_code`, por lo que la carga con `transformers` estándar puede fallar sin la implementación `modeling_qwen4_exp_v17.py`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v17
- Checkpoint base v16: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v16/tree/ed803ba8cc0eab0dea471a386fd2db97595f0b90
- Configuración de memoria V17: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v17/blob/main/configuration_qwen4_exp_v17.py
- Implementación del modelo: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v17/blob/main/modeling_qwen4_exp_v17.py
- Imagen Docker en Docker Hub: https://hub.docker.com/r/lovewin10/vllm-v17
- Receta de compilación del parche: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v17/blob/main/vllm-v17-patch/Dockerfile
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
