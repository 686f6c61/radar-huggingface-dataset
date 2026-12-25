# Joakimpalm-Zen/Muse-Glimmer-1.5-30B-derive-GGUF

## Resumen
Muse-Glimmer-1.5-30B-derive-GGUF es una cuantización GGUF derivada del modelo de texto `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario Joakimpalm-Zen en el Hub de Hugging Face. Se ha generado con la herramienta `runner derive` reduciendo el checkpoint BF16 original (55,7 GB) hasta un fichero de 18,0 GB, un 32,2 % del tamaño del padre, mediante una receta de descenso gradual por la escala de cuantizaciones Q6_K, Q5_K y Q4_K con una matriz de importancia.

El modelo subyacente es un decoder de texto de 52 capas que ocupa un espacio de parámetros completo de aproximadamente 27,85 mil millones, almacenado en safetensors/GGUF con licencia Apache 2.0. El fichero publica únicamente el decoder de texto (731 tensores), sin proyecciones de visión ni de audio, por lo que el GGUF está orientado a inferencia local en motores compatibles con GGUF.

Su relevancia es práctica: ofrece un punto de equilibrio entre tamaño en disco y fidelidad que permite ejecutar un modelo de casi 28 mil millones de parámetros en una sola GPU de consumo o en Apple Silicon, documentando explícitamente las métricas de fidelidad frente al fichero de referencia. La model card no publica resultados de benchmarks de tareas ni detalles del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (52 capas), decoder de texto únicamente |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluación se hizo con `-c 4096`) |
| Tipos de cuantizacion | GGUF mixto: Q6_K (embeddings y salida), Q5_K y Q4_K (bloques), F32 (normas) |
| Idiomas soportados | no disponibles (corpus de evaluación: inglés y un pasaje en sueco) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Muse-Glimmer-1.5-30B-derive-18GB.gguf`), con registros `.derive.json` y `.quant.json` |

## Arquitectura y entrenamiento
La model card describe un decoder de 52 capas denominado `muse-glimmer` con esquema de atención con normalización por query y key (`attn_q_norm`, `attn_k_norm`), RMSNorm en atención y FFN (`attn_norm`, `ffn_norm`, `post_attention_norm`, `post_ffw_norm`) y un bloque FFN con compuerta SwiGLU (`ffn_gate.weight` y `ffn_up.weight`). Los 731 tensores del fichero corresponden solo al decoder de texto: no incluye proyectores de visión ni de audio.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO del modelo base. La cuantización se ha realizado con `runner derive` usando `--group block` por defecto, lo que garantiza que cada bloque transformer se asigna a un único escalón de cuantización (Q5_K o Q4_K) y permite kernels fusionados exclusivos de Runner; los 313 tensores de normas permanecen en F32 y `token_embd.weight` se mantiene en Q6_K al carecer de entrada en la matriz de importancia.

## Capacidades
- Generación de texto conversacional, etiquetada con el tag `conversational` y `endpoints_compatible`.
- Inferencia local en motores GGUF compatibles (el nombre `runner-derive` indica uso con el motor Runner).
- Decoder solo de texto: no incluye visión, audio ni proyectores multimodales.
- Capacidad multilingüe no documentada; la única evidencia es una evaluación con documentación técnica en inglés y un fragmento en sueco.
- Soporte de tool calling, modo razonamiento o agentes: no disponible en la información proporcionada.

## Casos de uso
- Asistente conversacional local: para ejecutar un chat privado sin conexión en una GPU de consumo o en Apple Silicon, dado el tamaño reducido de 18 GB y la compatibilidad con `endpoints_compatible`.
- Generación de código y documentación técnica: la fidelidad se midió sobre un corpus con código y prosa técnica, por lo que es un uso coherente, aunque no se aportan benchmarks de tareas.
- Agentes locales en entornos con poca memoria: despliegue en equipos de desarrollo que no disponen de A100/H100, priorizando el equilibrio entre capacidad (27,85 mil millones de parámetros) y consumo de memoria.
- Evaluación técnica y benchmarking de cuantizaciones: el repositorio documenta con detalle KLD, top-1 y NLL, lo que permite auditar decisiones de cuantización de otros ficheros del mismo modelo.
- Entornos aislados o con requisitos de soberanía de datos: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Propagación y verificación en Apple Silicon: la model card documenta concordancia top-1 del 100 % entre Metal 4 y CPU en 511 posiciones, por lo que el fichero es apto para pruebas de regresión en hardware Apple.
- Integración en pipelines de generación de texto con memoria limitada en YAML/JSON: el peso reducido del fichero facilita su inclusión en imágenes de contenedor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas son de fidelidad de cuantización frente al fichero padre y al checkpoint float32 del publicador, todas sobre el corpus `gold-corpus-2k.txt`:

| Referencia | Posiciones | Mean KLD | Max KLD | Top-1 |
|---|---:|---:|---:|---:|
| Padre BF16 GGUF (Runner) | 1500 | 0,0150 | 0,1805 | 95,07 % (99,83 % con margen >0,5 nats) |
| Checkpoint float32 publicador | 300 | no disponible | no disponible | 93,33 % (99,57 % con margen) |
| Metal 4 vs CPU (M5) | 511 | 1,572e-07 | 4,774e-05 | 100,00 % |

NLL forzada por el profesor sobre 3609 tokens: 1,999215, frente a 2,005372 de `Local-Q4_K-Mixed`, 2,005140 de `Local-Query24`, 1,999800 de `FasterGPTQ-Q5H` y 1,988353 del fichero de 21,78 GB `UD-Q5_K_XL`.

## Requisitos de hardware
- Tamaño del fichero: 18,0 GB en disco (17.952.434.912 bytes), por debajo del objetivo de 18.000.000.000 bytes.
- VRAM estimada para inferencia: aproximadamente 18-20 GB para cargar todos los pesos en GPU con contexto moderado; con offload parcial en CPU se puede ejecutar con menos memoria.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, A6000 (48 GB), A100 (40/80 GB) y H100 (80 GB). Cabe en GPU de consumo con 24 GB de VRAM en cuantización mixta Q6_K/Q5_K/Q4_K.
- Apple Silicon: la model card documenta ejecución en Apple M5 con Metal 4 y una concordancia del 100 % top-1 frente a CPU en 511 posiciones.
- Opciones de despliegue: motores GGUF compatibles como llama.cpp, Ollama, vLLM (con soporte GGUF) o el propio motor Runner; el tag `endpoints_compatible` sugiere posibilidad de exposición vía endpoints.
- Latencia y throughput: no disponibles. Solo se documenta una comparación de distribuciones (no velocidad) entre Metal 4 y CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-derive-GGUF (18 GB) | ~27,85 mil millones | no disponible | NLL 1,999215 (3609 tokens) | apache-2.0 | GGUF local, 0 descargas |
| Muse-Glimmer-1.5-30B-BF16.gguf (padre) | ~27,85 mil millones | no disponible | Referencia de fidelidad | apache-2.0 | GGUF local |
| UD-Q5_K_XL (21,78 GB) | ~27,85 mil millones | no disponible | NLL 1,988353 | apache-2.0 | GGUF local |
| Local-Q4_K-Mixed | no disponible | no disponible | NLL 2,005372 | apache-2.0 | GGUF local |
| FasterGPTQ-Q5H | no disponible | no disponible | NLL 1,999800 | apache-2.0 | GGUF local |

## Limitaciones y advertencias
- Fidelidad imperfecta: la concordancia top-1 frente al fichero padre es del 95,07 % (una de cada 20 posiciones cambia el token más probable); frente al float32 del publicador baja al 93,33 % en plain top-1.
- Solo texto: no hay proyectores de visión ni audio, pese a que el nombre del modelo base pueda sugerir multimodalidad.
- No se han publicado benchmarks de tareas (razonamiento, código, matemáticas), por lo que no hay evidencia directa de calidad en aplicaciones específicas.
- Idiomas soportados no documentados; no hay garantías de comportamiento en castellano u otros idiomas distintos del inglés y sueco evaluados.
- Matemática de Runner: la fidelidad reportada depende del motor Runner, no del resultado en llama.cpp, Ollama u otros motores GGUF con distintos kernels.
- Sesgos y alucinaciones: no disponibles, al no haber documentación del modelo base.
- Restricción de uso comercial: no hay limitaciones adicionales por licencia Apache 2.0, aunque conviene verificar los términos del modelo base `meta-models/Muse-Glimmer-1.5-30B`.
- Repositorio sin descargas ni likes (0) y creado el mismo día de la consulta, por lo que el mantenimiento futuro no está garantizado.
- Contexto no documentado; la única evidencia es una evaluación con ventana de 4096 tokens, sin confirmación de capacidad máxima.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Joakimpalm-Zen/Muse-Glimmer-1.5-30B-derive-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Registro de derivación (nombre de fichero en el repo): `Muse-Glimmer-1.5-30B-derive-18GB.gguf.derive.json`
- Registro de cuantización (nombre de fichero en el repo): `Muse-Glimmer-1.5-30B-derive-18GB.gguf.quant.json`
- Corpus de evaluación referenciado en la model card: `gold-corpus-2k.txt`
- Repositorio de la herramienta: no disponible en la información proporcionada
