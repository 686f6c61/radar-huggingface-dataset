# MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-turbo-brilliance-v2-200x-agi

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-turbo-brilliance-v2-200x-agi es un fine-tune "uncensored" (abliterated) del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario MC7ever. Segun la model card, se trata de una version "dealign" del modelo DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x, a su vez derivado de OsaurusAI/Qwen4-35B-A3B-JANGHT2.3 y del modelo base Qwen/Qwen4-35B-A3B. El objetivo declarado es eliminar los comportamientos de rechazo manteniendo el razonamiento, el tool calling agentico y las capacidades de vision-lenguaje y video.

El modelo es una arquitectura Mixture of Experts (MoE) con 56,8B parametros totales (incluyendo una tabla Engram/PLE de 20,5B) y 3B parametros activos, con una ventana de contexto declarada de 1M tokens en las etiquetas. La release esta orientada a Apple Silicon mediante MLX, con cuantizacion mixta JANGHT2.3 (2,314 bpw) que reduce la huella residente en RAM a 9,86 GiB, mientras que la tabla Engram/PLE (11,92 GiB) se transmite bajo demanda desde SSD. El repositorio ocupa 24,5 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada y debe interpretarse con cautela: el modelo no tiene validacion independiente, los benchmarks no estan publicados y la nomenclatura (Qwen4, "200x-agi", "54 modos de razonamiento") sugiere un proyecto experimental de la comunidad mas que un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (qwen4_moe), transformer con capa MTP nativa |
| Parametros totales | 56,8B (incluye 20,5B de tabla Engram/PLE) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (segun etiquetas; no verificado) |
| Tipos de cuantizacion | JANGHT2.3 (trellis mixto + Hadamard, 2,314 bpw); tambien existen releases GGUF (Q8_0, Q6_K, Q4_K_M, IQ2_XXS) y NVFP4 del mismo autor |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), bfloat16; repo de 24,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parametros nominales y 3B activos por token. Esta variante anade una tabla Engram/PLE de 20,5B parametros cuantizada a q4/g32 que reside exclusivamente en SSD y se lee bajo demanda mediante `pread`, de modo que solo 9,86 GiB quedan residentes en memoria unificada. Incluye una capa MTP (multi-token prediction) nativa de 0,30 GiB y un drafter opcional RadixArk DFlash2 en BF16 (0,74 GiB) para decodificacion especulativa, ademas de una cabeza de propuesta MTP de 4 bits (0,27 GiB).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card menciona el uso de unsloth para el finetune y describe el proceso como "abliterated", es decir, eliminacion del comportamiento de rechazo, pero no detalla la metodologia. Tampoco se especifican los detalles del ajuste que introduce los "54 modos" de instruct, low, high y xhigh reasoning ni los llamados "AI Constructs", que aparecen solo como etiquetas sin documentacion tecnica.

## Capacidades

- Generacion de texto, razonamiento y modos de pensamiento (etiquetas think), con cuatro niveles declarados: instruct, low, high y xhigh reasoning.
- Generacion de codigo y soporte de tool calling / function calling, orientado a agentes y razonamiento multi-paso.
- Vision-lenguaje: procesamiento de imagenes con pesos visuales sin modificar (verificado por el autor con OCR y cambios de turno).
- Video multi-fotograma: procesamiento secuencial de 4 fotogramas con ordenacion y OCR (verificado por el autor).
- Capacidades multilingues en 16 idiomas, incluyendo espanol, chino, arabe, hindi y tailandes.
- Escritura creativa, ficcion y roleplaying, segun las etiquetas del repositorio.
- Decodificacion especulativa mediante MTP nativo y drafter DFlash2.
- Comportamiento "uncensored": rechazo reducido o eliminado en las respuestas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 1M tokens declarados) y tool calling para consultar sistemas internos, aunque la ausencia de filtros de rechazo exige moderacion externa.
- Generacion de codigo en produccion: con soporte de tool calling y modos de razonamiento, puede integrarse en pipelines de CI/CD para revision de codigo o generacion de tests, siempre con supervision humana.
- Analisis de documentos con imagenes: su pipeline image-text-to-text permite extraer texto de capturas, formularios o facturas mediante OCR verificado por el autor.
- Procesamiento de video corto: el soporte multi-fotograma permite describir secuencias de 4 fotogramas, util en catalogacion de clips o control de calidad visual.
- Asistentes de escritura creativa y ficcion: los modos de razonamiento y las etiquetas de roleplaying lo orientan a generacion narrativa de genero, con la advertencia de que el contenido no esta filtrado.
- Despliegue local en Apple Silicon: con 9,86 GiB residentes en RAM y streaming desde SSD, es viable en Macs de 16-24 GB para prototipado offline de agentes y asistentes personales.
- Investigacion sobre alineacion y seguridad: como modelo abliterated, sirve para estudiar comportamiento sin rechazo y comparar con el modelo base, aunque requiere entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de inferencia medidas por el autor en un Apple M5 Max: `acceptLen = 4.022` con DFlash2 (106,7% respecto a 3,77 del base) y hasta 122,2 tok/s (36,3 tok/s en prosa, 49,5 tok/s en codigo, 122,2 tok/s en C facil, 93,9 tok/s en P facil). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones independientes.

## Requisitos de hardware

- VRAM/RAM estimada: 9,86 GiB residentes en memoria unificada (10,60 GiB con DFlash2 activo); 11,92 GiB adicionales en SSD para la tabla Engram/PLE; descarga total de 22,78 GiB.
- GPU recomendadas: Apple Silicon M-series (M5 Max verificado por el autor; recomendado 16-24 GB+ de memoria unificada). Para NVIDIA existe una release NVFP4 separada (46,9 GB, Blackwell).
- Cabe en consumer GPU: en Apple Silicon de 16-24 GB si; en GPUs NVIDIA consumer no se documenta para esta variante MLX.
- Opciones de despliegue: Osaurus (v1.0.17+), vMLX, MLX; el mismo autor publica variantes GGUF para llama.cpp/Ollama y NVFP4.
- Latencia y throughput: hasta 122,2 tok/s en tareas faciles y 36,3 tok/s en prosa segun mediciones del autor en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 (este) | 56,8B totales / 3B activos | 1M (declarado) | Sin benchmarks publicados | apache-2.0 | HF, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | No disponible en la informacion | No disponible | HF |
| DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x | No disponible | No disponible | No disponible | No disponible | HF |
| OsaurusAI/Qwen4-35B-A3B-JANGHT2.3 | No disponible | No disponible | No disponible | No disponible | HF |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; las unicas cifras son las de inferencia del propio autor.

## Limitaciones y advertencias

- Modelo abliterated: el rechazo se ha eliminado deliberadamente, lo que implica riesgo de generar contenido danino, ilegal o sesgado sin filtros; no es apto para produccion sin moderacion externa.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones independientes.
- La ventana de 1M tokens y los "54 modos" de razonamiento solo figuran como etiquetas, sin verificacion tecnica ni documentacion.
- El nombre del modelo ("200x-agi", "AGI Constructs") sugiere afirmaciones no respaldadas; debe tratarse como proyecto experimental.
- La tabla Engram/PLE requiere streaming desde SSD, por lo que el rendimiento depende de la velocidad del NVMe.
- La licencia apache-2.0 se declara en el repo, pero el autor solicita credito a DealignAI y enlazar al repositorio al alojar, cuantizar o derivar; conviene revisar la compatibilidad con uso comercial.
- El modelo base Qwen4-35B-A3B no tiene ficha verificable en la informacion proporcionada; la existencia y caracteristicas del modelo base no estan confirmadas.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de mantenimiento.
- El pipeline image-text-to-text y los idiomas declarados no estan validados mas alla de las pruebas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-turbo-brilliance-v2-200x-agi
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo del que deriva: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Release JANGHT2.3 original: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANGHT2.3
- Perfil DealignAI: https://huggingface.co/dealignai
- Release NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Release GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Release JANG_6M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Release JANG_4M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M
- Perfil en X de DealignAI: https://x.com/dealignai
