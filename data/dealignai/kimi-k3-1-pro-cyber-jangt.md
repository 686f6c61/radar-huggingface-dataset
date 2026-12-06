# dealignai/Kimi-K3.1-Pro-CYBER-JANGT

## Resumen

Kimi-K3.1-Pro-CYBER-JANGT es una distribucion cuantizada y "descensurada" (uncensored) del modelo multimodal Kimi-K3.1-Pro de Moonshot AI, publicada por dealignai. Se trata de un Mixture-of-Experts (MoE) multimodal con vision (encoder MoonViT-V2), razonamiento extendido y soporte de tool calling, empaquetado en un formato propietario denominado JANGT (Pure Ragged) que ocupa 405,93 GB. El modelo base es moonshotai/Kimi-K3.1-Pro, sobre el que dealignai aplica su propia licencia comunitaria (dealignai-community-v0.3) y elimina restricciones de contenido.

Con 141.754.080.000 parametros totales (dato de safetensors) y 93 capas segun la model card, el modelo esta disenado para servir contexto de hasta 1M tokens mediante atencion sin duplicacion de KV (KDA + DSA). Incluye un drafter especulativo DFlash2 empaquetado para acelerar la decodificacion, y modos de razonamiento extendido (low, high, max; por defecto max).

Su relevancia actual reside en dos frentes: por un lado, es una de las primeras distribuciones publicas que documenta un runtime nativo para 4x NVIDIA DGX Spark (GB10, SM12.1a) con servidor compatible con las APIs de OpenAI y Anthropic; por otro, ejemplifica la tendencia de derivados comunitarios "sin censura" de modelos frontera, con implicaciones relevantes de licencia y seguridad para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Kimi K3.1 Pro) con encoder de vision MoonViT-V2, atencion KDA + DSA (zero-duplication context) |
| Parametros totales | 141.754.080.000 (141,75 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.320 tokens (1M) segun la model card |
| Tipos de cuantizacion | Formato propietario JANGT "Pure Ragged" (405,93 GB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, zh |
| Licencia | dealignai-community-v0.3 (licencia "other", no estandar) |
| Formato de pesos | safetensors + contenedor propietario .k3w (JANGT); drafter DFlash2 empaquetado |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal de 93 capas con un encoder de vision nativo MoonViT-V2 en BF16. La model card menciona dos mecanismos de atencion: KDA y DSA (descritos como "zero-duplication context"), orientados a mantener contexto de 1M tokens sin duplicar paginas KV. Incorpora un drafter especulativo DFlash2 empaquetado en el directorio `dflash2/`, que permite decodificacion especulativa con K=6 y 4,57-5,04 tokens emitidos por paso segun las mediciones del autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card del derivado no documenta el proceso de entrenamiento original de Kimi-K3.1-Pro; solo describe el empaquetado, el runtime y los modos de razonamiento (low/high/max). El autor declara que el modelo es "uncensored", lo que implica una modificacion del comportamiento del modelo base cuyos detalles tecnicos no se especifican.

## Capacidades

- Generacion de texto y razonamiento extendido con modos de esfuerzo low, high y max (por defecto max).
- Razonamiento multimodal: entrada image-text-to-text mediante el encoder MoonViT-V2.
- Tool calling / function calling, con `tool_choice` en modos auto, required y funcion forzada.
- Soporte de agentes multi-paso y APIs compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`, `/v1/messages/count_tokens`).
- Generacion de codigo (la model card documenta pruebas en TypeScript y refactorizacion de codigo).
- Matematicas y logica (pruebas de razonamiento con effort max).
- Capacidades multilingues limitadas a ingles y chino.
- Modo "uncensored": el autor declara la eliminacion de restricciones de contenido del modelo base.
- Contexto largo de hasta 1M tokens con recuperacion exacta en pruebas needle-in-a-haystack a 21,8K tokens.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto y prefix caching (TTFT de 4,75 ms en cache hit completo), el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar.
- Generacion y refactorizacion de codigo en produccion: el soporte de tool calling y la compatibilidad con las APIs de OpenAI y Anthropic permiten integrarlo en pipelines de CI/CD y en herramientas como Claude Code, Cursor o Cline.
- Analisis de documentos largos con vision: la combinacion de MoonViT-V2 y contexto de 1M tokens permite procesar informes, contratos o manuales con imagenes y tablas en una sola pasada.
- Agentes autonomos multi-paso: los modos de razonamiento extendido y el tool calling forzado (`tool_choice = "required"`) lo hacen adecuado para orquestacion de tareas con verificacion intermedia.
- Investigacion sobre alineacion y seguridad: al ser una variante "uncensored" de un modelo frontera, sirve para estudiar comportamientos sin filtros y evaluar riesgos de modelos abiertos.
- Despliegue en infraestructura propia de gama alta: el runtime documentado para 4x DGX Spark permite servir el modelo completo en un cluster pequeno sin dependencia de vLLM, SGLang o PyTorch.
- Recuperacion de informacion en corpus masivos: la prueba needle-in-a-haystack a 21,8K tokens con 100% de acierto respalda su uso en RAG de gran escala.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones de rendimiento del runtime del autor sobre 4x DGX Spark (GB10, SM12.1a):

| Metrica | Resultado |
|---|---|
| Carga de pesos O_DIRECT NVMe (366,89 GiB) | 42,22-42,37 GB/s; 9,45 s max |
| Arranque en frio del cluster (RDMA + pesos + KV 1M) | 13,64 s (15,55 s con MoonViT-V2) |
| Prefix cache 2.048/2.048 (hit completo) | 431.172 tok/s efectivos; TTFT 4,75 ms |
| Prefill en frio 512 tokens | 427,4 tok/s; 1,20 s |
| Prefill en frio 16.384 tokens | 504,5 tok/s; 32,47 s |
| Prefill en frio 100.000 tokens | 464,6 tok/s; 215,25 s |
| Prefill acumulado 0 a 1M tokens | 350,2 tok/s; 2.993,30 s |
| Generacion B=1 con DFlash2 (K=6) | 41,86-46,13 tok/s; 109,2 ms/paso |
| Generacion HTTP SSE con reasoning max | 33,58 tok/s |
| Generacion HTTP SSE razonamiento extendido (effort high, T=0,6) | 27,51 tok/s |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el bundle completo ocupa 405,93 GB (366,89 GiB de pesos cargados); el contenedor .k3w empaquetado es de 91,72 GiB por Spark en el despliegue de 4 nodos.
- Configuracion de referencia: 4x NVIDIA DGX Spark (GB10, SM12.1a, 128 GB de LPDDR5X-8533 unificada cada uno) conectados por anillo dual-200GbE ConnectX-7 RoCEv2 sin switch.
- GPU consumer: no cabe en ninguna GPU consumer individual; requiere un cluster multi-nodo o GPUs de centro de datos con memoria agregada superior a 400 GB.
- Opciones de despliegue: runtime nativo propio (`k3spark`, binarios C++20/CUDA 13/ibverbs/Rust) documentado en el repositorio de GitHub del autor; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: segun las mediciones del autor, 41,86-46,13 tok/s en B=1 con DFlash2 y TTFT de 4,75 ms en cache hit completo; el prefill en frio ronda los 350-600 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-CYBER-JANGT (este) | 141,75 B (MoE) | 1M | dealignai-community-v0.3 | Hugging Face, runtime propio |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible en esta ficha | no disponible | licencia del modelo base | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada; los datos del modelo base y de alternativas equivalentes no estan disponibles.

## Limitaciones y advertencias

- Licencia no estandar: dealignai-community-v0.3 es una licencia "other" con condiciones propias; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El autor exige atribucion a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados.
- Modelo "uncensored": la eliminacion de restricciones de contenido incrementa el riesgo de generar material danino, ofensivo o ilegal; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni benchmarks academicos que permitan cuantificarlo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El formato JANGT y el runtime `k3spark` son propietarios y solo estan documentados para 4x DGX Spark; no hay soporte documentado para vLLM, llama.cpp u otros motores estandar.
- El modelo base es Kimi-K3.1-Pro de Moonshot AI; las obligaciones de la licencia original pueden seguir aplicando en cascada.
- Requisitos de hardware extremos (mas de 400 GB de pesos) que lo excluyen de cualquier despliegue en GPU consumer.
- Las cifras de rendimiento proceden exclusivamente del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dealignai/Kimi-K3.1-Pro-CYBER-JANGT
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio del runtime 4x DGX Spark: https://github.com/jjang-ai/kimi-k3.1-dealign-dgx-spark
- Perfil del autor en X: https://x.com/dealignai
