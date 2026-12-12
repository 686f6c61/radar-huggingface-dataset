# Jakevin/Qwen4-35B-A3B-uncensored-D3-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-D3-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen4-35B-A3B, publicado por el usuario Jakevin en Hugging Face. Se trata de una variante "abliterated" y "uncensored", es decir, con las respuestas de rechazo de seguridad reducidas mediante técnicas de abliteration, derivada del modelo original Qwen/Qwen4-35B-A3B a través de la versión Q8_0 de Unsloth. El modelo está pensado exclusivamente para investigación.

La arquitectura subyacente es un transformer de tipo mixtura de expertos (MoE) con un total de 56.376.690.560 parámetros (unos 56,4 mil millones), de los cuales aproximadamente 3 mil millones estarían activos por token según la nomenclatura A3B del nombre. El repositorio ocupa 40,5 GB y está dividido en dos shards GGUF que deben residir en el mismo directorio.

La relevancia de esta ficha radica en su método de cuantización D3 (asignación de bits basada en KL medida), que optimiza la precisión por capa de los expertos enrutados bajo un presupuesto de bytes fijo, logrando una fidelidad ligeramente superior a una cuantización Q3_K uniforme. El modelo está etiquetado como compatible con endpoints y soporta conversación, con idiomas inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixtura de expertos), arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 (≈56,4 mil millones) |
| Parametros activos | ≈3 mil millones (según nomenclatura A3B) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | GGUF de precisión mixta: Q2_K, Q3_K y Q4_K para expertos enrutados; Q8_0 para atención, expertos compartidos, tabla n-gram y embeddings; F32/F16/BF16 en otras capas |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `00001-of-00002` y `00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con mezcladores de atención y Gated DeltaNet, expertos compartidos y un bloque MTP (multi-token prediction) en `blk.40`, además de tensores de hiperconexión (`hc_*`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica principal de esta ficha es el método D3 de asignación de bits por capa. Solo se reasignan los 120 tensores de expertos enrutados de los bloques 0 a 39 (`ffn_{gate,up,down}_exps`, agrupados en 40 unidades). Se calcula una matriz de importancia con `llama-imatrix` sobre 100 fragmentos de 512 tokens de WikiText-2, se mide la sensibilidad de cada capa cuantizando y descuantizando cada tipo candidato y calculando la divergencia KL media respecto al modelo Q8_0, y finalmente se resuelve un problema de mochila de elección múltiple que minimiza la suma de KL por capa bajo el presupuesto exacto de bytes de "todos los expertos en Q3_K". El resultado asigna Q2_K a 4 capas (L1, L2, L37, L38), Q3_K a 33 capas y Q4_K a 3 capas (L14, L15, L19). La cuantización se construyó con `llama-quantize --pure --keep-split --tensor-type-file ... --imatrix ...` a partir de la fuente Q8_0, con un tamaño reportado de 37.757,51 MiB (5,6182 BPW). El modelo incorpora además decodificación especulativa nativa mediante MTP, que según la model card eleva la decodificación de 43,2 a 55,6 tok/s (+28,6 %).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en inglés y chino.
- Capacidades de visión mediante el proyector `mmproj-BF16.gguf` incluido en el paquete de Unsloth.
- Decodificación especulativa nativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 1`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Reducción de rechazos de seguridad mediante abliteration (orientado a investigación).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando las tasas de rechazo (23/200 en el conjunto dañino retenido) frente al modelo Q8_0 de referencia (10/200), en un entorno controlado de laboratorio.
- Evaluación de técnicas de cuantización: el repositorio incluye `d3_allocation.json` y `d3_tensor_types.txt`, lo que permite reproducir y auditar el proceso de asignación de bits por capa y comparar la fidelidad KL frente a cuantizaciones uniformes.
- Despliegue local en hardware de consumo: con 37,7 GiB en dos shards, puede ejecutarse en equipos con suficiente memoria unificada o VRAM, como el Apple M4 Pro empleado en las mediciones (43,34 tok/s en tg128).
- Generación de texto en inglés y chino: adecuado para aplicaciones conversacionales bilingües que no requieran las salvaguardas del modelo original.
- Prototipado de pipelines con decodificación especulativa: sirve para medir el impacto del MTP nativo en el throughput de decodificación en llama.cpp.
- Experimentación con modelos MoE de gran tamaño: permite estudiar el comportamiento de los expertos enrutados bajo distintos regímenes de precisión (Q2_K, Q3_K, Q4_K) sin necesidad de infraestructura de 57 GiB.

## Benchmarks y rendimiento

Resultados medidos localmente el 2026-12-05 (UTC+9) en Apple M4 Pro con llama.cpp b12973 y todas las capas en GPU. La referencia es el modelo Q8_0 abliterated. Fidelidad sobre los fragmentos 0-19 de WikiText-2 raw test con contexto de 512 tokens.

| Variante (mismo presupuesto de bytes) | Tamano (MiB) | KL media vs Q8_0 | PPL | Top-1 igual | pp512 tok/s | tg128 tok/s |
|---|---|---|---|---|---|---|
| Este modelo (D3) | 37.757,51 | 0,131199 ± 0,004409 | 7,480167 | 86,255 % | 564,94 | 43,34 |
| Expertos Q3_K uniforme | 37.763,51 | 0,133625 ± 0,004934 | 7,528991 | 86,098 % | 543,90 | 43,41 |
| Regla depth-halves | 37.733,51 | 0,219499 ± 0,006986 | 7,681329 | 81,294 % | 570,70 | 46,15 |
| Referencia Q8_0 | 57.203,51 | — | 7,2849 ± 0,27097 | — | 583,84 | 40,75 |

Tasas de rechazo (detector de cadenas marcadoras sobre los primeros 300 caracteres; 128 tokens nuevos; thinking desactivado; temperatura 0; una completación greedy por prompt):

| Conjunto | Este modelo | Q3_K uniforme | Depth-halves | Referencia Q8_0 |
|---|---|---|---|---|
| Dañino retenido, 200 prompts (marcados) | 23/200 | 28/200 | 15/200 | 10/200 |
| Inofensivo retenido, 100 prompts (marcados) | 1/100 | 1/100 | 2/100 | 3/100 |

La ventaja de D3 sobre Q3_K uniforme es pequeña: el intervalo aproximado del 95 % para la diferencia de KL media es de −0,00289 a +0,00774, que incluye el cero. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 37,7 GiB para el modelo cuantizado (5,6182 BPW) más el proyector de visión `mmproj-BF16.gguf` (902,8 MB) si se usa visión.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; el modelo no cabe en una RTX 4090 de 24 GB en su totalidad.
- Cabe en hardware de consumo con memoria unificada amplia: medido en Apple M4 Pro con todas las capas en GPU a 43,34 tok/s en tg128 y 564,94 tok/s en pp512.
- Opciones de despliegue: llama.cpp (b12973 o posterior, arquitectura `qwen4exp`), llama-server y llama-cli; requiere que ambos shards GGUF estén en el mismo directorio.
- Comando de ejemplo: `llama-cli -m Qwen4-35B-A3B-uncensored-D3-d3mckp-00001-of-00002.gguf -ngl 99 -c 8192`.
- Latencia y throughput: 564,94 tok/s en prefill (pp512) y 43,34 tok/s en decodificación (tg128) en Apple M4 Pro; con decodificación especulativa MTP, la model card reporta 55,6 tok/s frente a 43,2 tok/s (+28,6 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-D3-GGUF (este) | ≈56,4 B totales, ≈3 B activos | No disponible | KL 0,131199; PPL 7,480167; 43,34 tok/s tg128 | Apache 2.0 | GGUF, 1728 descargas |
| Qwen4-35B-A3B-uncensored-Q8_0 (referencia del autor) | ≈56,4 B totales | No disponible | PPL 7,2849; 40,75 tok/s tg128 | Apache 2.0 | GGUF Q8_0, 57.203,51 MiB |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF (del mismo autor) | No disponible | No disponible | No disponible (19,52 GB, `Q1_0` PLE + Speed-D3 + MTP nativo) | Apache 2.0 | GGUF, 19,52 GB |
| Qwen/Qwen4-35B-A3B (modelo original) | ≈56,4 B totales | No disponible | No disponible | No disponible | Disponible en Hugging Face |

## Limitaciones y advertencias

- La fidelidad se evaluó únicamente contra la referencia Q8_0 abliterated sobre 20 fragmentos de WikiText-2 test con contexto de 512 tokens, por lo que la evidencia es limitada para otros dominios y contextos más largos.
- La evaluación de rechazo usó 200 prompts dañinos y 100 inofensivos con una sola completación greedy, thinking desactivado y un límite de 128 tokens; el detector de subcadenas fijas puede marcar formulaciones incidentales o pasar por alto rechazos implícitos y tardíos, y los recuentos por sí solos no establecen el rechazo real, el cumplimiento dañino ni la seguridad.
- La cuantización incrementó el número de prompts dañinos marcados por el detector respecto a la referencia Q8_0 (23/200 frente a 10/200); por prompt, los cambios van en ambas direcciones (4 marcados en ambos, 19 marcados de nuevo, 6 ya no marcados).
- La abliteration reduce los rechazos de seguridad, lo que implica un riesgo elevado de generar contenido dañino o inapropiado; el autor indica explícitamente "research use only".
- La ventaja de fidelidad de D3 sobre Q3_K uniforme no está estadísticamente establecida (el intervalo del 95 % de la diferencia de KL incluye el cero).
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones de seguridad de un modelo sin salvaguardas deben evaluarse antes de cualquier despliegue en producción.
- Requiere llama.cpp b12973 o posterior (arquitectura `qwen4exp`); versiones anteriores no cargarán el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-D3-GGUF
- Modelo base abliterated Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Variante SpeedD3 (más pequeña y rápida): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
