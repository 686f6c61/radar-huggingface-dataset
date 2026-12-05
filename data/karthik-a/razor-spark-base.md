# karthik-a/razor-spark-base

## Resumen

Razor-Spark Combined es un modelo de lenguaje causal en inglés publicado por el usuario karthik-a en Hugging Face, que combina una base densa de 24 capas con atención Differential Multi-Head Latent Attention (Diff-MLA) y seis capas de mezcla de expertos (MoE) fusionadas mediante puentes de proyección con compuerta escalar entrenable. El modelo se presenta como una arquitectura híbrida que integra "bancos de memoria" MoE de 30B parámetros nominales en una base compacta de aproximadamente 650M parámetros, con un tamaño de repositorio de 10,3 GB.

La propuesta técnica se centra en la fusión permanente de shards de conocimiento de alta densidad en capas selectivas de atención base, mediante proyecciones W_up (896→4096) y W_down (4096→896) moduladas por tanh(α). El modelo usa un vocabulario de 151.936 tokens con plantilla ChatML nativa y declara un footprint de inferencia de 6,24 GB, lo que lo haría desplegable en una GPU de 16 GB.

Es relevante por su enfoque arquitectónico poco convencional (Diff-MLA + MoE fusionado con compuerta), aunque su adopción es muy limitada: 32 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Diff-MLA y MoE fusionado (31 expertos enrutados + 1 compartido, Top-2) |
| Parametros totales | no disponible (base densa ~650M + bancos MoE de 30B nominales; el total efectivo no se especifica) |
| Parametros activos | no disponible (Top-2 sobre 31 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 10,3 GB; se infiere PyTorch/safetensors, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura parte de una base densa de 24 capas con hidden size 896, 14 cabezas de consulta y 2 cabezas KV con head_dim 64, RoPE como codificación posicional y MLP intermedio de 4.864. Las capas 0-11 son Diff-MLA + MLP denso; en las capas 12, 14, 16, 18, 20 y 22 se insertan bancos MoE fusionados con dimensión oculta 4.096 e intermedia 2.048, con 31 expertos enrutados más 1 compartido y gating Top-2. La fusión se realiza mediante un puente de proyección con escalar entrenable tanh(α), que según la model card se estabilizó en aproximadamente 0,0507 en las seis capas fusionadas. Las capas 13, 15, 17, 19, 21 y 23 actúan como refinamiento.

El entrenamiento documentado corresponde a una fase de alineamiento mediante SFT con enmascarado de prompt sobre CodeFeedback-Filtered-Instruction y OpenHermes-2.5. La pérdida de entropía cruzada bajó de 1,0785 a 0,5242 en 150 pasos de optimizador (600 micro-lotes). No se especifican el número de tokens de preentrenamiento, la composición completa del dataset ni si hubo RLHF o DPO. La model card no detalla innovaciones como decodificación especulativa o atención lineal más allá de Diff-MLA.

## Capacidades

- Generación de texto causal en inglés con plantilla ChatML nativa.
- Generación de código: la model card reporta funciones Python válidas (por ejemplo, `is_prime`) y algoritmos como ventana deslizante.
- Razonamiento matemático básico paso a paso (por ejemplo, cálculo de velocidad a partir de distancia y tiempo).
- Salida estructurada en JSON a partir de esquemas.
- Definición de conceptos técnicos con ejemplos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de los ejemplos citados.
- Capacidades multilingües limitadas al inglés según la etiqueta `language: en`.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Generación de código en prototipado: el modelo puede producir funciones Python autocontenidas (por ejemplo, `is_prime` o Fibonacci con memoización) y sirve para entornos de experimentación donde se requiere un modelo pequeño con footprint de 6,24 GB.
- Extracción de información estructurada: la model card muestra salida JSON exacta con claves de esquema, útil para pipelines de parsing de texto a JSON en inglés.
- Asistente conversacional ligero: con plantilla ChatML y ventana de contexto no especificada, puede gestionar turnos simples en inglés para demos o entornos educativos.
- Explicación de conceptos de informática: útil para generar definiciones con ejemplos (LIFO vs FIFO) en documentación técnica o material docente.
- Razonamiento aritmético elemental: resolución paso a paso de problemas de velocidad, distancia y tiempo en contextos de aprendizaje.
- Investigación arquitectónica: su combinación Diff-MLA + MoE fusionado con compuerta tanh(α) sirve como banco de pruebas para estudiar la fusión de expertos en capas de atención selectivas.
- Despliegue en hardware limitado: al declarar 6,24 GB de VRAM, encaja en GPUs de 16 GB para inferencia de baja concurrencia.

## Benchmarks y rendimiento

La model card incluye una comparación cualitativa entre la base "detached" (650M) y el modelo combinado, sin métricas numéricas estándar:

| Tarea | Base detached (650M) | Razor-Spark Combined |
|---|---|---|
| Código Python (primo) | Bucle de meta-tokens, sin código válido | Función Python válida (`is_prime`) |
| Razonamiento matemático | Sin cálculo | Paso a paso: 120/2 = 60 km/h |
| Definición de conceptos | Texto fragmentado | LIFO vs FIFO con código |
| Algoritmo (subcadena sin repetir) | Falla restricciones | Ventana deslizante con hash-map |
| Salida estructurada JSON | Texto no estructurado | JSON exacto con todas las claves |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,24 GB según la model card, lo que permite ejecución completa en una Tesla T4 de 16 GB.
- GPU recomendadas: Tesla T4 (16 GB) o cualquier GPU consumer con al menos 8 GB de VRAM; no se especifican requisitos para A100 o H100.
- Cabe en GPU consumer: sí, según el footprint declarado de 6,24 GB.
- Opciones de despliegue: la model card solo documenta inferencia con PyTorch/Transformers mediante un módulo propio `razor_spark_combined` y carga de dos repos (`karthik-a/razor-spark-base` y `karthik-a/razor-spark-30b`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Razor-Spark Combined | Base ~650M + MoE 30B nominales (activos no disponibles) | no disponible | Apache 2.0 | Hugging Face (32 descargas) | Diff-MLA + MoE fusionado con compuerta |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (según documentación pública de Qwen) | Apache 2.0 | Hugging Face, ampliamente adoptado | Usado como tokenizer en el propio quickstart de Razor-Spark |
| SmolLM2-360M-Instruct | 0,36B | 8K (según documentación pública) | Apache 2.0 | Hugging Face | Alternativa compacta para inglés |
| TinyLlama-1.1B-Chat | 1,1B | 2K (según documentación pública) | Apache 2.0 | Hugging Face | Referencia de modelo pequeño con chat |

La comparación de rendimiento con alternativas no está disponible porque Razor-Spark no publica métricas estándar.

## Limitaciones y advertencias

- Solo soporta inglés según la etiqueta de idioma; no se documentan capacidades multilingües.
- No se especifica la longitud de contexto, lo que impide planificar cargas con prompts largos.
- No hay benchmarks estándar publicados; las únicas comparaciones son cualitativas y provienen del propio autor.
- El repositorio tiene 32 descargas y 0 likes, lo que sugiere validación externa muy limitada.
- La carga requiere dos repositorios y un módulo propio (`razor_spark_combined`), no incluido en Transformers estándar, lo que complica la integración en producción.
- El tokenizer se toma de `Qwen/Qwen2.5-0.5B-Instruct`, no del propio repositorio, lo que introduce una dependencia externa.
- Riesgo de alucinación no cuantificado; no se documentan evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validación independiente desaconseja su uso en producción sin evaluación propia.
- El tamaño del repo (10,3 GB) y la mezcla de base densa con bancos MoE de 30B nominales hacen difícil verificar el número real de parámetros activos.

## Enlaces

- Hugging Face: https://huggingface.co/karthik-a/razor-spark-base
- Repositorio MoE referenciado en el quickstart: https://huggingface.co/karthik-a/razor-spark-30b
- Tokenizer referenciado: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
