# FlashML/Qwen4-35B-A3B-NVFP4

## Resumen

FlashML/Qwen4-35B-A3B-NVFP4 es una version cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, un transformer de tipo mezcla de expertos (MoE) con 56.800 millones de parametros totales y aproximadamente 3.000 millones activos por token. La ficha corresponde a un checkpoint derivado que combina dos tecnicas de cuantizacion: los expertos enrutados se almacenan en NVFP4 (W4A4, grupo de 16) y la parte densa en INT8 weight-only, manteniendo las activaciones en BF16.

El modelo parte del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4 y anade pesos de 8 bits para las capas densas, incluidas las lineales de hiperconexion (HC). El resultado reduce el peso leido por token en decodificacion de 5,20 GB a unos 3,08 GB con lote 1 y 3B activos, lo que abarata el coste de memoria y ancho de banda por token generado.

Es relevante porque demuestra una ruta de cuantizacion mixta (FP4 para expertos, INT8 para densas) con perdida de calidad muy contenida: la divergencia KL media frente al BF16 es de 0,1085, ligeramente mejor que la del checkpoint NVFP4 original (0,1096). Requiere el runtime FreeToken, ya que vLLM 0.35 no puede cargarlo por sus capas HC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion QSA, capas GDN (linear attention), hiperconexiones (HC) y capa MTP; torre de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | aproximadamente 3.000 millones (segun denominacion A3B) |
| Longitud de contexto | hasta 900K tokens verificados en prueba needle-in-a-haystack; longitud maxima nominal no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 grupo 16 (expertos enrutados), INT8_PB_WO weight-only (densas y HC), FP8 (tabla n-gram PLE), BF16 (embeddings, gates, normas, MTP, vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout ModelOpt MIXED_PRECISION (config.json quantization_config y hf_quant_config.json) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de expertos enrutados. Incorpora atencion QSA (q/k/v/o), capas GDN con in_proj_qkv, in_proj_z y out_proj, un experto compartido, lineales de hiperconexion (input_mix_weight_down/up y block_inject_weight), una tabla de embeddings n-gram PLE con proyecciones key/value y una capa MTP (multi-token prediction) usada para decodificacion especulativa. Tambien incluye una torre de vision en BF16.

Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento. Los expertos enrutados conservan el esquema NVFP4 W4A4 del checkpoint RadixArk. Las 251 lineales densas (QSA, GDN, experto compartido y lm_head) y las 242 lineales HC se almacenan como INT8_PB_WO: peso int8 simetrico en [-127, 127] con escala BF16 por cada 32 canales de entrada, calculada como amax/127; un grupo de ceros usa escala 1. Los codigos se redondean al mas cercano salvo en self_attn.o_proj y linear_attn.{in_proj_qkv, in_proj_z, out_proj}, donde GPTQ eligio los codigos bajo las mismas escalas usando hessianos de 512 muestras de post-entrenamiento Nemotron (680k tokens). La tabla PLE n-gram se guarda en FP8 y el resto (embeddings, gates del router, in_proj_a/b, conv1d, indexer QSA, proyecciones PLE, normas, MTP y vision) permanece en BF16.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (esfuerzo de razonamiento alto configurable).
- Razonamiento matematico de competicion: resultados en AIME 2025 y AIME 2026.
- Resolucion de problemas aritmeticos y de sentido comun (GSM8K).
- Uso de herramientas y agentes de terminal: evaluado en Terminal-Bench 2.1 con mini-swe-agent, lo que implica soporte de tool calling y ejecucion multi-paso.
- Procesamiento de contexto largo: needle-in-a-haystack superado de 32K a 900K tokens.
- Capacidades multimodales mediante torre de vision en BF16.
- Decodificacion especulativa nativa con la capa MTP incluida en el checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo obtiene 67,42% pass@1 en Terminal-Bench 2.1 con mini-swe-agent, por lo que es adecuado para tareas de linea de comandos multi-paso con contexto de 131.072 tokens.
- Razonamiento matematico asistido: con avg@8 de 92,50% en AIME 2025 y 83,33% en AIME 2026, sirve para tutoria, verificacion de demostraciones y generacion de soluciones paso a paso con modo thinking.
- Analisis de documentos extensos: la ventana verificada de hasta 900K tokens permite resumir, extraer y responder preguntas sobre corpus largos (contratos, expedientes, codigo fuente completo) sin trocear.
- Despliegue en GPUs con memoria limitada: al reducir la lectura por token a 3,08 GB, permite servir el modelo con menor ancho de banda y mayor throughput que el checkpoint NVFP4 original en el mismo hardware.
- Evaluacion de cuantizacion en pipelines de investigacion: la divergencia KL de 0,1085 frente a BF16 y los benchmarks publicados facilitan comparar tecnicas de cuantizacion mixta frente a alternativas.
- Asistentes de codigo y CI/CD: combinado con tool calling y la capa MTP para decodificacion especulativa, encaja en pipelines que requieren baja latencia por token y contexto de repositorio amplio.
- Procesamiento multimodal: la torre de vision en BF16 permite tareas de descripcion de imagenes y respuesta a preguntas visuales, aunque la informacion sobre su rendimiento no esta disponible.

## Benchmarks y rendimiento

Resultados medidos en FreeToken (main 9c391480) comparados con el checkpoint RadixArk NVFP4:

| Benchmark | Configuracion | Este checkpoint | RadixArk NVFP4 |
|---|---|---|---|
| GSM8K | 1319 preguntas, greedy | 97,04% | 97,42% |
| AIME 2025 | 30 x 8 muestras, 32K tokens | avg@8 92,50%, maj@8 29/30 | avg@8 87,08%, maj@8 29/30 |
| AIME 2026 | 30 x 8 muestras, 32K tokens | avg@8 83,33%, maj@8 28/30 | avg@8 83,75%, maj@8 27/30 |
| Needle in a haystack | 32K a 900K tokens, profundidad 10/50/90%, thinking off, greedy | 18/18 | 18/18 |
| Terminal-Bench 2.1 | 89 tareas, mini-swe-agent 2.4.6, pass@1, 131072 tokens | 67,42% (60/89) | 67,42% (60/89) |

Ademas, la divergencia KL media frente al BF16 Qwen4-35B-A3B sobre 417 conversaciones (204.609 tokens de asistente) es de 0,1085, frente a 0,1096 del checkpoint RadixArk. Las ejecuciones con muestreo usan T 1,0, top-p 0,95 y top-k 20; AIME 2026 proviene de MathArena/aime_2026.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 44,8 GB; con lote 1 y 3B activos se leen unos 3,08 GB de pesos por token decodificado. Con --moe-strategy fused todos los expertos residen en GPU, por lo que se necesita memoria suficiente para el conjunto de pesos cuantizados (del orden de decenas de GB) mas KV cache.
- La opcion --ple-backend pinned mantiene la tabla n-gram PLE en RAM del host, lo que reduce la presion sobre VRAM.
- GPU recomendadas: no disponible de forma explicita; por tamano de pesos, GPUs de 48-80 GB (A100, H100, L40S) son el objetivo razonable, aunque el autor no lo especifica.
- Cabe en GPU consumer: no disponible; el tamano del repo (44,8 GB) supera la VRAM de la mayoria de tarjetas consumer, salvo configuraciones con offload.
- Opciones de despliegue: FreeToken (main 9c391480 o posterior) con el comando `ft serve --model-path FlashML/Qwen4-35B-A3B-NVFP4 --spec-algo mtp --spec-num-steps 3 --ple-backend pinned --moe-strategy fused`. vLLM 0.35 no puede cargarlo porque sus capas HC no aceptan quant_config. llama.cpp, Ollama y TGI no estan soportados en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo publica la reduccion de lectura por token (3,08 GB frente a 5,20 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashML/Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales, ~3B activos | hasta 900K verificados | NVFP4 expertos + INT8 densas | Apache 2.0 | Hugging Face, runtime FreeToken |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales, ~3B activos | hasta 900K verificados | NVFP4 expertos, resto BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | hasta 900K verificados | BF16 | Apache 2.0 | Hugging Face |

Frente al checkpoint RadixArk, este modelo reduce la lectura por token un 40,8% (3,08 GB frente a 5,20 GB) con divergencia KL ligeramente menor (0,1085 frente a 0,1096) y resultados de benchmark practicamente identicos. Frente al BF16, la perdida se mide en esa misma divergencia KL; no se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Requiere el runtime FreeToken; vLLM 0.35 falla al cargar las capas HC. Esto limita la portabilidad a otros motores de inferencia.
- La cuantizacion introduce degradacion medible: divergencia KL de 0,1085 frente a BF16, con caidas pequenas en GSM8K (97,04% frente a 97,42% del RadixArk) y en avg@8 de AIME 2026 (83,33% frente a 83,75%).
- Riesgo de alucinacion inherente al modelo base; no se publican tasas especificas para esta version.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se remite a los terminos del modelo base Qwen4-35B-A3B.
- El checkpoint depende de ficheros de codigo remoto y plantilla de chat heredados de RadixArk; conviene auditar su procedencia antes de produccion.
- La tabla PLE en FP8 y el modo pinned consumen RAM del host, lo que anade requisitos de memoria fuera de la GPU.
- Los benchmarks se han medido en FreeToken con ajustes concretos (thinking on, esfuerzo alto, muestreo T 1,0/top-p 0,95/top-k 20); otros entornos pueden dar resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlashML/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Runtime FreeToken: https://github.com/FlashML-org/FreeToken
- Benchmark AIME 2026: MathArena/aime_2026 (referenciado en la model card)
