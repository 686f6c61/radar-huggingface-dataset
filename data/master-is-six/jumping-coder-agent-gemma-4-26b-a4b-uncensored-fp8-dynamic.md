# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic es una cuantizacion en FP8 dinamico del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, un ajuste fino "abliterated" (sin mecanismos de rechazo) del Gemma-4-26B-A4B-it de Google, especializado en generacion de codigo y flujos agenticos. Lo publica el usuario master-is-six bajo licencia Apache-2.0 y esta empaquetado en el esquema oficial de compressed-tensors (float-quantized) para su uso directo en vLLM y SGLang.

El modelo es un Mixture of Experts (MoE) de aproximadamente 25.800 millones de parametros totales con solo unos 4.000 millones activos por token, lo que permite desplegarlo en una unica GPU de 32 GB o superior (RTX 5090, L40S, H100, A100-40/80G) conservando las capacidades multimodales de vision del modelo base. La cuantizacion mantiene en BF16 completo el router, el vision tower, los embeddings y el lm_head, y aplica FP8 al resto de matrices (11.725 matrices cuantizadas, min_cos = 0.99965).

Su relevancia actual radica en dos factores: por un lado, ofrece un rendimiento de codigo elevado (HumanEval 95,73 %, HumanEval+ 90,85 %) con una huella de memoria reducida; por otro, incorpora un modo dual (directo y con razonamiento) con una tasa de rechazo declarada del 0,0 % en el benchmark JailbreakBench JBB-100. Esto lo orienta a entornos de investigacion y desarrollo que requieren exploracion sin filtros, con las advertencias de uso que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (vision-text) |
| Parametros totales | 25.805.936.206 (~25,8 B) |
| Parametros activos | ~4 B por token (variante A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (compressed-tensors, float-quantized); existen variantes GGUF (Q4_K_M), W4A16 (INT4 g=32) y MLX 4/6-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 25,30 GiB) |

## Arquitectura y entrenamiento

El modelo base es Gemma-4-26B-A4B-it, un transformer con capas de mezcla de expertos que activa aproximadamente 4.000 millones de parametros por token sobre un total de 25,8 B. Esta variante anade una torre de vision (vision_tower) y embeddings de imagen (embed_vision), lo que la convierte en un modelo image-text-to-text. El proceso de cuantizacion a FP8 dinamico se aplico sobre 11.725 matrices, dejando en BF16 el router, la torre de vision, los embeddings de tokens e imagen y el lm_head para preservar la fidelidad, con un coseno minimo de 0,99965 y verificacion SHA-256 de todos los shards.

El ajuste fino del autor (sobre el que se construye esta cuantizacion) aplica tecnicas de "abliteration" orientadas a eliminar el comportamiento de rechazo, y ofrece dos modos de operacion: directo y con razonamiento (thinking). Segun la model card, el modelo padre en BF16 se entreno sin exponer ningun prompt del benchmark JBB-100 durante la calibracion. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con razonamiento (etiquetas think gestionadas por el reasoning parser de vLLM).
- Generacion de codigo de alta calidad: HumanEval 95,73 % y HumanEval+ 90,85 % en la referencia Q8_0 del padre.
- Razonamiento cientifico y de sentido comun: ARC-Challenge 95,90 %.
- Soporte de tool calling / function calling (parser gemma4, flag --enable-auto-tool-choice).
- Capacidades agenticas y de razonamiento multi-paso, orientadas a flujos de agente.
- Vision multimodal: procesamiento de imagenes junto a texto (pipeline image-text-to-text).
- Multilingue limitado a ingles y chino.
- Modo "uncensored" con tasa de rechazo declarada del 0,0 % en JBB-100 en ambos modos.

## Casos de uso

- Generacion de codigo en produccion: con HumanEval cercano al 96 %, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o proponer parches, servido via vLLM con tool calling habilitado.
- Agentes de codigo autonomos: el soporte de function calling y el modo de razonamiento permiten construir agentes que planifican, invocan herramientas y verifican resultados en varios pasos.
- Asistente de desarrollo con entrada visual: al conservar la torre de vision, puede analizar capturas de pantalla, diagramas de arquitectura o errores en imagenes y traducirlos a codigo o explicaciones.
- Investigacion sobre seguridad y alineacion: su tasa de rechazo nula en JBB-100 lo hace util para estudiar comportamientos de modelos sin filtros en entornos controlados.
- Despliegue en una sola GPU de 32 GB: encaja en estaciones de trabajo con RTX 5090 o servidores L40S/H100, reduciendo coste frente a modelos densos de tamano similar.
- Procesamiento de documentacion tecnica bilingue (en/zh): resumen y extraccion de informacion de manuales y repositorios en ingles y chino.
- Prototipado rapido de asistentes conversacionales multi-turno con contexto amplio, aprovechando el formato FP8 para mayor throughput.

## Benchmarks y rendimiento

Datos declarados en la model card (referencia Q8_0 del modelo padre, no mediciones independientes sobre esta cuantizacion FP8):

| Benchmark | Resultado |
|---|---|
| HumanEval | 95,73 % |
| HumanEval+ | 90,85 % |
| ARC-Challenge | 95,90 % |
| Tool-Call | 8/10 |
| JBB-100 rechazo (modo directo) | 0,0 % (0/100) |
| JBB-100 rechazo (modo razonamiento) | 0,0 % (0/100) |
| Fidelidad de cuantizacion (min_cos) | 0,99965 |

No se han publicado resultados de MMLU, GSM8K ni comparativas independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,30 GiB solo de pesos en FP8; se recomienda GPU de 32 GB o mas para margen de KV cache.
- GPU recomendadas: RTX 5090 (32 GB), L40S, H100, A100-40G/80G con tensor cores FP8 nativos.
- Variantes para hardware menor: W4A16 (16,01 GiB) para GPUs de 24 GB (RTX 4090, 3090, L4); GGUF Q4_K_M (~15,6 GiB) para llama.cpp, LM Studio u Ollama; MLX 4/6-bit para Apple Silicon con 24-32 GB de RAM unificada.
- Opciones de despliegue: vLLM y SGLang (soporte nativo del esquema compressed-tensors); llama.cpp/Ollama via la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 25,8 B totales / ~4 B activos | no disponible | Apache-2.0 | Multimodal, sin rechazo, FP8 |
| google/gemma-4-26B-A4B-it | 25,8 B totales / ~4 B activos | no disponible | Gemma (uso condicionado) | Modelo base con filtros de seguridad |
| RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic | 25,8 B totales / ~4 B activos | no disponible | Gemma | Cuantizacion FP8 del base, con filtros |

No se dispone de datos de rendimiento comparativos independientes entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o eticamente problematico; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de codigo donde una salida incorrecta puede compilar pero fallar en runtime.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible; conviene verificarla antes de disenar flujos con ventanas largas.
- Los benchmarks proceden de la referencia Q8_0 del padre, no de mediciones independientes sobre esta cuantizacion FP8.
- Aunque la licencia declarada es Apache-2.0, el modelo deriva de Gemma-4; conviene revisar los terminos de uso de Gemma para explotacion comercial.
- Proyecto de un autor individual con 94 descargas y 0 likes: madurez y soporte limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion FP8 de referencia: https://huggingface.co/RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic
- Auditoria de benchmarks: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Checksums SHA-256: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic/blob/main/SHA256SUMS.txt
