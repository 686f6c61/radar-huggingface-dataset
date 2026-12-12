# augen6/Qwen4-35B-A3B-LookAtMyQuant-19.1GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-19.1GB es una compilación cuantizada del modelo Qwen4-35B-A3B (Qwen, arquitectura MoE con 35B parámetros totales y 3B activos) realizada por el usuario augen6 mediante la herramienta LookAtMyQuant, un compilador de cuantización post-entrenamiento que no requiere reentrenamiento ni ajuste fino. El resultado comprime los pesos de 69 GB en 16 bits a 19,1 GB en memoria (26,13 GB en disco, incluyendo tablas n-gram de 7,07 GB), manteniendo según el autor una puntuación combinada de 90,11% en un suite de razonamiento largo de 263 ítems, por encima del original de 16 bits (87,07%) y del GGUF UD-Q3_K_XL de Unsloth (87,45%).

El interés de esta ficha radica en que demuestra una técnica de cuantización mixta guiada por sensibilidad (trellis y Lloyd-Max con asignación de bits entre 1 y 8 por capa y por experto) aplicada a un MoE grande, con soporte tanto para Apple Silicon (MLX) como para NVIDIA CUDA a través del runtime propio de LookAtMyQuant. La relevancia es doble: por un lado, permite ejecutar un modelo de 35B parámetros en hardware de consumo con memoria unificada; por otro, cuestiona la suposición de que la cuantización agresiva degrada necesariamente el razonamiento, al reportar mejoras sobre el modelo original en varios benchmarks.

No se dispone de información sobre la licencia del modelo base ni del derivado, ni de detalles sobre el dataset de entrenamiento original de Qwen4-35B-A3B. Todos los datos de rendimiento proceden de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención dispersa, 256 expertos enrutados por capa |
| Parámetros totales | 35B (modelo base) |
| Parámetros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Trellis (rtr1–rtr4), Lloyd-Max (lm4–lm8), NVFP4 (nvfp4r); asignación mixta de 1 a 8 bits por proyección y experto |
| Idiomas soportados | inglés (según model card) |
| Licencia | no disponible |
| Formato de pesos | Formato propietario del runtime LookAtMyQuant (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida poco convencional: 40 capas en total, de las cuales 30 son capas Gated DeltaNet (un tipo de atención lineal con estado recurrente) y 10 son capas de atención dispersa, con 256 expertos enrutados por capa. Esta combinación busca reducir el coste computacional del contexto largo frente a un transformer denso clásico, manteniendo capacidad de recuperación de información mediante las capas de atención dispersa.

La compilación LookAtMyQuant aplica un planificador de precisión mixta guiado por sensibilidad: cada proyección densa, experto enrutado y bucket de frecuencia de tokens/n-gramas recibe una tasa de bits entre 1 y 8, determinada por la sensibilidad medida con la Hessiana. Además, la tabla n-gram de 160 millones de filas (capa 1) se reubica en un presupuesto de flash separado con buckets de 100 millones de tokens (Wikipedia, FineWeb-Edu, FineMath) y lectura paralela con `os.pread`, lo que permite mantenerla en disco sin ocupar RAM. No se documenta en la información disponible si el modelo base recibió RLHF o DPO, ni el volumen o composición exacta de su dataset de entrenamiento original.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) configurable y presupuesto de tokens de razonamiento (hasta 14.336 tokens en las evaluaciones reportadas).
- Razonamiento matemático simbólico: resolución de ecuaciones y problemas de competición (AIME, MATH-500).
- Razonamiento científico y de conocimiento experto (GPQA Diamond).
- Auditoría y seguimiento multi-hop sobre contextos largos (8K–32K tokens).
- Decodificación especulativa mediante un drafter de 51,9 MB y 4 bits, con salida greedy idéntica y 1,87 tokens por paso de verificación.
- Ejecución en Apple Silicon (MLX) y NVIDIA CUDA mediante el runtime LookAtMyQuant, con API Python y CLI.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Razonamiento matemático en producción con hardware de consumo: el modelo resuelve problemas de nivel AIME y MATH-500 con un 80,00% y 98,51% de acierto respectivamente en el suite reportado, por lo que puede emplearse en asistentes de tutoría matemática o verificación de soluciones en un portátil con Apple Silicon y 32 GB de memoria unificada.
- Auditoría de documentos largos: las capas híbridas y el rendimiento del 100% en el test multi-hop de 8K–32K permiten usar el modelo para seguimiento de referencias cruzadas, contratos o informes extensos donde se requiere localizar y relacionar información dispersa.
- Evaluación de conocimiento científico: con un 79,69% en GPQA Diamond, es adecuado para pre-filtrado de respuestas en dominios de física, química y biología antes de revisión humana.
- Despliegue en estaciones de trabajo sin GPU dedicada: al caber en 19,1 GB de memoria, puede ejecutarse en un Mac con memoria unificada de 32 GB mediante MLX, cubriendo tareas de generación y razonamiento sin infraestructura de centro de datos.
- Servicio de inferencia en GPU única: en una H100 80 GB el decode alcanza 157,6 tokens/s en decodificación simple, suficiente para un servicio interactivo de un solo flujo con presupuesto de razonamiento moderado.
- Aceleración de inferencia con drafter: en Apple Silicon, el drafter de 51,9 MB eleva el decode de 61,1 a 76,2 tokens/s (1,25×) con salida idéntica, útil en aplicaciones interactivas donde la latencia percibida es crítica.
- Investigación en cuantización: el modelo sirve como referencia reproducible para estudiar el impacto de la asignación mixta de bits en un MoE grande, comparando las distintas variantes de la lineup (19,1 GB, 14,7 GB, 11,4 GB) sobre el mismo suite de evaluación.

## Benchmarks y rendimiento

Evaluación sobre el suite de razonamiento largo de 263 ítems (reasoning_effort="high", presupuesto de pensamiento de 14.336 tokens, mismos IDs de prompt y corrección simbólica en todos los modelos):

| Benchmark | Esta build (19,1 GB) | Unsloth UD-Q3_K_XL (19,36 GB) | Original 16 bits (69,0 GB) |
|---|---:|---:|---:|
| AIME 2024 + 2025 (60 problemas, % acierto) | 80,00% | 80,00% | 78,33% |
| MATH-500 nivel 5 (67 problemas, % acierto) | 98,51% | 97,01% | 97,01% |
| GPQA Diamond (64 problemas, % acierto) | 79,69% | 70,31% | 71,88% |
| Auditoría multi-hop 8K–32K (72 ítems, % acierto) | 100,00% | 100,00% | 98,61% |
| Puntuación combinada 263 ítems | 90,11% | 87,45% | 87,07% |

Divergencia KL de siguiente token frente al original en trazas de pensamiento de 0–16K: 0,0206 nats/token.

Velocidad de decodificación (suma de kernels GPU medidos, bs=1, no throughput end-to-end de servidor):

| Hardware | Decode simple (tokens/s) | Con drafter de 51,9 MB (tokens/s) |
|---|---:|---:|
| NVIDIA H100 80 GB (CUDA) | 157,6 | 141,6 |
| Apple M5 Max (Metal / MLX) | 61,1 | 76,2 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 19,1 GB en memoria para esta build; 26,13 GB en disco incluyendo tablas n-gram.
- GPU recomendadas: NVIDIA H100 80 GB (157,6 tokens/s en decode simple); cualquier GPU CUDA con al menos 20 GB de VRAM efectiva.
- Apple Silicon: requiere memoria unificada de al menos 32 GB para acomodar los 19,1 GB más overhead del runtime; medido en M5 Max a 61,1 tokens/s (76,2 con drafter).
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090) siempre que el runtime CUDA de LookAtMyQuant gestione la tabla n-gram desde disco; no se documenta el consumo exacto en estas tarjetas.
- Opciones de despliegue: runtime LookAtMyQuant (CLI `lamq` y API Python `runtime_mlx` / `runtime_cuda`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al usar un formato de pesos propietario.
- Latencia y throughput: ver tabla de decodificación; el drafter mejora un 1,25× en Apple Silicon pero penaliza en H100 (141,6 frente a 157,6 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación combinada (263 ítems) | Memoria | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant 19,1 GB | 35B totales / 3B activos | no disponible | 90,11% | 19,1 GB | no disponible | Hugging Face (runtime propio) |
| Qwen4-35B-A3B-LookAtMyQuant 14,7 GB | 35B totales / 3B activos | no disponible | 88,59% | 14,7 GB | no disponible | Hugging Face (runtime propio) |
| Unsloth UD-Q3_K_XL (GGUF) | 35B totales / 3B activos | no disponible | 87,45% | 19,36 GB | no disponible | Hugging Face (compatible con llama.cpp) |
| Qwen4-35B-A3B original 16 bits | 35B totales / 3B activos | no disponible | 87,07% | 69,0 GB | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks proceden únicamente de la model card del autor y no han sido verificados de forma independiente; el suite de 263 ítems es propio y no equivale a evaluaciones estándar como MMLU o HumanEval.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido; debe consultarse la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en producción.
- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está validado y probablemente degrade la calidad.
- El formato de pesos es propietario del runtime LookAtMyQuant: no es compatible con ecosistemas estándar (llama.cpp, vLLM, Ollama, TGI), lo que limita la portabilidad y añade dependencia de un proyecto de un solo mantenedor.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible; la cuantización agresiva (hasta 1 bit en algunos buckets) puede amplificar errores en conocimiento factual de cola larga, aunque el autor reporta divergencia KL baja (0,0206 nats/token).
- La tabla n-gram reside en disco y se lee con `os.pread`; el rendimiento puede degradarse en almacenamiento lento (HDD, redes) y el consumo real de disco (26,13 GB) supera la cifra de memoria.
- El drafter especulativo mejora la latencia en Apple Silicon pero la empeora en H100 (141,6 frente a 157,6 tokens/s), por lo que su uso debe evaluarse por hardware.
- No se documentan sesgos conocidos, límites de contexto ni comportamiento en tool calling; estos datos figuran como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Variante 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Variante 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Variante split 5,3–13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Variante móvil 3,5–10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
