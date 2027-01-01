# harshil2345/cognova-v3-7b-lora

## Resumen
Cognova v3 (`cognova_v3_grpo_ck105`) es un adaptador LoRA sobre Qwen2.5-Coder-7B-Instruct, publicado por Harshil Hiren Soni (usuario harshil2345) en diciembre de 2026 bajo licencia Apache-2.0. Su objetivo es actuar como curador de memoria estructurada para agentes de programación en entornos local-first: no genera código desde cero, sino que selecciona, resume y ordena experiencias previas relevantes para una consulta o contexto de ingeniería.

El modelo se obtuvo con un pipeline de QLoRA SFT seguido de GRPO con preservación de anclas hasta el checkpoint 105. Se distribuye en dos artefactos: este repositorio con el adaptador LoRA en safetensors (0,3 GB) y un repositorio hermano con pesos GGUF cuantizados para ejecución local con Ollama. El modelo base aporta 7 mil millones de parámetros y capacidades de código; el adaptador especializa el comportamiento de recuperación y síntesis de memoria.

Resulta relevante porque propone una alternativa compacta y ejecutable en local para frameworks de memoria de agentes (integración con MCP), con métricas publicadas por el autor en un benchmark propio, `SWE-ContextBench`, y con un consumo medio de tokens por recuperación en torno a 180-200 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7 mil millones en el modelo base; adaptador LoRA de 0,3 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-Coder-7B-Instruct soporta hasta 32.768 tokens, no confirmado en la model card del adaptador) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M documentados en el repositorio GGUF hermano; el adaptador se publica en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (repo `cognova-v3-7b-GGUF`) |

## Arquitectura y entrenamiento
Cognova v3 es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros orientado a código. El autor documenta un pipeline en dos fases: primero QLoRA SFT y después GRPO con una técnica de preservación de anclas durante 105 checkpoints (`checkpoint-105`). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni detalles de hiperparámetros.

La especialización declarada es la curación de memoria de agente: recuperar, filtrar y condensar experiencias de memoria relevantes para consultas de ingeniería, integrable con servidores MCP (Model Context Protocol). El autor reporta evaluaciones bajo aislamiento estricto de 15 inventarios de benchmark y holdout protegidos, con foco en métricas de recuperación (R@1, R@3, R@5, R@10, R@20, MRR@5) y longitud media de contexto recuperado.

## Capacidades
- Selección y curaduría de memoria estructurada para agentes de código: devuelve fragmentos o experiencias relevantes con un presupuesto de tokens reducido (180-200 tokens de media en las evaluaciones del autor).
- Generación y razonamiento sobre código, heredados del modelo base Qwen2.5-Coder-7B-Instruct.
- Integración con MCP (Model Context Protocol) según el autor; repositorio de código y servidor MCP publicado en GitHub.
- Modo local-first: distribución GGUF para ejecución sin dependencia de API en entornos con Ollama.
- Capacidades multilingües: limitadas al inglés según la model card; no se declara soporte de otros idiomas.
- No se declaran capacidades de visión, audio ni tool calling específicas del adaptador.
- No dispone de datos publicados sobre ventana de contexto efectiva tras el fine-tuning.

## Casos de uso
- Recuperación de contexto para agentes de código en local: el modelo filtra experiencias previas relevantes a una consulta antes de invocar al modelo principal, reduciendo la longitud del prompt a unos 180-200 tokens medios y disminuyendo el coste de contexto.
- Integración vía MCP en asistentes de desarrollo: el servidor MCP de Cognova puede exponer la búsqueda de memoria como herramienta disponible para IDE o agentes, de modo que cada llamada devuelva un resumen estructurado de experiencias relevantes.
- Autoevaluación de memoria en pipelines propios: sirve como componente de un sistema RAG con memoria de experiencias (memories-only) o híbrido, evaluado por el autor con R@1/R@5/MRR sobre 362 tareas en `SWE-ContextBench Full`.
- Resumen de historial de conversación: el adaptador puede condensar contextos largos de interacciones previas en un bloque breve para su reutilización en la siguiente sesión.
- Despliegue local de bajo coste: cuantizado en Q4_K_M o Q5_K_M y ejecutado con Ollama, se puede correr en equipos de desarrollo sin GPU profesional, según el tamaño del modelo base de 7B.
- Experimentación científica en memoria de agentes: la publicación de los benchmarks internos y del código en GitHub permite reproducir y comparar configuraciones (ensemble de tres vías, RRF, ventana 512, bge-base, jina-code).

## Benchmarks y rendimiento

Resultados publicados por el autor en `SWE-ContextBench Lite` (99 tareas) frente a Supermemory v5:

| Benchmark | Supermemory v5 | Cognova v3 (ck105) |
|---|---|---|
| SWE-Lite Hybrid (ensemble_3way) | 70/99 R@1, 88/99 R@5, MRR 0.7904 (798,1 tok) | 72/99 R@1, 88/99 R@5, MRR 0.7916 (201,3 tok) |
| SWE-Lite Hybrid (jina-code 512-win) | 70/99 R@1, 88/99 R@5 (798,1 tok) | 63/99 R@1, 90/99 R@5 (199,3 tok) |
| SWE-Lite Memories-Only (bge-base 512-win) | 60/99 R@1, 81/99 R@5, MRR 0.6909 (227,6 tok) | 60/99 R@1, 89/99 R@5, MRR 0.7143 (198,8 tok) |
| SWE-Lite Memories-Only (3-way RRF) | 60/99 R@1, 81/99 R@5, MRR 0.6909 (227,6 tok) | 64/99 R@1, 87/99 R@5, MRR 0.7325 (201,8 tok) |
| Coding Arena v2 (interno, n=24) | 9/24 (25,0 % leak) | 22/24 (91,7 %, 4,17 % leak, 15,4 tok) |
| Unseen OSS 2026 (interno, n=13) | 6/13 (30,8 % leak) | 12/13 (92,3 %, 0,0 % leak) |

Resultados publicados en `SWE-ContextBench Full` (362 tareas, 1.007 experimentos, 1 error de parseo; 15/362 consultas pertenecen a repositorios sin experiencias y se contabilizan como fallos):

| Modo | R@1 | R@3 | R@5 | R@10 | R@20 | MRR@5 | Mean Tok |
|---|---|---|---|---|---|---|---|
| Hybrid `ensemble_3way_std` | 237/362 (65,5 % / 68,3 %) | 302/362 (83,4 %) | 316/362 (87,3 % / 91,1 %) | 325/362 (89,8 %) | 330/362 (91,2 %) | 0,7432 | 186,7 |
| Hybrid `hyb_3way_win_rrf` | 232/362 (64,1 %) | 300/362 (82,9 %) | 318/362 (87,8 % / 91,6 %) | 326/362 (90,1 %) | 336/362 (92,8 % / 96,8 %) | 0,7340 | 186,5 |
| Hybrid `hyb_jina512_win` | 228/362 (63,0 %) | 285/362 (78,7 %) | 303/362 (83,7 %) | 330/362 (91,2 %) | 337/362 (93,1 % / 97,1 %) | 0,7097 | 181,2 |
| Memories-Only `mem_3way_rrf` | 210/362 (58,0 % / 60,5 %) | 268/362 (74,0 %) | 291/362 (80,4 % / 83,9 %) | 306/362 (84,5 %) | 319/362 (88,1 %) | 0,6649 | 187,0 |
| Memories-Only `mem_bge512` | 190/362 (52,5 %) | 255/362 (70,4 %) | 287/362 (79,3 %) | 308/362 (85,1 %) | 311/362 (85,9 %) | 0,6241 | 182,6 |

Los porcentajes entre paréntesis corresponden al total de tareas recuperables (347). Todos los resultados proceden del autor del modelo y de benchmarks propios o definidos por él; no hay evaluaciones independientes publicadas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Para un modelo base de 7B en GGUF Q4_K_M se pueden estimar del orden de 4-6 GB de VRAM y en Q5_K_M del orden de 5-7 GB, aunque son cifras orientativas no publicadas por el autor.
- GPU recomendadas: no disponible. El adaptador es LoRA sobre Qwen2.5-Coder-7B-Instruct, cuyo despliegue en memoria depende principalimente del modelo base.
- Encaje en GPU de consumo: el autor documenta el uso vía Ollama con GGUF Q4_K_M y Q5_K_M, lo que sugiere viabilidad en GPUs de consumo de gama media-alta con 8-12 GB de VRAM; no se aportan mediciones concretas.
- Opciones de despliegue: Ollama (`ollama run hf.co/harshil2345/cognova-v3-7b-GGUF:Q4_K_M` o `Q5_K_M`) y servidor MCP incluido en el repositorio GitHub. No se documentan otros runners como vLLM, TGI o llama.cpp en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la información proporcionada. El único punto de comparación mencionado en la model card es el sistema propietario Supermemory v5, cuyos parámetros, licencia y disponibilidad no están documentados.

| Modelo | Parametros | Contexto | Licencia | Resultado comparado |
|---|---|---|---|---|
| Cognova v3 (ck105) | 7B (adaptador LoRA) | no disponible | Apache-2.0 | 72/99 R@1 y 88/99 R@5 en SWE-Lite Hybrid (autor) |
| Supermemory v5 | no disponible | no disponible | no disponible | 70/99 R@1 y 88/99 R@5 en SWE-Lite Hybrid (autor) |

## Limitaciones y advertencias
- Todos los benchmarks y métricas provienen del autor del modelo; no hay evaluación independiente ni informe técnico revisado.
- El modelo está especializado en inglés; no se declara soporte para castellano u otros idiomas.
- El adaptador LoRA requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct para usarse fuera del formato GGUF; su uso en producción va ligado a la licencia Apache-2.0 del base.
- No se especifica la longitud de contexto efectiva configurada durante el entrenamiento ni el formato exacto de entrada/salida esperado por el adaptador.
- El pipeline de evaluación reporta 15/362 consultas no recuperables por ausencia de experiencias en el conjunto de datos, lo que introduce un techo de rendimiento del 96 % aproximadamente en ese benchmark.
- Riesgo de alucinación en la síntesis de memoria: no se documentan mitigaciones técnicas (por ejemplo, verificación de citas o filtros de fidelidad).
- No se documentan sesgos conocidos ni limitaciones específicas de idioma del modelo base en la model card del adaptador.
- El repositorio del adaptador tenía 0 descargas y 0 me gusta en el momento de la consulta (31 de diciembre de 2026), por lo que la madurez y el soporte comunitario son muy limitados.
- No se indican restricciones comerciales adicionales más allá de la licencia Apache-2.0 declarada.

## Enlaces
- Adaptador LoRA en Hugging Face: https://huggingface.co/harshil2345/cognova-v3-7b-lora
- Pesos GGUF: https://huggingface.co/harshil2345/cognova-v3-7b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Código y servidor MCP en GitHub: https://github.com/harshilsoni5666/cognova
