# liodon-ai/kitsune-qwen3-0.6b-think-r32-FP8

## Resumen
kitsune-qwen3-0.6b-think-r32-FP8 es una cuantización en FP8 dinámico del modelo denjiharumi2/kitsune-qwen3-0.6b-think-r32, publicada por Liodon AI. Se trata de un modelo de generación de texto de 596.049.920 parámetros derivado de la familia Qwen3, con un adaptador LoRA de rango 32 (según el sufijo "r32" del nombre) y orientado a razonamiento con etiquetas think, según indica su denominación.

La aportación de esta versión es la reducción de huella de memoria: pasa de 1.2 GB en el modelo original a 0.8 GB en el repositorio cuantizado, usando el esquema FP8_DYNAMIC de llm-compressor. Los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinámicamente por token en inferencia, sin necesidad de conjunto de calibración, por lo que no introduce sesgo de calibración.

Es relevante para desarrolladores que necesitan desplegar un modelo de 0.6B en GPUs con compute capability ≥ 8.9 (Ada, Hopper o Blackwell) con menor consumo de VRAM y mayor rendimiento de inferencia en vLLM, TGI o SGLang, manteniendo el comportamiento numérico cercano al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (no se detalla la configuración interna) |
| Parametros totales | 596.049.920 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) dinámico: pesos por canal y activaciones por token; lm_head sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (repo de 0.8 GB, librería transformers, compatible con compressed-tensors) |

## Arquitectura y entrenamiento
El modelo base es denjiharumi2/kitsune-qwen3-0.6b-think-r32, un modelo de la familia Qwen3 de 0.6B parámetros con un adaptador de rango 32 (según el nombre) y modo de razonamiento con etiquetas think. No se dispone de información sobre la arquitectura interna detallada (número de capas, dimensiones, mecanismo de atención), el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La versión publicada por Liodon AI aplica cuantización FP8 dinámica mediante llm-compressor con el esquema FP8_DYNAMIC: los pesos se convierten a FP8 (E4M3) por canal antes de la inferencia y las activaciones se cuantizan dinámicamente por token durante la ejecución. Este esquema no requiere dataset de calibración, de modo que los pesos cuantizados son una conversión directa de los originales sin sesgo de calibración. La capa lm_head se mantiene sin cuantizar, práctica habitual por su tamaño reducido y su impacto desproporcionado en la calidad si se cuantiza.

## Capacidades
- Generación de texto conversacional, según la etiqueta "conversational" del modelo.
- Razonamiento con modo think, inferido del sufijo "think" en el nombre y de las etiquetas think mencionadas en la denominación.
- Cuantización FP8 compatible con compressed-tensors para inferencia acelerada.
- Compatibilidad con endpoints, según la etiqueta "endpoints_compatible".
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades de visión o audio: no disponible; el pipeline es text-generation.

## Casos de uso
- Despliegue de bajo consumo en GPU Ada o Hopper: el modelo cuantizado ocupa 0.8 GB, por lo que puede servirse en vLLM o TGI en GPUs como L4, L40S, RTX 4090 o H100 con una fracción mínima de VRAM, dejando el resto para otros servicios.
- Generación de texto conversacional en producción: al ser un modelo de 0.6B con formato conversacional, es adecuado para respuestas de baja latencia en aplicaciones de chat o asistentes ligeros, siempre que se valide su calidad frente al modelo original.
- Razonamiento con etiquetas think en tareas de análisis breve: el sufijo "think" indica soporte de modo de razonamiento, útil para preguntas de lógica o matemáticas sencillas donde el modelo puede exponer su cadena de pensamiento.
- Evaluación y experimentación de cuantización FP8: sirve como referencia para comparar la calidad del esquema FP8_DYNAMIC frente al modelo base de 1.2 GB en tareas de generación de texto.
- Integración en pipelines de CI/CD para pruebas de modelos: su tamaño reducido permite cargarlo rápidamente en entornos de test con GPUs compatibles con FP8.
- Servicio multi-modelo en una sola GPU: al ocupar menos de 1 GB en FP8, puede combinarse con otros modelos pequeños en la misma GPU mediante vLLM o SGLang.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio cuantizado pesa 0.8 GB; la VRAM real en inferencia dependerá de la longitud de contexto y del tamaño de lote, no disponible en la documentación.
- GPU recomendadas: NVIDIA con compute capability ≥ 8.9 para ejecución FP8 nativa, es decir, Ada (RTX 40-series, L4, L40S), Hopper (H100, H200) y Blackwell (B100, B200, GB10).
- En GPUs anteriores a compute capability 8.9, vLLM y TGI descomprimen los pesos a un formato de mayor precisión, perdiendo la ventaja de velocidad y memoria del FP8.
- Cabe en GPU de consumo: sí, en RTX 40-series (por ejemplo, RTX 4090) con ejecución FP8 nativa.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/kitsune-qwen3-0.6b-think-r32-FP8`), Text Generation Inference (TGI mediante imagen Docker) y SGLang (`python -m sglang.launch_server --model-path ...`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/kitsune-qwen3-0.6b-think-r32-FP8 | 596.049.920 | No disponible | FP8 (safetensors) | other | Hugging Face |
| denjiharumi2/kitsune-qwen3-0.6b-think-r32 (base) | 596.049.920 (aproximado, mismo modelo sin cuantizar) | No disponible | safetensors (1.2 GB) | other | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias
- Licencia "other": no se detallan los términos, por lo que debe revisarse el archivo de licencia antes de un uso comercial.
- La ejecución FP8 requiere GPU con compute capability ≥ 8.9; en hardware anterior se descomprime y se pierden las ventajas de rendimiento y memoria.
- No se especifican idiomas soportados, por lo que la cobertura multilingüe no está garantizada.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de calidad del modelo base ni del cuantizado.
- El modelo tiene 0.6B parámetros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor tamaño.
- La cuantización FP8 puede introducir degradación de calidad respecto al modelo original; no se proporcionan métricas que la cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/liodon-ai/kitsune-qwen3-0.6b-think-r32-FP8
- Modelo base: https://huggingface.co/denjiharumi2/kitsune-qwen3-0.6b-think-r32
- Perfil del autor: https://huggingface.co/liodon-ai
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
