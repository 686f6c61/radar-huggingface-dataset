# MohammadAminDHM/Molmo3-4B-GGUF

## Resumen

Molmo3-4B-GGUF es una conversión no oficial a formato GGUF del modelo multimodal Molmo3-4B, desarrollado originalmente por el Allen Institute for AI (Ai2). El paquete lo publica el usuario MohammadAminDHM como una "technical preview" (v0.1.0) que incluye tanto los pesos cuantizados como un parche de runtime necesario para ejecutarlos en llama.cpp. Se trata de una porción vertical validada del modelo, no de un lanzamiento general de Molmo3.

El modelo combina un backbone de texto de estilo Qwen3 (36 capas, 2560 de dimensión oculta, FFN de 9728, 32 cabezas de atención con 8 cabezas KV, contexto de 16384 tokens) con una torre de visión de 1152 de ancho, 25 capas y 16 cabezas que procesa imágenes de 378×378 con parches de 14×14. La innovación principal es una cabeza de "pointing" (señalización) que permite al modelo seleccionar puntos 2D estructurados sobre la imagen de forma nativa, sin necesidad de parsear coordenadas a partir del texto generado.

Su relevancia radica en que lleva las capacidades de grounding visual de Molmo3 al ecosistema llama.cpp, permitiendo inferencia sin Python y con soporte tanto para CPU como para CUDA. El paquete incluye dos ficheros GGUF: el backbone de texto en F16 (8,83 GB, 399 tensores) y el mmproj con torre de visión, conector, proyección de posición de parches y cabeza de pointing (920 MB, 437 tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de texto estilo Qwen3 + torre de visión + cabeza de pointing) |
| Parametros totales | 4.412.079.616 (~4B, incluye backbone de texto, torre de visión y cabeza de pointing) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens (backbone de texto) |
| Tipos de cuantizacion | F16 (texto en F16; tensores de visión/conector/pointing en F16, normas 1-D en F32) |
| Idiomas soportados | no disponibles (la validación se realizó con prompts en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: texto y mmproj) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con un backbone de texto de 36 capas y 2560 de dimensión oculta, equipado con atención de 32 cabezas y 8 cabezas KV (GQA). La torre de visión, de 25 capas y 1152 de ancho con 16 cabezas, procesa imágenes de 378×378 divididas en parches de 14×14; los tokens de imagen se proyectan al espacio de 2560 dimensiones del modelo de texto mediante un conector. La cabeza de pointing constituye un componente adicional que produce selecciones estructuradas (k, s, c) decodificadas a coordenadas de píxel en la imagen original.

Esta conversión no incluye fine-tuning: se generó con `convert_hf_to_gguf.py` a partir del checkpoint `allenai/Molmo3-4B` (revisión `59552be9`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La innovación técnica destacable es la integración nativa del grounding en llama.cpp mediante `mtmd`, con evaluación de la cabeza de pointing dentro del runtime y decodificación a puntos sin parsear texto generado.

## Capacidades

- Comprensión de imágenes en llama.cpp: la torre de visión y el adaptador de imagen se ejecutan de forma nativa a través de `mtmd`, proyectando tokens de imagen al espacio del modelo de texto.
- Pointing 2D nativo: la cabeza de grounding produce una selección estructurada que se decodifica a un punto en la imagen original, sin parsear coordenadas del texto.
- Generación de texto a partir de imagen y prompt, o solo texto.
- Cabeza de grounding opcional: un mmproj sin la cabeza sigue cargando y codificando imágenes, aunque se pierden los diagnósticos de pointing.
- Inferencia sin Python: un único árbol de código para CPU y CUDA.
- Capacidades de conversación (etiqueta `conversational` en los tags del repositorio).
- Capacidades multilingües: no disponibles (la validación se hizo con prompts en inglés).

## Casos de uso

- Grounding visual en pipelines de automatización: el modelo puede señalar elementos concretos de una imagen (por ejemplo, el centro de un rectángulo rojo) mediante la cabeza de pointing, útil para tareas de verificación visual y control de calidad donde se requiere una coordenada exacta y no una descripción textual.
- Descripción y etiquetado de imágenes: con el par texto+mmproj se pueden generar pies de foto y descripciones en un servidor llama.cpp sin dependencias de Python, integrándose en flujos de procesamiento de documentos o catálogos.
- Diagnóstico y depuración de modelos multimodales: la herramienta `llama-mtmd-debug` escribe ficheros JSON/bin con selecciones por paso, queries, logits y puntos decodificados, lo que permite auditar el comportamiento del grounding durante el desarrollo.
- Evaluación de paridad numérica: el paquete incluye validación de paridad matemática frente a la implementación de referencia en Transformers, útil para equipos que necesitan verificar conversiones GGUF antes de desplegarlas.
- Prototipado en CPU: al no requerir GPU ni Python en inferencia, permite experimentar con un modelo multimodal de ~4B en estaciones de trabajo convencionales con el runtime parcheado.
- Investigación en interfaces de señalización: la superficie interna de pointing (documentada en `docs/F09_INTERFACE.md`) sirve como base para estudiar interacciones imagen-punto en entornos C++.

## Benchmarks y rendimiento

Los datos disponibles corresponden a validación de corrección, no a benchmarks de velocidad. Referencia: checkpoint upstream en Transformers 5.26.0 (PyTorch 2.9.0+cu128), greedy, seed 1, `max_new_tokens=96`.

| Comprobacion | CPU | CUDA |
|---|---|---|
| Paridad matemática, 5/5 casos | 5/5 PASS (≤ 2 bf16 ulp, `cos_min ≥ 0.99998`) | 5/5 PASS con tolerancia documentada (≤ 4 ulp, marca `[cuda-tolerance]`) |
| Pointing extremo a extremo, 5/5 casos | 5/5 PASS, error normalizado 0.0009–0.0412 | 5/5 PASS, ids/selecciones idénticos a CPU |
| Bloque de regresión Molmo3 | 11 OK, 0 FAIL | 11 OK, 0 FAIL |
| Pie de foto, mmproj legacy vs grounding | salida idéntica, exit 0 | — |
| Generación solo texto | `Hello!`, exit 0 | — |

Resultados de pointing por caso:

| Caso | Seleccion nativa (k, s, c) | Dentro del objetivo | Error normalizado |
|---|---|---|---|
| F09_EASY | (385, 0, 10) | sí | 0.0287 |
| F09_MEDIUM | (339, 3, 4) | sí | 0.0412 |
| F09_HARD | (236, 3, 2) | sí | 0.0018 |
| CTRL_POINT_TOP_LEFT | (267, 3, 4) | sí | 0.0009 |
| CTRL_POINT_BOTTOM_RIGHT | (852, 2, 11) | sí | 0.0015 |

La paridad en CUDA se desvía de la referencia bf16 en una cola pequeña: 2–3 ulp bf16 en `1e-5 .. 2.5e-5` de los elementos, con `cos_min ≥ 0.999974`, mientras que la máscara pointable y el pooling de tokens se mantienen exactos. La causa es la ruta GEMM TF32 incondicional de ggml-cuda (`ggml/src/ggml-cuda/common.cuh:1525`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de texto F16 ocupa 8,83 GB y el mmproj 920 MB; en F16 se necesita aproximadamente 10 GB de VRAM para cargar ambos, más overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos ~12 GB de VRAM para F16 (por ejemplo, RTX 4090, A100, H100). El runtime soporta CUDA mediante `-DGGML_CUDA=ON`.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más para F16; no se ofrecen otras cuantizaciones en este repositorio.
- Opciones de despliegue: exclusivamente llama.cpp con el parche de runtime incluido (`runtime/llama.cpp-molmo3-f09-759d43c.patch`) sobre el commit base `759d43c1ea14b12bcc18b1dc4405da3a8d46ed69`. Stock llama.cpp no carga estos ficheros. Se requiere toolchain C++17 y CMake 3.14+.
- Latencia y throughput: no disponibles (la validación es de corrección, no de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad de grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B-GGUF (esta ficha) | ~4B | 16384 | Sí, pointing 2D nativo | Apache 2.0 | GGUF con runtime parcheado |
| Molmo3-4B (allenai) | ~4B | 16384 | Sí, pointing 2D nativo | Apache 2.0 | Pesos originales en Transformers |
| Alternativas multimodales de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos multimodales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial y una "technical preview" (v0.1.0): no es un lanzamiento general de Molmo3 y representa una porción vertical validada.
- Requiere un runtime parcheado específico: stock llama.cpp no carga estos ficheros, lo que limita su uso en despliegues estándar y añade mantenimiento.
- Solo se ofrece F16; no hay cuantizaciones menores que reduzcan los requisitos de VRAM.
- La validación se realizó con prompts en inglés; no hay datos sobre rendimiento en otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de sesgo en la información disponible.
- La cabeza de pointing es un componente opcional: si el mmproj no la incluye, se pierden los diagnósticos de señalización; una cabeza parcialmente convertida se rechaza al cargar.
- La interfaz de pointing es una superficie de diagnóstico interna, no una API orientada al cliente.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene revisar el fichero `NOTICE` y la procedencia de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MohammadAminDHM/Molmo3-4B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de validación: `docs/VALIDATION.md` (en el repositorio)
- Documentación de construcción y ejecución: `docs/BUILD_AND_RUN.md` (en el repositorio)
- Interfaz de pointing: `docs/F09_INTERFACE.md` (en el repositorio)
- Procedencia de pesos: `docs/PROVENANCE.md` (en el repositorio)
- Sumas de verificación: `CHECKSUMS.txt` (en el repositorio)
