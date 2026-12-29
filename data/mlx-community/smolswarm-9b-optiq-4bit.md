# mlx-community/SmolSwarm-9B-OptiQ-4bit

## Resumen

SmolSwarm-9B-OptiQ-4bit es una cuantización de precisión mixta en formato MLX del modelo HuggingFaceSwarms/SmolSwarm-9B, un modelo de 9.000 millones de parámetros derivado de Qwen3.5-9B y afinado para actuar como miembro de enjambres multiagente. La publica mlx-community con la herramienta mlx-optiq, orientada a ejecutar modelos de forma local en Apple Silicon sin PyTorch ni servicios en la nube.

El modelo resuelve el despliegue en memoria unificada de Apple Silicon de un modelo multimodal de 9B con torre de visión, reduciendo el peso en disco a 8,0 GB manteniendo la torre de visión en bf16. La cuantización reutiliza la asignación de bits por capa de Qwen3.5-9B-OptiQ-4bit (116 capas a 4 bits y 134 a 8 bits), ya que comparte arquitectura y tamaños de capa; esa asignación no se ha vuelto a medir sobre este modelo.

Es relevante ahora porque permite ejecutar localmente un modelo con capacidades de agente, tool calling y visión en equipos Apple, con una API compatible con OpenAI y Anthropic mediante `optiq serve`. La ficha corresponde a un repositorio recién creado (29 de diciembre de 2026), sin descargas ni valoraciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), con torre de visión; el repositorio declara la arquitectura `qwen3_5` |
| Parametros totales | 9B (según el nombre del modelo base; alcance del recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta OptiQ: 116 capas a 4 bits y 134 capas a 8 bits; torre de visión en bf16; KV cache de precisión mixta (`kv_config.json`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `optiq_vision.safetensors` para la visión |

## Arquitectura y entrenamiento

Arquitectura transformer de la familia Qwen3.5 con soporte multimodal de entrada imagen-texto a texto. El modelo base, SmolSwarm-9B, se entrenó a partir de Qwen3.5-9B para funcionar como compañero en enjambres multiagente. Esta versión no reentrena nada: aplica cuantización de precisión mixta OptiQ capa a capa, con la asignación de bits heredada de Qwen3.5-9B-OptiQ-4bit por compartir arquitectura y tamaños de capa.

El repositorio ocupa 8,0 GB e incluye la torre de visión en bf16. La etiqueta "4bit" identifica la familia de cuantización, no una media de bits, de forma análoga a los cuantos mixtos de llama.cpp. No se dispone de datos sobre volumen de tokens, composición del dataset ni métodos de alineación (RLHF, DPO) en la información proporcionada. Los autores recomiendan usar el modelo con el modo de razonamiento desactivado (`enable_thinking=False`) y los siguientes parámetros de muestreo: temperatura 1,0, top-p 1,0 y top-k 40.

## Capacidades

- Generación de texto conversacional y razonamiento en modo multiacturno.
- Coordinación multiagente: reparto de tareas y colaboración como miembro de un enjambre.
- Tool calling y function calling, con el procesamiento de entrada de imágenes mediante la torre de visión incluida.
- Capacidades de agente y razonamiento en varios pasos.
- Entrada multimodal imagen-texto a texto.
- Modo de razonamiento opcional (etiquetas think); los autores recomiendan desactivarlo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Orquestación multiagente local: dividir un objetivo (por ejemplo, redactar un changelog) entre varios agentes y usar SmolSwarm como coordinador o trabajador, aprovechando su entrenamiento específico para enjambres.
- Asistencia de código en equipos Apple: ejecutar `optiq serve` para exponer una API compatible con OpenAI y Anthropic e integrarla en editores o scripts de desarrollo local sin conexión a la nube.
- Automatización de tareas con herramientas: llamadas a funciones (BFCL-V3 simple 91,0% en la familia Qwen3.5-9B-OptiQ-4bit) para conectar el modelo con APIs y utilidades del sistema.
- Procesamiento de documentos con imágenes: combinar la torre de visión con la generación de texto para extraer información de capturas, gráficos o documentos escaneados en un dispositivo con memoria unificada.
- Prototipado de agentes en investigación: evaluar pipelines de razonamiento de varios pasos con un modelo de 9B cuantizado de forma local y reproducible.
- Cumplimiento de instrucciones en producción: el IFEval alcanzado por la familia (71,2% estricto) lo hace adecuado para tareas de formateo y seguimiento de instrucciones estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este modelo en la información disponible. La model card incluye las puntuaciones de la familia Qwen3.5-9B-OptiQ-4bit, de las que se reutiliza la asignación de bits, pero indica explícitamente que este modelo no fue evaluado:

| Metrica (Qwen3.5-9B-OptiQ-4bit) | Resultado |
|---|---:|
| MMLU (5-shot, 1000 muestras) | 69,1% |
| GSM8K (1000 muestras, 3-shot CoT) | 81,7% |
| IFEval (conjunto completo, estricto) | 71,2% |
| BFCL-V3 simple (200 llamadas) | 91,0% |
| HumanEval (164 problemas, pass@1) | 81,1% |
| HashHop (recuperación en contexto largo) | 25,0% |
| Puntuación de capacidad (media de 6) | 69,85 |

Para los resultados propios de SmolSwarm-9B, la model card remite a la ficha del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 8,0 GB de pesos en disco más la caché KV y el margen del sistema; el tamaño real de memoria depende de la longitud del contexto y de la configuración de `kv_config.json` (no disponible).
- Plataforma: Apple Silicon (MLX). No está pensado para GPU NVIDIA, aunque el modelo base podría convertirse.
- Opciones de despliegue: `mlx_lm` con el paquete `mlx-optiq` (que registra la arquitectura y los ficheros auxiliares) y el servidor `optiq serve`, con API compatible con OpenAI y Anthropic.
- Latencia y throughput: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada para GPU NVIDIA; el requisito es Apple Silicon con al menos 16 GB de memoria unificada para un contexto moderado (estimación orientativa, no publicada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-OptiQ-4bit | 9B | No disponible | No medido; familia: puntuación de capacidad 69,85 | Apache 2.0 | Hugging Face (MLX) |
| HuggingFaceSwarms/SmolSwarm-9B | 9B | No disponible | Ver ficha del modelo base (no incluida en la información) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-OptiQ-4bit | 9B | No disponible | MMLU 69,1%, HumanEval 81,1%, IFEval 71,2% | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-9B | 9B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar de Qwen3.5-9B los sesgos del modelo base son los esperables.
- Riesgo de alucinación: sin datos específicos; el rendimiento en recuperación de contexto largo de la familia (HashHop 25,0%) sugiere una fiabilidad limitada para recordar detalles en ventanas extensas.
- La asignación de bits por capa se reutilizó de otro modelo y no se volvió a medir; el rendimiento real de esta cuantización puede diferir de la familia.
- Modo de razonamiento: los autores recomiendan `enable_thinking=False`; los resultados publicados se obtuvieron con el razonamiento desactivado.
- Restricciones de licencia: Apache 2.0 permiten uso comercial, pero deben mantenerse las atribuciones y avisos correspondientes.
- La longitud de contexto no está indicada en la información disponible, por lo que no se puede planificar su uso en tareas de contexto largo sin verificar la ficha del modelo base.
- Disponibilidad: el repositorio no tiene descargas ni valoraciones registradas; es una publicación muy reciente y puede cambiar.
- Requiere el paquete `mlx-optiq` para cargar la arquitectura y los ficheros auxiliares; no es un safetensors estándar cargable en otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/SmolSwarm-9B-OptiQ-4bit
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantización de referencia: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Herramienta de cuantización: https://mlx-optiq.com
- Catálogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentación: https://mlx-optiq.com/docs/
