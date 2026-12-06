# LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17 es un fine-tune del modelo DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored, convertido por LTM-Lab a una arquitectura propia de memoria episódica denominada V17 (`Qwen3_5V17ForConditionalGeneration`). El modelo conserva los pesos BF16 del checkpoint original (55,6 GB, incluido el fichero de pesos MTP), la torre de visión, las plantillas de chat y el cabezal MTP, y añade dos ficheros de código remoto (`configuration_qwen_dense_v17.py` y `modeling_qwen_dense_v17.py`) que implementan el almacenamiento y recuperación de eventos.

La propuesta técnica es inusual: en lugar de modificar los pesos, la conversión envuelve el modelo con un sistema de memoria externa que almacena las claves y valores (KV) generados por las 16 capas de atención completa del transformer de 64 capas. Cada observación comprometida recibe una dirección propia que puede recuperarse en otra conversación o tras reiniciar el servidor. El modelo subyacente es un transformer denso con capas recurrentes (SSM/Mamba) y atención completa, con un total de 27.781.427.952 parámetros según los safetensors del repositorio.

El modelo es relevante para investigación en memoria a largo plazo y agentes conversacionales persistentes, no tanto por su calidad de generación (hereda la del modelo base) como por el mecanismo de memoria episódica, los procedimientos reutilizables y la previsión de eventos con marcas temporales. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text. El modelo se publicó el 20 de noviembre de 2026 y acumula 100 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas (16 de atención completa, resto recurrentes) con extensión de memoria episódica V17 (`Qwen3_5V17ForConditionalGeneration`) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (configuración de servicio SGLang) |
| Tipos de cuantizacion | BF16 (checkpoint principal); FP8 E4M3 para caché KV en servicio; edición FP8 disponible por separado |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con fichero adicional `model-mtp-restored.safetensors`; código remoto Python |

## Arquitectura y entrenamiento

El modelo base es un transformer de 64 capas que combina 16 capas de atención completa con capas recurrentes de tipo SSM (Mamba), según la configuración de servicio que emplea `--linear-attn-backend triton` y `--mamba-ssm-dtype float32`. La conversión V17 no reentrena los pesos: los hashes de los ficheros BF16 coinciden con el checkpoint fuente v16, y el modelo permanece congelado. Lo que añade es una capa de memoria episódica que intercepta las claves y valores producidos por las capas de atención completa durante la inferencia, los almacena como eventos junto con posiciones de token y factores de estado de las capas recurrentes, y permite que las consultas de un nuevo prompt voten por eventos anteriores para recargar sus spans KV en la atención.

El sistema incluye varios mecanismos diferenciados. Las observaciones repetidas se distinguen por evento fuente aunque el texto sea idéntico, de modo que una lectura puede recuperar la ocurrencia anterior tras una corrección o un reinicio. En modo reposo, el servicio SGLang reproduce nuevas observaciones y contrasta ejemplos antiguos potencialmente confundibles, registrando los pasajes que sustentan una relación o corrección. Los procedimientos confirmados (por ejemplo, una cadena equipo → pieza de repuesto → ubicación) pueden convertirse en consultas reutilizables, pero solo se activan tras superar un ejemplo positivo independiente y un control negativo. Las observaciones con marca temporal permiten estimar el siguiente estado y cuantiles de espera restante. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta de los datasets empleados (DavidAU/Polar-STRICT-Datasets, DavidAU/F451-STRICT-Datasets, DavidAU/THE-DECKARD-Datasets).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión conservada del checkpoint fuente.
- Memoria episódica persistente: cada observación comprometida tiene una dirección recuperable entre conversaciones y reinicios del servidor.
- Recuperación de ocurrencias repetidas diferenciadas por evento fuente, incluso tras correcciones.
- Procedimientos reutilizables con validación por ejemplo positivo y control negativo.
- Previsión de eventos con marcas temporales: probabilidades de siguiente estado y cuantiles de espera restante.
- Soporte de tool calling y function calling (parser `qwen3_coder` en la configuración de servicio).
- Modo de razonamiento con parser `qwen3-thinking` (etiquetas think).
- Decodificación especulativa EAGLE con 3 pasos y 4 tokens borrador.
- Capacidades multilingües en 16 idiomas.
- Fine-tune sin censura (etiqueta "uncensored" y "heretic").

## Casos de uso

- Asistentes conversacionales con memoria persistente: el modelo puede recordar observaciones de sesiones anteriores gracias al almacén de eventos direccionables, útil en atención al cliente donde el historial debe sobrevivir a reinicios del servicio.
- Agentes de soporte técnico con procedimientos reutilizables: una cadena de diagnóstico confirmada puede convertirse en consulta reutilizable y aplicarse a nuevos sujetos tras validación con ejemplo positivo y control negativo.
- Sistemas de mantenimiento predictivo con marcas temporales: las observaciones con timestamp permiten estimar el siguiente estado y el tiempo de espera restante, adecuado para seguimiento de equipos o inventario.
- Procesamiento de documentos con imagen y texto: la torre de visión conservada permite extraer información de capturas, formularios o diagramas en flujos multimodales.
- Investigación en memoria a largo plazo: el mecanismo de votación de consultas sobre eventos anteriores y la reinstauración de estado recurrente ofrecen un banco de pruebas para estudiar retención y olvido en LLM.
- Generación de código con tool calling: el parser `qwen3_coder` y el modo de razonamiento permiten integrar el modelo en pipelines de CI/CD para tareas de refactorización o generación de tests.
- Análisis de conversaciones multilingües: con 16 idiomas declarados, puede emplearse en moderación o resumen de hilos en árabe, chino, hindi, tailandés o vietnamita, entre otros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. Tampoco se documentan latencias ni throughput medidos para la configuración SGLang descrita.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo de pesos, más caché KV y estado recurrente; se recomienda un mínimo de 80 GB para el perfil de servicio descrito.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o GPUs con 96 GB o más para el perfil BF16 single-GPU de la model card.
- No cabe en GPUs de consumo (RTX 4090 con 24 GB) en BF16; sería necesaria cuantización agresiva no documentada en la información disponible.
- Despliegue: SGLang mediante la imagen Docker `lovewin10/sglang-v17:nightly-dev-cu13-20260924-ffac53d7-v17`, con backend de atención FlashInfer, backend de atención lineal Triton y decodificación especulativa EAGLE.
- El servicio requiere un volumen Docker persistente para el almacén de memoria (FORMAT 8) que sobrevive a reinicios.
- Parámetros de servicio documentados: `--context-length 262144`, `--max-prefill-tokens 32768`, `--max-running-requests 8`, `--kv-cache-dtype fp8_e4m3`, `--max-mamba-cache-size 16`, `--mem-fraction-static 0.78`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17 | 27,8 B | 262.144 | Sí (episódica V17) | Apache 2.0 | Hugging Face, imagen SGLang |
| Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16 (modelo base) | 27,8 B | No disponible | No | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17-FP8 | 27,8 B | No disponible | Sí (episódica V17) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado con otras alternativas. La comparativa se limita a variantes del mismo linaje, ya que no se han publicado benchmarks que permitan contrastar con modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo base está etiquetado como "uncensored" y "heretic", lo que implica una reducción deliberada de los filtros de seguridad; no es adecuado para aplicaciones orientadas al público sin capas adicionales de moderación.
- Riesgo de alucinación inherente a los LLM; la memoria episódica puede reforzar información errónea si una observación incorrecta se compromete como evento.
- La memoria episódica requiere el runtime SGLang específico y el volumen Docker persistente; no funciona con transformers estándar pese a declarar `library_name: transformers`.
- El código remoto (`trust_remote_code`) debe auditarse antes de desplegar en producción, ya que la conversión añade ficheros Python personalizados.
- El contexto de 262.144 tokens se declara para la configuración de servicio; no se especifica si el modelo base soporta esa longitud de forma nativa.
- Los idiomas declarados no incluyen catalán, gallego ni euskera; el soporte de castellano está listado pero sin evaluación publicada.
- El repositorio tiene 100 descargas y 0 likes, sin validación comunitaria significativa.
- No hay información sobre sesgos específicos, datos de entrenamiento detallados ni evaluaciones de seguridad.
- La fecha de creación (noviembre de 2026) y el linaje de versiones (v16 → v17) sugieren un desarrollo muy reciente sin ciclo de maduración documentado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17)
- [Modelo base v16](https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16)
- [Checkpoint fuente fijado (v16, commit 46466a7)](https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v16/tree/46466a75ed501e60bf3e078d2f451473830e903f)
- [Edición FP8 v17](https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v17-FP8)
- [Modelo original de DavidAU](https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored)
- [Imagen SGLang V17 en Docker Hub](https://hub.docker.com/r/lovewin10/sglang-v17)
