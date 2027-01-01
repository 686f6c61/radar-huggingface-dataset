# ggufvault/Carbon-X-i1-GGUF

## Resumen

Carbon-X es un modelo de lenguajes especializado en genómica y biología computacional desarrollado por HuggingFaceBio, construido sobre la arquitectura Qwen3 (Qwen3ForCausalLM) con 14.822 millones de parámetros y una ventana de contexto de 40.960 tokens. Su propósito principal es la predicción de efectos de variantes genéticas (variant-effect prediction), la comprensión de secuencias de ADN y tareas relacionadas con biología molecular, un nicho donde los modelos generalistas rinden de forma notablemente inferior.

La ficha que nos ocupa corresponde a la cuantización GGUF publicada por ggufvault bajo la edición `i1-GGUF` (iMatrix), con archivos en formato `IQ4_XS` preparados para su ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa 8,9 GB y está distribuido bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo resulta relevante ahora porque combina un rendimiento competitivo frente a modelos propietarios de gran escala en benchmarks específicos de genómica (con una media de 66,7 frente a 67,5 de GPT-6.1 Sol y 60,9 de Opus 5.5, según la model card) con la posibilidad de ejecutarse en hardware de consumo gracias a la cuantización de 4 bits. Está orientado únicamente al idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.822.046.720 (14,82B) |
| Parametros activos | No aplica (modelo denso; no disponible si es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio hermano ggufvault/Carbon-X-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base usa safetensors |

## Arquitectura y entrenamiento

Carbon-X emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only denso de 14,82B parámetros derivado del linaje Qwen3-14B. La ventana de contexto alcanza 40.960 tokens y el modelo utiliza la plantilla de chat ChatML adaptada de Qwen3 (marcada como "thinking-ready"), con tokens de parada `<|im_end|>` e `<|im_start|>`. La plantilla Jinja2 embebida en los GGUF es una variante de entrenamiento que siempre incluye un bloque de razonamiento y lo hace compatible con transiciones de llamada a herramientas (tool calling), con soporte de `--jinja` en llama.cpp.

Los detalles específicos del entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO, y la incorporación de datos genómicos) no están disponibles en la información proporcionada. Para la cuantización, ggufvault ha aplicado cuantización no lineal compacta `IQ*` con protección de tensores de salida y embeddings en `Q8_0`, usando un perfil denominado `kaggle_27b_q8` y un corpus de calibración `bartowski_v6` (mezcla de chat multi-turno, tool calling, cadenas de razonamiento matemático de GSM8K y código de Python). Los parámetros de generación recomendados por el autor del modelo base son `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML y modos de razonamiento ("thinking mode" mediante etiquetas think).
- Predicción de efectos de variantes genéticas (SNV, variantes complejas, variantes de codificación y no-SNV).
- Comprensión y predicción de secuencias de ADN, clasificación de elementos reguladores (enhancers, promoters, splice sites, motivos y sitios de unión de factores de transcripción).
- Soporte de tool calling / function calling mediante la plantilla ChatML con etiquetas `<tools>` y `<tool_call>`.
- Razonamiento en cadena de pasos (chain-of-thought) en tareas matemáticas y de código, según el corpus de calibración.
- Generación y razonamiento de código (Python), según el corpus de calibración.
- Capacidades multilingües limitadas al inglés (no se reporta soporte multilingüe).

## Casos de uso

- Análisis de variantes en pipelines de genómica clínica: el modelo puede evaluar la patogenicidad potencial de variantes de un solo nucleótido (benchmark FrontierVEP) y variantes complejas (BioReason), integrándose como componente de anotación y priorización junto a bases de datos como ClinVar.
- Investigación sobre splicing y elementos reguladores: clasificación de sitios de splicing (benchmark reportado 29,8 de precisión) y enhancers frente a promoters (70,0), útil como filtro previo en estudios de expresión génica.
- Predicción de secuencias (NextBase): el modelo obtiene 39,4 en este benchmark, superando a los modelos comparados, lo que lo hace adecuado para experimentos de modelado in silico de secuencias de ADN.
- Herramienta de asistente en laboratorios de biología computacional: chat conversacional con tool calling para orquestar consultas a APIs de genómica, extracción de información de papers y generación de scripts de análisis.
- Docencia y prototipado en bioinformática: despliegue local en LM Studio o Ollama sobre un portátil con GPU de consumo, permitiendo experimentación académica sin dependencia de servicios en la nube.
- Filtros biológicos dentro de pipelines de selección: combinado con un orquestador de agentes para filtrar candidatos en estudios de asociación génica o cribados masivos, aprovechando la ventana de contexto de 40K para incorporar anotaciones largas.
- Generación asistida de código de análisis en Python: gracias al soporte de tool calling y la calibración con instrucciones de código, el modelo puede redactar scripts de procesamiento de datos biológicos.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card del modelo base (HuggingFaceBio/Carbon-X) y comparan Carbon-X sin razonamiento frente a modelos propietarios:

| Tarea | Benchmark | Carbon-X (no reasoning) | GPT-6.1 Sol (Max) | Opus 5.5 (Max) | Gemini 4 Argon (Low) | GLM-5.3 (Low) | Kimi K3 (Low) | DeepSeek V4.1 Flash (Low) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Efectos de variantes en codificación | BioReason Coding | **74,9** | 71,0 | 70,3 | 6,5 | 52,1 | 53,9 | 51,4 |
| Variantes complejas | BioReason Non-SNV | 85,1 | 91,7 | **94,8** | 90,3 | 60,1 | 65,3 | 55,9 |
| Comprensión de ADN | GenomeQA | 63,6 | **67,2** | 62,2 | 63,1 | 44,6 | 52,0 | 49,7 |
| Predicción de ADN | NextBase | **39,4** | 32,9 | 1,1 | 31,2 | 9,7 | 30,6 | 27,2 |
| Variantes de una base | FrontierVEP | 70,4 | 74,9 | **76,2** | 58,0 | 32,7 | 50,1 | 51,3 |
| Media | | 66,7 | **67,5** | 60,9 | 49,8 | 39,8 | 50,4 | 47,1 |

Otras métricas de clasificación reportadas para Carbon-X:

| Tarea | Precisión |
|---|---:|
| Enhancer vs. promoter | 70,0 |
| Splice sites | 29,8 |
| Grupo de organismos (eucariota) | 93,2 |
| Histone marks | 34,6 |
| Sitios de unión de factores de transcripción | 64,0 |
| Motifs | 90,0 |

No se han publicado resultados de benchmarks específicos de la cuantización GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con la cuantización `IQ4_XS` (≈4 bits por peso), los 14,82B parámetros ocupan aproximadamente 8-9 GB en disco y requieren del orden de 9-11 GB de VRAM dependiendo del contexto asignado (la ventana es de 40.960 tokens, por lo que el KV cache debe dimensionarse en consecuencia).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) permiten ejecutar el modelo completo con margen; RTX 3090 (24 GB) y similares también son adecuados. Para contextos largos completos se recomienda al menos 16-24 GB de VRAM.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más (por ejemplo RTX 3060 de 12 GB o RTX 4070 de 12 GB) si se ajusta el tamaño de contexto; con 8 GB conviene reducir la ventana de contexto o usar cuantizaciones más agresivas (disponibles en el repositorio hermano).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. Compatibilidad declarada con la plataforma `endpoints_compatible` de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media benchmarks ADN (Carbon-X) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon-X (no reasoning) | 14,82B | 40.960 | 66,7 | Apache 2.0 | Público (HF) |
| GPT-6.1 Sol (Max) | No disponible | No disponible | 67,5 | Propietaria | API |
| Opus 5.5 (Max) | No disponible | No disponible | 60,9 | Propietaria | API |
| Gemini 4 Argon (Low) | No disponible | No disponible | 49,8 | Propietaria | API |
| GLM-5.3 (Low) | No disponible | No disponible | 39,8 | No disponible | No disponible |
| Kimi K3 (Low) | No disponible | No disponible | 50,4 | No disponible | No disponible |
| DeepSeek V4.1 Flash (Low) | No disponible | No disponible | 47,1 | No disponible | No disponible |

La comparativa relevante en modelos abiertos de biología computacional y genómica no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar entrenado únicamente en inglés, no se recomienda su uso en otros idiomas sin evaluación previa. No se detallan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir anotaciones o predicciones plausibles pero incorrectas; sus resultados biológicos deben validarse experimentalmente o cruzarse con bases de datos curadas.
- Limitaciones de contexto: 40.960 tokens pueden resultar insuficientes para ciertos análisis documentales extensos; además, en cuantización de 4 bits el KV cache consume recursos considerables, lo que puede obligar a reducir la ventana en GPUs modestas.
- Rendimiento desigual: en benchmarks como splice sites (29,8) o histone marks (34,6) la precisión es baja y no debería usarse como clasificador único en esas tareas.
- Restricciones de licencia: Apache 2.0 sin restricciones de uso comercial, pero las dependencias y el modelo base deben cumplir también sus propios términos (Qwen3-14B bajo Apache 2.0).
- Caveat en producción: la cuantización `IQ4_XS` introduce pérdida frente al modelo base; para aplicaciones clínicas o de investigación rigurosa se recomienda validar contra los resultados del modelo original en safetensors. La cuantización es realizada por un tercero (ggufvault), no por el autor del modelo base.
- Plantilla de chat modificada: la variante embebida incluye el bloque de razonamiento siempre activo, lo que afecta al comportamiento generativo; los desarrolladores deben probar el prompt format antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Carbon-X-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- Repositorio de cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Carbon-X-GGUF
- Linaje Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Autor de las cuantizaciones: https://huggingface.co/ggufvault
- Corpus de calibración bartowski_v6: no disponible como enlace directo en la información proporcionada
