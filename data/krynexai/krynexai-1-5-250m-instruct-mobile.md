# KrynexAI/KrynexAI-1.5-250M-Instruct-Mobile

## Resumen

KrynexAI 1.5 250M Instruct Mobile es una distribución cuantizada y espejo del modelo base SupraLabs/Supra2.1-Ultra, publicada por KrynexAI (KrynexLabs) bajo licencia Apache 2.0. Se trata de un modelo de lenguaje causal de arquitectura Llama con 229.688.064 parámetros reales (etiquetado comercialmente como 250M), orientado a inferencia en dispositivos locales y entornos edge. El autor indica explícitamente que no ha entrenado el modelo: los safetensors originales pertenecen a SupraLabs y el repositorio añade ficheros de cuantización GGUF para facilitar el despliegue.

El modelo emplea una arquitectura transformer causal clásica con 32 capas, dimensión oculta de 768, MLP SwiGLU con tamaño intermedio 1920, 12 cabezas de atención con dimensión 64 y GQA con 4 cabezas KV. El vocabulario es de 49.152 tokens, el contexto máximo de 2.048 tokens y el entrenamiento reportado por SupraLabs asciende a aproximadamente 40,4B tokens sobre datasets como FineWeb-Edu, DCLM-Baseline y FineMath. El modelo base se entrenó en una única A100 SXM.

Su relevancia práctica reside en la combinación de tamaño reducido, licencia permisiva y disponibilidad en safetensors más GGUF, lo que permite ejecutarlo en CPU, móviles y GPUs de consumo. No obstante, las métricas publicadas (20,64 en el Open SLM Leaderboard II, 37,18 de accuracy normalizada en HellaSwag) sitúan su rendimiento por debajo o cerca del azar en múltiples tareas, por lo que debe evaluarse antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (SwiGLU, GQA, RoPE) |
| Parámetros totales | 229.688.064 (etiquetado como 250M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | GGUF (archivos publicados en el repo); bfloat16 en safetensors; ONNX anunciado sin fecha |
| Idiomas soportados | Inglés (en), francés (fr), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Capas | 32 |
| Dimensión oculta | 768 |
| Tamaño intermedio MLP | 1.920 |
| Cabezas de atención | 12 (dimensión por cabeza 64) |
| Cabezas KV (GQA) | 4 |
| Vocabulario | 49.152 tokens |
| RoPE theta | 10.000 |
| Activación | SiLU (SwiGLU) |
| Embeddings compartidos (tied) | Sí |
| Precisión original | bfloat16 |
| Tokens de entrenamiento vistos | ~40,4B |
| Modelo base | SupraLabs/Supra2.1-Ultra |
| Añadido por KrynexAI | Cuantizaciones GGUF y espejo del repo original |
| Tamaño del repositorio | 2,4 GB |
| Pipeline de Hugging Face | text-generation |
| Compatible con TGI y endpoints | Sí (tags text-generation-inference, endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Llama con 32 capas, dimensión oculta 768, MLP SwiGLU de tamaño intermedio 1920 y atención multi-cabeza de 12 cabezas con GQA y 4 cabezas KV. Emplea RoPE con theta 10.000, embeddings atados (tied) entre entrada y salida y un vocabulario de 49.152 tokens. No es un modelo MoE ni híbrido SSM: se trata de la arquitectura Llama estándar en tamaño pequeño (250M nominales, 229,7M reales). La ventana de contexto declarada es de 2.048 tokens.

Según la model card, el entrenamiento corresponde íntegramente al modelo base SupraLabs/Supra2.1-Ultra, que vio aproximadamente 40,4B tokens usando los datasets FineWeb-Edu, DCLM-Baseline y FineMath. El entrenamiento se realizó en una única A100 SXM. La model card no especifica si hubo fases de RLHF, DPO, SFT ni detalles del algoritmo de decodificación. El repositorio de KrynexAI no añade entrenamiento: replica los safetensors originales y añade ficheros GGUF de cuantización, además de anunciar de forma pública ("ONNX soon") conversiones ONNX sin fecha ni detalle técnico.

Una advertencia relevante: la model card se contradice a sí misma. La cabecera afirma que es un "llm" y "chat" y que 250M es el tamaño de referencia, mientras que la sección "Base Model" aclara que el repositorio no es un modelo nuevo, sino un cuantizado y espejo del original. Cualquier decisión técnica debe basarse en el modelo base Supra2.1-Ultra.

## Capacidades

- Generación de texto causal en inglés, francés y chino según la metadata de idiomas declarada.
- Generación de conversaciones multi-turno (pipeline_tag text-generation, tag conversational en el Hub).
- Modelo de chat/instructivo orientado a dispositivos locales y edge (tags on-device, edge-ai, local, eco).
- Compatible con TGI y con endpoints de Hugging Face (tags text-generation-inference, endpoints_compatible).
- Compatible con librería transformers y con lectores GGUF (llama.cpp y similares) para despliegue en CPU/GPU/edge.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, matemáticas avanzadas ni modo de razonamiento extendido.
- No se documenta soporte de etiquetas think ni modo de pensamiento explícito.

## Casos de uso

- Autocompletado y generación de texto en aplicaciones móviles o de escritorio: el modelo cabe en bfloat16 en ~0,5 GB y en GGUF Q4 en un rango mucho menor, por lo que puede embeberse en una app local sin enviar datos a la nube; el contexto de 2.048 tokens limita las peticiones a prompts cortos.
- Chatbots embebidos de ámbito acotado (soporte interno, clasificación de consultas frecuentes, asistentes de formulario) con prompts guiados y el modelo como generador principal, siempre con validación humana en las respuestas.
- Generación asistida de plantillas, correos y resúmenes cortos en inglés/francés/chino para usuarios multilingües en dispositivos sin GPU dedicada.
- Componente de bajo coste en pipelines de anonimización textual, etiquetado de claves o normalización de texto donde la precisión solo requiera un modelo de respaldo.
- Ensayo y benchmarking de pipelines de inferencia (vLLM y llama.cpp) en hardware de consumo: por su tamaño, es útil como modelo de referencia para medir latencia y throughput antes de subir a modelos mayores.
- Investigación y docencia sobre cuantización y despliegue edge: el repositorio sirve como ejemplo de cuantización GGUF de un modelo base con licencia Apache 2.0 y como caso de estudio de las advertencias de model cards de terceros.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo (0-shot, sin etiquetar versión de harness):

| Benchmark | Shots | Accuracy | Accuracy normalizada | Azar |
|---|---:|---:|---:|---:|
| HellaSwag | 0 | 31,64 | 37,18 | 25,0 |
| PIQA | 0 | 65,78 | 64,91 | 50,0 |
| ARC-Easy | 0 | 57,11 | 50,46 | 25,0 |
| ARC-Challenge | 0 | 25,00 | 26,28 | 25,0 |
| Arithmark-v3 | 0 | 38,00 | 38,20 | No disponible |
| Open SLM Leaderboard II | - | 20,64 | - | - |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. Los resultados de ARC-Challenge (26,28 de accuracy normalizada, frente a 25 de azar) indican un rendimiento prácticamente aleatorio en razonamiento complejo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,46 GB solo para pesos (229,7M × 2 bytes), más KV cache y buffers; cabe con holgura en cualquier GPU de consumo.
- VRAM estimada en GGUF: dependiendo de la cuantización (no se publican nombres de archivo ni cuantizaciones concretas), el rango esperado es desde menos de 200 MB en 4-bit hasta ~500 MB en 8-bit. No se detallan los ficheros publicados.
- GPU recomendadas: no se requieren GPU. Funciona en CPU y móvil. Para uso acelerado, sirve cualquier GPU moderna (RTX 3060, RTX 4070, RTX 4090, L4, A10, A100, H100). Incluso una iGPU de portátil es viable.
- Cabe en GPU de consumo: sí, sin problema para CUDA, ROCm y Metal.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp, Ollama y cualquier runtime GGUF, TGI (tags de compatibilidad) y endpoints de Hugging Face. vLLM compatible en principio por arquitectura Llama, sin confirmación oficial.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

No se dispone de datos fiables de otros modelos de 250M equivalentes dentro de la información proporcionada. Comparativa cualitativa con el modelo base y referencias de tamaño:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI 1.5 250M Instruct Mobile | 229,7M | 2.048 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| SupraLabs/Supra2.1-Ultra (base) | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de ~250-300M (SmolLM, Qwen2.5-0.5B, etc.) | No disponible en la información | No disponible | No disponible | No disponible |

No se han publicado comparativas directas contra modelos de la misma categoría en la información disponible. Cualquier comparación con creces debe hacerse contra SupraLabs/Supra2.1-Ultra, dado que el modelo base es el origen real del repositorio.

## Limitaciones y advertencias

- El autor indica de forma explícita que el repositorio no es un modelo nuevo, sino una cuantización y espejo del modelo SupraLabs/Supra2.1-Ultra. Si Supra2.1-Ultra se actualiza o retira, este espejo no incorpora los cambios.
- Las métricas publicadas son muy bajas en tareas de razonamiento: ARC-Challenge 25,00 de accuracy (azar), HellaSwag 37,18 normalizado, y 20,64 en el Open SLM Leaderboard II. El riesgo de respuestas incorrectas o incoherentes es alto.
- Riesgo elevado de alucinación: el modelo tiene 229,7M de parámetros y ~40,4B tokens de entrenamiento; por escala, no puede almacenar conocimiento factual sólido ni razonar de forma fiable.
- Ventana de contexto de solo 2.048 tokens: insuficiente para chat largo, documentos extensos o generación de código con trazabilidad; no es apto para tareas de agente con múltiples pasos y herramientas.
- Idiomas limitados a inglés, francés y chino. No hay soporte declarado de español; la calidad en español no está documentada.
- La model card contiene contradicciones internas (se presenta como instruct y como espejo cuantizado en secciones distintas, y la cabecera enseña 250M como tamaño de referencia). Esto dificulta la reproducibilidad y la fecha de publicación (27-12-2026) y las descargas (0) no permiten validar si es un lanzamiento reciente o un espejo recién creado.
- No se documenta si el modelo base se sometió a RLHF, DPO o SFT. El comportamiento "chat" no está respaldado por detalles de entrenamiento en la información disponible.
- Aunque la licencia es Apache 2.0 (permite uso comercial y modificación), conviene verificar los términos del modelo base Supra2.1-Ultra antes de usarlo en producto; no se aportan datos de su licencia en esta ficha.
- No se documenta el contenido de las cuantizaciones GGUF (no se listan archivos concretos ni niveles de compresión), por lo que la reproducibilidad del despliegue queda en manos del usuario.
- La model card incluye un aviso del autor sobre entrenamiento en una sola A100 SXM que conviene interpretar como dato del modelo base, no de KrynexAI.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/KrynexAI/KrynexAI-1.5-250M-Instruct-Mobile
- Modelo base SupraLabs/Supra2.1-Ultra: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-Baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Licencia Apache 2.0 (referencia): https://www.apache.org/licenses/LICENSE-2.0
