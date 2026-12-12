# ITheEqualizer/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB es una cuantización extrema del modelo Qwen4-35B-A3B (un MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token) realizada por el usuario ITheEqualizer bajo la técnica LookAtMyQuant. El objetivo es permitir la inferencia de un modelo de esta escala en dispositivos con un presupuesto de memoria muy reducido: 3,5 GB de RAM en pico y 10,6 GB de almacenamiento flash, lo que lo hace apto para un smartphone o un portátil con 8 GB de memoria.

La innovación principal es una división del checkpoint en dos partes: pesos "calientes" (capas densas, cabeza de salida, embeddings y los expertos enrutados más utilizados) que residen permanentemente en RAM, y expertos "fríos" que se transmiten bajo demanda desde flash mediante `os.pread` con un caché LRU de 256 MB. Incorpora además una tabla n-grama de 100 millones de tokens con precisión de cola de 2-3 bits, y dos modos de enrutador conmutables (`stock` y `fast`) que intercambian precisión por reducción del tráfico de lectura.

El modelo se distribuye con el runtime propio LookAtMyQuant, que soporta Apple Silicon (MLX) y NVIDIA CUDA. Es relevante porque demuestra que un MoE de 35B puede ejecutarse en hardware de consumo muy limitado manteniendo una precisión combinada del 85,17% en el conjunto de evaluación de 263 ítems del autor, a costa de un rendimiento de decodificación moderado (alrededor de 60-160 tokens/s según plataforma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con división RAM/flash y enrutadores conmutables |
| Parametros totales | 35.000 millones (modelo base); checkpoint cuantizado a 2 bits destilado |
| Parametros activos | 3.000 millones (aproximado, según nomenclatura A3B) |
| Longitud de contexto | Hasta 32K evaluado (pruebas multi-hop 8K–32K); contexto máximo del base no disponible |
| Tipos de cuantizacion | 2 bits destilado con cola de 2-3 bits; pesos calientes empaquetados, expertos fríos en binario alineado a 4.096 bytes |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (capas empaquetadas y steering/luts) + binarios `.bin` para expertos fríos + `ple_ngram.bin` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token. Esta versión cuantizada no reentrena el modelo: parte de los pesos destilados a 2 bits de 11,4 GB y los reorganiza en un checkpoint dividido (`qwen4-packed-1-split`). Las capas densas, la cabeza de salida, los embeddings y los expertos enrutados más solicitados (2,90 GB de pesos calientes más enrutadores conmutables) permanecen en RAM; los expertos fríos (15,62 GB en flash, 18,56 GB totales en disco) se leen bajo demanda mediante `os.pread` con alineación de 4.096 bytes y un caché LRU de 256 MB.

Entre las innovaciones técnicas destacan: una tabla n-grama/embedding de 100 millones de tokens (7,07 GB) con lectura paralela de 16 vías y precisión de cola de 2-3 bits que recupera +6,4 puntos porcentuales en recuerdo factual sobre PopQA y SimpleQA sin coste adicional de RAM; dos conjuntos de enrutadores en `steering.safetensors` (`stock`, por defecto, con 85,17% de precisión y 141,0 MB de lectura fría por token; y `fast`, con 59,3 MB por token, una reducción de 2,4× en tráfico de almacenamiento a costa de bajar al 74,90%); adaptadores densos compactos de rango 16 (~28 MB); y compatibilidad con un borrador especulativo de 4 bits de 51,9 MB que alcanza 1,87 tokens por paso de verificación en Apple Silicon. El proceso de destilación y cuantización es obra del autor de la ficha, no de Qwen.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento (`thinking=True` en la API de Python).
- Razonamiento matemático: resuelve problemas de competición (71,67% en modo `stock`) y MATH-500 nivel 5 (97,01%).
- Razonamiento científico de nivel graduado (68,75% en modo `stock`).
- Razonamiento multi-hop con contexto largo: 100% de acierto en el conjunto de 72 ítems de 8K–32K en modo `stock`.
- Recuperación factual mejorada mediante la tabla n-grama de 100M de tokens (PopQA y SimpleQA).
- Decodificación especulativa opcional con borrador de 4 bits (51,9 MB) en Apple Silicon.
- Conmutación instantánea de enrutador (`stock`/`fast`) para ajustar precisión frente a E/S de flash.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Visión y audio: no disponible.

## Casos de uso

- Asistencia matemática en dispositivos móviles: un smartphone de 8 GB puede resolver ecuaciones y problemas de competición con el modo `stock`, mostrando los pasos, gracias a los 3,5 GB de RAM en pico y a la tabla n-grama que compensa la cuantización agresiva.
- Tutor científico sin conexión: el modelo alcanza 68,75% en ciencia graduada en modo `stock`, lo que permite desplegarlo en portátiles de 8 GB para explicar conceptos de física o química sin depender de la nube.
- Razonamiento sobre documentos largos en el borde: con contexto evaluado de 8K a 32K y 100% en el conjunto multi-hop, puede responder preguntas que requieren cruzar información de varias secciones de un informe o contrato.
- Prototipado rápido en Apple Silicon: el runtime MLX con borrador especulativo alcanza 74,8 tokens/s en M5 Max en modo `fast`, suficiente para iterar en cuadernos y demos interactivas.
- Evaluación de técnicas de cuantización extrema: investigadores pueden comparar los modos `stock` y `fast` y las distintas variantes de la familia (19,1 GB, 14,7 GB, 11,4 GB, 5,3 GB) para estudiar el compromiso precisión/memoria/E/S.
- Servicio de generación de texto en GPU de gama alta con presupuesto de VRAM ajustado: en H100 alcanza 157-163 tokens/s con solo 3,5 GB de RAM en pico, liberando VRAM para otros procesos o para lotes mayores.
- Recuperación factual asistida: la tabla n-grama de 100M de tokens y la precisión de cola de 2-3 bits mejoran el recuerdo en PopQA/SimpleQA, útil para responder preguntas de cultura general o datos concretos en asistentes locales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 263 ítems combinados (modo `stock` frente a `fast`):

| Benchmark | stock | fast |
|---|---:|---:|
| Competition Math (60) | 71,67% | 55,00% |
| MATH-500 L5 (67) | 97,01% | 95,52% |
| Graduate Science (64) | 68,75% | 46,88% |
| Multi-Hop 8K–32K (72) | 100,00% | 97,22% |
| Precisión combinada (263) | 85,17% | 74,90% |
| Divergencia next-token 0–16K (nats/token) | 0,0922 | 0,1284 |
| Lectura fría por token | 141,0 MB | 59,3 MB |

Velocidad de decodificación (single-stream, `bs=1`, suma de kernels y lecturas solapadas):

| Modo | H100 (tok/s) | M5 Max (tok/s) | M5 Max + borrador 4 bits (tok/s) |
|---|---:|---:|---:|
| stock | 157,0 | 60,4 | 61,5 |
| fast | 163,0 | 64,3 | 74,8 |

Comparativa interna de la familia LookAtMyQuant (263 ítems):

| Versión | RAM | Almacenamiento | Precisión combinada | Divergencia (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | 0,0922 |
| 5,3–13,5 GB split | 5,3 GB pico | 17,07 GB frío | 84,41% / 88,59% | 0,0813 / 0,0495 |
| 3,5–10,6 GB (este) | 3,5 GB pico | 15,62 GB frío | 85,17% / 74,90% | 0,0922 / 0,1284 |
| Borrador 4 bits | 51,9 MB | 51,9 MB | sin pérdida (1,87 tok/verificación) | 0,0000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM en pico: 3,5 GB (2,90 GB de pesos calientes + 0,256 GB de caché LRU + ~0,45 GB de caché KV y overhead del runtime).
- Almacenamiento: 15,62 GB de flash frío; 18,56 GB totales en disco.
- GPU recomendadas: NVIDIA H100 para máximo throughput (157-163 tok/s); Apple Silicon M5 Max para 60-75 tok/s; cualquier GPU CUDA compatible con el runtime LookAtMyQuant.
- Cabe en GPU de consumo: sí, siempre que se disponga de al menos 3,5 GB de VRAM/RAM unificada; también en smartphones y portátiles de 8 GB.
- Opciones de despliegue: runtime propio LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), con backend MLX en Apple Silicon y CUDA en NVIDIA. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 157 tok/s (H100, stock), 163 tok/s (H100, fast), 60,4-64,3 tok/s (M5 Max sin borrador), 61,5-74,8 tok/s (M5 Max con borrador de 4 bits).
- Borrador especulativo opcional: 51,9 MB adicionales, 1,87 tokens por paso de verificación, sin pérdida de precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (3,5–10,6 GB) | 35B totales / ~3B activos | 8K–32K evaluado | 85,17% (stock) en 263 ítems; 157-163 tok/s en H100 | no disponible | Hugging Face, runtime LookAtMyQuant |
| LookAtMyQuant 11,4 GB | 35B totales / ~3B activos | 8K–32K evaluado | 85,17%; misma precisión, 11,4 GB de RAM | no disponible | Hugging Face |
| LookAtMyQuant 19,1 GB | 35B totales / ~3B activos | 8K–32K evaluado | 90,11%; 19,1 GB de RAM | no disponible | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | referencia de precisión completa | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |

No se dispone de datos de benchmarks estándar ni de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- La cuantización a 2 bits con cola de 2-3 bits introduce degradación: la divergencia next-token es de 0,0922 nats/token en modo `stock` y 0,1284 en `fast`.
- El modo `fast` reduce drásticamente la precisión en ciencia graduada (46,88% frente a 68,75%) y en matemáticas de competición (55,00% frente a 71,67%); no es adecuado para tareas de razonamiento exigente.
- Riesgo de alucinación factual: aunque la tabla n-grama mejora PopQA y SimpleQA en +6,4 puntos, el modelo sigue siendo una cuantización agresiva de un modelo de 35B.
- Dependencia de E/S de almacenamiento: el rendimiento depende de la velocidad de flash/NVMe; en almacenamiento lento la latencia se degrada notablemente.
- Requiere el runtime propietario LookAtMyQuant; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que limita su integración en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validación externa de los resultados reportados por el autor.
- Los benchmarks son un conjunto propio de 263 ítems, no estándares de la comunidad; la comparación con otros modelos es limitada.
- Soporte de tool calling, agentes y visión no confirmado en la documentación.
- El modelo base Qwen4-35B-A3B no está descrito en detalle en la información disponible (contexto máximo, datos de entrenamiento, RLHF), por lo que sus capacidades heredadas no pueden verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITheEqualizer/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos destilados 11,4 GB de origen: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Variante 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Variante 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Variante split 5,3–13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Borrador especulativo 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
