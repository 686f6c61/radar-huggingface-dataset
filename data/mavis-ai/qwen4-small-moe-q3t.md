# mavis-ai/Qwen4-Small-MoE-Q3T

## Resumen

Qwen4-Small-MoE-Q3T es una cuantización sin datos (data-free) del modelo multimodal Qwen4-35B-A3B, desarrollada por mavis-ai para su plataforma R.E.V.I.S., un sistema operativo cognitivo local para macOS sobre Apple Silicon. El modelo base es un mixto de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, más una tabla de embeddings de n-gramas de 20.000 millones de parámetros y un módulo MTP (multi-token prediction) de 2.000 millones que actúa como drafter para decodificación especulativa.

Esta build concreta emplea un formato propietario denominado Q3T: los expertos enrutados se almacenan como tensores con codificación trellis de 3 bits por peso, mientras que el resto de matrices lineales del modelo de texto usan cuantización afín de 8 bits con grupo de 64. El resultado son 16,17 GB de pesos (frente a los aproximadamente 70 GB en BF16 del checkpoint original), lo que hace viable su ejecución en equipos Mac con memoria unificada.

La relevancia de esta ficha radica en su carácter marcadamente específico: no es un modelo de propósito general distribuible en formatos estándar, sino un artefacto empaquetado para un motor de inferencia concreto (R.E.V.I.S. v1.3.5 o superior sobre macOS 27 o posterior). No funciona en mlx-lm, mlx-vlm, transformers ni vLLM, y requiere descargar por separado una tabla de n-gramas de 23 GB o 41 GB según la variante. El contexto nativo del modelo base es de 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, cada una seguida de mezcla de expertos; hidden size 2048 |
| Parametros totales | 12.173.285.267 (según safetensors del repo); el modelo base declara 35B totales con 3B activos, más 20B de n-gramas y 2B de MTP |
| Parametros activos | 3B (modelo base, por token) |
| Longitud de contexto | 1.048.576 tokens (nativo del modelo base) |
| Tipos de cuantizacion | Q3T: expertos enrutados trellis 3 bits; resto de lineales en afín 8 bits grupo 64; router, gates, normas y estado en BF16; torre de visión en BF16; caché KV en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 archivo core + 8 archivos de expertos); requiere librería propietaria `trellis` |

| Parametro adicional | Valor |
|---|---|
| Expertos | 256 enrutados, 8 activos por token + 1 compartido, tamaño intermedio 512 |
| Vocabulario | 248.320 |
| Capas | 40 |
| Tamano de pesos | 16,17 GB (15,1 GiB) |
| Drafter incluido | MTP Qwen4-35B-A3B-Draft-Q8 + ProposalHead (1,14 GB) |
| Tabla n-gramas | Externa obligatoria: 160.003.584 filas × 128 valores; Q8 = 23,04 GB, BF16 = 40,96 GB |
| Datos de calibración | Ninguno (data-free) |
| Entrada | Texto, imágenes, vídeo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atención en una pila de 40 capas: 30 capas de Gated DeltaNet (una variante de atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention. Cada capa va seguida de un bloque MoE con 256 expertos enrutados, de los cuales se activan 8 por token más un experto compartido, con tamaño intermedio de 512 y hidden size de 2048. El vocabulario es de 248.320 tokens. La tabla de n-gramas de 20B parámetros se lee en la capa 2 y codifica bigramas y trigramas en 160 millones de filas de 128 valores.

Esta build Q3T no implica entrenamiento alguno: es una cuantización data-free derivada del checkpoint BF16 oficial (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`). Los expertos enrutados se codifican con trellis de 3 bits, mientras que las 416 matrices lineales restantes (incluidos embeddings de tokens y LM head) usan cuantización afín de 8 bits con grupo de 64, con escala y sesgo reajustados por mínimos cuadrados. Router, gate del experto compartido, gates de escritura residual, proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet, proyección del indexador, normas y tensores de estado permanecen en BF16, igual que la torre de visión. El paquete incluye un drafter MTP con ProposalHead para decodificación especulativa.

La innovación técnica principal es el formato trellis, que requiere kernels de decodificación específicos no presentes en las librerías estándar. El motor R.E.V.I.S. los proporciona de forma nativa. La tabla de n-gramas se localiza junto al paquete por tamaño de archivo y digests de cabecera y payload declarados en `qelvari-ngram-table.json`, no por nombre de carpeta.

## Capacidades

- Generación de texto multimodal: acepta texto, imágenes y vídeo como entrada (pipeline `image-text-to-text`).
- Razonamiento multi-paso y agentes: el modelo base está orientado a flujos agénticos; la plataforma R.E.V.I.S. se describe como sistema multiagéntico.
- Decodificación especulativa integrada mediante el drafter MTP incluido, que acelera la generación.
- Contexto largo: hasta 1.048.576 tokens nativos, adecuado para documentos extensos o conversaciones prolongadas.
- Capacidades multilingües: no disponible (no se declaran idiomas en la model card).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión: torre de visión en BF16 preservada, con soporte de imagen y vídeo.
- Embeddings de n-gramas: consulta de bigramas y trigramas en la capa 2 como señal adicional.

## Casos de uso

- Asistente local en Mac para desarrolladores: el modelo se ejecuta íntegramente en Apple Silicon mediante R.E.V.I.S., sin enviar datos a la nube, lo que resulta adecuado para código propietario o documentación confidencial.
- Análisis de documentos largos: con 1.048.576 tokens de contexto puede procesar libros completos, bases de código o expedientes en una sola pasada, útil para resumen y extracción de información.
- Procesamiento de vídeo e imagen: la torre de visión en BF16 permite describir, clasificar o extraer información de capturas, fotogramas y material audiovisual en pipelines locales.
- Agentes multi-paso sobre archivos locales: la plataforma R.E.V.I.S. está diseñada para orquestar agentes; el modelo puede actuar como cerebro del agente en tareas de manipulación de ficheros, búsqueda y automatización del escritorio.
- Generación asistida con decodificación especulativa: el drafter MTP incluido reduce la latencia en tareas interactivas como autocompletado o chat en tiempo real sobre hardware de consumo.
- Investigación en cuantización: el formato trellis de 3 bits y la comparación con la tabla de n-gramas Q8 frente a BF16 lo convierten en un banco de pruebas para estudiar el impacto de la compresión extrema en MoE multimodales.
- Despliegue de bajo consumo en estaciones de trabajo Mac: 16,17 GB de pesos más 23 GB de tabla Q8 caben en equipos con 64 GB o más de memoria unificada, permitiendo inferencia local de un modelo de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de KLD y velocidad se midieron con la tabla Q8, pero no se incluyen valores numéricos en el material proporcionado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pesos del paquete 16,17 GB + tabla de n-gramas Q8 23,04 GB (o BF16 40,96 GB) + drafter 1,14 GB + caché KV en 8 bits. En la práctica se recomienda un mínimo de 64 GB de memoria unificada para la variante Q8 y 96 GB o más para la BF16.
- GPU: exclusivamente Apple Silicon (Mac). No hay soporte para A100, H100 ni RTX 4090 porque el motor R.E.V.I.S. y los kernels trellis son específicos de macOS 27 o posterior.
- Cabe en GPU de consumo: sí, en equipos Mac con memoria unificada suficiente (familias M-series con 64 GB o más).
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.5 o superior. No funciona en vLLM, llama.cpp, Ollama, TGI, transformers, mlx-lm ni mlx-vlm.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que existen mediciones de velocidad pero no las reproduce.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-Small-MoE-Q3T (esta ficha) | 35B totales / 3B activos + 20B n-gramas | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. en macOS | Cuantización trellis 3 bits, requiere tabla externa |
| Qwen4-35B-A3B (base) | 35B / 3B activos + 20B n-gramas | 1.048.576 | Apache 2.0 | Pesos BF16 estándar | Checkpoint original; mayor huella de memoria |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Compatibilidad restringida: no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.5+ sobre macOS 27 o posterior, lo que limita su uso a un único ecosistema.
- Dependencia externa obligatoria: sin la tabla de n-gramas (`Qwen4-Small-NGram-Q8` o `Qwen4-Small-NGram`) colocada junto al paquete, la carga se rechaza con el código `unsupportedProfile`. Una carpeta de tabla dentro del directorio del paquete tampoco se lee.
- Formato propietario: los expertos trellis exigen kernels específicos; no hay interoperabilidad con herramientas estándar de cuantización o serving.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Sesgos: no disponibles; la model card no detalla evaluación de sesgos.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Cuantización agresiva: los expertos a 3 bits pueden degradar la calidad frente al BF16 original; no se publican métricas de perplejidad o KLD en el material disponible.
- Licencia Apache 2.0 permite uso comercial, pero mavis-ai declara no poseer derechos sobre el modelo subyacente, cuyos derechos permanecen con el equipo Qwen.
- Fecha de creación futura (2026-12-08) y cero descargas: el artefacto es muy reciente y sin validación comunitaria.
- El repositorio no incluye la tabla de n-gramas; el tamaño total real desplegado supera los 39 GB en la variante Q8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla de n-gramas Q8: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla de n-gramas BF16: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X de mavis-ai: https://x.com/mavis_ai_jp
