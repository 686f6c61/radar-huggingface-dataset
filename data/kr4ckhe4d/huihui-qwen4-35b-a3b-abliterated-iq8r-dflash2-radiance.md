# kr4ckhe4d/huihui-qwen4-35b-a3b-abliterated-iq8r-dflash2-radiance

## Resumen

Este repositorio contiene un contenedor `.rad` de Radiance 2.9.0 que empaqueta una versión abliterated de Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El autor, kr4ckhe4d, parte del release BF16 de huihui-ai (abliterated en capas 3 a 31) y lo cuantiza con la receta IQ8R de StillDeadcode (int8 rotado sin datos de calibración), añadiendo el drafter DFlash2 de RadixArk para decodificación especulativa e incluyendo la torre de visión, por lo que el pipeline es image-text-to-text.

La relevancia de esta ficha radica en que es un artefacto muy específico: un contenedor optimizado para ROCm y GPUs AMD (Radeon AI PRO R9700 y RX 9070 XT), con cuantización int8 por bloques de 128 en la dimensión K, tabla n-gram de 19,1 GiB en E4M3 y decodificación especulativa con 7 tokens de borrador. El repositorio ocupa 58,2 GB y el archivo principal `.rad` mide 54,20 GiB. La licencia es Apache 2.0, pero el propio autor advierte de que el filtrado de seguridad está significativamente reducido y recomienda uso experimental, no producción ni aplicaciones públicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con torre de visión; trunk, experto compartido y 256 expertos enrutados; matrices de mezcla hyper-connection; tabla n-gram por capa (PLE) |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens en la configuración de ejemplo; el comando de conversión usa `--max-ctx 200000` |
| Tipos de cuantizacion | IQ8R: int8 por bloques de 128 en K con rotación Hadamard y escala bf16 por (fila, 128 de K), round-to-nearest con búsqueda de escala; hyper-connection E4M3 con escalas f32; tabla PLE en E4M3 con escala fija; `lm_head` en int8; router, norms, embedding y torre de visión en bf16; drafter DFlash2 en int8 rotado con cabeza en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (54,20 GiB), más dos archivos `.recipe` (qwen4-35b-a3b-df2.recipe y qwen4-35b-a3b-iq8r.recipe) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados más un experto compartido, y con una tabla n-gram por capa (PLE) que ocupa 19,1 GiB del archivo en formato E4M3 bajo una escala fija. Sobre esa base, huihui-ai aplicó una ablación de rechazos (abliterated) en las capas 3 a 31, lo que elimina la dirección de rechazo del modelo sin reentrenarlo desde cero. La cuantización posterior es data-free: no se usa dataset de calibración, sino rotación Hadamard de cada bloque de 128 en la dimensión K y búsqueda de escala para el redondeo a int8. La tabla PLE resultante es byte-idéntica a la del IQ8R estándar de StillDeadcode, ya que la ablación no la modifica.

El contenedor incorpora además el drafter RadixArk/Qwen4-35B-A3B-Dflash2, entrenado sobre Qwen4 estándar, como modelo de borrador para decodificación especulativa; la capa MTP no se escribe porque el contenedor redacta con DFlash2. La conversión se realizó en CPU en 29 minutos con `rad-convert`, copiando la carpeta `tokenizer-compat/` desde Qwen/Qwen4-35B-A3B porque el repositorio de huihui no la incluye. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable: el template de Qwen4 acepta los niveles `low`, `high` y `xhigh`; sin nivel explícito piensa en `high`. Los presupuestos de ejemplo son 2.048 tokens para `low`, 8.192 para `high` y 12.288 para `xhigh`.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión incluida en el contenedor, que permanece en bf16. El autor indica que el archivo nombra correctamente los colores de una imagen de prueba con dos colores.
- Generación de código, matemáticas y demostraciones: en las pruebas de velocidad se usan prompts de historia, explicación, código y demostración; el archivo responde correctamente a `17*23`.
- Decodificación especulativa con DFlash2 (7 tokens de borrador y ventana adaptativa en la configuración de ejemplo), orientada a reducir la latencia de decodificación.
- Soporte de agentes y multi-turno mediante instantáneas del estado delta-net en disco (`checkpoint-dir`), que permiten reutilizar el prefijo entre turnos de agente.
- Capacidades multilingües: no disponible (el campo de idiomas del repositorio no está relleno).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD con dos GPUs: el contenedor está pensado para ROCm y Radiance 2.9.0, con `tp: 2` sobre una Radeon AI PRO R9700 (32 GB) y una RX 9070 XT (16 GB), lo que permite servir el modelo con contexto de 128K en hardware de consumo profesional.
- Decodificación de alta velocidad en pipelines interactivos: con DFlash2 se midieron 293,5 tok/s de decodificación en el par de GPUs citado, adecuado para asistentes de chat o generación de código con baja latencia percibida.
- Procesamiento de documentos largos con imagen: la ventana de 131.072 tokens y la torre de visión permiten tareas de image-text-to-text sobre documentos extensos, aunque la tabla n-gram conviene colocarla en NVMe (`ngram-placement: disk=/ngram`) para no penalizar la memoria fijada.
- Agentes multi-turno con reutilización de prefijo: el `checkpoint-dir` guarda instantáneas del estado delta-net en disco para que los turnos sucesivos de un agente reutilicen su prefijo, reduciendo el coste de prefill.
- Investigación sobre modelos sin filtrado de seguridad: el modelo está orientado a experimentación con salidas sin censura, útil para estudiar comportamientos de rechazo o para tareas creativas donde el filtrado resulta limitante, siempre con revisión humana.
- Evaluación comparativa de cuantizaciones: los archivos `.recipe` permiten reproducir la conversión y comparar IQ8R frente a Q8_0 o UD-Q6_K_XL de llama.cpp en pruebas de KLD y coincidencia de top token.
- Servicio de razonamiento con presupuesto de pensamiento controlado: los niveles `low`, `high` y `xhigh` con presupuestos de tokens permiten ajustar el coste computacional según la tarea (por ejemplo, `low` con 2.048 tokens para clasificación y `xhigh` con 12.288 para demostraciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de calidad de cuantización y velocidad:

| Metrica | Valor | Contexto |
|---|---|---|
| KLD medio vs BF16 | 0,0265 | Receta IQ8R de StillDeadcode sobre Qwen4 estándar, 32 prompts de chat, top-20 |
| Coincidencia de top token | 96,3 % | Mismo test |
| KLD de llama.cpp Q8_0 | 0,0238 | Mismo test |
| KLD de UD-Q6_K_XL | 0,0267 | Mismo test |
| Decodificación con DFlash2 | 293,5 tok/s | R9700 + RX 9070 XT, tp 2, 128K, bf16 KV, greedy, thinking off, 4 prompts x 512 tokens, dos ejecuciones |
| Decodificación IQ8R estándar | ~309 tok/s | Mismo setup; el drafter se entrenó sobre Qwen4 estándar |
| Prefill | ~5,5K tok/s a 8K y ~6,1K tok/s a 30K | Mismo setup |

La calidad de este archivo concreto no se midió: no había referencia BF16 del modelo de huihui disponible. Los valores de KLD corresponden a la misma receta aplicada a Qwen4 estándar.

## Requisitos de hardware

- VRAM: el archivo `.rad` ocupa 54,20 GiB. Con `tp: 2` sobre 32 GB + 16 GB, Radiance dimensiona ambos rangos según la tarjeta menor y exige un pool de host fijado de 11 GiB (las configuraciones de 8 y 10 GiB se rechazan al arranque); bloquea unos 13,9 GiB de RAM de host.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) y RX 9070 XT (16 GB) en par con `tp: 2`; el contenedor está construido para ROCm y Radiance 2.9.0 (`stilldeadcode/radiance:2.9.0`). No hay datos de funcionamiento en NVIDIA.
- GPU de consumo: cabe en un par de GPUs AMD de consumo/profesional de 32 GB + 16 GB con `host-pool-mib: 11264`; no cabe en una sola GPU de 16 GB ni de 24 GB.
- Opciones de despliegue: Radiance 2.9.0 en Docker sobre ROCm, con `tp: 2`, `kv-cache-dtype: bf16`, `max-num-seqs: 4`, `max-model-len: 131072`, `num-speculative-tokens: 7` y `draft-window: adaptive`. La tabla n-gram puede residir en disco (`ngram-placement: disk=/ngram`) y la torre de visión en RAM (`vision-tower-placement: ram`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 293,5 tok/s de decodificación con DFlash2 y ~5,5K/6,1K tok/s de prefill a 8K/30K en el setup citado. Con la tabla n-gram en una SSD SATA, un prompt de ~118K tardó 72 s frente a 16 s en NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este contenedor (huihui Qwen4-35B-A3B IQ8R + DFlash2) | 35B totales / 3B activos | 131.072 (hasta 200.000 en conversión) | 293,5 tok/s decode; KLD de referencia 0,0265 sobre Qwen4 estándar | Apache 2.0 | Radiance `.rad`, ROCm |
| StillDeadcode/qwen4-35b-a3b-iq8r-rtn | 35B totales / 3B activos | no disponible | ~309 tok/s decode en el mismo setup; KLD 0,0265 vs BF16 | no disponible | Radiance `.rad` |
| llama.cpp Q8_0 de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | KLD 0,0238 vs BF16 en el mismo test | no disponible | GGUF |
| llama.cpp UD-Q6_K_XL de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | KLD 0,0267 vs BF16 en el mismo test | no disponible | GGUF |

La diferencia principal frente a las alternativas es la ablación de rechazos en capas 3 a 31 y el empaquetado con DFlash2 y torre de visión en un único contenedor para ROCm; el rendimiento de decodificación es ligeramente inferior al IQ8R estándar porque el drafter se entrenó sobre Qwen4 sin ablacionar.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: el propio autor advierte del riesgo de salidas sensibles o controvertidas y de que el modelo no es adecuado para audiencias generales, menores ni aplicaciones que requieran filtrado estricto.
- Responsabilidad legal y ética: el usuario debe asegurarse de que su uso cumple la legislación local y se recomienda uso experimental, no producción ni uso comercial de cara al público.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para este archivo; la calidad solo se ha comprobado de forma anecdótica (`17*23` y una imagen de dos colores).
- Calidad no medida en este archivo: no había referencia BF16 del modelo de huihui, por lo que los valores de KLD proceden de la receta aplicada a Qwen4 estándar.
- Restricciones de contexto: la configuración de ejemplo limita a 131.072 tokens aunque la conversión admite 200.000; con la tabla n-gram en SSD SATA el prefill de prompts largos se degrada notablemente (72 s frente a 16 s para ~118K).
- Requisitos de memoria estrictos: con `tp: 2` el pool de host de 8 y 10 GiB se rechaza al arranque; se necesitan 11 GiB fijados y unos 13,9 GiB de RAM de host.
- Compatibilidad limitada: el formato `.rad` y el runtime Radiance 2.9.0 sobre ROCm no son intercambiables con ecosistemas GGUF, vLLM o TGI; el repositorio no incluye `tokenizer-compat/` y hubo que copiarlo desde Qwen/Qwen4-35B-A3B.
- Idiomas soportados no disponibles: no se ha documentado la cobertura multilingüe de esta versión.
- Sin datos de tool calling ni de agentes más allá del mecanismo de reutilización de prefijo mediante instantáneas delta-net.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kr4ckhe4d/huihui-qwen4-35b-a3b-abliterated-iq8r-dflash2-radiance
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta IQ8R de referencia: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker de Radiance 2.9.0: `stilldeadcode/radiance:2.9.0`
