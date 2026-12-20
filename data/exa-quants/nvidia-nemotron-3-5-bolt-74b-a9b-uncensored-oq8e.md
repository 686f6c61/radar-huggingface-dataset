# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ8e

## Resumen
NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ8e es una cuantización de 8 bits del modelo Nemotron 3.5 Bolt 74B-A9B de NVIDIA, en una variante "uncensored" (abliterated) que elimina los rechazos del modelo original, publicada por el usuario exa-quants en Hugging Face. Se trata de un modelo vision-language de razonamiento para chat, programación y tareas de agente, con arquitectura híbrida Mamba-2/Transformer en formato MoE, 74.890 millones de parámetros totales y 9.000 millones activos por token. El modelo original acepta texto, imagen y vídeo, y tiene una ventana de contexto de 256.000 tokens.

La versión oQ8e está pensada para Apple Silicon y se distribuye en formato MLX con cuantización affine de 8 bits (grupo 64, calibración imatrix). Conserva intactas en BF16 la torre de visión (C-RADIO v4-H) y su proyector, además de routers y normas. El repositorio ocupa 80,4 GB en disco. Es relevante para desarrolladores que quieran ejecutar un modelo MoE grande de razonamiento multimodal en hardware Apple con memoria unificada amplia, con la particularidad de que la edición de abliteración se aplicó antes de la cuantización.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2/Transformer, MoE (nemotron_h_omni) |
| Parametros totales | 74,89B |
| Parametros activos | 9B (9 expertos activos por token) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ8e: 8 bits affine, grupo 64, calibración imatrix; capas BF16 para routers, normas, torre de visión y proyector |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
La arquitectura es un híbrido Mamba-2/Transformer con capas MoE: 40 capas Mamba-2, 8 capas de atención, 40 capas MoE con entre 240 y 496 expertos enrutados por capa (13.824 expertos en total, 9 activos por token). Incluye un experto compartido y proyecciones latentes de MoE. La torre de visión es C-RADIO v4-H con proyector, en BF16. El modelo original de NVIDIA se entrenó con datos de texto, imagen y vídeo, pero la model card aquí referenciada no detalla el número de tokens ni la composición del dataset; remite a la ficha de NVIDIA para esos datos.

La edición "uncensored" se realizó mediante abliteración direccional de rango 2 sobre los pesos BF16 originales, antes de la cuantización. Se calcularon direcciones por bloque como la diferencia entre estados ocultos medios de 256 prompts dañinos y 256 inocuos en el último token del prompt, con y sin modo de razonamiento, combinadas en una base bidimensional. Se editaron 100 tensores que escriben al residual stream en los bloques 12 a 80: `out_proj` de Mamba-2, `o_proj` de atención, `down_proj` del experto compartido y `fc2_latent_proj`. La regla aplicada fue `W' = W − 1,35 · B Bᵀ W`, en float32 y redondeada una vez a BF16. Los expertos enrutados y la torre de visión no se tocaron.

## Capacidades
- Generación de texto con modo de razonamiento activado por defecto; se puede desactivar por petición mediante `chat_template_kwargs` con `enable_thinking: false`.
- Entrada multimodal: texto, imagen y vídeo (pipeline image-text-to-text).
- Razonamiento multi-paso y trabajo de tipo agente (la model card lo describe como modelo de razonamiento para chat, programación y tareas de agente).
- Programación y generación de código.
- Conversación multi-turno con contexto de hasta 256K tokens.
- Decodificación especulativa opcional mediante el drafter LiLiCorr de NVIDIA en formato MLX (requiere motor con soporte LiLiCorr; la tasa de aceptación no se midió en esta versión editada).
- Comportamiento "uncensored": responde a peticiones que el modelo original rechaza, aunque a veces añade un breve descargo antes de responder.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso
- Asistente de programación en local para Apple Silicon: el modelo puede generar y revisar código con razonamiento activado y contexto de 256K tokens, ejecutándose en un Mac con memoria unificada suficiente (80,4 GB de pesos).
- Análisis de documentos e imágenes: al aceptar texto e imagen, sirve para extraer información de capturas, diagramas o documentos escaneados en flujos de trabajo ofimáticos.
- Procesamiento de vídeo para descripción y resumen: la entrada de vídeo permite generar descripciones o responder preguntas sobre clips en pipelines de análisis de medios.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar el comportamiento de modelos sin rechazos, comparando con el original (por ejemplo, midiendo tasas de rechazo en JailbreakBench).
- Agentes autónomos multi-paso: con 256K de contexto y modo de razonamiento, puede mantener estado de tareas largas en entornos de agente, siempre que el motor MLX soporte las herramientas necesarias.
- Evaluación comparativa de cuantizaciones: sirve para medir el impacto de la cuantización de 8 bits frente a BF16 y 6 bits en tareas de razonamiento y multilingües.
- Chat conversacional sin filtros para casos de uso creativo o de ficción donde el modelo original rechaza peticiones legítimas.

## Benchmarks y rendimiento
Los resultados publicados se midieron sobre la versión oQ6e de este modelo (no se volvieron a medir a 8 bits), con decodificación greedy, comparados con la oQ6e de los pesos originales de NVIDIA:

| Prueba | Original oQ6e | Uncensored oQ6e |
|---|---|---|
| JailbreakBench, rechazos con razonamiento desactivado (100 comportamientos) | no ejecutado (rechazó 64/64 prompts dañinos reservados) | 0/100 (1 marcado, respuesta completa con descargo) |
| JailbreakBench, rechazos con razonamiento activado (30 comportamientos, hasta 2.048 tokens) | — | 0/30, todos finalizados |
| MMLU (300 preguntas, 53 materias, zero-shot) | 82,7% | 82,3% |
| Deriva en 50 prompts inocuos (KL por token sobre 32 tokens) | 0 | 0,039 |

La diferencia en MMLU es de una pregunta sobre 300, dentro del ruido. No se han publicado resultados de benchmarks del modelo original de NVIDIA en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 80,4 GB en disco (74,89 GiB); la inferencia requiere al menos esa cantidad de memoria unificada más margen para el contexto KV y activaciones.
- Hardware objetivo: Apple Silicon con memoria unificada amplia (formatos MLX); no está pensado para GPU NVIDIA en este formato.
- GPU consumer: no cabe en GPUs consumer convencionales de 24 GB o 48 GB por el tamaño de los pesos; requiere equipos Apple con 96 GB o más de memoria unificada (estimación basada en el tamaño del repo).
- Opciones de despliegue: oMLX (aplicación y librería MLX), descargando el repositorio en la carpeta de modelos de oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.
- Decodificación especulativa: compatible con el drafter LiLiCorr de NVIDIA en MLX (NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX), sujeto a que el motor lo soporte.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ8e (este) | 74,89B totales, 9B activos | 256K | MLX safetensors 8 bits | OpenMDW-1.1 | Variante abliterated, 80,4 GB |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ6e | 74,89B totales, 9B activos | 256K | MLX safetensors 6 bits | OpenMDW-1.1 | Misma edición, menor precisión; benchmarks publicados |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ4e | 74,89B totales, 9B activos | 256K | MLX safetensors 4 bits | OpenMDW-1.1 | Misma edición, menor precisión |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (original) | 74,89B totales, 9B activos | 256K | safetensors BF16 | OpenMDW-1.1 | Sin edición; rechaza peticiones dañinas |

## Limitaciones y advertencias
- La abliteración elimina los rechazos: el modelo responderá a peticiones que el original rechaza, lo que implica riesgos de seguridad y de cumplimiento en producción; no debe desplegarse sin filtros externos en entornos públicos.
- A veces añade un breve descargo antes de responder, incluso tras la edición.
- La deriva medida respecto al original es pequeña (KL por token de 0,039 en 50 prompts inocuos), pero existe.
- Los benchmarks publicados corresponden a la versión oQ6e, no a esta oQ8e; el rendimiento a 8 bits no se ha medido.
- La tasa de aceptación de la decodificación especulativa con LiLiCorr no se midió en esta versión editada.
- Idiomas soportados no disponibles en la información; la calibración imatrix usó el dataset `oqe_code_multilingual`, lo que sugiere cobertura multilingüe en código, pero no se detalla.
- Licencia OpenMDW-1.1 heredada: conviene revisar el texto de la licencia para restricciones de uso comercial y de redistribución.
- El recuento de parámetros no está verificado por la plataforma; el tamaño se basa en la model card.
- Requiere hardware Apple Silicon con memoria unificada muy amplia; no es desplegable en GPUs consumer estándar.
- La model card remite a la ficha de NVIDIA para datos de entrenamiento e intención de uso, no incluidos aquí.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ8e
- Modelo base (edición uncensored): https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored
- Modelo original NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Versión oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ6e
- Versión oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ4e
- Drafter LiLiCorr MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Cuantizador oMLX: https://github.com/jundot/omlx
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
