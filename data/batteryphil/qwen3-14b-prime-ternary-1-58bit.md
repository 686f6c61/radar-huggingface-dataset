# batteryphil/Qwen3-14B-PRIME-Ternary-1.58bit

## Resumen
Qwen3-14B-PRIME-Ternary-1.58bit es una cuantizacion ternaria pura de pos-entrenamiento del modelo Qwen/Qwen3-14B, publicada por el usuario batteryphil en Hugging Face. El objetivo declarado es responder de forma reproducible a una pregunta concreta: si un modelo ternario de 1.58 bits aplicado solo tras el entrenamiento queda destruido funcionalmente o conserva capacidad de razonamiento en una GPU de consumo de 8 GB.

Todos los lineales del cuerpo transformer (280 de 280, 13.21B parametros) se empaquetan en trits estrictos del conjunto {-1, 0, +1} a 5 trits por byte, con un ancho efectivo de 1.7276 bits por peso incluyendo escalas de grupo doblemente cuantizadas; no quedan capas ocultas en 4 o 8 bits. Las embeddings originales y el lm_head se mantienen en BF16 sin tocar. El cuerpo transformer ocupa 2.853 GB frente a los 26.42 GB en BF16 (9.26x menos), y el checkpoint completo pesa 5.966 GB, lo que permite inferencia en unos 6.1 GB de VRAM.

La relevancia practica esta en que un modelo de 14B parametros queda ejecutable en tarjetas de 8 GB con una retencion media del 84.14% en una bateria de siete tareas de opcion multiple frente al BF16 original. La licencia es Apache 2.0 y el repositorio incluye un verificador independiente de pureza, scripts de chat y registros JSON de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3 (40 capas, 7 proyecciones por capa) con lineales cuantizados en ternario {-1, 0, +1} empaquetados en base 3 |
| Parametros totales | 13.21B en el cuerpo transformer (el checkpoint incluye embeddings y lm_head en BF16 sin cuantizar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ternaria pura de 1.58 bits (trits {-1, 0, +1}, 5 trits/byte), 1.7276 bpw efectivos incluyendo escalas de grupo g=64 doblemente cuantizadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model_ternary_158.safetensors); loader Python propio con kernels opcionales Triton y fallback a PyTorch |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-14B, un transformer denso de 40 capas con siete proyecciones por capa (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). Todas ellas se han reemplazado por representaciones ternarias estrictas con 13,212,057,600 trits en total. El empaquetado usa codificacion en base 3 con 5 trits por byte (rango de byte 0 a 242), y las escalas de grupo con tamano g=64 se cuantizan de forma doble, lo que anade 0.1276 bpw sobre los 1.60 bpw de los trits empaquetados.

Se trata de cuantizacion post-entrenamiento (PTQ) sin informacion publicada sobre reentrenamiento, datos de calibracion, RLHF, DPO ni destilacion. La esparsidad exacta de trits con valor cero es del 45.21%. Las embeddings (embed_tokens) y el lm_head permanecen en BF16 originales, por lo que el cuerpo cuantizado ocupa 2.853 GB mientras que el checkpoint completo alcanza 5.966 GB. El repositorio incluye un verificador de pureza (verify_purity.py) que comprueba en CPU que las 280 capas lineales del cuerpo son ternarias y que ninguna queda en 4 o 8 bits.

## Capacidades
- Generacion de texto conversacional en ingles, con plantilla de chat de Qwen3 y opcion de modo thinking (desactivado en el ejemplo de la model card).
- Razonamiento matematico multi-paso: 86.50% en GSM8K-200 con cadena de pensamiento codiciosa.
- Razonamiento de sentido comun y ciencia en opcion multiple: SciQ, PIQA, ARC-Easy, ARC-Challenge, WinoGrande y BoolQ evaluados.
- Conocimiento general multitematico: MMLU-570 con 57 asignaturas.
- Inferencia en CUDA, AMD ROCm, Apple MPS y CPU mediante el loader incluido, con kernel de desempaquetado Triton opcional en CUDA/ROCm.
- No hay informacion publicada sobre soporte de tool calling, function calling, capacidades de agente, vision, audio ni otros idiomas distintos del ingles.

## Casos de uso
- Inferencia local en GPU de 8 GB: modelos de 14B como Qwen3 no caben en BF16 en una tarjeta de 8 GB, y esta version ocupa unos 6.1 GB de VRAM, por lo que permite ejecutar un 14B en hardware de consumo.
- Asistentes conversacionales en ingles autoalojados: el checkpoint funciona con la plantilla de chat estandar de Qwen3 y un script de chat interactivo incluido en el repo.
- Prototipos en equipos sin GPU dedicada: el loader admite MPS y CPU, ideal para demos y pruebas de integracion en portatiles o entornos de desarrollo.
- Evaluacion de tecnicas de cuantizacion ternaria: el repo incluye el script verify_purity.py y registros JSON de benchmarks, util para investigadores que comparan bitnet o cuantizacion ternaria pura frente a cuantizacion mixta.
- Razonamiento aritmetico de varios pasos: con un 86.50% en GSM8K-200, sirve para asistentes educativos de matematicas basicas o validadores de calculo en pipelines internos, asumiendo supervision humana.
- Clasificacion y respuesta a preguntas de opcion multiple en ingles: aplicable a filtrados de preguntas frecuentes, etiquetado de documentos y triaje de consultas, aunque con perdida notable en tareas tipo MMLU o BoolQ segun los datos del autor.
- Despliegue en entornos con presupuesto de memoria muy ajustado en centros de datos: al reducir el cuerpo a 2.853 GB, caben varias instancias del modelo en una sola GPU de gama alta.

## Benchmarks y rendimiento

| Benchmark | Qwen3-14B BF16 | PRIME-Ternary-1.58bit | Retencion vs BF16 |
|---|---:|---:|---:|
| SciQ (1.000 preguntas) | 97.10% | 93.60% | 96.40% |
| PIQA (1.838 preguntas) | 79.92% | 76.01% | 95.11% |
| WinoGrande (1.267 preguntas) | 73.09% | 67.01% | 91.68% |
| ARC-Easy (2.376 preguntas) | 82.79% | 72.52% | 87.60% |
| ARC-Challenge (1.172 preguntas) | 60.67% | 47.27% | 77.91% |
| MMLU-570 (57 asignaturas x 10) | 82.11% | 57.54% | 70.08% |
| BoolQ (1.000 preguntas) | 88.90% | 61.10% | 68.73% |
| Media 7 tareas opcion multiple | 80.65% | 67.86% | 84.14% |
| WikiText-2 PPL (subtoken) | 8.25 | 12.59 | +4.34 PPL |
| GSM8K-200 (CoT codiciosa) | No ejecutado localmente | 86.50% (173/200) | No disponible |

| Metrica de eficiencia | Qwen3-14B BF16 | PRIME-Ternary-1.58bit |
|---|---:|---:|
| Pesos del cuerpo transformer | 26.42 GB (16.0 bpw) | 2.853 GB (1.7276 bpw, 9.26x menor) |
| Checkpoint completo en disco | ~29.5 GB | 5.966 GB |
| VRAM residente | > 28 GB | ~6.1 GB (6.35 GB medidos en sysfs en una RX 9060 XT de 16 GB) |
| Decodificacion en una RX 9060 XT de 16 GB | 0.66 tok/s (streaming desde RAM de CPU) | 4.17 tok/s (desempaquetado PyTorch/Triton) |

Las evaluaciones se realizaron con el mismo arnes, tokenizador, formato de prompt y particiones de muestras en ambos modelos, segun el autor. Los registros JSON estan en benchmarks/eval_bf16.json y benchmarks/eval_pure_158bit.json.

## Requisitos de hardware
- VRAM estimada: unos 6.1 GB en inferencia (6.35 GB medidos en sysfs segun el autor), gracias a que el cuerpo cuantizado ocupa 2.853 GB y las embeddings y lm_head permanecen en BF16.
- Cabe en GPU de consumo: el propio autor indica que entra comodamente en cualquier GPU de 8 GB; probado en una AMD RX 9060 XT de 16 GB mediante ROCm.
- El modelo BF16 equivalente necesita mas de 28 GB, por lo que en 16 GB exigia streaming desde RAM con 0.66 tok/s; esta version evita ese cuello de botella.
- Opciones de despliegue: el repo incluye chat.py y prime_ternary.py con soporte para CUDA, ROCm, MPS y CPU; usa un kernel Triton de desempaquetado en CUDA/ROCm si Triton esta instalado y cae a PyTorch puro en otro caso. No hay enlaces a vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: 4.17 tok/s de decodificacion en una RX 9060 XT de 16 GB con desempaquetado PyTorch/Triton; el autor indica que puede ser mayor con un kernel GEMV dedicado en C++/HIP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-14B-PRIME-Ternary-1.58bit | 13.21B cuerpo (ternario, 1.73 bpw) | No disponible | Cuantizacion PTQ publica en HF | Apache 2.0 | safetensors con loader propio |
| Qwen/Qwen3-14B (base BF16) | 14B (16 bpw) | No disponible en la informacion proporcionada | Modelo original | Apache 2.0 | safetensors |
| Otras cuantizaciones ternarias tipo BitNet | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se han publicado en la informacion disponible comparaciones con modelos ternarios alternativos del mismo tamano ni con cuantizaciones mixtas (por ejemplo 4 bits o 8 bits) de Qwen3-14B; la comparativa solo cubre frente a su modelo base BF16.

## Limitaciones y advertencias
- Caidas importantes de rendimiento frente al BF16 original en varias tareas: MMLU cae de 82.11% a 57.54% y BoolQ de 88.90% a 61.10%, con retencion de solo 68.73% y 70.08% respectivamente; ARC-Challenge baja a 47.27%.
- Perplejidad en WikiText-2 de 12.59 frente a 8.25 del BF16, lo que indica un aumento claro de la perplexidad en generacion de texto libre.
- La cuantizacion solo esta documentada para ingles; no hay evidencia de la calidad en castellano ni en otros idiomas.
- No hay datos publicados sobre comportamiento en tool calling, modo agente ni en conversaciones largas con prompt extenso; la ventana de contexto no se detalla en la model card.
- Al ser una cuantizacion post-entrenamiento sin calibracion documentada, existe riesgo de alucinacion mayor que en el modelo original por la perdida de precision; el autor no publica una metrica de factualidad.
- Despliegue limitado: no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI; requiere el loader Python del repo, lo que anade codigo propio a mantener en produccion.
- El throughput de 4.17 tok/s medido en una RX 9060 XT puede ser insuficiente para aplicaciones en tiempo real con varios usuarios concurrentes; no se documentan batched inference ni concurrencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la fecha de creacion es 2026-12-31, por lo que la validacion por la comunidad es practicamente inexistente.
- Aunque la licencia declarada es Apache 2.0, conviene revisar si el autor mantiene derechos de redistribucion compatibles con el modelo base Qwen3-14B, que tambien es Apache 2.0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/batteryphil/Qwen3-14B-PRIME-Ternary-1.58bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Ficheros y scripts mencionados en el repositorio (chat.py, prime_ternary.py, verify_purity.py, benchmarks/eval_bf16.json, benchmarks/eval_pure_158bit.json): accesibles a traves del propio repositorio de Hugging Face.
- No se han encontrado en la busqueda web papers, blogs, demos ni repositorios adicionales asociados a este modelo.
