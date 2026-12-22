# klyce-ai/Clyx-A100M-Base

## Resumen

Clyx-A100M-Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso, decoder-only, desarrollado por Klyce AI y entrenado completamente desde cero, incluido su propio tokenizador Byte-Level BPE de 32.768 tokens. Cuenta con unos 270,6 millones de parámetros totales, de los cuales aproximadamente 100,8 millones están activos por token (37,2 %) gracias a un enrutamiento top-2 sobre 8 expertos por capa.

El modelo emplea la arquitectura Mixtral (`MixtralForCausalLM`) con RoPE, RMSNorm, expertos SwiGLU y atención con GQA (12 cabezas de consulta y 4 de clave-valor), con una longitud de contexto de 2.048 tokens y 12 capas. Se distribuye en safetensors (bfloat16) y en cuantizaciones GGUF Q8_0 y Q4_K_M, además de plantillas para Ollama, lo que facilita su ejecución local en CPU o GPU de gama media.

Su relevancia radica en ser un modelo base pequeño y de licencia Apache 2.0 pensado como punto de partida para fine-tuning e investigación en arquitecturas MoE de bajo coste computacional. No está orientado al chat directo: para conversación, el autor remite a la variante instruida Clyx-A100M-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtral Sparse MoE decoder-only (`MixtralForCausalLM`: RoPE, RMSNorm, expertos SwiGLU, GQA) |
| Parametros totales | 270.625.536 (~270,6M, embeddings atados) |
| Parametros activos | 100.756.224 (~100,8M, 37,2 % activos por token) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0, Q4_K_M) y plantillas Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixtral de MoE disperso: 12 capas, tamaño oculto de 768, 8 expertos por capa con enrutamiento top-2 y tamaño intermedio de experto (FFN) de 1.024. La atención usa 12 cabezas de consulta y 4 de clave-valor (GQA 3:1, `head_dim=64`). El vocabulario es de 32.768 tokens mediante un tokenizador Byte-Level BPE entrenado desde cero por el autor. Los embeddings están atados.

El preentrenamiento se realizó sobre 1.379,1 millones de tokens con una mezcla de datos compuesta por un 55 % de `HuggingFaceFW/fineweb-edu` (sample-10BT), un 35 % de `HuggingFaceTB/smollm-corpus` (cosmopedia-v2) y un 10 % de `wikimedia/wikipedia` (20231101.en). El entrenamiento se llevó a cabo en NVIDIA A100-SXM4-40GB en precisión bfloat16. La pérdida de validación final fue de 3,1571 y la perplejidad de 23,5. No se indica en la información disponible si hubo fases de RLHF o DPO; el modelo es un base model preentrenado.

## Capacidades

- Generación de texto autoregresiva en ingles como modelo base de completado.
- Razonamiento y conocimiento general limitados por su tamaño (~100,8M parámetros activos) y su presupuesto de entrenamiento compacto.
- Capacidad de código y matemáticas básicas derivada de la mezcla de datos (fineweb-edu, cosmopedia-v2), sin benchmarks publicados que lo confirmen.
- No incluye soporte de tool calling ni function calling de forma nativa (es un modelo base, no instruido).
- No soporta agentes ni razonamiento multi-paso de forma nativa; requeriría fine-tuning.
- Capacidades multilingues: solo ingles segun los metadatos disponibles.
- Sin capacidades de visión, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Fine-tuning supervisado para tareas de dominio especifico: al ser un base model Apache 2.0 con 100,8M parámetros activos, es adecuado para ajustar sobre datasets propios en una sola GPU de gama media.
- Investigación en arquitecturas MoE: permite estudiar el comportamiento del enrutamiento top-2, el balanceo de carga entre expertos y la relación entre parámetros activos y totales en un modelo pequeño.
- Experimentos de destilación y comparación de tokenizadores: su tokenizador BPE propio de 32.768 tokens entrenado desde cero sirve como caso de estudio frente a tokenizadores estándar.
- Inferencia local en CPU o dispositivos de borde: las cuantizaciones GGUF Q4_K_M (165,2 MB) y Q8_0 (275,6 MB) permiten ejecutarlo con llama.cpp u Ollama en equipos sin GPU.
- Generación de texto de completado en pipelines de prototipado: con 2.048 tokens de contexto, puede usarse para autocompletado de parrafos o generacion de texto corto en demos y pruebas.
- Base para modelos especializados en un idioma o dominio: partir de un checkpoint preentrenado reduce el coste frente a entrenar desde cero cuando se dispone de un corpus pequeno.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de Q4_K_M frente a Q8_0 y bfloat16 en perplejidad y latencia en un MoE pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento reportados en la model card son la pérdida de validación final (3,1571) y la perplejidad (23,5) sobre el conjunto de validación del preentrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,52 GB para los pesos (516,2 MB), con overhead adicional de activaciones y caché KV; en la práctica cabe en cualquier GPU con 2-4 GB de VRAM.
- GGUF Q8_0: 275,6 MB de pesos; GGUF Q4_K_M: 165,2 MB de pesos, aptos para CPU y dispositivos de borde.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada para bfloat16; el modelo se entrenó en NVIDIA A100-SXM4-40GB, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer y en CPU: si, con margen amplio en ambos casos.
- Opciones de despliegue: Hugging Face `transformers`, `llama.cpp`, Ollama (con los Modelfiles incluidos o directamente desde Hugging Face con `ollama run hf.co/klyce-ai/Clyx-A100M-Base:Q4_K_M`), y text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clyx-A100M-Base | ~270,6M / ~100,8M | 2.048 | MoE Mixtral (8 expertos, top-2) | Apache 2.0 | Hugging Face (safetensors, GGUF, Ollama) |
| SmolLM2-135M | ~135M (denso) | no disponible en esta ficha | Transformer denso | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | ~0,5B (denso) | no disponible en esta ficha | Transformer denso | Apache 2.0 | Hugging Face |

Nota: los datos de SmolLM2-135M y Qwen2.5-0.5B se incluyen solo como referencia de categoria; no se dispone en la informacion proporcionada de sus cifras de contexto ni de benchmarks comparativos con Clyx-A100M-Base.

## Limitaciones y advertencias

- Es un modelo base de completado, no un asistente conversacional; no responde de forma fiable a instrucciones sin fine-tuning previo.
- Riesgo elevado de alucinacion y de texto incoherente por su tamano reducido (~100,8M parámetros activos) y su presupuesto de entrenamiento compacto.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos heredados de los datasets de preentrenamiento (fineweb-edu, smollm-corpus, Wikipedia en ingles).
- Licencia Apache 2.0: permite uso comercial, pero el modelo no incluye garantias de calidad para produccion.
- No dispone de soporte nativo de tool calling, agentes ni modo de razonamiento; cualquier capacidad de ese tipo exigiria fine-tuning adicional.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia publica de su rendimiento en tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klyce-ai/Clyx-A100M-Base
- Variante instruida: https://huggingface.co/klyce-ai/Clyx-A100M-Instruct
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
