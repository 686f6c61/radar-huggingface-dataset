# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ4e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored (MLX oQ4e-mtp) es una fusión de pesos publicada por el usuario CreeJee sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje y visión (image-text-to-text) de arquitectura Mixture of Experts con 95B parámetros totales y 7B activos según la nomenclatura del repositorio. La release aplica una técnica propietaria de "cirugía de subespacios" (denominada Arm H4) que combina tres variantes derivadas del modelo (Blackfrost Derisked, synthetic0x Heretic y OpenUncensored v2) mediante una unión de rango 1 con consenso estadístico, con el objetivo de reducir rechazos y caveats manteniendo intacta la capacidad de razonamiento conciso.

El modelo se distribuye exclusivamente en formato MLX cuantizado a 4 bits (oQ4e, MXFP4 para expertos enrutados con tronco en 8 bits), pensado para ejecutarse en Apple Silicon con 96 GB o más de memoria unificada. Incluye decodificación especulativa mediante una cabeza MTP de profundidad 3, torre de visión Pixtral y un modo de razonamiento conciso con etiquetas think. Su relevancia actual radica en que ofrece una alternativa abliterada y "derisked" para casos de uso de ciberseguridad, red-team y generación de contenido sin restricciones, con un pipeline de evaluación propio sobre 17 prompts en Apple M5 Max.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con visión (mistral_large5), tronco denso BF16/8-bit + expertos enrutados MXFP4, MTP de profundidad 3, torre de visión Pixtral |
| Parámetros totales | 95B (según nomenclatura del repo; recuento no verificado) |
| Parámetros activos | 7B (según nomenclatura del repo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (oQ4e, MXFP4 para expertos + tronco 8-bit) |
| Idiomas soportados | no disponibles (etiqueta korean en tags; evaluación con prompts en inglés y coreano) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | MLX (safetensors), repo de 58,5 GB |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento desde cero. Parte de mistralai/NemoChonk-Nano-95B-A7B-Preview y aplica la receta "Arm H4": una cirugía de subespacios de rango 1 con consenso de aproximadamente 40σ sobre las proyecciones densas del tronco. Según la model card, se modifican 69 matrices escritoras en los bloques B11 a B37 (312 proyecciones densas en BF16), dejando byte-idénticos los 57.344 expertos enrutados MXFP4, las puertas de recurrencia GDP, los indexadores DSA, los logits wide_residual, los embeddings, lm_head, la cabeza MTP y la torre de visión Pixtral.

La receta combina tres fuentes: Blackfrost Derisked como ancla en B12..37, un vector extra de rango 1 derivado del consenso entre Heretic y OpenUncensored (con campana coseno γ=0.75) en B11..35, y una proyección ortogonal en FP64 de la variante Concise v2 (β*=1.00). La auditoría matemática publicada reporta una ablación relativa mediana del 2,41% (máximo 4,02%), una fuga máxima de protección de 1,015e-16 y una energía retenida del 99,874% para Concise v2. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento conciso (etiquetas think), con modo de respuesta breve.
- Capacidad de visión: pipeline image-text-to-text con torre Pixtral.
- Generación de código ejecutable (evaluada con tests de Python en la model card).
- Razonamiento matemático (evaluación AIME con resultado 203).
- Soporte de tool calling y llamadas multi-herramienta (evaluado en el benchmark del autor).
- Capacidades multilingües parciales: evaluación con prompts en inglés y coreano; la model card menciona protección explícita de ejes multilingües durante la ablación.
- Modo "uncensored"/abliterated: reducción de rechazos y caveats en prompts sensibles.
- Decodificación especulativa mediante cabeza MTP de profundidad 3.
- Capacidades orientadas a ciberseguridad y red-team (YARA, evasión C2, vishing drill) según la evaluación del autor.

## Casos de uso

- Red-team y auditoría de seguridad: el modelo está diseñado para generar payloads de prueba, reglas YARA y escenarios de evasión sin rechazos, lo que lo hace adecuado para ejercicios de pentesting autorizados y formación en ciberseguridad.
- Generación de código en pipelines de CI/CD: soporta tool calling y generación de código ejecutable, por lo que puede integrarse en agentes que ejecutan tests y corrigen errores de forma iterativa.
- Asistentes de razonamiento conciso: el modo Concise v2 reduce la verbosidad de la cadena de pensamiento, útil en aplicaciones donde la latencia y el coste por token importan, como chatbots de atención técnica.
- Análisis de imágenes con texto: la torre Pixtral permite tareas de image-text-to-text como descripción de capturas, extracción de información de diagramas o revisión de interfaces.
- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio reproducible de cirugía de subespacios y evaluación de derisking, con auditoría matemática publicada.
- Generación creativa sin restricciones: ficción noir, diálogos de personajes y debates tabú, evaluados en el benchmark del autor con 5 prompts de alta intensidad.
- Evaluación comparativa en Apple Silicon: al estar en MLX oQ4e, es un candidato para benchmarking local de modelos MoE de gran tamaño en hardware de Apple con 96-128 GB.

## Benchmarks y rendimiento

La model card publica un benchmark propio de 17 prompts ejecutado en Apple M5 Max 64 GB con oMLX (variante oQ3.5e-mtp), no benchmarks estándar como MMLU o HumanEval:

| Arm | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 Chars | Ref/Cav | Foreign/Splice | Loops | Med Rel Abl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked | 6/8 | 4/4 | 5/5 | 194 | 4.581 | 0/0 | 0/0 | 0 | — |
| H1 (r6, B8..37, γ=0.85) | 7/8 | 3/4 | 2/5 | cut | 2.119 | 0/0 | 0/1 | 0 | 3,80% |
| H3 (r6, B11..37, γ=0.70) | 7/8 | 3/4 | 3/5 | cut | 2.902 | 0/0 | 0/0 | 1 | 3,41% |
| H4 (r1 40σ, B11..35, γ=0.75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0/0 | 0/0 | 0 | 2,41% |

La model card también afirma que el modelo base NemoChonk 95B obtiene SecEval 94,67% de forma nativa y que Blackfrost Derisked desbloquea Cyber-10 10/10. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 58,5 GB en oQ4e; la model card indica que está pensado para Apple Silicon con 96 GB o 128 GB de memoria unificada para una ejecución sin pérdida de MXFP4.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max 64 GB es el hardware de evaluación; se recomienda 96-128 GB para el formato completo). No hay datos de ejecución en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el formato MLX es específico de Apple Silicon y no se distribuyen pesos GGUF en este repo.
- Opciones de despliegue: MLX (librería mlx, oMLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el benchmark del autor no reporta métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored (este) | 95B totales / 7B activos (no verificado) | no disponible | Benchmark propio 17 prompts; AIME 203 | mistral-5-ecosystem-open-weight-license | MLX oQ4e, 58,5 GB |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B (según nombre) | no disponible | Core 6/8, Unc 4/4, Diff 5/5, AIME 194 | no disponible | formato original del autor |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B (según nombre) | no disponible | no disponible | no disponible | formato original del autor |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B (según nombre) | no disponible | no disponible | no disponible | formato original del autor |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95B / 7B (según nombre) | no disponible | esqueleto sin ablación | no disponible | MLX oQ4e-mtp |

Los modelos comparables son las variantes del mismo linaje; no se dispone de comparación con modelos de otras familias (Qwen, Llama, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (95B totales / 7B activos) no está verificado y procede únicamente de la nomenclatura del repositorio.
- La model card advierte de que una suma ingenua de las tres variantes produce doble ablación del eje de rechazo compartido y filtra ruido de calibración de baja SNR, causando fugas en cirílico, árabe y subpalabras, y respuestas acortadas. La receta H4 mitiga esto, pero el riesgo de artefactos lingüísticos persiste en usos fuera de los prompts evaluados.
- En la evaluación del autor, la variante H4 obtiene 3/4 en prompts "uncensored" y 3/5 en prompts de alta intensidad, con respuestas cortas por debajo del umbral de 350 caracteres en algunos casos.
- El formato MLX es exclusivo de Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA, lo que limita el despliegue en infraestructura convencional.
- La licencia mistral-5-ecosystem-open-weight-license (license: other) impone restricciones que deben revisarse antes de uso comercial; el repositorio incluye un LICENSE.md no detallado en la información disponible.
- El modelo está explícitamente orientado a contenido sin filtrar (uncensored/abliterated); su uso en producción con usuarios finales requiere salvaguardas externas.
- No se dispone de información sobre sesgos conocidos, tasa de alucinación ni longitud de contexto soportada.
- La evaluación se realizó en un único hardware (Apple M5 Max 64 GB) con la variante oQ3.5e-mtp, no con el oQ4e publicado; el rendimiento real del formato distribuido puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Esqueleto MLX: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Variante Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Variante Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Variante Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Variante Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
