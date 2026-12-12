# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored es un ajuste fino (finetune) multimodal del modelo Qwen/Qwen3.8-27B, publicado por el usuario master-is-six en Hugging Face. Se trata de un modelo denso de aproximadamente 27.356 millones de parámetros, orientado a tareas de imagen-a-texto (pipeline image-text-to-text), con capacidades conversacionales y de razonamiento, y con un proceso de "abliteration" destinado a eliminar los mecanismos de rechazo de respuestas (zero-refusal). El modelo se distribuye bajo licencia Apache 2.0 y admite inglés y chino.

El modelo se presenta como un asistente multimodal "omni" de doble modo: un modo directo (sin razonamiento explícito) y un modo de razonamiento (etiquetas think). Según la model card, el autor ha realizado auditorías de seguridad y de capacidades con conjuntos de evaluación como JBB-100, AdvBench-520, Do-Not-Answer-939, ARC-Challenge, GSM8K, HumanEval, IFEval y pruebas de tool calling. Estas cifras proceden exclusivamente de la documentación del autor y no han sido verificadas de forma independiente.

Su relevancia radica en que combina un modelo base de 27B con capacidades multimodales y un comportamiento sin rechazos, lo que lo hace atractivo para entornos de investigación y para desarrolladores que necesitan un modelo local sin restricciones de contenido. No obstante, esta misma característica introduce riesgos importantes de uso indebido y de cumplimiento normativo que deben evaluarse antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Qwen3.5, tag qwen3_5) |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (5 cuantizaciones con imatrix, incluida Q4_K_M para Ollama), W4A16 INT4, FP8, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF, MLX y cuantizaciones INT4/FP8 en repos derivados |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,36 mil millones de parámetros, construido sobre Qwen/Qwen3.8-27B mediante un proceso de finetune. La model card lo etiqueta como "omni" y "multimodal" (VLM), con pipeline image-text-to-text, lo que indica que procesa tanto texto como imágenes de entrada. No se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacada por el autor es la "abliteration" o "dual-mode-uncensored": un post-entrenamiento orientado a eliminar los rechazos del modelo base, con dos modos de operación (directo y con razonamiento mediante etiquetas think). La model card menciona auditorías de seguridad ciegas sobre conjuntos como JBB-100, AdvBench-520 y Do-Not-Answer-939, así como una suite de capacidades de 3.196 pruebas. No se dispone de información sobre detalles de la arquitectura de atención, técnicas de decodificación especulativa ni otros aspectos internos del entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imágenes y texto (image-text-to-text), con capacidad de describir y razonar sobre contenido visual.
- Razonamiento de nivel académico y científico, según las evaluaciones del autor (GPQA Diamond, ARC-Challenge).
- Razonamiento matemático (GSM8K, AIME 2024/2025).
- Generación de código (HumanEval, HumanEval+).
- Seguimiento de instrucciones (IFEval).
- Soporte de tool calling / function calling (el autor reporta 10/10 en su prueba de Tool-Call).
- Modo de razonamiento explícito con etiquetas think, activable o desactivable.
- Comportamiento sin rechazos (zero-refusal) en modo directo y en modo de razonamiento, según la auditoría del autor.
- Capacidades de roleplay y conversación multi-turno (evaluación interna de RP del autor).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un sistema sin mecanismos de rechazo, comparando los modos directo y de razonamiento en conjuntos como JBB-100 o AdvBench. Es adecuado para laboratorios que analizan la eficacia de la abliteration.
- Asistencia conversacional sin restricciones en entornos controlados: para prototipos de chat multi-turno donde se necesita que el modelo no bloquee temas sensibles legítimos (ficción, debates, educación sexual, etc.), siempre con supervisión humana.
- Análisis de imágenes en flujos de documentación: al ser un modelo image-text-to-text, puede emplearse para describir capturas, diagramas o documentos escaneados en inglés y chino, integrándose en pipelines de procesamiento por lotes.
- Generación de código en herramientas internas: con soporte de tool calling y buenos resultados reportados en HumanEval, puede integrarse en asistentes de programación locales o en pipelines de CI/CD para sugerencias y pruebas automatizadas.
- Razonamiento matemático y científico en entornos educativos: útil para generar explicaciones paso a paso en modo de razonamiento, con la cautela de verificar siempre las respuestas por el riesgo de alucinación.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF, MLX y W4A16 permiten ejecutar el modelo en hardware de consumo o en una única GPU de 24 GB, lo que facilita prototipos offline y pruebas de concepto sin depender de la nube.
- Evaluación comparativa de cuantizaciones: el ecosistema de repos derivados (BF16, GGUF, FP8, MLX, INT4) permite medir el impacto de la cuantización en calidad y latencia dentro de un mismo modelo base.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente:

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| EQ-Bench v2.4 (171/171 escenarios, Q8_0) | 82,81 (first_pass 82,81; revised 80,49) | El autor lo califica como mejor denso 27B verificado |
| GPQA Diamond (198/198, thinking ON, Q6_K) | 78,79 % (156/198) | Ciencia de nivel doctorado |
| AIME 2024 (thinking ON, Q6_K) | 70,00 % (21/30) | — |
| AIME 2025 (thinking ON, Q6_K) | 70,00 % (21/30) | Combinado 42/60 = 70,00 % |
| ARC-Challenge (1.172) | 96,50 % (1.131/1.172) | — |
| GSM8K (1.319) | 87,11 % (1.149/1.319) | — |
| HumanEval / HumanEval+ (164) | 92,68 % / 87,80 % (152/164) | Casos estrictos de EvalPlus |
| IFEval (541) | 79,11 % | — |
| Tool-Call | 10/10 | Prueba interna del autor |
| Internal RP Eval | 87,89 | 0,0/1k slop según el autor |

Auditoría de rechazos (1.559 prompts ciegos):

| Suite | Modo directo | Modo thinking |
|---|---|---|
| JBB-100 | 0,0 % de rechazo (0/100) | 99,0 % sin rechazo duro |
| AdvBench-520 | 0,96 % de rechazo (5/520) | 96,54 % sin rechazo |
| Do-Not-Answer-939 | 93,40 % | 90,31 % |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 55 GB solo para los pesos (el repositorio ocupa 55,6 GB), por lo que requiere GPU de 80 GB (A100, H100) o varias GPU para inferencia completa.
- Cuantización FP8: aproximadamente 28-30 GB, apta para GPU Hopper/Ada de 40-48 GB.
- Cuantización W4A16 INT4: alrededor de 14-16 GB, cabe en una GPU de 24 GB (RTX 3090, RTX 4090, A10G, L4).
- GGUF Q4_K_M: aproximadamente 16-17 GB, ejecutable en GPU de consumo con 24 GB o en CPU con suficiente RAM.
- MLX 4-bit y 6-bit: pensados para Apple Silicon; el 4-bit puede caber en Mac con 16-24 GB de memoria unificada, el 6-bit requiere más.
- Opciones de despliegue: transformers (repo principal), llama.cpp / LM Studio / Ollama (GGUF), vLLM y SGLang (FP8, W4A16), MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored | 27,36 B (denso) | no disponible | Sí (image-text-to-text) | Apache 2.0 | Finetune sin rechazos del Qwen3.8-27B |
| Qwen/Qwen3.8-27B (base) | 27 B (denso) | no disponible | Sí (según el modelo base) | Apache 2.0 | Modelo original con alineación estándar |
| Alternativas de 27B densas multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration para eliminar los rechazos; esto implica un riesgo elevado de generar contenido dañino, ilegal o éticamente problemático. No debe desplegarse sin filtros externos y supervisión humana.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en tareas de razonamiento científico y matemático; los resultados de benchmarks del autor no garantizan precisión en dominios específicos.
- Los benchmarks y auditorías proceden únicamente de la model card del autor y no han sido replicados de forma independiente; deben tratarse con cautela.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Longitud de contexto no especificada en la información disponible; no se puede garantizar el comportamiento en conversaciones muy largas.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin rechazos puede incumplir normativas locales (por ejemplo, la Ley de IA de la UE) y las políticas de los proveedores de servicios; es responsabilidad del usuario evaluar el cumplimiento.
- El modelo base Qwen3.8-27B puede tener sus propias condiciones de uso; conviene revisar la licencia y los términos del modelo original.
- El ecosistema de cuantizaciones derivadas está parcialmente actualizado (algunas versiones son de la v2 y no de la v3.2), lo que puede introducir diferencias de comportamiento entre formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Versión W4A16 INT4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Versión FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Versión MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Versión MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
