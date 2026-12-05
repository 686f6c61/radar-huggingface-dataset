# LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17-FP8

## Resumen

El modelo LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17-FP8 es un ajuste fino de la familia Qwen3.8, derivado a su vez del checkpoint v16 FP8 del mismo autor, que incorpora una arquitectura de memoria episódica denominada V17. Lo desarrolla LTM-Lab sobre los pesos TWIN TURBO de 64 capas de DavidAU, conservando la torre de visión, las plantillas de chat y la cabeza MTP del modelo original. Con 27.781.427.952 parámetros y un repositorio de 30,9 GB en formato FP8, está pensado para servir conversaciones con memoria persistente entre peticiones y reinicios del servidor.

La propuesta diferencial no es el ajuste de pesos, que permanece congelado respecto a la versión anterior, sino la capa de memoria: las capas de atención completa generan claves y valores que se almacenan como eventos junto con posiciones de token y factores de estado de las capas recurrentes. Cuando llega un prompt nuevo, sus consultas votan por eventos anteriores y el lector carga los tramos KV seleccionados en la atención, pudiendo incluso reinstaurar el estado recurrente de eventos recordados directamente.

El modelo se distribuye con licencia Apache 2.0, soporte declarado para dieciséis idiomas (entre ellos el castellano) y un perfil de despliegue específico para SGLang en Docker con contexto de 262.144 tokens. Su relevancia actual reside en que ejemplifica una línea de trabajo poco habitual: memoria episódica direccionable y procedimientos reutilizables sobre un transformer denso con capas híbridas, en lugar de limitarse a ampliar la ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas con atención completa e híbrida (capas recurrentes tipo SSM/Mamba), cabeza MTP y memoria episódica V17 (Qwen3_5V17ForConditionalGeneration) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (configuración de servicio SGLang) |
| Tipos de cuantizacion | FP8 E4M3 con una escala inversa BF16 por bloque de 128x128 en las proyecciones principales; embeddings, cabeza de salida y torre de visión en precisión original; existe edición BF16 separada |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye model-mtp-restored.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de los pesos TWIN TURBO de DavidAU, un transformer de 64 capas en el que conviven capas de atención completa y capas recurrentes con estado. La conversión a V17 no reentrena los pesos: añade un módulo de memoria episódica registrado en config.json mediante qwen_dense_v17_memory_config y dos archivos de código remoto (configuration_qwen_dense_v17.py y modeling_qwen_dense_v17.py). Dieciséis capas de atención completa son las que suministran las claves y valores que alimentan el almacén episódico, mientras que las capas recurrentes aportan factores de estado que también pueden recuperarse.

El entrenamiento original del que deriva la familia incluye ajuste fino multi-etapa con las técnicas que el autor etiqueta como Cold Fusion, GAIN Training y Multi-stage tuning, sobre los datasets DavidAU/Polar-STRICT-Datasets, DavidAU/F451-STRICT-Datasets y DavidAU/THE-DECKARD-Datasets, con soporte de Unsloth. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. La innovación técnica destacable es el mecanismo de memoria: los eventos se almacenan con posiciones de token y estado recurrente, las consultas votan por eventos previos, el lector carga tramos KV en la atención y el llamante puede direccionar un evento por su ID. Durante el reposo del servicio, el modelo congelado reproduce observaciones nuevas y contrasta ejemplos antiguos potencialmente confundibles, registrando los pasajes que sustentan una relación o corrección. Además se soportan procedimientos reutilizables (cadenas confirmadas que requieren un ejemplo positivo independiente y un control negativo antes de activarse) y pronósticos temporales con cuantiles de espera restante.

## Capacidades

- Generación de texto conversacional multi-turno con memoria episódica persistente entre peticiones y reinicios del servicio.
- Procesamiento image-text-to-text: conserva la torre de visión del checkpoint de origen.
- Razonamiento con modo thinking, con parser de razonamiento qwen3-thinking en SGLang.
- Tool calling y function calling, con parser qwen3_coder.
- Memoria episódica direccionable: recuperación de observaciones por ID, distinción entre ocurrencias con texto idéntico y recuperación tras correcciones.
- Procedimientos reutilizables con validación positiva y control negativo.
- Pronóstico temporal sobre observaciones con marca de tiempo (probabilidades de siguiente estado y cuantiles de espera restante).
- Decodificación especulativa EAGLE integrada en el perfil de servicio.
- Capacidades multilingües en dieciséis idiomas, incluido el castellano.
- Ajuste orientado a uso sin restricciones de contenido (etiqueta uncensored y heretic).

## Casos de uso

- Atención al cliente con memoria entre sesiones: el almacén episódico permite recuperar una corrección previa del cliente aunque el servidor se haya reiniciado, algo que una ventana de contexto convencional no cubre por sí sola.
- Asistentes de mantenimiento industrial: una cadena confirmada como equipo → pieza de repuesto → ubicación en almacén puede registrarse como procedimiento reutilizable y aplicarse a un nuevo sujeto tras superar el ejemplo positivo y el control negativo.
- Análisis de documentación con imágenes: al conservar la torre de visión y la pipeline image-text-to-text, sirve para extraer y relacionar información de capturas, planos o fichas escaneadas junto con texto.
- Sistemas de seguimiento de incidencias con marcas temporales: los pronósticos de siguiente estado y espera restante permiten estimar cuándo se resolverá un caso a partir de observaciones fechadas.
- Agentes multi-paso con tool calling: el parser qwen3_coder y la decodificación especulativa EAGLE encajan en pipelines de agentes que encadenan llamadas a funciones con latencia controlada.
- Asistencia multilingüe en producción: con dieciséis idiomas declarados, puede desplegarse como servicio único para soporte en castellano, francés, alemán, portugués, árabe, chino, japonés y coreano, entre otros.
- Investigación sobre memoria en LLM: la separación entre pesos congelados y capa de memoria episódica facilita experimentar con recuperación KV y estado recurrente sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa 30,9 GB en disco, por lo que la inferencia requiere al menos una GPU con más de 32 GB de memoria para pesos, más espacio para caché KV en FP8 E4M3 y caché Mamba.
- GPU recomendadas: el perfil documentado es de una sola GPU; encajan A100 80 GB, H100 80 GB y tarjetas profesionales de 48 GB o más. En consumer, una RTX 4090 de 24 GB no es suficiente para el checkpoint FP8 completo.
- Cabe en consumer GPU: no con este checkpoint; sería necesario recurrir a cuantizaciones adicionales no publicadas en la información disponible.
- Despliegue: SGLang mediante la imagen Docker lovewin10/sglang-v17 (nightly-dev-cu13-20260924-ffac53d7-v17), con backend de atención flashinfer, backend de atención lineal triton, mamba-ssm-dtype float32, kv-cache-dtype fp8_e4m3, mem-fraction-static 0.78, max-running-requests 8, max-prefill-tokens 32768 y max-mamba-cache-size 16. También es compatible con transformers y trust-remote-code.
- Latencia y throughput: no disponibles; la model card solo indica que las mediciones citadas provienen de la tarjeta anterior de TWIN TURBO y no aporta cifras en esta versión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LTM-Lab/Qwen3.8-27B-TWIN-TURBO-...-v17-FP8 | 27,8 B | 262.144 | Apache 2.0 | Hugging Face, 128 descargas | Memoria episódica V17, FP8, visión, MTP |
| LTM-Lab/Qwen3.8-27B-TWIN-TURBO-...-v17 (BF16) | 27,8 B | no disponible | Apache 2.0 | Hugging Face | Misma arquitectura en precisión BF16 |
| LTM-Lab/Qwen3.8-27B-TWIN-TURBO-...-v16-FP8 | 27,8 B | no disponible | Apache 2.0 | Hugging Face | Checkpoint de origen, sin capa de memoria V17 |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Pesos TWIN TURBO originales de 64 capas |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo está etiquetado como uncensored y heretic: cabe esperar una reducción de los rechazos ante contenido sensible, con el riesgo asociado en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La memoria episódica persiste en un volumen Docker (twin-turbo-27b-fp8-v17-memory); su gestión, retención y borrado son responsabilidad del operador.
- El perfil de servicio está muy acoplado a una imagen SGLang concreta y a código remoto (trust-remote-code), lo que implica revisar configuration_qwen_dense_v17.py y modeling_qwen_dense_v17.py antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el origen de los datos de ajuste fino y las etiquetas de contenido sin censura deben evaluarse conforme a la política de cada organización.
- El contexto de 262.144 tokens es una configuración de servicio, no un valor verificado de ventana efectiva; el consumo de memoria crece con la caché KV y la caché Mamba.
- El modelo tiene 128 descargas y 0 likes en el momento de la ficha, con una comunidad muy reducida y sin validación externa conocida.
- No se especifican los tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar coberturas y sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17-FP8
- Edición BF16 v17: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17
- Checkpoint de origen v16 FP8 (revisión fijada): https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16-FP8/tree/8ef01aba95033586108609cd7f978b634a4670fa
- Pesos TWIN TURBO originales: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Imagen SGLang V17: https://hub.docker.com/r/lovewin10/sglang-v17
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Dataset THE-DECKARD: https://huggingface.co/datasets/DavidAU/THE-DECKARD-Datasets
