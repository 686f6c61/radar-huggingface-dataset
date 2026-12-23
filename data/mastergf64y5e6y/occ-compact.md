# MasterGF64y5e6y/OCC-compact

## Resumen

OCC-compact es un repositorio de investigación publicado por el usuario MasterGF64y5e6y que contiene dos modelos de texto destilados a partir de OCC-4B (occ-ai/OCC-4B): Loop GQA (variante 57) y DeltaLoop (variante 60). Ambos son modelos de 4,23 mil millones de parámetros con arquitectura derivada de Qwen3.5 que incorpora capas Gated DeltaNet, weight-sharing y un bucle de capas propietario (occ_loop), con pesos en safetensors en precisión de 8 bits y código de inferencia propio en PyTorch y Triton.

El objetivo es reducir el coste de inferencia del modelo profesor manteniendo calidad competitiva: DeltaLoop reduce la memoria pico un 50,83 % y aumenta el throughput de decodificación un 26,36 % frente a OCC-4B en H100, a costa de un 28,76 % más de latencia del primer token. Loop GQA prioriza calidad (70,9 % en BFCL-Python frente a 68,5 % de DeltaLoop y 73,2 % del profesor).

Es relevante porque demuestra una vía de compresión por destilación con decodificación lineal (DeltaNet) y reutilización de pesos, aunque su integración requiere el runtime incluido: los cargadores estándar de Transformers, GGUF y MLX no pueden leer este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 con Gated DeltaNet, weight-sharing y bucle de capas (occ_loop) |
| Parametros totales | 4.229.774.416 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (evaluado con entradas de 16.384 tokens en las pruebas de inferencia) |
| Tipos de cuantizacion | Pesos almacenados en 8 bits (int8); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout empaquetado propio, no compatible con AutoModel estándar) |

## Arquitectura y entrenamiento

Los dos modelos son estudiantes destilados de OCC-4B. La arquitectura parte de Qwen3.5 e introduce capas Gated DeltaNet, una atención lineal recurrente que sustituye parte de la atención cuadrática para reducir el coste de decodificación. Además, aplican weight-sharing y un esquema de bucle de capas (occ_loop) que reutiliza bloques en profundidad. Los pesos se almacenan en int8 y se cargan con capas empaquetadas personalizadas y una caché propia implementada en PyTorch y Triton.

La destilación se realizó desde el checkpoint OCC-4B (commit 4dcad63). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Las dos variantes difieren en el equilibrio entre calidad y eficiencia: Loop GQA (variante 57) obtiene mejor puntuación en llamadas a funciones, mientras que DeltaLoop (variante 60) minimiza memoria y tiempo por token.

## Capacidades

- Generación de texto en modo solo texto (el repositorio no incluye pesos de visión).
- Razonamiento matemático: evaluado en GSM8K (1.319 problemas) y MATH-clean (497 problemas).
- Llamada a funciones (tool calling): evaluado en BFCL-Python, BFCL-40, BFCL-First y BFCL-History, con escenarios de historial y comprobaciones de irrelevancia.
- Recuperación aumentada con búsqueda: evaluado en BrowseComp-Plus con recuperación BM25.
- Seguimiento de contexto largo: ambas variantes obtienen un 100 % en RULER según la comparativa publicada.
- Decodificación eficiente en contexto largo: DeltaLoop alcanza 128,18 tokens/s con 16.384 tokens de entrada en H100.
- Capacidades multilingües: no disponibles (los idiomas no están documentados).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistente de atención al cliente con contexto largo: la ventana de 16.384 tokens validada en las pruebas permite mantener conversaciones multi-turno extensas; DeltaLoop reduce el coste por token en un 20,86 % respecto al profesor, lo que abarata sesiones largas.
- Automatización de llamadas a herramientas en agentes: Loop GQA obtiene un 70,9 % en BFCL-Python, suficiente para pipelines de function calling de un solo turno donde prima la precisión sobre la velocidad.
- Servicio de inferencia con restricción de memoria: DeltaLoop reduce la memoria pico un 50,83 % frente a OCC-4B (3,791 GiB de pesos CUDA cargados), lo que permite desplegarlo en GPUs con menos VRAM.
- Resolución de problemas matemáticos en lote: el modelo está evaluado en GSM8K y MATH-clean con respuestas normalizadas, adecuado para pipelines de verificación de ejercicios.
- Búsqueda aumentada (RAG) con BM25: evaluado en BrowseComp-Plus con coincidencia exacta normalizada, útil para respuestas sobre documentos recuperados.
- Investigación sobre destilación y arquitecturas lineales: el repositorio incluye código, CSV de evaluación y scripts de medición en H100, lo que lo convierte en una base reproducible para estudiar DeltaNet y weight-sharing.
- Prototipado de decodificación especulativa o bucle de capas: la arquitectura occ_loop y la caché personalizada permiten experimentar con reutilización de bloques en profundidad.

## Benchmarks y rendimiento

| Prueba | Loop GQA | DeltaLoop | OCC-4B (profesor) |
|---|---|---|---|
| BFCL-Python | 70,9 % | 68,5 % | 73,2 % |
| RULER | 100 % | 100 % | No disponible en la información |
| Memoria pico (H100) | No disponible | -50,83 % vs OCC-4B | Referencia |
| Throughput de decodificación | No disponible | +26,36 % vs OCC-4B | Referencia |
| TTFT | No disponible | +28,76 % vs OCC-4B | Referencia |
| TPOT | No disponible | -20,86 % vs OCC-4B | Referencia |
| E2E (256 tokens, estimado) | No disponible | -12,92 % vs OCC-4B | Referencia |

Mediciones concretas en H100 con una petición de 16.384 tokens de entrada: DeltaLoop decodifica 128,18 tokens/s frente a 63,56 de OCC-4B; el primer token tarda 2,83 s frente a 1,98 s. Los resultados completos de las 15 slices de evaluación están en evaluation/benchmarks.csv del repositorio.

## Requisitos de hardware

- VRAM: DeltaLoop requiere 3,791 GiB para los pesos CUDA cargados; la memoria pico durante la generación incluye además la caché y buffers temporales. Los pesos de texto en MLX 4-bit ocupan 2,205 GiB en disco.
- GPU recomendadas: H100 (entorno validado con PyTorch 2.9.1+cu128 y Triton 3.5.1). Se requiere una GPU NVIDIA con soporte BF16 y driver compatible con CUDA 12.8.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el entorno objetivo declarado es Linux x86-64 con GPU NVIDIA BF16.
- Despliegue: solo mediante el lanzador incluido en el repositorio (--variant 57 para Loop GQA, --variant 60 para DeltaLoop). No es compatible con vLLM, llama.cpp, Ollama, TGI, GGUF ni MLX estándar.
- Latencia y throughput: en H100 con 16.384 tokens de entrada, DeltaLoop alcanza 128,18 tokens/s de decodificación y 2,83 s de TTFT; con ocho peticiones simultáneas el throughput es el agregado de las ocho.
- Nota de carga: la carga inicial y la compilación de kernels requieren memoria y tiempo adicionales; las comprobaciones de integridad rechazan archivos de modelo enlazados simbólicamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL-Python | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-compact (Loop GQA) | 4,23 B | No disponible | 70,9 % | Apache 2.0 | Hugging Face, runtime propio |
| OCC-compact (DeltaLoop) | 4,23 B | No disponible | 68,5 % | Apache 2.0 | Hugging Face, runtime propio |
| OCC-4B (profesor) | No disponible | No disponible | 73,2 % | No disponible | Hugging Face (occ-ai/OCC-4B) |
| OCC-4B-MLX-6bit | No disponible | No disponible | No disponible | No disponible | Hugging Face (occ-ai/OCC-4B-MLX-6bit) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: el repositorio no incluye pesos de visión, a diferencia de OCC-4B y los archivos MLX.
- Integración restringida: los cargadores estándar de Transformers (AutoModel), GGUF y MLX no pueden leer este layout; es obligatorio usar el lanzador y el código incluidos.
- Entorno muy específico: Linux x86-64, Python 3.12, PyTorch 2.9.1+cu128, Triton 3.5.1 y driver CUDA 12.8; no hay soporte documentado para Apple Silicon ni para GPUs de consumo.
- Caída de calidad frente al profesor: ambos estudiantes pierden puntos en BFCL-Python (hasta 4,7 puntos en DeltaLoop), la tarea con mayor degradación.
- Evaluaciones de agentes limitadas: las pruebas de BFCL no usan simulador interactivo y no miden episodios multi-turno completos.
- Muestras pequeñas: BrowseComp-Plus usa 40 preguntas (cada ejemplo vale 2,5 puntos porcentuales) y los intervalos de confianza bootstrap son exploratorios.
- Algunas slices comparten preguntas, por lo que un promedio simple de las 15 sobrepondera ciertos problemas.
- Latencia del primer token: DeltaLoop tarda un 28,76 % más en el primer token que OCC-4B, lo que penaliza respuestas muy cortas.
- Idiomas no documentados: no se especifica qué lenguas soporta el modelo.
- Sesgos y alucinación: no hay información publicada sobre sesgos ni tasas de alucinación.
- Repositorio de investigación con 34 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/MasterGF64y5e6y/OCC-compact
- Modelo base OCC-4B: https://huggingface.co/occ-ai/OCC-4B
- Checkpoint del profesor usado: https://huggingface.co/occ-ai/OCC-4B/tree/4dcad63aff62cb87d86f5c7c7899cd438f95db53
- Pesos MLX del profesor: https://huggingface.co/occ-ai/OCC-4B-MLX-6bit
- Repositorio GitHub: https://github.com/Master-Star-Field/Qwen3DeltaNetDistill
- Evaluación (PDF): evaluation/results.pdf
- CSV de benchmarks: evaluation/benchmarks.csv
- CSV de pesos: evaluation/weights.csv
- CSV de inferencia: evaluation/inference.csv
