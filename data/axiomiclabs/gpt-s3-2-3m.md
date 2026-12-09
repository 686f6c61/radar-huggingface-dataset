# AxiomicLabs/GPT-S3.2-3M

## Resumen

GPT-S3.2-3M es un modelo de lenguaje de 2.973.666 parámetros desarrollado por AxiomicLabs, un laboratorio que trabaja en modelos de lenguaje de escala muy reducida. Se trata de la tercera iteración de la arquitectura GPT-S3, reentrenada desde cero sobre una mezcla actualizada de datos centrada en un subconjunto filtrado del dataset DCLM-X. El modelo mantiene la arquitectura híbrida de su predecesor: seis capas con Gated DeltaNet-2 (atención lineal con compuertas) y dos capas con gated GQA (atención por grupos de consultas con compuerta de salida), junto con Full Attention Residuals y un tokenizador propio.

El interés de este modelo no reside en su capacidad bruta, sino en su diseño arquitectónico: combina mecanismos de atención lineal (GDN-2) con atención tradicional en una proporción 3:1, lo que reduce el coste computacional del contexto y explora alternativas a los transformers densos convencionales. Con 26B tokens de entrenamiento para apenas 3M de parámetros, la relación tokens/parámetros es extraordinariamente alta (unas 8.700 veces), lo que lo convierte en un caso de estudio sobre sobreentrenamiento a escala diminuta.

Según la model card, el modelo lidera la categoría de menos de 3M de parámetros en la Open SLM Leaderboard, una clasificación mantenida por el propio autor. Su ventana de contexto es de 1.024 tokens y solo soporta inglés. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas Gated DeltaNet-2 (atención lineal) + 2 capas gated GQA (atención tradicional), con Full Attention Residuals |
| Parámetros totales | 2.973.666 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de mezcla de tokens. Seis de las ocho capas usan Gated DeltaNet-2, un mecanismo de atención lineal con tres cabezas de dimensión 48, compuertas de borrado y escritura por canal, proyecciones de decaimiento y de compuerta de salida de rango completo, convolución causal corta de kernel 4 y normalización L2 de q y k. Las capas 4 y 8 usan gated GQA con tres cabezas de consulta y una de clave/valor (ratio 3:1), dimensión de cabeza 48, QK-norm y compuerta de salida sigmoide. El flujo residual emplea Full Attention Residuals, con 17 agregaciones softmax aprendidas a lo largo de la profundidad, en lugar de sumas residuales convencionales. La codificación posicional es RoPE parcial sobre 24 de las 48 dimensiones de atención (theta = 10.000) en las capas GQA; las capas GDN-2 no requieren codificación posicional. La normalización es RMSNorm con upcast a float32, la feed-forward es SwiGLU con dimensión intermedia 352 (ratio 2,44x) y el embedding está atado (weight tying) a la cabeza de lenguaje.

El entrenamiento se realizó desde cero con la herramienta interna TrainWork, sobre una mezcla principalmente compuesta por un subconjunto filtrado de DCLM-X, totalizando 26B tokens. El tokenizador es un BPE byte-level con vocabulario de 4.096 entradas y división de dígitos. El optimizador empleado fue Muon, según las etiquetas del repositorio. No se documentan fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto en inglés: continuación de texto y generación libre dentro de la ventana de 1.024 tokens.
- Razonamiento básico y respuesta a preguntas de conocimiento general, con rendimiento medido en HellaSwag, ARC y PIQA.
- Aritmética de un solo dígito o de complejidad muy limitada, evaluada mediante ArithMark-4.
- Capacidades multilingües: únicamente inglés; no se documenta soporte de otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas reproducible para estudiar el comportamiento de Gated DeltaNet-2 combinado con GQA en una escala de 3M de parámetros, permitiendo experimentos de ablación con coste computacional mínimo.
- Docencia y divulgación: su tamaño permite ejecutar el modelo completo en cualquier portátil y examinar cada capa, compuerta y agregación residual con fines pedagógicos sobre mecanismos de atención.
- Generación de texto corto en entornos embebidos: con 1.024 tokens de contexto y 3M de parámetros, puede desplegarse en microcontroladores o dispositivos de baja potencia para completar frases o plantillas en inglés.
- Evaluación comparativa de tokenizadores: el tokenizador BPE byte-level con división de dígitos y vocabulario de 4.096 permite estudiar el impacto del vocabulario en el rendimiento aritmético y en la compresión de texto.
- Pruebas de pipelines de entrenamiento: al entrenarse con TrainWork y el optimizador Muon, sirve para validar infraestructura de entrenamiento a pequeña escala antes de escalar configuraciones.
- Baseline en benchmarks de modelos diminutos: su inclusión en la Open SLM Leaderboard lo hace útil como referencia para comparar nuevas arquitecturas por debajo de 3M de parámetros.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación interna):

| Modelo | Parámetros | Int Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-S3.2-3M | 2,97M | 9,07 | 28,45% | 37,75% | 23,12% | 61,43% | 24,30% |
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25% | 38,09% | 22,61% | 59,19% | 24,53% |
| GPT-S3-3M | 2,97M | 6,22 | 27,71% | 34,55% | 23,12% | 57,13% | 25,34% |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la información disponible. Los datos proceden de la evaluación interna del autor y deben interpretarse con cautela dado el tamaño del modelo y la ausencia de verificación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en fp32 (3M de parámetros × 4 bytes ≈ 12 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni RTX 4090. Una GTX 1050 o una iGPU moderna son suficientes.
- Cabe en consumer GPU: sí, en todas; también en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: transformers (librería indicada en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada (gpts3_hybrid con custom_code) probablemente requiera cargar el código remoto del repositorio.
- Latencia y throughput estimados: no disponibles; por el tamaño, la latencia será de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| GPT-S3.2-3M | 2,97M | 1.024 | Apache 2.0 | Arquitectura híbrida GDN-2/GQA; solo inglés |
| GPT-S3.1-3M | 2,97M | 1.024 | Apache 2.0 | Predecesor directo; mismos parámetros y arquitectura base |
| GPT-S3-3M | 2,97M | 1.024 | Apache 2.0 | Primera iteración de la familia GPT-S3 |

No se dispone de información sobre modelos comparables de otros autores en esta categoría de tamaño. La comparativa se limita a las iteraciones previas de la misma familia, todas ellas publicadas por AxiomicLabs.

## Limitaciones y advertencias

- Escala extremadamente reducida: con 3M de parámetros, la capacidad de conocimiento factual, razonamiento y coherencia es muy limitada; no es apto para tareas de producción que requieran precisión.
- Riesgo elevado de alucinación: la baja capacidad del modelo y su entrenamiento sin RLHF ni ajuste por instrucciones favorecen respuestas plausibles pero incorrectas.
- Contexto muy corto: 1.024 tokens impiden conversaciones multi-turno largas, resumen de documentos extensos o cualquier tarea que requiera memoria amplia.
- Solo inglés: no hay soporte documentado de castellano ni de otros idiomas.
- Sesgos: no se documenta ninguna evaluación de sesgos; el entrenamiento sobre DCLM-X filtrado puede heredar sesgos del corpus web.
- Sin ajuste por instrucciones: el modelo es un modelo base, no un asistente conversacional; requiere prompting de continuación de texto.
- Arquitectura personalizada: depende de código remoto (custom_code) y de la clase gpts3_hybrid, lo que puede dificultar la portabilidad a otros runtimes de inferencia.
- Benchmarks no verificados: los resultados proceden de la evaluación interna del autor y la leaderboard citada está mantenida por el propio AxiomicLabs.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de garantías y el autor no ofrece soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxiomicLabs/GPT-S3.2-3M
- Dataset DCLM-X: https://huggingface.co/datasets/AxiomicLabs/DCLM-X
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
