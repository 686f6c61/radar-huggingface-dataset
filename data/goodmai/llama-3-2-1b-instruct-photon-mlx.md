# goodmai/Llama-3.2-1B-Instruct-PHOTON-MLX

## Resumen

Llama-3.2-1B-Instruct-PHOTON-MLX es una prueba de concepto publicada por el usuario goodmai que convierte el modelo denso Llama-3.2-1B-Instruct (en la variante de unsloth) en una arquitectura PHOTON de transformer jerarquico autoregresivo de dos niveles. El objetivo es demostrar que se pueden reorganizar los 16 bloques del transformer donante en pilas de encoder y decoder anidadas (4 capas por pila), anadiendo mecanismos de chunking y conversion Conv1D, sin duplicar ni anadir parametros: los pesos completos siguen siendo 1.548.836.864 (aproximadamente 1,55 mil millones).

El modelo se distribuye en formato MLX safetensors para Apple Silicon (3,1 GB de repositorio) y se entrena en dos fases mediante destilacion KL desde el modelo original, combinada con reconstruccion latente recursiva. Es relevante como experimento de investigacion sobre arquitecturas jerarquicas y upcycling de modelos densos, no como sustituto listo para produccion del Llama-3.2-1B-Instruct original: las generaciones de ejemplo publicadas en la model card muestran degradacion severa del lenguaje.

La ficha refleja exclusivamente los datos disponibles en el repositorio y la model card. No hay informacion sobre benchmarks estandar, idiomas declarados ni resultados comparativos con modelos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTON: transformer jerarquico autoregresivo de 2 niveles (`chunker_type: linear`, `converter_type: conv1d`, `decoding_mode: hier_gen`) |
| Parametros totales | 1.548.836.864 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso; `tie_word_embeddings: true`) |
| Longitud de contexto | No disponible (entrenamiento con `seq_len=512` empaquetado) |
| Tipos de cuantizacion | No disponible (solo pesos MLX safetensors sin cuantizar publicados) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura redefine el transformer estandar en dos niveles (`levels: 2`) con `chunk_factors: [4, 4]` y `conditioning_lengths: [2, 2]`. Cada nivel dispone de un encoder y un decoder de 4 capas, de modo que los 16 bloques del Llama-3.2-1B donante se reparten 1:1 sin duplicacion. Las dimensiones internas se mantienen respecto al modelo original: `hidden_dim: 2048`, `intermediate_dim: 8192`, `num_heads: 32`, `num_kv_heads: 8` (GQA) y `head_dim: 64`. Los embeddings de entrada y salida estan atados (`tie_word_embeddings: true`) y el entrenamiento incorpora un termino de reconstruccion recursiva con `recursive_loss_alpha: 0.3`.

El entrenamiento combina datos de `HuggingFaceFW/fineweb-edu` (`sample-10BT`, 70%) y `HuggingFaceH4/ultrachat_200k` (30%), empaquetados a `seq_len=512` con un lote efectivo de 8.192 tokens por paso. La fase 1 (200 pasos) alinea los puentes (`chunker`, `converter`, `start_latent`, normas de pila y `encoder_embed_tokens`) con los bloques del transformer congelados. La fase 2 (800 pasos) aplica LoRA (`r=128`, `alpha=256.0`) sobre los 16 bloques mas los puentes, RMSNorms y embeddings, con la perdida `0.3 * CE + 0.7 * KL(student || teacher) + 0.3 * rec_cosine_distance`. Los adaptadores se fusionan en los pesos estandar de `PHOTONModel` de MLX.

Los resultados de evaluacion en 48 secuencias de 512 tokens (24.576 tokens de validacion) muestran la evolucion: el profesor Llama-3.2-1B-Instruct alcanza CE 2.5450 y PPL 12,74; el PHOTON inicial tiene CE 13,2909, PPL 591805,27 y KL 11,0764; tras la destilacion, el PHOTON final llega a CE 5,4365, PPL 229,63 y KL 3,2492, con perdida de reconstruccion de 0,0601. La brecha frente al profesor sigue siendo amplia.

## Capacidades

- Generacion de texto autoregresiva en modo jerarquico (`hier_gen` con streaming), segun la configuracion.
- Capacidad conversacional nominal: hereda la etiqueta `conversational` del modelo base, pero las muestras publicadas no muestran coherencia conversacional.
- Capacidad de completar texto con correlacion local debil, aunque con repeticiones y colapso de coherencia en prompts largos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre upcycling de transformers densos: el modelo sirve como referencia reproducible para estudiar como reorganizar capas en arquitecturas jerarquicas sin anadir parametros y medir la perdida de calidad mediante KL y PPL frente al profesor.
- Experimentos de destilacion KL con LoRA y reconstruccion latente recursiva: los scripts y pesos publicados permiten replicar las dos fases (200 + 800 pasos) y analizar el efecto de `recursive_loss_alpha` y de los `chunk_factors`.
- Prototipado en Apple Silicon con MLX: el formato safetensors MLX encaja directamente en el stack de MLX y en el servidor Basalt (`basalt serve --model goodmai/Llama-3.2-1B-Instruct-PHOTON-MLX --rest`), util para validar tuberias de inferencia local en Macs con arquitectura ARM.
- Evaluacion de decodificacion jerarquica (`hier_gen`): permite medir el compromiso entre velocidad de muestreo por niveles y fidelidad respecto a una decodificacion plana, util en laboratorios de eficiencia computacional.
- Pruebas de integracion de APIs locales: Basalt expone endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`), de modo que el modelo puede usarse como conector de pruebas en pipelines de agentes antes de sustituirlo por un modelo productivo.
- Ensenanza de arquitecturas jerarquicas: la configuracion explicita (`levels`, `conditioning_lengths`, `converter_type`) estructura los conceptos de chunking, conversion y latentes condicionantes en un caso real y pequeno.
- No se recomienda para atencion al cliente, generacion de codigo, analisis documental ni tareas de produccion: las muestras publicadas (repeticiones tipo "carbon carbon carbon", "air air air air", salida de codigo incoherente) evidencian que el modelo no conserva la calidad instructiva del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos son las metricas de validacion de la model card:

| Modelo / etapa | Val CE | Val PPL | Val KL | Val Rec Loss |
|---|---:|---:|---:|---:|
| Profesor (`Llama-3.2-1B-Instruct`) | 2,5450 | 12,74 | — | — |
| PHOTON inicial (upcycled) | 13,2909 | 591805,27 | 11,0764 | 0,3817 |
| PHOTON destilado (final) | 5,4365 | 229,63 | 3,2492 | 0,0601 |

La evaluacion se realizo sobre 48 secuencias de 512 tokens (24.576 tokens). El PPL final es aproximadamente 18 veces mayor que el del profesor, por lo que el modelo es funcional como prueba de concepto pero no competitivo en generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB para los pesos publicados en BF16/FP16 safetensors MLX; unos 0,8-1,5 GB si se cuantizara a 8 o 4 bits (cuantizacion no verificada en el repositorio).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) porque el repositorio es MLX y encaja de forma nativa en el framework de Apple; no es un formato CUDA directo.
- Cabe en GPU consumer: si, en Macs Apple Silicon con al menos 8 GB de memoria unificada (dado el tamano del repositorio de 3,1 GB).
- Opciones de despliegue: Basalt (Swift 6.4 / MLX) con `basalt serve --model ... --rest` y soporte `/v1/*`, `/v1/messages` y `--mcp`; inferencia directa con MLX (`mlx` en Python) o con `mlx-lm` si la arquitectura PHOTON esta registrada. No se ha publicado soporte para llama.cpp, Ollama, vLLM o TGI, ya que los pesos estan en formato MLX y la arquitectura no es un Llama estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Llama-3.2-1B-Instruct-PHOTON-MLX | 1,5488347 B | No disponible (entrenado a 512) | Val PPL 229,63; Val KL 3,2492 frente al profesor | Apache-2.0 | Hugging Face (MLX), 69 descargas, 0 likes |
| Llama-3.2-1B-Instruct (Meta) | 1,24 B | No disponible en la informacion | No disponible | Llama 3.2 Community License | Hugging Face / llama.com |
| unsloth/Llama-3.2-1B-Instruct | 1,24 B | No disponible en la informacion | Val CE 2,5450; Val PPL 12,74 (segun la model card) | Llama 3.2 Community License | Hugging Face |
| Modelos ~1B de alternativa (p. ej. Qwen2.5-1.5B-Instruct, Gemma-3-1B, SmolLM2-1.7B) | 1-1,7 B | Entre 8K y 128K segun modelo | No disponible en la informacion | Apache-2.0 / permiso propio | Hugging Face / Ollama / llama.cpp |

La comparativa es limitada: solo se dispone de datos de calidad del modelo base y del PHOTON. Frente al Llama-3.2-1B original, el PHOTON destilado pierde calidad de forma marcada (PPL 229,63 frente a 12,74), pero conserva el tamano de parametros y el formato MLX para Apple Silicon. Su ventaja no es el rendimiento, sino servir como demostracion pedagogica de una arquitectura jerarquica.

## Limitaciones y advertencias

- Degradacion severa de coherencia: las muestras publicadas muestran repeticiones triviales y salida semantica incoherente en prompts de ciencia, chat y codigo. No debe usarse en produccion sin evaluacion adicional y, en su estado actual, no sustituye al modelo base.
- Contexto de entrenamiento corto (512 tokens): el comportamiento fuera de ese rango no esta documentado y previsiblemente se degrada.
- Idiomas declarados: no disponibles en el repositorio, pese a que el modelo base si es multilingue; no hay garantia de conservacion de capacidades en castellano.
- Riesgo de alucinacion elevado debido a la perdida de fidelidad respecto al profesor (KL 3,2492).
- Sesgos: no documentados; dado el dataset de destilacion (fineweb-edu y ultrachat_200k), puede heredar sesgos del modelo base y de los conjuntos de datos, sin filtros publicados.
- Restricciones de licencia: el repositorio PHOTON esta licenciado Apache-2.0, pero el modelo base es Llama 3.2 con Llama 3.2 Community License; hay que comprobar la compatibilidad de la licencia derivada para uso comercial, en especial las clausulas de marca, umbral de usuarios y redistribucion de los pesos base de Meta.
- Soporte no estandar: al no ser un Llama estandar, herramientas como llama.cpp, Ollama, TGI o vLLM no cargaran los pesos directamente; el autor indica que cada repositorio lleva su propia licencia de pesos y que la arquitectura requiere MLX o Basalt.
- Repositorio con muy poca traccion (69 descargas, 0 likes, actualizado en diciembre de 2026) y modelo "proof-of-concept" segun el propio autor.
- Las etiquetas del Hub incluyen `distillation` y `hierarchical-transformer`; no hay informacion sobre evaluacion en tareas instruccionales (chat, tool calling, codigo) que permita descartar un colapso aun mayor de capacidades.
- Requiere Apple Silicon o un entorno MLX compatible; no se documenta ruta de ejecucion en Linux o Windows con GPU NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Llama-3.2-1B-Instruct-PHOTON-MLX
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Repositorio Basalt en GitHub: https://github.com/basalt (segun la model card)
- Release Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- Indice ModelScope de Basalt: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de un clic de Basalt: https://goodmai-run-with-basalt.static.hf.space/
- Conjunto de datos fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Conjunto de datos ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
