# haiping/Qwen4-velox

## Resumen

Qwen4-velox es un artefacto de pesos parciales para el modelo multimodal Qwen4-35B-A3B, empaquetado en el formato propietario `.vi` v1 del motor de inferencia velox. Lo publica el usuario haiping y no constituye un modelo entrenado de forma independiente: contiene únicamente dos componentes extraídos y recuantizados del modelo base Qwen/Qwen4-35B-A3B, concretamente la torre de visión (cuantizada a NVFP4) y la tabla de embeddings n-gram PLE (cuantizada a NF4). El resto de los pesos de texto debe tomarse del repositorio ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF.

La relevancia del artefacto es de índole práctica: permite servir Qwen4-35B-A3B con entrada de imagen en una GPU consumer de 24 GB (RTX 5090 Laptop), manteniendo dos contextos concurrentes de 64K tokens. Para ello sustituye la tabla n-gram en BF16 de 41 GB del GGUF original por una versión NF4 de 11,70 GB que velox mantiene en memoria de host fijada, no en VRAM, y evita así descargar el segundo fichero GGUF.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) de 35B parámetros totales con 3B activos por token, según la nomenclatura A3B del identificador. La licencia declarada es Apache 2.0. El artefacto solo puede leerse con velox (rama `rtx-5090-24g-qwen4`); llama.cpp y NInfer no interpretan ficheros `.vi`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); artefacto con torre de vision y tabla n-gram PLE |
| Parametros totales | 35B (modelo base); el artefacto de este repo contiene solo vision + tabla n-gram |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens por carril; 2 carriles concurrentes |
| Tipos de cuantizacion | Vision: NVFP4 (`block_scale_k16_m128x4_v1`), q6 (patch embedding), bf16 (norms, biases, tabla de posiciones). N-gram: NF4 (`nf4_g16_e4m3fn` / `row_paged_g16_4k_v1`). Texto: IQ3_XXS (GGUF de ISTA-DASLab) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vi` v1 (propietario de velox); el texto se importa desde GGUF IQ3_XXS |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos. Una particularidad arquitectónica relevante es la presencia de una tabla de embeddings n-gram por capa (denominada PLE en la model card), que en el GGUF original ocupa 41 GB en BF16 y que aquí se recuantiza a NF4 con 128 shards y una escala E4M3 por cada 16 valores. Esta tabla se mantiene en memoria de host fijada, lo que explica que el artefacto completo (27,6 GB) pueda servirse en 18,6 GB de VRAM tras el warm-up.

La torre de visión se deriva de `mmproj-Qwen4-35B-A3B-BF16.gguf` mediante `velox vision-requant --format nvfp4`. Se cuantizan a NVFP4 las matrices de atención y MLP de las 27 capas y el merger, con activaciones en bf16; como NVFP4 exige anchos de capa múltiplos de 128, el ancho MLP de 4304 se rellena con ceros hasta 4352 (sin efecto en la salida porque GELU(0) = 0). El patch embedding va en q6 y las normas, sesgos y tabla de posiciones en bf16. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no verificables con este artefacto aislado).
- Entrada de imagen: la torre de visión NVFP4 procesa imágenes; el ejemplo medido es una captura de pantalla de 1920×1080 en ~0,31 s.
- Decodificación especulativa: el artefacto de referencia incluía un drafter DFlash2; sin él, velox usa la cabeza MTP del GGUF.
- Concurrencia: dos carriles de 64K tokens simultáneos con la torre de visión cargada.
- Uso en agentes de tipo computer-use: la model card reporta ~0,35 s por paso con caché de prefijo caliente.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Agentes de computer-use sobre capturas de pantalla: el artefacto procesa una imagen 1920×1080 en ~0,31 s y ejecuta pasos con prefijo cacheado en ~0,35 s, lo que permite bucles de interacción visual con latencia interactiva en una sola GPU consumer.
- Automatización de escritorio y RPA asistida por visión: con dos carriles de 64K tokens se puede mantener el historial de una sesión larga y, en paralelo, un contexto de instrucciones o documentación de referencia.
- Asistencia sobre documentos e interfaces extensos: los 65.536 tokens por carril permiten incluir manuales, código o registros completos junto con la imagen relevante sin truncar.
- Despliegue en estación de trabajo con RTX 5090: el consumo de 18,6 GB de VRAM tras el warm-up deja margen en 24 GB para el resto del sistema, lo que habilita prototipos locales de modelos MoE de 35B con visión.
- Evaluación de cuantizaciones NVFP4 frente a Q4/q5 en torres de visión: el repositorio incluye la metodología de comparación contra una torre BF16, útil para estudiar la degradación por cuantización en tareas visuales.
- Investigación sobre embeddings n-gram en MoE: la tabla PLE en NF4 con escalas E4M3 por grupo de 16 valores sirve para analizar el impacto de la cuantización agresiva de estas tablas en la perplejidad y en la calidad de generación.
- Servicio local de inferencia multimodal vía API HTTP: velox expone el artefacto con `serve` en el puerto 8010, lo que permite integrarlo en pipelines internos sin depender de la nube.

## Benchmarks y rendimiento

Mediciones del autor sobre una RTX 5090 Laptop (24 GB, 82 SMs, WSL2), el 2026-12-10, con dos carriles de 64K y la torre de visión cargada:

| Metrica | Resultado |
|---|---|
| VRAM tras warm-up | 18,6 GB |
| Prefill, prompt de 4K | 7,8–8,0K tok/s |
| Prefill, prompt de 16K | 8,25K tok/s |
| Prefill, prompt de 64K | 7,85K tok/s |
| Torre de visión, captura 1920×1080 | ~0,31 s |
| Paso de computer-use con caché de prefijo caliente | ~0,35 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 18,6 GB tras warm-up con el artefacto completo (texto IQ3_XXS + visión NVFP4 + tabla n-gram en memoria de host).
- GPU de referencia: RTX 5090 Laptop (24 GB, 82 SMs). El artefacto está dimensionado para 24 GB.
- Cabe en GPU consumer de 24 GB; no hay datos para GPUs de menor capacidad.
- La tabla n-gram NF4 (11,70 GB) reside en memoria de host fijada, no en VRAM, por lo que se requiere RAM de sistema suficiente además de la VRAM.
- Despliegue: exclusivamente mediante velox, rama `rtx-5090-24g-qwen4`, con imagen Docker `docker/serve.Dockerfile`. llama.cpp y NInfer no pueden leer ficheros `.vi`.
- Variables de entorno recomendadas por el autor: `VELOX_WARM_LONG=1` y `VELOX_GRAPH_REUSE=1` bajo Windows WDDM; desactivarlas en Linux nativo.
- Throughput de prefill medido: 7,85–8,25K tok/s según longitud de prompt. No se proporciona throughput de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-velox (este repo) | 35B totales / 3B activos | 65.536 × 2 carriles | Si (NVFP4) | Apache 2.0 | `.vi`, solo velox |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | via mmproj separado | no disponible | GGUF IQ3_XXS, llama.cpp |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Si (BF16) | Apache 2.0 | safetensors / BF16 |

La comparativa se limita a las variantes del mismo modelo base porque la información disponible no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: sin los pesos de texto del GGUF de ISTA-DASLab y los ficheros de configuración y tokenizador de Qwen/Qwen4-35B-A3B, el artefacto no es funcional.
- Dependencia total de velox: los ficheros `.vi` no son legibles por llama.cpp, NInfer ni otras herramientas estándar, lo que limita la portabilidad y la integración con ecosistemas convencionales.
- El artefacto de referencia con el que se midieron los benchmarks incluía un drafter DFlash2 ausente en este repositorio; sin él, la decodificación especulativa usa la cabeza MTP del GGUF y el rendimiento puede diferir.
- La cuantización IQ3_XXS del texto y NF4 de la tabla n-gram son agresivas; no se aportan métricas de degradación de calidad frente al modelo en BF16.
- El padding del ancho MLP de 4304 a 4352 en la torre de visión asume que GELU(0) = 0; cualquier cambio en la función de activación invalidaría esa suposición.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador del modelo base; se recomienda verificar los hashes sha256 publicados antes de usar los ficheros.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe específico de este artefacto.
- Las mediciones se realizaron en WSL2 sobre una GPU de portátil; el rendimiento en otros entornos no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haiping/Qwen4-velox
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de texto: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor velox: https://github.com/Oceania2018/velox-inferer (rama `rtx-5090-24g-qwen4`)
