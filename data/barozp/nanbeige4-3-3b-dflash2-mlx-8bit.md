# barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit

## Resumen

Nanbeige4.3-3B-Dflash2-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo borrador (draft model) oficial DFlash 2 de Nanbeige, diseñado para decodificación especulativa sobre el modelo objetivo Nanbeige4.3-3B. No se trata de un modelo de lenguaje autónomo, sino de un componente auxiliar de 5 capas y 872 millones de parámetros que predice bloques de tokens candidatos para acelerar la generación del modelo grande. La conversión la firma el usuario barozp, no el equipo de Nanbeige, y está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El modelo emplea una arquitectura de difusión de bloques (block-diffusion) con tamaño de bloque 8, un proyector de fusión y un selector de candidatos de bajo rango, y conserva los metadatos necesarios para emparejarse con las capas ocultas del objetivo en las posiciones 1, 10, 22, 32 y 40 de las 44 capas efectivas del modelo grande. Su relevancia radica en que permite aplicar decodificación especulativa en entornos MLX, una técnica que reduce la latencia de inferencia sin alterar la distribución de salida del modelo objetivo.

La ficha describe las especificaciones de la conversión cuantizada, no del modelo base original, del que solo se heredan el tokenizador, los idiomas (inglés y chino) y la licencia Apache 2.0. Cualquier dato sobre rendimiento o benchmarks del draft model en sí no está publicado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DFlash 2 de difusión de bloques sobre transformer de 5 capas, con proyector de fusión, convoluciones causales dinámicas agrupadas y selector de candidatos de bajo rango |
| Parametros totales | 872.445.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del objetivo Nanbeige4.3-3B, no especificada) |
| Tipos de cuantizacion | MLX affine 8-bit con group_size=64; 35 proyecciones lineales cuantizadas, 46 tensores sensibles preservados en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), checkpoint de 1024,2 MiB; repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en difusión de bloques: en lugar de generar tokens de uno en uno, propone un bloque completo de 8 tokens candidatos que el modelo objetivo verifica en paralelo. La red tiene 5 capas transformer con proyecciones q/k/v/o y gate/up/down, un proyector de fusión (`fc`) que combina las representaciones del borrador con las capas ocultas capturadas del objetivo, convoluciones causales dinámicas agrupadas y un selector de candidatos de bajo rango con rango 256 y top-k 16. Los metadatos preservados en la conversión incluyen `block_size=8`, `mask_token_id=166143` y `target_layer_ids=[1, 10, 22, 32, 40]`, que corresponden a capas del objetivo Nanbeige4.3-3B con `num_loops=2` (44 capas efectivas).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicaron técnicas de RLHF o DPO. La conversión cuantizada solo afecta a los pesos: 35 proyecciones lineales se cuantizan a 8 bits con grupo de 64, mientras que normas, proyector de fusión, convoluciones y selector se mantienen en BF16 por su sensibilidad numérica. Para usar el modelo en oMLX se requiere soporte de captura de estados ocultos de capas objetivo para `model_type: "nanbeige"` con `num_loops=2`.

## Capacidades

- Generación de tokens candidatos por bloques de 8 para decodificación especulativa sobre Nanbeige4.3-3B.
- Verificación paralela de bloques por parte del modelo objetivo, con aceptación selectiva de tokens.
- Predicción condicionada a estados ocultos de las capas 1, 10, 22, 32 y 40 del objetivo.
- Selección de candidatos mediante proyector de bajo rango (rango 256, top-k 16).
- Soporte de los idiomas inglés y chino, heredado del tokenizador del modelo base.
- No es un modelo de chat autónomo: no genera respuestas por sí solo ni soporta tool calling, agentes o visión de forma nativa.
- No dispone de modo de razonamiento (thinking mode) propio.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: emparejado con barozp/Nanbeige4.3-3B-MLX-8bit u otra cuantización MLX del objetivo, el borrador propone bloques de 8 tokens que el modelo grande verifica, reduciendo la latencia por token en Mac con chip M-series.
- Despliegue de asistentes en chino e inglés en entornos sin GPU dedicada: al ejecutarse en MLX sobre memoria unificada, permite servir Nanbeige4.3-3B con decodificación especulativa en portátiles y estaciones Mac.
- Evaluación de técnicas de decodificación especulativa: sirve como banco de pruebas para comparar difusión de bloques frente a borradores autoregresivos clásicos en marcos MLX.
- Prototipado de pipelines de generación de texto de baja latencia: útil cuando se necesita throughput interactivo con un modelo de 3B en hardware de consumo.
- Investigación sobre cuantización mixta: el checkpoint conserva en BF16 los tensores sensibles, lo que permite estudiar el impacto de cuantizar solo proyecciones lineales en la tasa de aceptación del borrador.
- Integración en herramientas de desarrollo para macOS: al estar en formato MLX, se puede cargar desde scripts Python con mlx-lm para experimentos de generación asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de tasa de aceptación de tokens, speedup medido, MMLU, HumanEval ni otras métricas para esta conversión ni para el borrador original.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 1024,2 MiB (aproximadamente 1 GB); en ejecución se suma la memoria del modelo objetivo (varios GB según su cuantización) y los estados ocultos capturados de 5 capas.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no está pensado para CUDA.
- Cabe en GPUs de consumo Apple con memoria unificada de 16 GB o más, siempre que se acompañe de una cuantización 4-bit u 8-bit del objetivo.
- Opciones de despliegue: MLX y oMLX (con soporte de captura de capas para `model_type: "nanbeige"` y `num_loops=2`); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI por el formato y la dependencia del objetivo.
- Latencia y throughput: no disponibles; dependen del objetivo emparejado y de la tasa de aceptación del borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit | 872 M (borrador) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B-Dflash2 | 872 M (borrador) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| barozp/Nanbeige4.3-3B-MLX-4bit | 3B (objetivo) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| barozp/Nanbeige4.3-3B-MLX-8bit | 3B (objetivo) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |

La comparación relevante es con el borrador original en BF16 (mayor fidelidad numérica, mayor tamaño) y con las cuantizaciones del objetivo con las que debe emparejarse. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo Nanbeige4.3-3B emparejado no produce texto útil.
- Requiere soporte específico en oMLX para capturar estados ocultos de `model_type: "nanbeige"` con `num_loops=2`; sin él, la decodificación especulativa no funciona.
- Solo soporta inglés y chino; no se ha validado para otros idiomas.
- La cuantización a 8 bits puede reducir la tasa de aceptación del borrador frente al original en BF16, aunque se preservan en BF16 los tensores sensibles.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, no evaluados en esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Nanbeige4.3-3B y del borrador original.
- Conversión de terceros (barozp), sin garantías de mantenimiento ni validación por parte de Nanbeige.
- Sin datos publicados de benchmarks, latencia ni tasa de aceptación; no se recomienda para producción sin medición previa.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit
- Colección del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Modelo base (borrador DFlash 2): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Objetivo MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Objetivo MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
