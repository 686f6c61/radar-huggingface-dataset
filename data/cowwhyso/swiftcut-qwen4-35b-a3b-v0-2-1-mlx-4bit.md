# cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-MLX-4bit

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-MLX-4bit es un derivado experimental de Qwen4-35B-A3B publicado por el usuario cowWhySo en Hugging Face. No es un modelo entrenado desde cero ni un modelo podado: aplica una edición de pesos (*weight editing*) sobre el modelo base, extrayendo direcciones de la diferencia entre Swift-Qwen4 y Qwen4 mediante SVD aleatorizado y aplicándolas a 71 matrices de atención. La arquitectura y el recuento de parámetros de Qwen4 se preservan intactos.

El objetivo declarado es reducir el número de tokens generados en tareas de razonamiento matemático sin degradar la precisión en problemas de respuesta exacta. En un experimento previo fijo en Q3, tanto el base como SwiftCut resolvieron 48/48 problemas de matemáticas retenidos, con una reducción del 18,53 % en tokens generados (de 27.884 a 22.717). El paquete exportado es una conversión MLX-LM solo de texto, cuantizada en 4 bits afines con tamaño de grupo 64, y está marcado explícitamente como candidato experimental.

El modelo es relevante como ejemplo de técnica de edición de pesos aplicada a un MoE de 35B parámetros totales, pero su uso en producción no está recomendado: el propio autor indica que los archivos no han pasado benchmarks y que las salidas deben tratarse como no confiables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), atención densa; conversión MLX-LM solo texto (excluye visión y MTP) |
| Parámetros totales | 35B (según identificador del modelo base; recuento sin verificar) |
| Parámetros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine, group size 64; atención y routers MoE exentos de cuantización; atención en FP16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B, un transformer de mezcla de expertos con atención densa. La modificación consiste en una edición de pesos sin entrenamiento por gradiente: se calcula la diferencia entre Swift-Qwen4 y Qwen4, se retienen como máximo dos direcciones por matriz seleccionada mediante SVD aleatorizado (107 direcciones en total sobre 71 matrices de atención) y se aplica la actualización `base + 1 × (B @ A)` en FP32, con conversión directa a FP16. Los factores FP32 ocupan 3,03 MiB. El identificador de investigación es `first_2`.

La conversión a MLX-LM es solo de texto y excluye los módulos de visión y MTP. Los módulos no pertenecientes a atención elegibles se cuantizan en 4 bits afines con grupo 64, mientras que la atención y los routers MoE quedan fuera de la cuantización. No se realizó entrenamiento con gradientes para este derivado. El autor indica que las pruebas en runtime de Apple Silicon están pendientes.

## Capacidades

- Generación de texto y razonamiento matemático: el modelo base Qwen4-35B-A3B es un MoE orientado a razonamiento; el derivado mantiene esas capacidades con un supuesto ahorro de tokens en matemáticas.
- Modo de razonamiento con etiquetas think: la model card menciona el marcador de cierre de pensamiento y mide tokens antes de él.
- Capacidades de código, planificación y escritura: no verificadas en este paquete; el autor advierte explícitamente que las mediciones de ahorro no se extienden a esos dominios.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Visión y audio: excluidos en esta conversión (solo texto).

## Casos de uso

- Investigación en edición de pesos: el paquete sirve como artefacto reproducible para estudiar cómo direcciones extraídas por SVD de un delta de pesos afectan al comportamiento de un MoE, comparando con el base Qwen4-35B-A3B en el mismo entorno MLX.
- Evaluación de ahorro de tokens en matemáticas: útil para replicar el experimento E27–E30 (GSM8K y MATH-500 con respuesta entera) y medir la reducción de tokens antes del marcador de cierre de pensamiento.
- Prototipado local en Apple Silicon: al ser una conversión MLX 4-bit, permite cargar el modelo en equipos con memoria unificada suficiente para experimentar con inferencia local, aunque el runtime no está validado.
- Estudio de cuantización selectiva: la combinación de 4-bit affine en módulos no de atención con atención en FP16 y routers sin cuantizar es un caso de estudio para analizar el impacto de la cuantización por tipo de módulo.
- Benchmarking de derivados: como candidato experimental, encaja en pipelines de evaluación comparativa frente al modelo base para detectar regresiones antes de cualquier uso serio.
- Docencia y divulgación técnica: ilustra de forma concreta la diferencia entre poda, destilación y edición de pesos en un modelo MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos para este paquete exportado. El autor indica que el constructor de la release no ha ejecutado ningún benchmark sobre estos archivos. Los únicos datos disponibles provienen de un experimento previo fijo en Q3:

| Métrica | Base | SwiftCut | Cambio |
|---|---|---|---|
| Problemas de matemáticas retenidos resueltos | 48/48 | 48/48 | 0 |
| Tokens generados totales | 27.884 | 22.717 | −18,53 % |
| Ahorro en 24 preguntas GSM8K | — | — | 10,68 % |
| Ahorro en 24 problemas MATH-500 (respuesta entera) | — | — | 20,38 % |
| Tokens antes del marcador de cierre de pensamiento | — | — | −26,07 % |

Estas cifras corresponden al experimento Q3 anterior, no al paquete MLX 4-bit publicado, y no establecen ahorros en código, planificación, escritura, tiempo de pared ni en este export.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma verificada. El repositorio ocupa 33,1 GB; el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (memoria unificada); no se indica compatibilidad con GPU NVIDIA.
- Cabe en GPU de consumo: no confirmado; requiere memoria suficiente para un MoE de 35B en 4 bits más overhead de atención en FP16.
- Opciones de despliegue: MLX-LM (comando `mlx_lm.generate`), usando el commit de MLX-LM listado en BUILD.json. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el runtime en Apple Silicon está pendiente de pruebas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-MLX-4bit | 35B totales / ~3B activos (sin verificar) | no disponible | 48/48 en matemáticas retenidas (experimento Q3 previo) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | referencia base del experimento (48/48) | no disponible en la información | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Candidato experimental: el autor lo etiqueta como tal y advierte que las salidas deben tratarse como no confiables.
- Sin benchmarks sobre el paquete publicado: las mediciones de ahorro proceden de un experimento Q3 distinto y no se extrapolan a este export MLX 4-bit.
- Ahorro no demostrado fuera de matemáticas: no hay evidencia de reducción de tokens en código, planificación, escritura, otros dominios ni tiempo de pared.
- Runtime sin validar: las pruebas en Apple Silicon están pendientes; solo se han hecho comprobaciones locales de recarga perezosa, tokenizador, config, exención de atención del cast a BF16, hashes de 71 tensores de atención en FP16 y checksums.
- Pesos posiblemente privados: la model card indica que se necesita una cuenta autenticada para acceder a los pesos.
- Repositorio de investigación con acceso restringido: el proyecto de GitHub puede requerir acceso de colaborador.
- Sesgos y alucinaciones: no documentados en la información disponible; al ser un derivado sin entrenamiento adicional, hereda los del modelo base.
- Idiomas y contexto: no disponibles; no se puede garantizar cobertura multilingüe ni una ventana de contexto concreta.
- Licencia: apache-2.0 declarada, pero los archivos de atribución y licencia upstream acompañan al derivado y deben revisarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-MLX-4bit
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Modelo fuente Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Repositorio de investigación en GitHub: https://github.com/whit3rabbit/qwen4-weight-lab
- Snapshot de evidencia: https://github.com/whit3rabbit/qwen4-weight-lab/tree/3636cd9e52dad887650e09f54b9e10fe5b2970b2/evidence
- Metodología (holdout): https://github.com/whit3rabbit/qwen4-weight-lab/blob/3636cd9e52dad887650e09f54b9e10fe5b2970b2/docs/04-holdout.md
- Notebook de construcción: https://github.com/whit3rabbit/qwen4-weight-lab/blob/main/notebooks/05_build_adaptive1.ipynb
