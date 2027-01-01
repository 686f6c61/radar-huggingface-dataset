# harshil2345/cognova-v3-7b-GGUF

## Resumen

Cognova v3 (`cognova_v3_grpo_ck105`) es un modelo derivado de Qwen2.5-Coder-7B-Instruct, desarrollado por Harshil Hiren Soni (harshil2345), orientado a tareas de agente de programación estructurado y curador de memoria para agentes. Se distribuye en formato GGUF para ejecución local y se publica bajo licencia Apache-2.0. El modelo se ha afinado mediante QLoRA SFT seguido de GRPO con preservación de anclas (checkpoint 105), y está pensado para ser usado junto con un servidor MCP y una base de experiencias recuperadas.

El problema que resuelve es el de la recuperación de memoria contextual relevante en agentes de código: en lugar de inyectar grandes volúmenes de texto en el prompt, el modelo se entrena para operar sobre experiencias indexadas (memorias) y producir respuestas compactas con alto recall. Según la documentación del autor, reduce el consumo medio de tokens a aproximadamente 180-200 por consulta frente a las aproximadamente 798 tokens de las alternativas comparadas, manteniendo o mejorando la precisión de recuperación en los conjuntos evaluados.

Es relevante ahora porque los agentes de programación en local necesitan un equilibrio entre calidad, coste de contexto y privacidad, y esta ficha documenta una propuesta concreta (GGUF + MCP + curaduría de memoria) con resultados internos publicados, aunque con un ecosistema aún incipiente y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | No disponible con verificación (el autor no publica el recuento; el modelo base es de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M (según quickstart con Ollama) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo con cuantizaciones publicadas; también se enlaza el adaptador LoRA) |

## Arquitectura y entrenamiento

Cognova v3 parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros optimizado para código. Sobre ese modelo base, el autor aplica un proceso en dos fases: primero QLoRA SFT y después GRPO (Group Relative Policy Optimization) con preservación de anclas hasta el checkpoint 105 (`ck105`). El objetivo del ajuste es convertir el modelo en un curador de memoria estructurada para agentes de programación, es decir, seleccionar y resumir experiencias relevantes de un almacén de memorias en lugar de recibir contexto bruto extenso.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la presencia de DPO o RLHF adicional ni innovaciones arquitectónicas propias (el modelo hereda la arquitectura y los mecanismos de atención del base). La pieza diferencial está en el pipeline de evaluación y despliegue: el proyecto incluye un servidor MCP, un benchmark propio (`SWE-ContextBench` en versiones Lite y Full) y una metodología de aislamiento estricto sin fugas (zero-leakage) sobre 15 inventarios de benchmark y holdout.

## Capacidades

- Generación de texto y razonamiento técnico orientado a código, heredado del modelo base Qwen2.5-Coder.
- Curaduría de memoria de agente: selección y compresión de experiencias recuperadas para minimizar el consumo de tokens por consulta (media de ~187-201 tokens en los benchmarks del autor).
- Recuperación asistida en modo híbrido (memorias + búsqueda semántica) y en modo memories-only, según los modos evaluados.
- Integración con servidor MCP (Model Context Protocol) para uso como agente local de programación.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada, aunque el base lo soporta y el caso de uso previsto es de agente con herramientas.
- Flujo conversacional (`conversational` en los tags) y compatibilidad con endpoints estándar (`endpoints_compatible`).
- Multilingüe: limitado a inglés según el campo `language`.

## Casos de uso

- Agente de programación local-first: desplegado con Ollama y conectado a un servidor MCP, el modelo resuelve consultas sobre un repositorio consumiendo memorias preindexadas, lo que reduce el prompt a ~200 tokens por consulta.
- Curaduría de memoria de sesiones de desarrollo: a partir de un histórico de experiencias (snippets, decisiones, fixes), el modelo selecciona y resume las entradas relevantes para futuras consultas.
- Asistente de revisión de código en pipelines de CI: el modelo, ejecutándose en local, puede analizar diffs o errores de build apoyándose en memorias de fallos previos, con privacidad total al no enviar código a la nube.
- Sistemas de preguntas y respuestas sobre documentación interna: el modo híbrido combina memoria estructurada y búsqueda semántica para localizar información con alto recall (R@5 de 87-91% en SWE-ContextBench Full según el autor).
- Prototipado de asistentes de mantenimiento de código legacy: el modelo trabaja sobre un conjunto de experiencias específicas del repositorio para orientar cambios y explicar código antiguo.
- Evaluación y formación de agentes: el proyecto incluye benchmarks propios (`SWE-ContextBench`, `Coding Arena v2`, `Unseen OSS 2026`) que permiten medir capacidades de recuperación y fuga de contexto antes de desplegar el agente en producción.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluaciones internas o propias del proyecto, no verificables de forma independiente):

| Benchmark | Supermemory v5 | Cognova v3 (ck105) |
|---|---|---|
| SWE-Lite Hybrid (`ensemble_3way`) | 70/99 R@1, 88/99 R@5, MRR 0.7904, 798.1 tok | 72/99 R@1, 88/99 R@5, MRR 0.7916, 201.3 tok |
| SWE-Lite Hybrid (`jina-code` 512-win) | 70/99 R@1, 88/99 R@5, 798.1 tok | 63/99 R@1, 90/99 R@5, 199.3 tok |
| SWE-Lite Memories-Only (`bge-base` 512-win) | 60/99 R@1, 81/99 R@5, MRR 0.6909, 227.6 tok | 60/99 R@1, 89/99 R@5, MRR 0.7143, 198.8 tok |
| SWE-Lite Memories-Only (`3-way RRF`) | 60/99 R@1, 81/99 R@5, MRR 0.6909, 227.6 tok | 64/99 R@1, 87/99 R@5, MRR 0.7325, 201.8 tok |
| Coding Arena v2 (interno, n=24) | 9/24 (25.0% fuga) | 22/24 (91.7%, 4.17% fuga, 15.4 tok) |
| Unseen OSS 2026 (interno, n=13) | 6/13 (30.8% fuga) | 12/13 (92.3%, 0.0% fuga) |

SWE-ContextBench Full (362 tareas, 1.007 experiencias, 1 error de parseo):

| Modo | R@1 | R@3 | R@5 | R@10 | R@20 | MRR@5 | Tokens medios |
|---|---|---|---|---|---|---|---|
| Hybrid `ensemble_3way_std` | 237/362 (65.5%) | 302/362 (83.4%) | 316/362 (87.3%) | 325/362 (89.8%) | 330/362 (91.2%) | 0.7432 | 186.7 |
| Hybrid `hyb_3way_win_rrf` | 232/362 (64.1%) | 300/362 (82.9%) | 318/362 (87.8%) | 326/362 (90.1%) | 336/362 (92.8%) | 0.7340 | 186.5 |
| Hybrid `hyb_jina512_win` | 228/362 (63.0%) | 285/362 (78.7%) | 303/362 (83.7%) | 330/362 (91.2%) | 337/362 (93.1%) | 0.7097 | 181.2 |
| Memories-Only `mem_3way_rrf` | 210/362 (58.0%) | 268/362 (74.0%) | 291/362 (80.4%) | 306/362 (84.5%) | 319/362 (88.1%) | 0.6649 | 187.0 |
| Memories-Only `mem_bge512` | 190/362 (52.5%) | 255/362 (70.4%) | 287/362 (79.3%) | 308/362 (85.1%) | 311/362 (85.9%) | 0.6241 | 182.6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card advierte que 15 de las 362 consultas corresponden a repositorios sin experiencias en el conjunto de evaluación y se puntúan como fallos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir el tamaño a partir de ese dato. El repositorio ocupa 10,1 GB, lo que corresponde al conjunto de archivos GGUF publicados en varias cuantizaciones.
- Para un modelo base de 7B en GGUF, las cuantizaciones Q4_K_M y Q5_K_M están soportadas por Ollama según el quickstart (`ollama run hf.co/harshil2345/cognova-v3-7b-GGUF:Q4_K_M`).
- GPU recomendadas: no consta una recomendación explícita del autor. Dado el formato GGUF y el tamaño del base, es razonable esperar ejecución en GPU consumer (por ejemplo, RTX 3090/4090 con 24 GB) y en GPU de datacenter (A10, L4, A100, H100), pero estas cifras son estimaciones generales, no datos del modelo.
- Opciones de despliegue documentadas: Ollama; el proyecto enlaza además un servidor MCP. No se mencionan vLLM, TGI ni llama.cpp directo en la información disponible.
- Latencia y throughput: no se publican datos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cognova v3 7B GGUF | base 7B (recuento no verificado) | no disponible | SWE-ContextBench Full: 65.5% R@1, 87.3% R@5 (modo Hybrid ensemble_3way_std) | Apache-2.0 | GGUF en Hugging Face, 0 descargas |
| Supermemory v5 (referencia del autor) | no disponible | no disponible | SWE-Lite Hybrid: 70/99 R@1, 88/99 R@5, 798.1 tok | no disponible | sistema propietario según la ficha |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible en esta ficha | no se reportan aquí benchmarks del base | Apache-2.0 (según el base) | ampliamente disponible |

La comparativa se limita a la línea de referencia que el propio autor emplea (Supermemory v5) y al modelo base; no se dispone de comparaciones con otros modelos de recuperación de memoria o agentes de código de similar tamaño.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos; el entrenamiento parte de Qwen2.5-Coder, por lo que hereda los sesgos del base, no evaluados en la ficha.
- Riesgo de alucinación: no se aportan métricas de fidelidad de las respuestas; los benchmarks miden recuperación (R@n, MRR) y fugas de contexto, no veracidad de la generación.
- Idioma: el modelo está etiquetado solo en inglés; su comportamiento en castellano u otros idiomas no está evaluada.
- Longitud de contexto: no documentada; conviene validar el máximo efectivo antes de usarlo en producción con repositorios grandes.
- Licencia: Apache-2.0 permite uso comercial; sin embargo, el mapeo de licencias de dependencias (server MCP, datasets) debe verificarse por separado.
- Reproducibilidad: el recuento de parámetros no está verificado, los benchmarks son internos del autor sin evaluación independiente y la ventana de liberación (diciembre de 2026) muestra cero descargas y cero likes, lo que indica ausencia de validación por la comunidad.
- Restricción de uso: no se recomienda emplearlo en producción sin pruebas propias sobre el dominio objetivo, dado que los resultados de SWE-ContextBench son autodeclarados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/harshil2345/cognova-v3-7b-GGUF
- Adaptador LoRA: https://huggingface.co/harshil2345/cognova-v3-7b-lora
- Código y servidor MCP: https://github.com/harshilsoni5666/cognova
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Papers, blogs y demos: no disponibles en la información proporcionada.
