# BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw es una cuantizacion EXL3 de 8 bits por peso (8,00 bpw, codebook `mul1`) del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, a su vez derivado del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario BobClawblaw y esta orientado a inferencia en Apple Silicon mediante el stack TensorFold con Metal 4 NAX. El modelo conserva la arquitectura MoE del original (40 capas, 256 expertos enrutados por capa) y anade una torre de vision de 27 capas, por lo que su pipeline es `image-text-to-text`.

La relevancia de esta ficha radica en que el checkpoint reduce el peso en disco a 55,36 GiB (59,44 GB) manteniendo el backbone, la vision y las proyecciones densas en BF16/F32 sin perdida, cuantizando solo los expertos enrutados (30.720 matrices) y la tabla PLE N-Gram en FP8 E4M3. El autor reporta una divergencia KL media de 0,0224 frente al BF16 de referencia y un 94,72 % de coincidencia top-1, con un 98,63 % en codigo. Es un ejemplo de cuantizacion agresiva pero calibrada con estadisticas Hessian de 65.536 tokens.

El modelo incorpora ademas la modificacion "abliterated" del checkpoint base, pensada para eliminar rechazos en la generacion, lo que condiciona su uso en produccion y debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, 256 expertos enrutados por capa, con torre de vision de 27 capas |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el nombre sugiere 35B totales y 3B activos, dato no confirmado) |
| Parametros activos | No disponible (el identificador sugiere A3B, es decir, ~3B activos, no confirmado) |
| Longitud de contexto | 65.536 tokens (verificado en la evaluacion del autor con `--vision`) |
| Tipos de cuantizacion | EXL3 8,00 bpw (`mul1` codebook) para expertos enrutados; FP8 E4M3 con escala por tensor para la tabla PLE N-Gram; BF16/F32 sin perdida para backbone, densas y vision |
| Idiomas soportados | No disponible (la evaluacion 4-dominio incluye texto multilingue, pero no se lista el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `experts-L00..L39.safetensors`, `backbone-bf16.safetensors`, `ple-fp8-01..05.safetensors`); tokenizer y chat template en `tokenizer-compat/` y `tiktoken.model` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, y hereda la modificacion "abliterated" de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. La cuantizacion EXL3 se aplica exclusivamente a las 30.720 matrices de expertos enrutados (40 capas x 256 expertos x 3 matrices), codificadas a 8,00 bpw con codebook `mul1` mediante QTIP lattice encoding, rotacion Hadamard, retroalimentacion de error LDLQ y decodificacion trellis Viterbi. La calibracion Hessian se realizo con 65.536 tokens (128 x 512) de activaciones MoE capa por capa extraidas del BF16 original.

El backbone, las capas densas y la torre de vision (27 capas) se conservan en BF16/F32 sin cuantizar (6,09 GiB), y la tabla PLE N-Gram (128 shards) se almacena en FP8 E4M3 con escala por tensor (19,07 GiB). El autor reporta SQNR de reconstruccion por capa de 41,89 dB de media en `gate_up_proj` (rango 41,13-42,87 dB) y 37,13 dB en `down_proj` (rango 36,38-37,42 dB). El stack de inferencia asociado (TensorFold, rama `feat/qwen4-metal4-unified`) anade prefill de 2048 filas en Metal 4 NAX, MoE EXL3 con `p64` y `BK=32`, GDN-v3, FlashAttention QSA dispersa con GQA-8 y decodificacion especulativa DFlash2 con un drafter `RadixArk/Qwen4-35B-A3B-Dflash2` de bloque 8.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento y modo "thinking" conmutable mediante la plantilla de chat oficial de Qwen4.
- Generacion y comprension de codigo (Python, Zig y otros lenguajes en la evaluacion del autor).
- Capacidades multimodales de imagen a texto gracias a la torre de vision de 27 capas incluida en el backbone.
- Salidas estructuradas y tool calling / function calling, con plantilla de chat y tokenizer oficiales incluidos en el repo.
- Uso en agentes y razonamiento multi-paso, apoyado en el contexto largo y el soporte de herramientas.
- Capacidades multilingues (el autor evalua un dominio multilingue, aunque no detalla los idiomas).
- Decodificacion especulativa DFlash2 para acelerar la generacion en Apple Silicon.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo mantiene un 98,63 % de coincidencia top-1 con el BF16 en el dominio de codigo y puede ejecutarse con 65.536 tokens de contexto en memoria unificada, lo que permite indexar repositorios completos en un Mac de gama alta.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno con capturas de pantalla o documentos escaneados, manteniendo el hilo gracias a la ventana de 65.536 tokens.
- Agentes con tool calling: la inclusion de la plantilla de chat oficial de Qwen4 y `tiktoken.model` en el repo permite integrar el modelo en pipelines de agentes que invocan funciones externas sin configuracion adicional.
- Analisis de documentacion tecnica: el dominio "technical" de la evaluacion muestra una perplejidad de 9,59 frente a 9,57 del BF16, por lo que es adecuado para resumir y responder preguntas sobre manuales y especificaciones.
- Generacion asistida en entornos con requisitos de privacidad: al ejecutarse en local con TensorFold sobre Metal, los datos no salen del equipo, lo que encaja en flujos con informacion sensible.
- Prototipado rapido de aplicaciones de vision-lenguaje: la torre de vision sin cuantizar evita perdida adicional en tareas de descripcion de imagenes y respuesta visual a preguntas.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia de 8 bpw frente al hermano de 4 bpw del mismo autor para medir el impacto de la cuantizacion en tareas concretas.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas de fidelidad de cuantizacion y de rendimiento de inferencia.

Fidelidad frente al BF16 de referencia (corpus retenido de 4 dominios, 2.048 tokens):

| Checkpoint | PPL global | Delta PPL | KL media | KL mediana | KL p95 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| OBLITERATED BF16 (referencia) | 5,5513 | 0,0000 | 0,000000 | 0,000000 | 0,000000 | 100,00 % | 100,00 % |
| EXL3 8,00 bpw (este repo) | 5,5100 | -0,0413 | 0,022393 | 0,004910 | 0,099206 | 94,72 % | 99,85 % |
| EXL3 4,00 bpw (referencia) | 5,5918 | +0,0405 | 0,046543 | 0,009746 | 0,207061 | 91,88 % | 99,56 % |
| Base BF16 vs OBLITERATED BF16 | 5,5057 | -0,0456 | 0,052857 | 0,013082 | 0,245279 | 91,10 % | 99,76 % |

Desglose por dominio del checkpoint de 8 bpw frente al BF16:

| Dominio (511 tokens puntuados) | PPL BF16 | PPL 8 bpw | KL media | KL mediana | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Codigo | 2,4406 | 2,4382 | 0,004924 | 0,000504 | 98,63 % | 100,00 % |
| Tecnico | 9,5661 | 9,5942 | 0,020570 | 0,013964 | 93,15 % | 100,00 % |
| Wikipedia | 6,1493 | 6,0465 | 0,025467 | 0,006303 | 94,91 % | 99,41 % |
| Multilingue | 6,6149 | 6,5166 | 0,038610 | 0,005499 | 92,17 % | 100,00 % |

Rendimiento de inferencia (Apple M5 Ultra, Metal 4 NAX, contexto de 65.536 tokens, con `--vision` y drafter DFlash2): 5.304 tok/s a 8K, 5.611 tok/s a 16K y 5.955 tok/s en regimen estable, con 32/32 tokens greedy identicos y una aceleracion de 7,64x segun el autor.

## Requisitos de hardware

- Peso en disco: 55,36 GiB (59,44 GB) en el repo; requiere memoria unificada o VRAM equivalente o superior, mas overhead de KV cache en BF16 sin perdida.
- GPU recomendadas: Apple Silicon de gama alta con Metal 4 NAX (el autor verifica en Apple M5 Ultra); no se han publicado pruebas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no cabe en GPUs consumer con 24 GB o menos; en Apple Silicon necesita equipos con al menos 64 GB de memoria unificada, y de forma comoda 96 GB o mas para contexto largo.
- Opciones de despliegue: TensorFold con Metal 4 NAX (rama `feat/qwen4-metal4-unified`), con guia de servido en `BobClawblaw/qwen4-35b-obliterated-exl3-8bpw-metal`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 no es compatible con esos motores de forma estandar.
- Latencia y throughput: 5.304 tok/s a 8K, 5.611 tok/s a 16K y 5.955 tok/s en regimen estable en Apple M5 Ultra con decodificacion especulativa DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw (este repo) | No disponible (~35B totales / ~3B activos segun nombre) | 65.536 | EXL3 8 bpw | Apache 2.0 | Hugging Face, 157 descargas |
| Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw | No disponible | No disponible | EXL3 4 bpw | Apache 2.0 | Hugging Face (mismo autor) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | No disponible | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | BF16 | Apache 2.0 | Hugging Face |

El checkpoint de 8 bpw reduce la divergencia KL a la mitad respecto al de 4 bpw (0,0224 frente a 0,0465) a costa de duplicar el tamano en disco. Frente al BF16 de OBLITERATUS, la perdida de cuantizacion es menor que el desplazamiento introducido por la propia abliteracion (KL 0,0224 frente a 0,0529).

## Limitaciones y advertencias

- El checkpoint deriva de una version "abliterated", que elimina mecanismos de rechazo del modelo base; esto puede producir respuestas inapropiadas o inseguras y exige filtros adicionales en produccion.
- No se han publicado evaluaciones de seguridad, sesgos ni alucinacion; el riesgo de alucinacion es el propio de un modelo de 35B sin datos especificos.
- La cuantizacion EXL3 no es compatible con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI); el despliegue esta atado al stack TensorFold y a Apple Silicon con Metal 4 NAX.
- El requisito de memoria (mas de 55 GiB de pesos) excluye GPUs consumer y obliga a equipos Apple de gama alta o GPUs de datacenter con soporte del stack.
- Los idiomas soportados no estan documentados; la evaluacion multilingue es limitada (511 tokens) y no permite concluir cobertura amplia.
- El recuento de parametros del repo no esta verificado y el tamano real de parametros totales y activos no se confirma en la model card.
- El modelo incluye torre de vision, pero no se detallan resoluciones, tareas visuales evaluadas ni limites de imagenes por peticion.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion abliterated puede entrar en conflicto con politicas de uso aceptable del modelo base Qwen; conviene revisar los terminos de Qwen antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw
- Modelo base OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano de 4 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw
- Rama TensorFold Metal 4: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Guia de servido en Apple Silicon: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-8bpw-metal
- Receta de evaluacion: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-8bpw-m5/20261207-151337-logic/
- Puerta de logica de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-8bpw-m5/
- Ledger de resultados: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-obliterated-exl3-8bpw-m5.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
