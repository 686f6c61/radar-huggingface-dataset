# MESHIVEAI/Qwen-3.8-27B-Q4_K_M-Imatrix

## Resumen

Qwen-3.8-27B-Q4_K_M-Imatrix es una cuantización GGUF de 4 bits del modelo Qwen/Qwen3.8-27B, publicada por MESHIVEAI. No se trata de un modelo entrenado desde cero, sino de una conversión a Q4_K_M realizada con una importance matrix (imatrix) calibrada sobre texto en inglés, orientada a su ejecución con llama.cpp, Ollama y otros runtimes compatibles con GGUF. El modelo base cuenta con 27.320.697.856 parámetros y una arquitectura híbrida denominada `qwen35`, compuesta por 65 bloques: 48 capas Gated DeltaNet de estado constante y 17 capas de atención completa.

La relevancia de esta publicación reside en la documentación cuantitativa del proceso: el autor mide la degradación frente al GGUF F16 de referencia sobre el conjunto de test completo de Wikitext-2 (296.960 tokens, 580 chunks) y demuestra que la imatrix reduce la divergencia KL media un 31% respecto a una cuantización Q4_K_M idéntica sin imatrix, con un incremento de perplejidad de solo +0,0092 frente a F16. También publica mediciones de velocidad y requisitos de VRAM por profundidad de contexto.

El contexto de entrenamiento declarado es de 262.144 tokens, con un vocabulario de 248.320 entradas y pesos distribuidos en Q4_K (439 tensores), Q6_K (67) y F32 (360). El repositorio ocupa 16,8 GB y el fichero GGUF pesa 15,65 GiB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` híbrida: 65 bloques (48 Gated DeltaNet + 17 atención completa) |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens entrenados (ver limitaciones) |
| Tipos de cuantizacion | Q4_K_M con imatrix; pesos Q4_K ×439, Q6_K ×67, F32 ×360 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero de 15,65 GiB / 16.810.714.624 bytes) |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen3.8-27B |
| Metodo de cuantizacion | llama.cpp con importance matrix calibrada en inglés (326k tokens) |
| Dataset de calibración | Wikitext |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida poco habitual: de los 65 bloques, 48 son capas Gated DeltaNet con estado constante y solo 17 son capas de atención completa con caché KV creciente. Esta proporción tiene una consecuencia directa sobre el coste de inferencia en contextos largos, ya que únicamente 17 capas acumulan estado por token. Las 17 capas de atención usan 4 cabezas KV con dimensión de cabeza 512 en F16, según los cálculos de KV cache que el autor documenta en la model card.

Sobre el entrenamiento del modelo base (composición del dataset, número de tokens, uso de RLHF o DPO) no se proporciona información en los materiales disponibles. La model card de esta cuantización se centra exclusivamente en el proceso de cuantización y en su evaluación.

La innovación técnica documentada es el uso de una importance matrix para el quantizer de 4 bits. La imatrix se construyó con 326.000 tokens de texto en inglés y se aplicó sobre el mismo GGUF F16 y la misma receta Q4_K_M que la variante sin imatrix, de modo que ambos ficheros tienen idéntico tamaño de datos de tensor y solo difieren en los valores elegidos por el cuantizador. El autor compara el resultado con el marcador de referencia de llama.cpp, que reporta una mejora de KLD de aproximadamente el 10% con una imatrix de 10M de tokens, frente al 31% obtenido aquí con 326k tokens.

## Capacidades

- Generación de texto conversacional en inglés y coreano, según los idiomas declarados en la model card.
- Razonamiento y respuesta multi-turno, con plantilla de chat propia del modelo base (el autor advierte explícitamente de no usar ChatML ni fijar plantilla manual).
- Procesamiento de contextos largos: hasta 262.144 tokens declarados, con degradación de velocidad medida a 16k, 64k y 128k.
- Ejecución como servidor compatible con la API de OpenAI mediante `llama-server`.
- Integración con Ollama y LM Studio a través de Modelfile.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto declarados y un consumo de VRAM de ~27 GB a 128k, el modelo permite analizar contratos, informes o bases de código extensas en una sola pasada sobre una GPU de 32 GB.
- Asistente conversacional autoalojado en inglés o coreano: la licencia Apache 2.0 y el formato GGUF permiten desplegar un endpoint compatible con OpenAI mediante `llama-server` sin dependencia de proveedores externos.
- Generación de texto en estaciones de trabajo con GPU de consumo: a 8k de contexto el modelo cabe en ~18 GB de VRAM, lo que lo hace utilizable en tarjetas de 24 GB como la RTX 4090 con todas las capas offloaded.
- Prototipado e investigación sobre cuantización: la model card documenta la metodología de medición (KLD, top-token agreement, RMS Δp, perplejidad) de forma reproducible, lo que sirve como referencia para evaluar otras cuantizaciones con imatrix.
- Despliegue en CPU con 32 GB de RAM: el autor confirma que la inferencia solo en CPU es viable, lo que habilita entornos sin GPU para tareas de baja concurrencia.
- Evaluación comparativa de calidad de cuantización en dominios fuera del inglés: la propia model card incluye una medición sobre Wikipedia en coreano (1.123.328 tokens) que sirve de plantilla para auditar la degradación en otros idiomas.
- Servicio de inferencia por minutos en cloud con GPU: el autor documenta el despliegue en pods con RTX PRO 6000 Blackwell (96 GB) facturados por minuto, adecuado para cargas intermitentes.

## Benchmarks y rendimiento

Calidad de cuantización medida sobre el conjunto de test completo de Wikitext-2 (296.960 tokens, 580 chunks) frente al GGUF F16 de referencia (PPL 6,9527 ± 0,0450):

| Metrica | Este modelo (imatrix) | Q4_K_M sin imatrix | Mejora |
|---|---|---|---|
| Divergencia KL media (↓) | 0,017486 ± 0,000201 | 0,025196 ± 0,000291 | −31% |
| Acuerdo en token top (↑) | 94,18% ± 0,06 | 92,97% ± 0,07 | +1,21 pp |
| RMS Δp (↓) | 3,583% ± 0,034 | 4,305% ± 0,040 | −17% |
| Δp medio (↓) | −0,124% ± 0,009 | −0,195% ± 0,011 | −36% |
| Perplejidad | 6,9619 | 6,9755 | — |
| ΔPPL vs F16 (↓) | +0,0092 ± 0,0041 | +0,0228 ± 0,0050 | −60% |

Verificación fuera de dominio sobre Wikipedia en coreano (`wikimedia/wikipedia`, `20231101.ko`, 1.123.328 tokens):

| Metrica | F16 | Este modelo | Sin imatrix |
|---|---|---|---|
| Perplejidad | 6,8782 | 6,9485 | 6,9596 |
| Degradación vs F16 | — | +1,02% | +1,18% |

Velocidad medida en una RTX PRO 6000 Blackwell Workstation Edition (96 GB), CUDA 13.0, build de llama.cpp `d077b4c21`, todas las capas offloaded:

| Profundidad de contexto | Prefill (pp4096) | Generación (tg128) | tg retenido |
|---|---|---|---|
| 0 | 4.019 t/s | 79,85 t/s | 100% |
| 16.384 | 3.474 t/s | 73,83 t/s | 92% |
| 65.536 | 2.276 t/s | 64,37 t/s | 81% |
| 131.072 | 1.571 t/s | 54,85 t/s | 69% |

La generación está limitada por ancho de banda de memoria, operando a aproximadamente 1,29 TB/s, un 72% del pico teórico de la tarjeta.

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Peso de los pesos: 15,65 GiB. El autor advierte explícitamente que 16 GB de VRAM no es suficiente.
- VRAM total estimada incluyendo caché KV: ~18 GB a 8k de contexto, ~20 GB a 32k, ~23 GB a 64k y ~27 GB a 128k.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para las mediciones publicadas; viable en tarjetas de 24 GB (RTX 4090, RTX 3090) hasta 64k de contexto; se requiere una tarjeta de 32 GB para 128k.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con contexto de hasta 64k; en 16 GB no cabe.
- Reducción de caché KV: usar `--cache-type-k q8_0 --cache-type-v q8_0` para aproximadamente la mitad de VRAM de caché, o reducir capas offloaded con `-ngl`.
- CPU: funciona solo con CPU si se dispone de 32 GB de RAM de sistema.
- Opciones de despliegue: llama.cpp (build reciente con soporte `qwen35`), `llama-server` como API compatible con OpenAI, Ollama y LM Studio (ambos requieren versión reciente de su llama.cpp embebido).
- Throughput medido: 79,85 t/s de generación y 4.019 t/s de prefill a contexto cero en RTX PRO 6000 Blackwell; 54,85 t/s de generación a 131k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-3.8-27B-Q4_K_M-Imatrix (este) | 27,32 B | 262.144 | GGUF Q4_K_M | Apache 2.0 | Cuantización con imatrix; KLD 0,017486 vs F16 |
| Qwen-3.8-27B Q4_K_M sin imatrix | 27,32 B | 262.144 | GGUF Q4_K_M | Apache 2.0 | Misma receta sin imatrix; KLD 0,025196 |
| Qwen/Qwen3.8-27B (F16) | 27,32 B | 262.144 | safetensors / GGUF F16 | Apache 2.0 | Referencia de calidad; PPL 6,9527 en Wikitext-2 |

No se dispone de datos de benchmarks de conocimiento que permitan comparar con modelos de otros desarrolladores de tamaño similar. La comparación disponible se limita a las tres variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- La model card incluye una sección "Known issues" enlazada desde el dato de contexto, pero su contenido no está recogido en la información disponible; conviene revisarla antes de desplegar en producción.
- La imatrix se calibró sobre texto en inglés (326k tokens), por lo que la mejora medida en Wikitext-2 es el mejor caso. En coreano la degradación frente a F16 es de aproximadamente +1,02%, frente a un +1,18% sin imatrix: la imatrix reduce la brecha pero no la cierra.
- La medición en coreano solo reporta perplejidad, sin las estadísticas emparejadas por token del modo de divergencia KL; el autor la califica de indicativa y no de tamaño de efecto establecido.
- Solo se declaran los idiomas inglés y coreano. El rendimiento en castellano no está documentado y no debería asumirse.
- Riesgo de alucinación: no cuantificado en la información disponible. La model card no incluye evaluaciones de veracidad ni de sesgo.
- Sesgos conocidos: no documentados en la información disponible.
- La cuantización a 4 bits introduce una divergencia medible frente a F16 (KLD 0,017486, acuerdo en token top del 94,18%); para tareas sensibles a la distribución exacta de salida puede ser preferible una cuantización de mayor precisión.
- Requiere un build de llama.cpp con soporte de la arquitectura `qwen35`; versiones anteriores fallan al cargar con error de tensor o arquitectura. Ollama y LM Studio deben actualizarse igualmente.
- No se debe fijar una plantilla de chat manualmente ni usar ChatML; debe emplearse la plantilla propia del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución correspondiente y verificarse las condiciones del modelo base Qwen/Qwen3.8-27B.
- El modelo tiene 0 likes y 264 descargas en el momento de la consulta, con fecha de creación de 2026-08-24; es una publicación reciente con poca validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/MESHIVEAI/Qwen-3.8-27B-Q4_K_M-Imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Servicio de GPU del autor: https://meshive.ai/pods
- Dataset de calibración (Wikitext): no disponible como enlace directo en la información proporcionada
- Dataset de evaluación en coreano (`wikimedia/wikipedia`, `20231101.ko`): no disponible como enlace directo en la información proporcionada
- Paper, blog o repositorio adicionales: no disponible en la información proporcionada
