# JuloEco/opsiom-fr-tokenizer

## Resumen

Opsiom es un proyecto educativo de modelo de lenguaje autorregresivo en francés desarrollado por JuloEco, construido íntegramente desde cero: tokenizer, arquitectura, preentrenamiento y ajuste fino conversacional. La idea central no es competir con modelos comerciales, sino recorrer y documentar cada etapa del pipeline de un LLM, incluyendo la infraestructura de entrenamiento sobre GPUs gratuitas (Colab T4, Kaggle T4×2). El repositorio alojado en Hugging Face corresponde al tokenizer francés del proyecto (`opsiom-fr-tokenizer`), aunque la model card describe el conjunto del sistema.

La arquitectura sigue el patrón de los transformers decoder de la familia LLaMA/Qwen, con RMSNorm, RoPE, GQA, SwiGLU, weight tying entre embeddings y cabeza de salida, y KV-cache para generación. El proyecto define cinco presets de tamaño que van desde ~5M hasta ~196,77M de parámetros, con longitudes de contexto que oscilan entre 192 y 512 tokens según el preset. El tokenizer es un BPE byte-level con vocabulario de 16.000 tokens, entrenado sobre párrafos de Wikipedia francesa.

Su relevancia actual es fundamentalmente didáctica y de investigación reproducible: documenta decisiones de dimensionamiento basadas en la regla de Chinchilla (~20 tokens por parámetro), describe el pipeline de datos con pesos por fuente (Wikipedia FR, FineWeb-2 FR, OSCAR-2301, TinyStories-French) y expone abiertamente las limitaciones de los modelos ya entrenados, que en su mayoría están infraentrenados. El preset Opsiom-Large es el primero en respetar el ratio Chinchilla con un corpus de ~3.935 millones de tokens (~7,8 GB de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autorregresivo (RMSNorm, RoPE, GQA, SwiGLU, weight tying, KV-cache) |
| Parametros totales | 5 presets: Micro ~5M, Nano ~15-26M, Small ~45M, Medium ~95M, Large ~196,77M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 192 (Micro), 256 (Nano), 320 (Small), 384 (Medium), 512 (Large) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (fr) |
| Licencia | Unknown (no especificada) |
| Formato de pesos | No disponible (el repositorio contiene el tokenizer, no los pesos) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder autorregresivo con normalización RMSNorm, embeddings posicionales rotatorios (RoPE), atención GQA implementada mediante `scaled_dot_product_attention` (FlashAttention), MLP con SwiGLU y pesos ligados entre `tok_embeddings` y `lm_head`. Toda la configuración está parametrizada en una dataclass `ModelArgs` (`dim`, `n_layers`, `n_heads`, `n_kv_heads`, `max_seq_len`), de modo que cambiar el tamaño del modelo solo requiere modificar esos campos. La generación soporta KV-cache y parámetros de muestreo como temperatura, top-k, top-p y penalización por repetición.

El entrenamiento se divide en dos fases. La fase base (`main.py`) hace preentrenamiento next-token sobre texto francés crudo, mezclando Wikipedia FR (15%), FineWeb-2 FR (70%), OSCAR-2301 (15%, oportunista y sujeto a aceptación de condiciones de acceso) y TinyStories-French integrado una vez en la fase inicial. En la práctica, el último run no pudo cargar OSCAR-2301 y la distribución real quedó en ~26% Wikipedia / ~74% FineWeb-2. Un filtro anti-LaTeX elimina fórmulas crudas de Wikipedia. La fase chat (`train_chat.py`) hace ajuste fino sobre pares pregunta/respuesta usando `jpacifico/French-Alpaca-dataset-Instruct-55K` (hasta ~55K ejemplos filtrados) y `tbboukhari/Alpaca-in-french`. No se mencionan RLHF ni DPO. El tokenizer es BPE byte-level con 16.000 tokens, entrenado sobre una muestra de Wikipedia francesa y cacheado en `fr_bpe_tokenizer.json`; el token especial `<|endoftext|>` actúa como separador de documentos.

## Capacidades

- Generación de texto en francés mediante decodificación autorregresiva con KV-cache.
- Ajuste fino conversacional (fase chat) sobre pares instrucción/respuesta en francés.
- Tokenización byte-level sin tokens fuera de vocabulario (OOV).
- Control de muestreo: temperatura, top-k, top-p y penalización por repetición.
- Capacidad de razonamiento: no documentada de forma específica; el proyecto menciona RAG y razonamiento como exploraciones en curso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al francés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Capacidad de código y matemáticas: no documentada; el filtro anti-LaTeX sugiere que el corpus evita fórmulas matemáticas.

## Casos de uso

- Investigación educativa sobre pipelines de LLM: el proyecto sirve como referencia completa para estudiar tokenización, preentrenamiento y ajuste fino conversacional desde cero, con código reproducible sobre GPUs gratuitas.
- Experimentación con tokenizers franceses compactos: el vocabulario de 16.000 tokens permite estudiar el equilibrio entre tamaño de embeddings y presupuesto de parámetros en modelos pequeños en francés.
- Generación de texto narrativo simple: el preset Nano, entrenado parcialmente con TinyStories-French, es adecuado para experimentos de generación de cuentos cortos y texto de estilo sencillo.
- Reproducción de entrenamientos en Colab/Kaggle: la infraestructura descrita (T4 único o T4×2) permite replicar runs de los presets Micro a Small con recursos gratuitos.
- Estudio de la regla de Chinchilla en modelos pequeños: Opsiom-Large, con ~196,77M de parámetros y un corpus de ~3.935 millones de tokens, permite analizar empíricamente el efecto del ratio tokens/parámetro en la pérdida de preentrenamiento.
- Base para ajuste fino de instrucciones en francés: la fase chat con datasets Alpaca en francés sirve como plantilla para experimentar con fine-tuning conversacional sobre modelos base pequeños.
- Análisis de calidad de corpus web filtrado: la mezcla ponderada de FineWeb-2, Wikipedia y OSCAR permite estudiar el impacto de la composición del dataset en modelos de baja escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los presets (5M a ~196,77M de parámetros), la inferencia en fp32 o fp16 cabría holgadamente en GPUs de consumo, pero no se aportan cifras concretas.
- GPU recomendadas: el proyecto está diseñado para Colab T4 y Kaggle T4×2 durante el entrenamiento; no se especifican GPUs recomendadas para inferencia.
- Cabe en GPU de consumo: previsiblemente sí para todos los presets, dado su reducido número de parámetros, aunque no se documenta.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el proyecto usa scripts propios (`main.py`, `train_chat.py`) y un tokenizer cacheado en JSON.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Opsiom (presets) | ~5M a ~196,77M | 192 a 512 | Unknown | Repositorio Hugging Face (tokenizer); pesos no confirmados |
| TinyLlama | ~1,1B | 2048 | Apache 2.0 | Pesos públicos en Hugging Face |
| SmolLM (135M) | ~135M | 2048 | Apache 2.0 | Pesos públicos en Hugging Face |
| GPT-2 small | ~124M | 1024 | MIT | Pesos públicos |

La comparación es orientativa: Opsiom se distingue por ser un proyecto educativo en francés construido desde cero, con contexto muy reducido (máximo 512 tokens) y licencia sin especificar, frente a alternativas consolidadas con pesos públicos, contextos mayores y licencias permisivas. No se dispone de datos de rendimiento comparables para Opsiom.

## Limitaciones y advertencias

- Los presets Micro a Medium están significativamente infraentrenados respecto al ratio Chinchilla; la model card indica que Nano vio ~5-6M tokens frente a los ~515M necesarios.
- El preset Large es el primero en respetar Chinchilla, pero la model card advierte que respetar el ratio no garantiza buen comportamiento conversacional, que depende del volumen y calidad del ajuste fino chat.
- El contexto máximo es muy reducido (192 a 512 tokens), lo que limita conversaciones multi-turno y documentos largos.
- El modelo está orientado exclusivamente al francés; no se documentan capacidades multilingües.
- La licencia figura como "unknown", lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- La distribución real del corpus puede diferir de la planificada (OSCAR-2301 no se cargó en el último run), lo que afecta a la diversidad de datos.
- No hay resultados de benchmarks publicados, por lo que no es posible evaluar su calidad objetiva frente a alternativas.
- El repositorio alojado contiene el tokenizer, no los pesos del modelo; la disponibilidad de los pesos no está confirmada en la información proporcionada.
- Riesgo de alucinación y sesgos: no documentado, pero esperable en modelos pequeños entrenados sobre corpus web filtrado.

## Enlaces

- Hugging Face: https://huggingface.co/JuloEco/opsiom-fr-tokenizer
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
