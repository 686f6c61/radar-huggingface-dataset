# dealignai/Kimi-K3.1-Pro-CYBER-JANGT

## Resumen

Kimi-K3.1-Pro-CYBER-JANGT es una distribución no oficial del modelo multimodal Kimi K3.1 Pro de Moonshot AI, publicada por dealignai bajo el identificador `dealignai/Kimi-K3.1-Pro-CYBER-JANGT`. Se trata de una conversión cuantizada y reempaquetada del modelo base `moonshotai/Kimi-K3.1-Pro`, orientada a inferencia de gran escala sobre clústeres de 4× NVIDIA DGX Spark (GB10, SM12.1a) mediante un runtime nativo en C++20/CUDA 13 con RDMA sobre ConnectX-7. El repositorio incluye además un encoder de visión MoonViT-V2 en BF16 y un drafter especulativo DFlash2 empaquetado.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con 141.754.080.000 parámetros totales según los safetensors publicados, licencia propia `dealignai-community-v0.3` y acceso restringido mediante aprobación manual. Según la model card, incorpora una ventana de contexto de hasta 1M tokens sin duplicación de KV (KDA + DSA), modo de razonamiento extendido con niveles `low`/`high`/`max` (por defecto `max`), capacidades de tool calling y visión completa.

Su relevancia radica en dos factores: por un lado, demuestra que un modelo de ~142B parámetros puede servirse íntegramente en hardware de consumo profesional (4× DGX Spark con 128 GB de LPDDR5X unificada cada uno) gracias al empaquetado JANGT y al runtime especializado; por otro, la variante "CYBER" y el tag `uncensored` indican un ajuste orientado a eliminar restricciones de seguridad del modelo original, lo que condiciona fuertemente su uso responsable y su encaje legal en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con encoder de visión MoonViT-V2; atención con KDA + DSA (contexto sin duplicación) |
| Parámetros totales | 141.754.080.000 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1.048.320 tokens (1M), según model card |
| Tipos de cuantización | Pure Ragged JANGT (405,93 GB); contenedor `.k3w` O_DIRECT empaquetado a 91,72 GiB por Spark; no se detallan otros formatos (GGUF, AWQ, GPTQ) |
| Idiomas soportados | en, zh |
| Licencia | dealignai-community-v0.3 (acceso manual, 18+) |
| Formato de pesos | safetensors + empaquetado propietario `.k3w`; repo de 411,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Kimi K3.1 Pro de Moonshot AI, un transformer MoE con 93 capas según la model card, que combina atención de contexto largo mediante KDA (mecanismo propietario de atención con caché sin duplicación) y DSA, y un encoder de visión MoonViT-V2 en BF16 para entrada image-text-to-text. El modelo incorpora un modo de razonamiento extendido con tres niveles (`low`, `high`, `max`, por defecto `max`) y un drafter especulativo DFlash2 empaquetado en el directorio `dflash2/` para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias en el modelo base. La contribución específica de dealignai consiste en la cuantización/empaquetado JANGT (Pure Ragged), la integración del runtime multi-DGX Spark y, presumiblemente, un ajuste "CYBER" orientado a eliminar filtros de seguridad, aunque la model card no documenta el proceso de fine-tuning ni los datos empleados para ello. La innovación técnica destacable es el motor de inferencia nativo sin Python, PyTorch, SGLang, vLLM, Docker ni NCCL, con binarios precompilados de ~10,2 MB y arranque en frío de 13,64 s (15,55 s con MoonViT-V2).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento extendido configurable (`low`/`high`/`max`).
- Procesamiento multimodal image-text-to-text mediante el encoder MoonViT-V2 (visión completa).
- Tool calling / function calling con `tool_choice = "auto"`, `"required"` y función forzada.
- Soporte de agentes y flujos multi-turno con contexto de hasta 1M tokens.
- Compatibilidad con APIs OpenAI `/v1/chat/completions` y `/v1/responses` (incluye `previous_response_id`) y Anthropic `/v1/messages` y `/v1/messages/count_tokens`.
- Decodificación especulativa mediante el drafter DFlash2 empaquetado.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Variante "uncensored": el ajuste CYBER elimina presumiblemente restricciones de contenido del modelo base (no documentado en detalle).

## Casos de uso

- Análisis de documentos extensos y contratos: con 1M tokens de contexto y caché de prefijo (431.172 tok/s efectivos en hit completo, TTFT de 4,75 ms), el modelo puede procesar expedientes completos de cientos de miles de tokens en una sola pasada sin truncamiento.
- Asistentes de código integrados en IDE (Claude Code, Cursor, Cline): el runtime expone la API Anthropic `/v1/messages` con soporte de tool calling y razonamiento `max`, lo que permite sustituir el backend de asistentes de programación manteniendo el flujo de trabajo.
- Agentes autónomos multi-paso: la combinación de `tool_choice = "required"`, contexto de 1M y prefix cache hace viable mantener trayectorias largas de agente con historial completo sin recortes.
- Procesamiento de imágenes en pipelines documentales: el encoder MoonViT-V2 permite extraer información de capturas, diagramas o documentos escaneados junto con texto en la misma llamada.
- Búsqueda y recuperación aumentada (RAG) sobre corpus masivos: el prefill en frío sostenido (~350-500 tok/s en el clúster de 4 Sparks) permite indexar y consultar pasajes de hasta 100.000 tokens en 215 s, con recuperación exacta verificada en pruebas needle-in-a-haystack al 100%.
- Investigación en seguridad y red teaming: la variante "uncensored" y el ajuste CYBER la hacen útil para estudiar comportamientos sin filtros, siempre bajo entornos controlados y con las advertencias legales correspondientes.
- Despliegue en infraestructura de borde con DGX Spark: organizaciones con 4× DGX Spark pueden servir el modelo completo en local sin depender de la nube, con arranque en frío de ~14 s y ~9-12 GiB de RAM libre por nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de rendimiento del runtime:

| Métrica | Valor medido | Detalle |
|---|---|---|
| Carga de pesos NVMe O_DIRECT (366,89 GiB) | 42,22–42,37 GB/s | 9,45 s máx. en 4 Sparks |
| Arranque en frío del clúster | 13,64 s (15,55 s con MoonViT-V2) | Listo para servir HTTP |
| Prefix cache hit completo (2.048/2.048) | 431.172 tok/s efectivos | TTFT 4,75 ms, paridad greedy exacta |
| Prefix cache 4.096 + 64 compartido | 7.896,5 tok/s efectivos | TTFT 526,82 ms |
| Prefill en frío (512 tokens) | 427,4 tok/s | 1,20 s, TP=4 + DCP=4 |
| Prefill en frío (2.048 tokens) | 598,9 tok/s | 3,42 s |
| Prefill en frío (8.192 tokens) | 524,2 tok/s | 15,63 s |
| Prefill en frío (32.768 tokens) | 488,9 tok/s | 67,02 s |
| Prefill en frío (100.000 tokens) | 464,6 tok/s | 215,25 s |
| Prefill acumulado 0→1.048.320 tokens | 350,2 tok/s | 2.993,30 s, 0 páginas KV duplicadas |
| Needle-in-a-haystack HTTP 21.832 tokens | 494,0 tok/s prefill | 44,19 s TTFT, 100% recuperación exacta |

## Requisitos de hardware

- VRAM/RAM estimada: el bundle completo ocupa 405,93 GB en disco; el contenedor `.k3w` empaquetado requiere 91,72 GiB por nodo, distribuido en 4× DGX Spark con 128 GB de LPDDR5X-8533 unificada cada uno (~9,1–11,7 GiB libres por Spark tras el arranque).
- GPU recomendadas: exclusivamente 4× NVIDIA DGX Spark (GB10, SM12.1a) según el runtime publicado; no se documenta soporte para A100, H100, RTX 4090 u otras GPU.
- ¿Cabe en GPU de consumo? No en una sola; el despliegue de referencia exige el clúster de 4 Sparks interconectados por dual-200GbE ConnectX-7 RoCEv2 en anillo sin switch.
- Opciones de despliegue: runtime nativo `k3spark`/`k3front` (binarios C++20/CUDA 13/Rust, sin Python, PyTorch, vLLM, SGLang, Docker ni NCCL); compatible a nivel de API con clientes OpenAI y Anthropic. No se documenta soporte para llama.cpp, Ollama, TGI ni vLLM.
- Latencia y throughput: TTFT de 4,75 ms con prefix cache completo; 526,82 ms con prompt compartido de 4.096 tokens; prefill en frío sostenido entre 427 y 599 tok/s según longitud; 350,2 tok/s en el llenado acumulado de 1M tokens. No se proporcionan cifras de decodificación (tok/s de generación) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-CYBER-JANGT (este) | 141,75B | 1M | dealignai-community-v0.3 (manual, 18+) | Gated en HF | Runtime propietario 4× DGX Spark, uncensored |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible | no disponible | no disponible | HF oficial | Modelo original sin cuantizar ni ajuste CYBER |
| Alternativas de ~140B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (tamaño, contexto o tarea) para establecer una comparativa cuantitativa rigurosa. Los datos del modelo base Kimi K3.1 Pro no están incluidos en la documentación consultada más allá de su identificador.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated con aprobación manual; es necesario confirmar mayoría de edad (18+) y aceptar responsabilidad total sobre las salidas.
- Licencia `dealignai-community-v0.3`: no es una licencia open source estándar; las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo `LICENSE` del repositorio.
- Variante "uncensored" y ajuste "CYBER": el modelo está diseñado para eliminar filtros de seguridad, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones de cara al público sin moderación adicional.
- Idiomas limitados a inglés y chino: no se garantiza un rendimiento fiable en castellano u otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo LLM, puede generar información incorrecta con aparente seguridad.
- Hardware muy específico: el runtime publicado solo soporta 4× DGX Spark; no hay soporte documentado para GPU convencionales, lo que limita la portabilidad.
- Tamaño prohibitivo: 411,6 GB de repositorio y 405,93 GB de pesos requieren almacenamiento NVMe de alta velocidad y un clúster dedicado.
- Sin benchmarks de calidad publicados: no es posible validar empíricamente el rendimiento en tareas de razonamiento, código o matemáticas a partir de la información disponible.
- Obligación de atribución: la model card solicita crédito explícito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o derivar del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/dealignai/Kimi-K3.1-Pro-CYBER-JANGT
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Runtime 4× DGX Spark: https://github.com/jjang-ai/kimi-k3.1-dealign-dgx-spark
- Perfil de DealignAI en Hugging Face: https://huggingface.co/dealignai
- Cuenta de X: https://x.com/dealignai
