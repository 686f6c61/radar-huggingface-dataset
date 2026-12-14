# davetha/Flux-35B-A3B-CyberAgent-W4A16-FP8PLE-B70

## Resumen

Flux-35B-A3B-CyberAgent-W4A16-FP8PLE-B70 es una cuantización del modelo j4n4/Flux-35B-A3B-CyberAgent preparada por davetha para ejecutarse en una única GPU Intel Arc Pro B70 de 32 GB mediante el motor GRIMOIRE. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de la familia Qwen4, con 35B de parámetros totales y 3B activos por token, especializado en ciberseguridad y empaquetado en formato GPTQ int4 con pesos activados en BF16 (W4A16) y una tabla PLE en FP8 E4M3.

El modelo base difiere del Qwen4-35B-A3B estándar en 276 tensores, incluyendo proyecciones de atención, delta-net, expertos compartidos y las proyecciones down de los expertos enrutados en 26 capas. Esta variante cuantizada conserva esas modificaciones y añade la cuantización int4 en grupo 128 para los expertos enrutados, manteniendo el resto de componentes en BF16 con los pesos originales de Flux.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo MoE de 35B con contexto de 1M de tokens en hardware Intel consumer/prosumer, alcanzando 211 tok/s en prosa y 416 tok/s en código con decodificación especulativa DFlash2, y superando comprobaciones de aritmética, tool calling y recuperación de información (needle) a 73K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (transformer con expertos enrutados + delta-net + PLE n-gram) |
| Parametros totales | 35B (según denominación del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 GPTQ int4 grupo 128 en expertos enrutados; BF16 en atención, expertos compartidos, routers, embeddings y lm_head; FP8 E4M3 en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout GPTQ con qweight/scales/qzeros, repaquetado para GRIMOIRE) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35B de parámetros totales y 3B activos por token. Flux introduce modificaciones en 276 tensores respecto al Qwen4-35B-A3B estándar: proyecciones de atención y delta-net, expertos compartidos y proyecciones down de los expertos enrutados en 26 capas (capas 8 a 33, los 256 expertos de cada una). Las proyecciones gate/up de los expertos enrutados no se modificaron.

La cuantización aplica int4 simétrico con grupo 128 a las proyecciones gate/up de expertos enrutados tomadas del build AutoRound de Intel (intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound), y cuantización int4 grupo 128 por round-to-nearest a las proyecciones down modificadas por Flux (6.656 tensores), con un error de peso aproximado del 12-13% frente al 11-12% de AutoRound. El resto de componentes mantiene los pesos BF16 originales de Flux. La tabla PLE n-gram se almacena en FP8 E4M3 con una escala global, ocupando 19,07 GiB en memoria de host.

El layout final es GPTQ (qweight/scales/qzeros) repaquetado con la herramienta de GRIMOIRE, verificando tensor a tensor tras el repaqueteado. No se incluye la cabeza MTP de Flux, ya que GRIMOIRE utiliza el drafter DFlash2 (incoai/Qwen4-35B-A3B-DFlash2) para decodificación especulativa. El tokenizador es el propio de Qwen4, con separación dígito a dígito.

## Capacidades

- Generación de texto en prosa y código con rendimiento medido de 211 tok/s en prosa y 416 tok/s en código (greedy, single stream, Arc Pro B70).
- Razonamiento aritmético (verificado mediante checks de aritmética).
- Tool calling / function calling (verificado mediante check de tool call).
- Recuperación de información en contexto largo: needle a 73K tokens con lectura completa del prompt en 7,7 segundos.
- Contexto extenso de hasta 1M de tokens.
- Especialización declarada en ciberseguridad (tag `cybersecurity`).
- Decodificación especulativa mediante drafter DFlash2.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Análisis de código y auditoría de seguridad: el modelo está etiquetado como especializado en ciberseguridad y puede revisar repositorios grandes aprovechando el contexto de 1M de tokens para cargar múltiples ficheros y detectar patrones de vulnerabilidad en una sola pasada.
- Asistentes de desarrollo con tool calling: gracias al soporte verificado de function calling, puede integrarse en pipelines de CI/CD para invocar herramientas de análisis estático, ejecutar consultas o generar parches automáticamente.
- Procesamiento de documentación técnica extensa: la ventana de 1M tokens permite ingerir manuales completos, especificaciones o expedientes de incidentes y responder preguntas con recuperación verificada (needle a 73K tokens).
- Generación de código de alto rendimiento: los 416 tok/s en código lo hacen adecuado para autocompletado y generación interactiva en entornos de desarrollo sobre hardware Intel Arc Pro B70.
- Investigación en seguridad ofensiva/defensiva: análisis de logs, correlación de eventos y generación de reglas de detección en un único modelo con contexto largo.
- Despliegue en entornos con GPU Intel: único caso de uso documentado con instrucciones completas (Docker + GRIMOIRE + Arc Pro B70), útil para laboratorios que quieran evaluar modelos MoE grandes sin GPUs NVIDIA.
- Chat multi-turno con contexto largo: la ventana de 1M tokens y el rendimiento en prosa permiten conversaciones con historial extenso sin truncado agresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son mediciones del autor en una Intel Arc Pro B70 con GRIMOIRE v1.10.30, drafter DFlash2, contexto de 1M tokens, single stream y decodificación greedy:

| Metrica | Valor |
|---|---|
| Velocidad en prosa | 211 tok/s |
| Velocidad en codigo | 416 tok/s |
| Needle a 73K tokens | superado (prompt leido en 7,7 s) |
| Check aritmetico | superado |
| Check de tool call | superado |

## Requisitos de hardware

- VRAM: el modelo está empaquetado para una única Intel Arc Pro B70 de 32 GB. El tamaño del repositorio es de 43,8 GB, pero la tabla PLE FP8 (19,07 GiB) reside en memoria de host, no en VRAM.
- RAM de host: aproximadamente 20 GiB libres necesarios para alojar la tabla PLE n-gram en FP8.
- GPU recomendada: Intel Arc Pro B70 (32 GB). No hay datos de ejecución en otras GPU.
- GPU consumer: no disponible para NVIDIA/AMD; el formato está específicamente repaquetado para el motor GRIMOIRE sobre XPU Intel.
- Opciones de despliegue: GRIMOIRE v1.10.30 (imagen `grimoire-b70:v1.10.30`), servidor OpenAI-compatible en el puerto 8000 sirviendo el modelo como `qwen4-35b-a3b`. Requiere Docker con acceso a `/dev/dri/card*` y `/dev/dri/renderD128`.
- Decodificación especulativa: drafter incoai/Qwen4-35B-A3B-DFlash2.
- Latencia y throughput: 211 tok/s en prosa y 416 tok/s en código en un único Arc Pro B70 con decodificación especulativa activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-W4A16-FP8PLE-B70 (este) | 35B totales / 3B activos | 1M | W4A16 + FP8 PLE (GPTQ) | Apache 2.0 | Intel Arc Pro B70 (32 GB) |
| j4n4/Flux-35B-A3B-CyberAgent (base) | 35B totales / 3B activos | no disponible | BF16 | no disponible | no disponible |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B totales / 3B activos | no disponible | W4A16 AutoRound | no disponible | no disponible |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible (drafter) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de los alternativos para comparar velocidades o calidad.

## Limitaciones y advertencias

- Los expertos modificados por Flux están cuantizados con round-to-nearest, no con calibración AutoRound; una pasada AutoRound calibrada sería ligeramente más precisa.
- GRIMOIRE lee los prompts con expertos W4A8 y proyecciones densas W8A8 por diseño, mientras que la decodificación usa los pesos W4A16; la calidad no se ha medido frente a BF16 más allá de los checks mencionados.
- GRIMOIRE es un motor experimental; las cifras provienen de una única máquina con la tabla PLE en RAM de host.
- El drafter DFlash2 fue entrenado sobre Qwen4-35B-A3B estándar, no sobre Flux; la cifra de velocidad se midió sobre Flux pero el drafter no está adaptado.
- El error de peso de los expertos down cuantizados por RTN es del 12-13% frente al 11-12% de AutoRound.
- La cuantización está específicamente orientada a Intel Arc Pro B70 y al motor GRIMOIRE; no es portable a vLLM, llama.cpp, Ollama o TGI sin reconversión.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no disponible información específica.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los componentes de terceros (AutoRound de Intel, drafter DFlash2) pueden tener condiciones propias no detalladas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/davetha/Flux-35B-A3B-CyberAgent-W4A16-FP8PLE-B70
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Build AutoRound de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor GRIMOIRE: https://github.com/doopeworld/GRIMOIRE
- Comunidad Launch80 (Discord): https://discord.gg/launch80
