# MichaelAnthony/qwen4-35b-a3b-basalt-2x5060ti

## Resumen

Repositorio de configuración de inferencia para Qwen4-35B-A3B sobre Basalt v0.7.3, un motor de inferencia CUDA desarrollado por jesdga95. El autor, MichaelAnthony, publica una configuración ajustada y medida para servir el modelo en dos tarjetas NVIDIA RTX 5060 Ti de 16 GB (arquitectura Blackwell, sm_120), junto con la unidad systemd, un gate de disponibilidad de GPU y los resultados de rendimiento de cada variante probada.

Qwen4-35B-A3B es un modelo MoE de la familia Qwen4-Exp con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El pack NVFP4 ocupa unos 34,4 GB en disco y unos 26,8 GiB en memoria cargada, repartidos entre aproximadamente 20 GiB de VRAM y unos 7 GiB de expertos residentes en RAM del sistema. El modelo soporta un contexto nativo de 1.048.576 tokens, aunque esta configuración sirve 131.072.

La relevancia del repositorio es práctica: demuestra que dos GPU de consumo de gama media (unos 430 USD cada una) pueden igualar en decodificación de un solo usuario a una tarjeta de estación de trabajo de 32 GB (Radeon AI PRO R9700, unos 2.000 USD), dentro de un margen del ±15 % según el tipo de contenido. También documenta de forma honesta dónde no compite: la concurrencia y el prefill agregado favorecen claramente a la tarjeta única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-Exp MoE; 40 capas (30 gated delta-net + 10 QSA sparse attention con indexer) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 131.072 servidos en esta configuración |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (calibrado), int8 en proyecciones densas, int8 en cabeza de salida, FP8 en hyper-connections, IQ4_NL en tabla n-gram; variante NVFP4 KV disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Pack propietario de Basalt (`Qwen4-35B-A3B-NVFP4.basalt`); checkpoint base en BF16 |
| Expertos | 256 enrutados por capa, top-8 + 1 compartido |
| Drafters incluidos | MTP (usado en esta configuración) y RadixArk DFlash 2 block drafter |
| Tamano del pack | ~34,4 GB en disco; ~26,8 GiB cargados (~20 GiB VRAM + ~7 GiB RAM) |
| Motor de inferencia | Basalt v0.7.3, CUDA 13, compilado desde fuente con `-DBASALT_MODELS=qwen4exp` |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido de la familia Qwen4-Exp. De las 40 capas, 30 emplean gated delta-net (una variante de atención lineal con estado recurrente) y 10 emplean QSA sparse attention con indexer, lo que reduce el coste cuadrático de la atención en secuencias largas y permite el contexto nativo de más de un millón de tokens. Cada capa enruta entre 256 expertos, activando los 8 mejores más 1 experto compartido. El modelo incorpora hyper-connections y PLE n-gram embedding, una tabla de embeddings de n-gramas cuantizada en IQ4_NL dentro del pack.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El pack de cuantización incluye dos drafters para decodificación especulativa: MTP (multi-token prediction), que es el que usa esta configuración, y RadixArk DFlash 2 block drafter. Según las mediciones del autor, MTP alcanza una tasa de aceptación de borrador del 56 % en conversación y prosa larga, del 73 % en JSON estructurado y del 77 % en generación de código.

## Capacidades

- Generación de texto en cuatro cargas de trabajo medidas: conversación, prosa larga, JSON estructurado y generación de código.
- Razonamiento con presupuesto de thinking acotado por defecto en esta configuración (el autor indica que el motor Radiance, en comparación, gasta entre 63 y 120 tokens de razonamiento por petición en el test de 8 usuarios).
- Generación de código con tasa de aceptación de borrador MTP del 77 %.
- Salida JSON estructurada, la carga con mayor velocidad medida (277 tok/s).
- Contexto largo: hasta 131.072 tokens servidos, con opción de cuantizar la KV en NVFP4 para reducir a la mitad la memoria de caché.
- Decodificación especulativa mediante MTP integrado en el pack.
- Caché de conversación: una petición repetida en caliente es aproximadamente 4 veces más rápida.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling, function calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Generación de JSON estructurado en producción: con 277 tok/s de decodificación y una tasa de aceptación MTP del 73 %, es la carga más eficiente de esta configuración. Adecuado para extracción de campos, clasificación con esquema fijo y respuestas de API que deban validarse contra un JSON Schema.
- Asistencia de código en editor o pipeline: 239 tok/s en generación de código con 77 % de aceptación de borrador. El contexto de 131.072 tokens permite incluir varios ficheros del repositorio en el prompt.
- Chat conversacional multi-turno: 183 tok/s por usuario y caché de conversación que acelera unas 4 veces las peticiones repetidas. El TTFT de unos 0,2 s en prompts cortos lo hace viable para interfaces interactivas.
- Servicio para un equipo pequeño (hasta 8 usuarios concurrentes): 376 tok/s de pico agregado y 283 tok/s sostenidos, con 44-57 tok/s por usuario a 8 vías. Adecuado para un servidor interno de desarrollo con 8 slots configurados.
- Procesamiento de documentos largos: el contexto servido de 131.072 tokens y el prefill de 5.542 tok/s en prompts de ~8k tokens permiten resumir o analizar documentos extensos; para contextos muy largos conviene activar la KV en NVFP4, que reduce a la mitad su memoria sin cambiar la velocidad en contexto corto.
- Despliegue en hardware de consumo con presupuesto ajustado: dos RTX 5060 Ti de 16 GB cuestan aproximadamente la mitad que una Radeon AI PRO R9700 y una fracción de una RTX 5090, con rendimiento de un solo usuario dentro del ±15 % de la R9700.
- Evaluación comparativa de motores de inferencia: el repositorio incluye el harness y las mediciones de cuatro variantes de configuración (split + MTP + int8 KV, peer + MTP, peer + DFlash 2, split + MTP + NVFP4 KV), útil como referencia para decidir configuraciones en tarjetas pequeñas.

## Benchmarks y rendimiento

Decodificación de un solo usuario (Basalt v0.7.3, 2× RTX 5060 Ti 16 GB, split + MTP + int8 KV):

| Carga de trabajo | tok/s | Aceptación MTP |
|---|---:|---:|
| JSON estructurado | 277 | 73 % |
| Generación de código | 239 | 77 % |
| Conversacional | 183 | 56 % |
| Prosa larga | 148 | 56 % |

Escalado:

| Métrica | Valor |
|---|---:|
| Throughput agregado a 8 usuarios | 376 tok/s pico (283 sostenidos) |
| Velocidad por usuario a 8 vías | 44-57 tok/s |
| Prefill, prompt de ~8k tokens | 5.542 tok/s |
| Time-to-first-token, prompt corto | ~0,2 s |
| Prompt repetido en caliente | ~4× más rápido (caché de conversación) |

Comparativa directa el mismo día contra Radiance 0.2.3 (pack `iq4r-v4`, DFlash2 adaptativo hasta 15 tokens, KV int8, 262k de contexto, 32 slots) en una Radeon AI PRO R9700 (32 GB, 640 GB/s, 300 W, RDNA4):

| Carga de trabajo | Basalt, 2× 5060 Ti | Radiance, 1× R9700 | Diferencia |
|---|---:|---:|---|
| Conversacional | 183 | 144 | Basalt +27 % |
| Prosa larga | 148 | 167 | Radiance +13 % |
| JSON estructurado | 277 | 318 | Radiance +15 % |
| Código | 239 | 227 | Basalt +5 % |
| Throughput agregado a 8 vías | 283 tok/s | 625 tok/s | Radiance +121 % |
| Prefill, ~8k tokens | 5.542 tok/s | 6.759 tok/s | Radiance +22 % |
| Slots concurrentes | 8 | 32 | — |
| Contexto máximo servido | 131k | 262k | — |

Variantes de configuración medidas con las mismas cuatro cargas:

| Variante | Chat | Prosa | JSON | Código | Veredicto |
|---|---:|---:|---:|---:|---|
| split + MTP + int8 KV (este repo) | 183 | 148 | 277 | 239 | ganadora |
| peer + MTP | 171 | 142 | 280 | 215 | sin ganancia |
| peer + DFlash 2 | 162 | 157 | 258 | 223 | DFlash2 cuesta más de lo que ahorra en tarjetas pequeñas |
| split + MTP + NVFP4 KV | 180 | 146 | 276 | 239 | misma velocidad en contexto corto; mitad de memoria KV |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son de rendimiento de inferencia, no de precisión de tareas.

## Requisitos de hardware

- VRAM estimada: ~20 GiB de VRAM más ~7 GiB de RAM del sistema para los expertos residentes, sobre un pack de ~34,4 GB en disco y ~26,8 GiB cargados. Con KV en NVFP4 se reduce a la mitad la memoria de caché KV.
- GPU recomendadas: 2× NVIDIA RTX 5060 Ti 16 GB (Blackwell, sm_120, ~448 GB/s cada una) como configuración de referencia. Una RTX 5090 (~1.792 GB/s) alcanza ~600 tok/s en este modelo según el autor.
- Cabe en GPU de consumo: sí, en dos RTX 5060 Ti de 16 GB. La decodificación está limitada por ancho de banda; dos tarjetas de 448 GB/s no pueden igualar a una de 1.792 GB/s en un solo usuario, pero compiten en precio.
- Requisitos de sistema del autor: 32 GB de RAM, CPU x86-64 de 16 núcleos con AVX2, Ubuntu Linux, systemd de usuario sin root.
- Opciones de despliegue: Basalt v0.7.3 con CUDA 13, compilado desde fuente con `-DBASALT_MODELS=qwen4exp`; descarga del pack con `hf download jesdga/Qwen4-35B-A3B-Basalt Qwen4-35B-A3B-NVFP4.basalt --local-dir models`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de ~0,2 s en prompt corto; 5.542 tok/s de prefill en ~8k tokens; 148-277 tok/s de decodificación por usuario según carga; 376 tok/s de pico agregado a 8 usuarios.

## Comparativa con modelos similares

| Modelo / configuración | Parámetros | Contexto | Rendimiento de decodificación (1 usuario) | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B en Basalt, 2× RTX 5060 Ti 16 GB | 35B totales / ~3B activos | 131k servidos (1.048.576 nativos) | 148-277 tok/s | apache-2.0 | 2× 5060 Ti 16 GB (~860 USD) |
| Qwen4-35B-A3B en Radiance, 1× Radeon AI PRO R9700 | 35B totales / ~3B activos | 262k servidos | 144-318 tok/s | apache-2.0 | 1× R9700 32 GB (~2.000 USD) |
| Qwen4-35B-A3B en Basalt, 1× RTX 5090 | 35B totales / ~3B activos | no disponible | ~600 tok/s | apache-2.0 | 1× RTX 5090 |

La comparativa se limita a la misma familia de modelo bajo distintos motores y hardware, que es lo que documenta el repositorio. No se dispone en la información proporcionada de modelos alternativos de otros desarrolladores con los que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La concurrencia es el punto débil de esta configuración: 283 tok/s agregados a 8 vías frente a 625 tok/s de una R9700, y solo 8 slots frente a 32. El reparto entre dos tarjetas implica un viaje entre tarjetas por capa y por token.
- La decodificación está limitada por ancho de banda de memoria: dos tarjetas de 448 GB/s no pueden igualar a una de 1.792 GB/s en un solo usuario, sea cual sea la configuración.
- DFlash 2 no aporta en tarjetas de 16 GB: el coste del pase de borrador supera la ganancia de aceptación. Es una función para tarjetas grandes, donde según el autor duplica la velocidad en salida estructurada en una RTX 5090.
- El modo peer no aporta ganancia frente a split en dos tarjetas idénticas de 16 GB.
- El presupuesto de thinking está acotado por defecto en esta configuración; si la tarea requiere razonamiento extenso, hay que ajustarlo. En la comparativa, las peticiones de Radiance gastaron entre 63 y 120 tokens de razonamiento cada una y algunas alcanzaron el límite sin terminar.
- No hay datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni de sesgos conocidos del modelo en la información disponible.
- No se documentan los idiomas soportados ni capacidades de tool calling, agentes o visión.
- La licencia del modelo base es Apache 2.0, permisiva para uso comercial, pero el pack de cuantización y el motor Basalt son artefactos de terceros cuyos términos no se detallan en la información disponible.
- El repositorio no tiene descargas ni likes en el momento de la consulta y la librería declarada es `basalt`, no `transformers`; la integración con el ecosistema estándar de Hugging Face no está documentada.
- El modelo y el repositorio tienen fecha de creación de diciembre de 2026; verificar la vigencia de las versiones de Basalt (v0.7.3) y CUDA (13) antes de reproducir las mediciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MichaelAnthony/qwen4-35b-a3b-basalt-2x5060ti
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
