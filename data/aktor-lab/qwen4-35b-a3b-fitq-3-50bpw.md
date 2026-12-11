# aktor-lab/Qwen4-35B-A3B-FITQ-3.50bpw

## Resumen

Qwen4-35B-A3B-FITQ-3.50bpw es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el colectivo aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai) bajo licencia Apache-2.0. Emplea el formato FITQ (trellis) a 3.50 bits por peso, implementado y servido mediante el motor propietario TensorFold, y está optimizada específicamente para GPUs NVIDIA Blackwell (sm_120, RTX PRO 6000 y serie RTX 50; sm_121, DGX Spark).

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B. La cuantización reduce el peso del checkpoint a 37,93 GB y el tronco de texto residente en tarjeta a 15,12 GiB, lo que permite ejecutarlo en GPUs de 24 GB de VRAM. La fidelidad respecto a BF16 es alta: divergencia KL directa de 0,05186 nats/token, 92,76 % de coincidencia top-1 y 99,58 % top-5, con una perplejidad de 3,799 frente a 3,809 del original.

La relevancia actual del modelo reside en su perfil de compromiso: es el nivel compacto de la familia FITQ de aktor-lab, pensado para tarjetas de 24 GB, y ofrece la decodificación plana más rápida en DGX Spark (57,0 tok/s con concurrencia 1). Se recomienda combinarlo con el drafter DFlash2 de 6,00 bpw para decodificación especulativa. Su punto débil declarado es el rendimiento multilingüe, notablemente inferior al resto de dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3 000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ (trellis) a 3.50 bpw; familia completa: 3.00, 3.50, 4.00, 5.00 y 6.00 bpw |
| Idiomas soportados | no disponible (la model card advierte que el multilingue es el dominio mas debil) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario de TensorFold), 37 932 645 504 B (37,93 GB) |
| Tamano del repositorio | 38,0 GB |
| SHA-256 del checkpoint | `b82032efdfbb195ee48647ccc03bdf4b3c00f684dea5819f9f9fe09b99805aba` |
| Digest de pesos | `a944210c315f319dabe068d7b6d80094049fdb3068baeb55ed62b91841467df0` |
| Empaquetado | r4096: cada bloque Hadamard de entrada ≤ 4 096 |
| Residentes en tarjeta (tronco de texto) | 15,12 GiB (admitido con `--card-cap 24`, 212 grupos / 0 rechazados) |
| Tensores MTP | 541 tensores MTP conservados |
| Libreria | tensorfold |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La aportación técnica de esta ficha es la cuantización FITQ (trellis) a 3.50 bits por peso, que incluye una transformada de Hadamard por bloques de entrada de hasta 4 096 elementos (pack r4096) y conserva 541 tensores MTP (multi-token prediction). El checkpoint se sirve mediante TensorFold, un motor propietario del mismo colectivo, con un pase de verificación `fitq verify` superado sobre 33 166 tensores y una admisión de 212 grupos sin rechazos. La model card indica que los tensores MTP sirven con exactitud pero resultan más lentos que la decodificación plana en TensorFold, por lo que recomienda usar el drafter DFlash2 en su lugar.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, con pipeline `text-generation` y plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matemáticas: la evaluación de fidelidad incluye dominios de chat, código, matemáticas, estructurado y herramientas, con perplejidad dentro del ±0,3 % de BF16.
- Generación de código: dominio de código evaluado explícitamente y con velocidades de decodificación medidas (tok/s de código, prosa y estructurado).
- Soporte de tool calling y function calling: dominio de herramientas incluido en el corpus de evaluación de la cuantización.
- Salida estructurada: dominio estructurado evaluado y medido en velocidad.
- Predicción multi-token (MTP): 541 tensores MTP conservados, aunque la model card recomienda no usarlos para decodificación por ser más lentos que la ruta plana.
- Decodificación especulativa: compatible con el drafter `aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`; se reporta paridad greedy plana = DFlash2 en 6/6 casos.
- Concurrencia: paridad solo = c=6 concurrente en 6/6 casos según el receipt del autor.
- Capacidades multilingües: presentes pero notablemente degradadas en este nivel (top-1 multilingüe del 83,6 % frente al 92,76 % global).
- Visión: la variante de 3,00 bpw se sirve solo texto por defecto para ahorrar VRAM, pero FITQ `--vision` está soportado en TensorFold fijado a `c2211054`; no se confirma visión en esta variante de 3,50 bpw.

## Casos de uso

- Asistente conversacional en GPU de 24 GB: el tronco de texto residente ocupa 15,12 GiB, por lo que cabe en tarjetas consumer de gama alta y permite desplegar un asistente multi-turno con el modelo completo sin offloading a CPU.
- Generación de código en pipelines de CI/CD: el dominio de código está evaluado y medido en velocidad; el modelo soporta tool calling, lo que facilita integrarlo en flujos de revisión automática, generación de tests o parcheo de errores.
- Automatización de tareas con herramientas: el dominio de herramientas del corpus de evaluación y el soporte de function calling permiten construir agentes que invocan APIs externas y encadenan pasos.
- Extracción de datos estructurados: el dominio estructurado está evaluado explícitamente y el modelo mantiene una perplejidad cercana a BF16, lo que lo hace apto para convertir texto libre en JSON o formularios.
- Decodificación especulativa de alto rendimiento en DGX Spark: con 57,0 tok/s en decodificación plana a concurrencia 1, es la opción más rápida de la familia para este hardware; combinado con el drafter DFlash2 se obtiene paridad greedy 6/6.
- Servicio concurrente de baja latencia: la paridad solo = c=6 concurrente en 6/6 casos permite atender varias sesiones simultáneas en una sola tarjeta sin degradar la calidad de forma apreciable.
- Razonamiento matemático y resolución de problemas: el dominio de matemáticas está incluido en la evaluación de fidelidad y la perplejidad se mantiene dentro del ±0,3 % de BF16, lo que respalda su uso en tutoría o verificación de cálculos.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente a BF16 (corpus v1, 32 × 2 048 = 65 504 predicciones, ruta de activación A8):

| Nivel | Tamano | KL directa | Top-1 | Top-5 | PPL FITQ vs BF16 | Residentes en tarjeta |
|---|---:|---:|---:|---:|---|---:|
| 6.00 bpw + MTP | 48,41 GB | 0,01596* | 95,82 % | 99,92 % | 3,544 vs 3,550 | 25,29 GiB |
| 5.00 bpw + MTP | 44,17 GB | 0,01922* | 95,40 % | 99,91 % | 3,548 vs 3,549 | 21,35 GiB |
| 4.00 bpw | 40,01 GB | 0,03695 | 93,97 % | 99,71 % | 3,807 vs 3,813 | 17,05 GiB |
| 3.50 bpw + MTP | 37,93 GB | 0,05186 | 92,76 % | 99,58 % | 3,799 vs 3,809 | 15,12 GiB |
| 3.00 bpw | 35,82 GB | 0,09213 | 90,04 % | 99,19 % | 3,801 vs 3,810 | 13,15 GiB |

\* Las filas de 6,00 y 5,00 bpw se midieron en un panel emparejado de 48 documentos (32 005 tokens) y no son directamente comparables con el panel de corpus v1 usado para 4,00, 3,50 y 3,00 bpw.

Fidelidad por dominio en 3,50 bpw: KL multilingüe de 0,143 y top-1 multilingüe del 83,6 %, frente a la KL global de 0,05186 y el top-1 global del 92,76 %. En el nivel de 6,00 bpw la KL multilingüe es de 0,069; en 4,00 bpw, de 0,105; en 3,00 bpw, de 0,249.

Velocidad en DGX Spark (límite de reloj de GPU a 2 200 MHz, greedy, KV en FP8, sin caché de prompt, prompts calibrados de 8K, 400 tokens de salida): 57,0 tok/s en decodificación plana a concurrencia 1, según la model card. No se han publicado en la información disponible los resultados completos de las tablas de velocidad para RTX PRO 6000 Blackwell 96 GB ni para RTX 5090 (la tabla de RTX PRO 6000 aparece truncada).

## Requisitos de hardware

- VRAM estimada: 15,12 GiB de tronco de texto residente en tarjeta, con admisión mediante `--card-cap 24`; el checkpoint completo en disco ocupa 37,93 GB.
- GPUs objetivo: NVIDIA Blackwell sm_120 (RTX PRO 6000, serie RTX 50) y sm_121 (DGX Spark). El motor TensorFold está compilado para estas arquitecturas.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB (por ejemplo RTX 4090 o RTX 5090) gracias a los 15,12 GiB residentes; la model card la describe explícitamente como la variante compacta para tarjetas de 24 GB.
- Opciones de despliegue: exclusivamente el motor TensorFold (rama `qwen4-fitq`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `model.fitq` no es compatible con ellos.
- Latencia y throughput: 57,0 tok/s en decodificación plana a concurrencia 1 en DGX Spark con reloj limitado a 2 200 MHz; paridad solo = c=6 concurrente en 6/6 casos. Las tablas de velocidad para RTX PRO 6000 y RTX 5090 están incompletas en la información disponible.
- Decodificación especulativa: se recomienda emparejarla con `aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`; los tensores MTP incluidos son más lentos que la ruta plana en TensorFold.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.50bpw | 35B totales / 3B activos | no disponible | Apache-2.0 | `model.fitq` (TensorFold) | Hugging Face, 263 descargas |
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B totales / 3B activos | no disponible | Apache-2.0 | `model.fitq` (TensorFold) | Hugging Face |
| Qwen4-35B-A3B-FITQ-6.00bpw | 35B totales / 3B activos | no disponible | Apache-2.0 | `model.fitq` (TensorFold) | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (presumible) | Hugging Face |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Dentro de la propia familia FITQ, el nivel de 3,50 bpw ofrece el mejor equilibrio entre tamano residente (15,12 GiB) y fidelidad (KL 0,05186) para tarjetas de 24 GB; el nivel de 4,00 bpw mejora el top-1 al 93,97 % a cambio de 17,05 GiB residentes, y el de 6,00 bpw alcanza el 95,82 % con 25,29 GiB.

## Limitaciones y advertencias

- Rendimiento multilingüe degradado: KL de 0,143 y top-1 del 83,6 % en 3,50 bpw, el peor dominio de todos los evaluados. La model card recomienda usar 4,00 bpw o superior para cargas multilingües.
- Dependencia de hardware: solo funciona en GPUs NVIDIA Blackwell sm_120 y sm_121 con el motor TensorFold; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Formato propietario: los pesos en `model.fitq` no son safetensors ni GGUF, lo que limita la portabilidad y obliga a usar la herramienta del autor.
- Los tensores MTP incluidos sirven con exactitud pero son más lentos que la decodificación plana en TensorFold; para decodificación especulativa debe usarse el drafter DFlash2.
- La configuración del cuantizador se mantiene privada, lo que impide reproducir la cuantización de forma independiente.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos en la información disponible; la fidelidad medida es respecto a BF16, no respecto a la verdad factual.
- Longitud de contexto no disponible: la model card no especifica la ventana máxima del modelo base.
- Idiomas soportados no disponibles: la model card no enumera los idiomas cubiertos.
- Uso comercial: la licencia Apache-2.0 lo permite, pero las condiciones del motor TensorFold y del modelo base deben verificarse por separado.
- Advertencia de producción: la variante de 3,00 bpw se sirve solo texto por defecto para ahorrar VRAM; en 3,50 bpw no se confirma el soporte de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Todos los modelos del autor: https://huggingface.co/aktor-lab
- Drafter DFlash2 6.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Variante 6.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw
- Variante 5.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw
- Variante 4.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Variante 3.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.00bpw
- Receipt de 3,50 bpw: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n6-fitq-3p50-42d29304-20261204/README.md
- Receipt de 4,00 bpw en RTX PRO 6000: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/qwen4-35b-a3b-fitq-4p0-rtxpro6000-sm120.md
