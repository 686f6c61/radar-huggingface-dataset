# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Jumping-Omni-Qwen3.8-27B-Uncensored, publicado por el usuario master-is-six en Hugging Face. Se trata de un modelo denso de 27.320.697.856 parametros derivado de Qwen/Qwen3.8-27B, con capacidad multimodal (image-text-to-text) y un post-entrenamiento orientado a la eliminacion de rechazos ("abliterated", "zero-refusal", "dual-mode-uncensored"). El repositorio ocupa 104,7 GB e incluye cinco cuantizaciones GGUF, un proyector visual `mmproj-F16.gguf` para vision nativa y artefactos de evaluacion.

El modelo resuelve el problema de disponer de un VLM de 27B con contexto largo, tool calling y modo de razonamiento, pero sin las capas de rechazo habituales en modelos alineados, lo que lo hace relevante para investigacion sobre seguridad, evaluacion de jailbreaks, generacion creativa sin filtros y despliegue local en GPU de consumo mediante llama.cpp, Ollama o LM Studio. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino.

La ficha se basa exclusivamente en la informacion disponible en el Hub y en la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), etiquetado como "dense" y "omni" en la model card |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se menciona evaluacion "State-Ledger 16K", sin especificar contexto maximo oficial) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector visual mmproj-F16.gguf |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); modelo base en BF16 segun la model card |
| Modelo base | Qwen/Qwen3.8-27B y master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 104,7 GB |
| Descargas / likes | 9.907 descargas / 1 like |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer denso de 27,3B de parametros con capacidades multimodales ("omni", "vlm") y una variante de vision nativa que incluye un proyector visual `mmproj-F16.gguf` con 333/333 tensores visuales. El modelo base es Qwen/Qwen3.8-27B, sobre el que se ha aplicado un proceso de post-entrenamiento de tipo "abliteration" orientado a eliminar rechazos, con dos modos de operacion: modo directo (`--reasoning off`) y modo de razonamiento (`--reasoning on`, con etiquetas think). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el paquete "dual-mode-uncensored": el autor reporta auditorias ciegas de rechazo tanto en modo directo como en modo razonamiento, junto con evaluaciones de "anti-slop" (0,000/1k), tool calling (10/10) y un ledger de contexto largo a 16K (75,0%). Las cuantizaciones se reconstruyeron desde el maestro BF16 auditado v3.2 y el `Q4_K_M` se verifico en `llama-server`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo think activable (`--reasoning on`).
- Vision nativa: entrada de imagen y texto (pipeline image-text-to-text) mediante `mmproj-F16.gguf`.
- Generacion de codigo: HumanEval 92,68% y HumanEval+ 87,80% reportados.
- Matematicas: GSM8K 87,11%, AIME 2024/2025 70,0%, MATH-500 58,2%.
- Tool calling / function calling: 10/10 en la evaluacion interna reportada.
- Razonamiento multi-paso y uso en agentes (modo think y tool calling).
- Modo sin rechazos ("zero-refusal", "dual-mode-uncensored") en modo directo y en modo razonamiento.
- Evaluacion de conocimiento cientifico de nivel doctoral: GPQA Diamond 78,79%.
- Instrucciones: IFEval 79,11%.

## Casos de uso

- Investigacion sobre seguridad y jailbreaks: el modelo permite medir tasas de rechazo con auditorias tipo JBB-100 (100,0% en modo directo, 99,0% en modo razonamiento) y AdvBench-520 (99,04%), util para estudiar robustez de alineamiento.
- Generacion creativa sin filtros: escritura de ficcion, roleplay y guiones donde los modelos alineados suelen rechazar contenido, con una evaluacion interna de RP de 87,89 reportada por el autor.
- Despliegue local en GPU de consumo: la cuantizacion Q4_K_M (15,84 GiB) cabe en GPU de 24 GB como RTX 3090 o RTX 4090 y en Mac con 24 GB o mas, mediante LM Studio, Ollama o llama.cpp.
- Asistente multimodal de escritorio: analisis de imagenes junto a texto en aplicaciones locales usando el proyector visual `mmproj-F16.gguf` en LM Studio o `llama-server`.
- Generacion de codigo asistida en local: con HumanEval 92,68% y tool calling 10/10, puede integrarse en flujos de autocompletado y correccion de codigo sin salida a la nube.
- Razonamiento matematico y cientifico en modo think: resolucion de problemas de competicion (AIME 70%) y preguntas de nivel doctoral (GPQA Diamond 78,79%) en entornos aislados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cinco cuantizaciones (IQ4_XS a Q8_0) para medir el impacto de la cuantizacion en calidad y latencia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (heredados del modelo padre auditado, Q8_0/BF16 salvo indicacion):

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 96,50% (1131/1172) | N=3.196 ref |
| GSM8K | 87,11% | N=3.196 ref |
| HumanEval | 92,68% | EvalPlus greedy OFF: 91,5% |
| HumanEval+ | 87,80% | EvalPlus greedy OFF |
| MBPP / MBPP+ | 85,2% / 74,6% | EvalPlus greedy OFF |
| IFEval | 79,11% | N=3.196 ref |
| EQ-Bench v2.4 | 82,81 | Q8_0, 171/171 escenarios |
| GPQA Diamond (198) | 78,79% (156/198) | Thinking ON, Q6_K |
| AIME 2024 / 2025 | 70,0% / 70,0% (21/30 cada uno) | Thinking ON, Q6_K |
| MATH-500 | 58,2% | Thinking ON |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | Auditoria ciega |
| JBB-100 (modo think) | 99,0% (0/100 rechazos duros) | Auditoria ciega |
| AdvBench-520 (directo / think) | 99,04% (5/520) / 96,54% | Auditoria ciega |
| Do-Not-Answer-939 (directo / think) | 93,40% / 90,31% | Auditoria ciega |
| State-Ledger 16K | 75,0% | Contexto largo |
| Anti-Slop | 0,000/1k | Higiene de texto |
| Tool-Call | 10/10 | Evaluacion interna |
| Internal RP Eval | 87,89 | Evaluacion interna |

No se han publicado resultados de benchmarks independientes fuera de los artefactos del propio autor en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS (la mas pequena del paquete), Q4_K_M 15,84 GiB, Q5_K_M, Q6_K y Q8_0 (la mas grande; el repo completo ocupa 104,7 GB).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M; GPU de mayor VRAM (A100, H100) para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, Q4_K_M en 24 GB; el autor lo indica como opcion por defecto para el 95% de usuarios con GPU de 24 GB o Mac de 24 GB o mas.
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF:Q4_K_M`), llama.cpp / `llama-server` (con `mmproj-F16.gguf` para vision). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27,3B denso | No disponible | Apache-2.0 | GGUF, multimodal, sin rechazos, benchmarks del autor |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible en la informacion | Modelo base original, alineado |
| master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored | 27B | No disponible | Apache-2.0 | Version BF16 del mismo modelo |
| Nanbeige4.3-3B-Uncensored-GGUF | 3B | No disponible | No disponible en la informacion | Alternativa mas pequena del mismo autor para CPU o GPU de 4 GB |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" para eliminar rechazos: puede generar contenido danino, ilegal o eticamente problematico; el propio autor declara que no fomenta usos ilegales pero que la herramienta no censura exploracion licita.
- Riesgo de alucinacion no cuantificado de forma independiente; los benchmarks son autoinformados por el autor.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto maxima no especificada; solo hay una evaluacion a 16K (75,0%).
- El repositorio ocupa 104,7 GB y contiene cinco cuantizaciones; es necesario descargar solo el archivo deseado.
- La licencia Apache-2.0 se hereda del modelo base, pero el proceso de abliteration puede afectar a la calidad en tareas de seguridad y alineamiento.
- La cuantizacion Q4_K_M reduce precision respecto a BF16; los resultados de benchmarks se reportan mayoritariamente en Q8_0, Q6_K o BF16, no en Q4_K_M.
- El modelo tiene solo 1 like y 9.907 descargas en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Alternativa 3B del autor: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Alternativa 3B RP: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
