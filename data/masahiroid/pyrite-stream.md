# masahiroid/pyrite-stream

## Resumen

Pyrite-stream (Project Pyrite Phase 2: MoE-Stream Engine) es un motor de inferencia publicado por Masahiro Nakatsugawa (n.p.minerva & Co. / AntenneFrance) en el repositorio `masahiroid/pyrite-stream` de Hugging Face. No es un modelo de pesos entrenado por el autor, sino una implementación de inferencia en MLX que permite ejecutar modelos Mixture-of-Experts (MoE) de gran tamaño (hasta 141B parámetros, como Mixtral-8x22B-Instruct, o 15.7B como DeepSeek-Coder-V2-Lite) en Macs con Apple Silicon de 16 GB de RAM.

El mecanismo consiste en separar el conjunto residente estático (atención, LayerNorms, routers de gating, embeddings y LM head) de los expertos enrutados dinámicamente, y transmitir solo los expertos Top-K activos desde el SSD NVMe a la memoria unificada mediante `mmap` con slicing de bytes sin copia y una caché LRU en memoria. El autor reporta un uso de RAM de 1,55–2,01 GB para DeepSeek-Coder-V2-Lite y de 2,84–3,61 GB para Mixtral-8x22B-Instruct, con una velocidad de generación de 2,83 tok/s en el primer caso sobre un Apple M2 Pro de 16 GB.

La relevancia radica en que reduce drásticamente la barrera de hardware para modelos MoE de gran escala, aunque el repositorio figura con tamaño 0,0 GB, 0 descargas y 0 likes, y la información disponible proviene únicamente de la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia MLX para modelos MoE (Mixtral, DeepSeek); no es un modelo propio |
| Parametros totales | No disponible (el motor soporta modelos de 15,7B a 141B) |
| Parametros activos | No disponible (Top-K configurable: K=2/8 en Mixtral, K=6/64 en DeepSeek-Coder-V2-Lite) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits mencionado en los cálculos de la model card; no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (slicing por bytes sobre shards); backend MLX / Metal 4 |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo: implementa un motor de streaming de expertos para arquitecturas MoE. El diseño divide la ejecución en dos zonas. La zona residente en RAM (aproximadamente 1,5 GB para DeepSeek y 2,3 GB para Mixtral-8x22B) contiene la atención multi-cabeza (MLA/GQA), RMSNorm, las matrices de gating del router, los embeddings, el LM head y, en DeepSeek, los expertos compartidos. La zona dinámica contiene solo los expertos Top-K activos por token, extraídos del SSD mediante `mmap` con cálculo de límites lineales de bytes por experto.

La innovación técnica declarada es la extracción zero-copy con latencia de 68 microsegundos por experto directamente en buffers de memoria unificada de Metal, combinada con una caché LRU en memoria (ring cache) que, según el autor, alcanza una tasa de acierto del 40–60 % en generación secuencial de código o texto, reduciendo el I/O real por token a aproximadamente 1,0–1,5 GB. El autor compara este enfoque con motores de offloading denso como AirLLM, que reporta ~0,07 tok/s (14 s/token) al leer secuencialmente todos los parámetros de un modelo denso de 70B. No se dispone de información sobre datos de entrenamiento, RLHF, DPO ni procesos de ajuste, al no tratarse de un modelo entrenado.

## Capacidades

- Generación de texto autoregresiva sobre modelos MoE (Mixtral-8x22B-Instruct, DeepSeek-Coder-V2-Lite).
- Ejecución de modelos de hasta 141B parámetros en equipos con 16 GB de RAM mediante streaming de expertos desde NVMe.
- Extracción zero-copy de tensores de expertos con `mmap` y slicing por bytes (68 µs declarados).
- Caché LRU en memoria de expertos con tasa de acierto declarada del 40–60 % en generación secuencial.
- Soporte de modelos con expertos compartidos (DeepSeek) y con atención MLA/GQA.
- Backend MLX sobre Apple Metal 4 para Apple Silicon.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Ejecución local de Mixtral-8x22B-Instruct en un Mac de 16 GB: el motor mantiene ~2,3 GB residentes y transmite los expertos Top-2 activos desde el SSD, permitiendo generar texto con un modelo de 141B en un portátil de consumo.
- Prototipado de aplicaciones con DeepSeek-Coder-V2-Lite en MacBook Air: con 1,55–2,01 GB de RAM ocupada y 2,83 tok/s, es viable para asistencia de código interactiva en entornos sin GPU dedicada.
- Evaluación e investigación de arquitecturas MoE: permite inspeccionar el comportamiento de routers y expertos sin disponer de un clúster multi-GPU, útil para estudiar sparsity y patrones de activación.
- Despliegue en entornos con restricciones de memoria: escenarios donde el presupuesto de RAM es inferior a 4 GB y no se puede recurrir a cuantización agresiva ni a modelos densos pequeños.
- Pruebas de concepto de inferencia con modelos de gran escala en hardware Apple Silicon: validación de pipelines MLX y Metal antes de migrar a infraestructura con GPU NVIDIA.
- Generación de texto por lotes en segundo plano: con 12 GB de RAM libre en un equipo de 16 GB, el motor puede convivir con otras aplicaciones de escritorio mientras genera con modelos MoE.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, medidos sobre un Apple M2 Pro de 16 GB:

| Modelo | Parametros totales | RAM estandar requerida | RAM con Pyrite MoE-Stream | Reduccion de RAM | Velocidad |
|---|---|---|---|---|---|
| DeepSeek-Coder-V2-Lite | 15,7B (64 expertos) | 12–32 GB | 1,55–2,01 GB | 83–93 % | 2,83 tok/s |
| Mixtral-8x22B-Instruct | 141,0B (8 expertos) | 80–280 GB | 2,84–3,61 GB | 95–98 % | Forward pass completo de 56 capas verificado |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,55–2,01 GB para DeepSeek-Coder-V2-Lite y 2,84–3,61 GB para Mixtral-8x22B-Instruct, según la model card.
- Hardware objetivo: Apple Silicon con memoria unificada y Metal 4; el benchmark se realizó en un Apple M2 Pro de 16 GB.
- Almacenamiento: SSD NVMe con espacio para los pesos completos (70–280 GB en disco para Mixtral-8x22B según la model card).
- Cabe en GPU de consumo: sí, en Macs de 16 GB; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: librería MLX (backend Metal); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,83 tok/s para DeepSeek-Coder-V2-Lite; para Mixtral-8x22B solo se declara la verificación del forward pass de 56 capas, sin cifra de velocidad.

## Comparativa con modelos similares

| Aspecto | Pyrite MoE-Stream | AirLLM (referencia citada) | Inferencia estándar MLX |
|---|---|---|---|
| Tipo | Motor de streaming de expertos MoE | Motor de offloading de modelos densos | Runtime de inferencia MLX |
| RAM requerida | 1,55–3,61 GB para modelos de 15,7B–141B | ~70 GB de lectura secuencial por token en densos de 70B | RAM completa del modelo |
| Velocidad declarada | 2,83 tok/s (DeepSeek-Coder-V2-Lite, M2 Pro 16 GB) | ~0,07 tok/s (14 s/token) | No disponible |
| Licencia | Apache 2.0 | No disponible en la información | MIT (MLX) |
| Disponibilidad | Repositorio HF con 0 descargas y 0 likes | Proyecto público en GitHub | Ampliamente disponible |

No se dispone de datos suficientes para comparar con otros motores de streaming de expertos (por ejemplo, implementaciones de offloading MoE en CUDA) más allá de la referencia a AirLLM incluida en la model card.

## Limitaciones y advertencias

- El repositorio figura con tamaño 0,0 GB, 0 descargas y 0 likes; no hay evidencia pública de uso ni de mantenimiento más allá de los metadatos.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; solo se publica velocidad para DeepSeek-Coder-V2-Lite y no hay métricas de calidad.
- El rendimiento depende fuertemente del SSD NVMe: la tasa de acierto de la caché LRU (40–60 % declarada) y el ancho de banda de disco condicionan la latencia real.
- Solo soporta Apple Silicon y Metal 4; no hay soporte documentado para CUDA, ROCm ni CPU x86.
- La cuantización mencionada es de 4 bits; no se detallan otros formatos ni su impacto en calidad.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los modelos base que se carguen (Mixtral y DeepSeek tienen sus propias condiciones).
- Riesgo de alucinación: inherente a los modelos base; el motor no añade mecanismos de mitigación.
- La model card está parcialmente truncada en la información proporcionada, por lo que pueden existir detalles adicionales no recogidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/masahiroid/pyrite-stream
- Preprint DOI: https://doi.org/10.5281/zenodo.23811995
- Registro Zenodo: https://zenodo.org/records/23811995
- ORCID del autor: https://orcid.org/0009-0000-3224-0103
- README en japonés: README.ja.md (referenciado en la model card, sin URL directa disponible)
