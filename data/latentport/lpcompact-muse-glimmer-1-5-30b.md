# latentport/LPCompact-Muse-Glimmer-1.5-30B

## Resumen

LPCompact-Muse-Glimmer-1.5-30B es un selector de compactación de memoria de atención entrenado por LatentPort (Simon P. Villani) para el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo de lenguaje autónomo: es un artefacto auxiliar (un checkpoint de safetensors con su config.json) que se expone a través de la API `state.compact()` del runtime LatentPort 0.4.19 o superior y decide qué posiciones del KV cache deben conservarse y cuáles descartarse.

El problema que resuelve es el coste de memoria en inferencia de contexto largo: puntúa los valores de las capas 3, 15 y 31 del modelo base, retiene las posiciones seleccionadas en las 13 capas de atención global y preserva las 39 ventanas deslizantes. Con una ratio por defecto de 8× y activación a partir de 65.536 posiciones físicas, el autor reporta una reducción de almacenamiento KV de aproximadamente el 80 % en BF16, NF4 y GGUF INT4 Q4_K.

Es relevante porque la compactación se aplica sin reentrenar el modelo base y el estado resultante admite append, save/load y fork. La ventana nativa del modelo base es de 1.048.576 posiciones lógicas, y el selector está pensado para escenarios de recuperación sobre historiales muy largos en una única secuencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención (lpcompact_selector) sobre un transformer con atención global y ventanas deslizantes; el artefacto contiene el selector, no los pesos del modelo base |
| Parametros totales | 98.561 según los metadatos del Hub (corresponden al selector; el modelo base Muse-Glimmer-1.5-30B se distribuye por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana nativa del modelo base: 1.048.576 posiciones lógicas; activación normal de la compactación a partir de 65.536 posiciones físicas |
| Tipos de cuantizacion | Selector en safetensors; backend de inferencia compatible con BF16, NF4 y GGUF INT4 Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); el modelo base y las dependencias conservan sus licencias originales |
| Formato de pesos | safetensors (model.safetensors) junto a config.json con arquitectura, política y huellas del checkpoint |

## Arquitectura y entrenamiento

El selector puntúa los valores de las capas 3, 15 y 31 del modelo base y aplica una política que retiene las posiciones elegidas en las 13 capas de atención global, mantiene intactas las 39 ventanas deslizantes y continúa desde el reloj lógico original. La política protege siempre las primeras y las últimas 512 posiciones, con un suelo de 1.024 posiciones, y por defecto aplica una ratio de 8× (ratio=4 retiene más memoria).

El entrenamiento usó el modelo base BF16 congelado para generar todas las características y la supervisión derivada de la atención. La fase de warm-up con etiquetas de registro empleó 16 historiales independientes de 16K y 256 actualizaciones de AdamW. La fase de utilidad añadió 32 historiales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historial y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado solo consume tensores de estado, sin acceso al historial de texto.

## Capacidades

- Compactación de KV cache en inferencia de texto de una única secuencia, con ratio configurable (8× por defecto, 4× para retener más memoria).
- Selección de posiciones en 13 capas de atención global con preservación de 39 ventanas deslizantes.
- Protección determinista de los extremos del contexto: primeras y últimas 512 posiciones, con suelo de 1.024 posiciones.
- Continuidad del reloj lógico: la generación posterior parte del estado original sin reiniciar el contador de posiciones.
- Estado compactado persistente con operaciones de append, save/load y fork.
- Soporte de tres backends de inferencia: BF16 y GGUF (llama.cpp b12977) mediante `latentport[muse]`, y NF4 mediante `latentport[muse-nf4]`.
- No incluye capacidades propias de razonamiento, generación de código, visión, audio, tool calling ni agentes: son capacidades del modelo base, no del selector.
- El selector no procesa imágenes, vídeo, decodificación especulativa ni transferencia de estados compactados entre dispositivos.

## Casos de uso

- Análisis de repositorios extensos: el modelo base puede recibir historiales de cientos de miles de tokens y, con `state.compact()`, mantener en memoria solo 8.192 posiciones globales; la evaluación del autor muestra 32/32 aciertos en búsqueda de funciones de repositorio con memoria compactada.
- Asistentes sobre documentación interna de gran volumen: la compactación a 8× reduce aproximadamente el 80 % del almacenamiento KV (incluidas las ventanas deslizantes), lo que permite servir historiales de 65.537 tokens en una única NVIDIA L40S.
- Recuperación de la última decisión en hilos largos: la tarea "latest decision" obtuvo 32/32 con memoria completa y 32/32 tras compactar, lo que la hace adecuada para reconstruir decisiones recientes en registros extensos.
- Consulta de registros estructurados: la tarea "structured record lookup" mantuvo 32/32 aciertos en ambas condiciones, útil para extraer campos concretos de tablas o logs embebidos en el contexto.
- Recuperación de dos saltos entre documentos: el benchmark registra 20/32 con memoria completa y 22/32 con compactación; es un escenario de QA multi-documento donde conviene validar con datos propios por la variabilidad observada.
- Persistencia de sesiones con fork y reanudación: el estado compactado admite guardado, carga y bifurcación, lo que permite congelar el contexto de una investigación y ramificarlo en varias consultas posteriores sin reprocesar el historial.
- Despliegue en cuantización reducida: la misma compactación 8× con 8.192 posiciones globales obtiene 4/4 en BF16, 4/4 en NF4 y 4/4 en GGUF INT4 Q4_K, lo que facilita ejecutar el modelo base en GPU con presupuesto de memoria limitado.

## Benchmarks y rendimiento

Evaluación del autor con Transformers 5.17.0 sobre ocho sondas para cada uno de ocho historiales independientes por longitud; una respuesta cuenta como correcta si todos los tokens greedy coinciden con la respuesta esperada, incluido el token de fin de turno.

| History tokens | Full memory | 8× compaction | Full-memory answers retained |
| ---: | ---: | ---: | ---: |
| 65.536 | 57/64 | 57/64 | 56/57 |
| 131.072 | 59/64 | 61/64 | 58/59 |

| Task, both lengths combined | Full memory | 8× compaction | Lost after compaction | Gained after compaction |
| --- | ---: | ---: | ---: | ---: |
| Repository function lookup | 32/32 | 32/32 | 0 | 0 |
| Latest decision | 32/32 | 32/32 | 0 | 0 |
| Structured record lookup | 32/32 | 32/32 | 0 | 0 |
| Two-hop document lookup | 20/32 | 22/32 | 2 | 4 |

Evaluación por backend sobre un historial separado de 65.537 tokens, con guardado y recarga del estado compactado antes de preguntar, en una NVIDIA L40S con LatentPort 0.4.19 y Transformers 5.26.0:

| Backend | Global positions retained | Full memory | Restored compacted memory |
| --- | ---: | ---: | ---: |
| BF16 | 8.192 | 4/4 | 4/4 |
| NF4 | 8.192 | 4/4 | 4/4 |
| GGUF INT4 Q4_K | 8.192 | 4/4 | 4/4 |

Los resultados provienen de una única semilla de entrenamiento y de tareas sintéticas de recuperación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que miden capacidades del modelo base y no del selector.

## Requisitos de hardware

- El selector ocupa 98.561 parámetros, por lo que su huella en memoria es despreciable frente al modelo base.
- La memoria total la determina el modelo base Muse-Glimmer-1.5-30B: con 30B parámetros, el orden de magnitud es de decenas de GB en BF16, aproximadamente la mitad en NF4/INT4 y menos en cuantizaciones de 4 bits o inferiores; no se han publicado cifras exactas de VRAM en la información disponible.
- GPU utilizadas en la evaluación del autor: una NVIDIA L40S por backend, para BF16, NF4 y GGUF INT4 Q4_K.
- No se ha publicado si el modelo base cabe en GPU de consumo (RTX 4090, 3090, etc.) ni con qué cuantización.
- Opciones de despliegue: runtime LatentPort 0.4.19 o superior con Python 3.11+ y CUDA PyTorch; backends BF16 y GGUF mediante `latentport[muse]`, y NF4 mediante `latentport[muse-nf4]`; el camino GGUF usa llama.cpp b12977. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput no disponibles; el autor solo reporta la reducción de almacenamiento KV, cifrada en aproximadamente el 80 % con las ventanas deslizantes incluidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| LPCompact-Muse-Glimmer-1.5-30B | Selector de compactación para Muse-Glimmer-1.5-30B | 98.561 (selector) | 1.048.576 lógicas (base) | Apache-2.0 | Publicado en Hugging Face |
| Muse-Glimmer-1.5-30B | Modelo base generativo | 30B (por nombre) | 1.048.576 lógicas | Licencia del upstream, no disponible | Publicado por meta-models |
| Muse-Glimmer-1.5-30B-GGUF (INT4 Q4_K) | Cuantización del modelo base | No disponible | No disponible | Licencia del upstream, no disponible | Publicado por meta-models |

No se dispone de información sobre otros selectores de compactación comparables en la documentación facilitada.

## Limitaciones y advertencias

- La compactación puede descartar evidencia útil; en la tarea de recuperación de dos saltos se perdieron 2 respuestas que la memoria completa sí resolvía.
- La ratio solicitada se aplica solo a las posiciones KV globales; las ventanas locales y los pesos del modelo base permanecen en memoria.
- Los resultados se limitan a tareas sintéticas de recuperación de texto y a una única semilla de entrenamiento; el autor advierte que las respuestas exactas dependen del modelo base y del historial.
- El selector solo admite una secuencia de texto; no cubre imagen, vídeo, decodificación especulativa ni transferencia de estados compactados.
- Con historiales cortos la compactación no tiene efecto: la activación normal empieza en 65.536 posiciones físicas.
- La política protege las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones; información relevante situada en esas zonas no se ve afectada, pero tampoco se optimiza.
- Requiere LatentPort 0.4.19 o superior, Python 3.11+ y CUDA PyTorch; no es un checkpoint utilizable con cargadores estándar de Transformers sin el runtime LatentPort.
- La licencia Apache-2.0 cubre el selector y el código LatentPort, pero el uso del modelo base y de las dependencias (incluido llama.cpp) está sujeto a sus licencias upstream, que no se detallan en la información disponible.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgos de alucinación específicos; hereda los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF INT4 Q4_K del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Repositorio GitHub de LatentPort: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Guía de compactación (sección Muse-Glimmer 1.5 30B): https://github.com/LatentPort/latentport/blob/main/docs/compaction.md#muse-glimmer-15-30b
- LinkedIn del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
