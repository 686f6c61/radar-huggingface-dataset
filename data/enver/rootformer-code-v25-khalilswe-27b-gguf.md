# enver/rootformer-code-v25-khalilswe-27b-GGUF

## Resumen

Rootformer-Code v25 (etapa 25.2, variante KhalilSWE v3.6) es un modelo de lenguaje de 27.320.697.856 parámetros (unos 27,3 mil millones) especializado en generación de código y resolución de tareas de ingeniería de software, desarrollado por el usuario enver. Esta ficha corresponde a la cuantización oficial Q4_K_M en formato GGUF, publicada para su ejecución local en una sola GPU de 24 GB de VRAM o en equipos Apple Silicon con 32 GB o más de memoria unificada. El modelo base sin cuantizar está disponible por separado en BF16 (52,6 GB).

El modelo se presenta como una propuesta orientada a tareas agénticas de software engineering, con resultados declarados en SWE-bench Verified y en un conjunto propio de evaluación (SWE-HO6). Además incluye capacidades multimodales mediante un proyector de visión opcional (mmproj-BF16.gguf) y soporte declarado de inglés, árabe y código, con etiquetas que mencionan gramática árabe clásica y un modo de razonamiento denominado "qata".

La relevancia actual del lanzamiento radica en que empaqueta un modelo de 27B en un GGUF de 16,2 GiB con cuantización Q4_K_M, lo que permite desplegarlo en hardware de consumo y en estaciones de trabajo con una sola GPU, manteniendo una precisión superior (q6_K) en capas críticas como attn_v y ffn_down, y f32 en las normas y en las compuertas del SSM Gated DeltaNet. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y SSM Gated DeltaNet, cabeza MTP (multi-token prediction) |
| Parametros totales | 27.320.697.856 (unos 27,3 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo (llama-server --ctx-size 16384); máximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (4,98 BPW) en esta ficha; BF16 en el modelo base; proyector de visión BF16 |
| Idiomas soportados | Inglés (en), árabe (ar), código (code) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta ficha); safetensors BF16 en el modelo base (18 shards, 52,6 GB) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida que combina capas de atención con un SSM Gated DeltaNet, e incluye una cabeza de predicción multi-token (MTP) identificada como blk.64.nextn.*, que se preserva en la cuantización. La cuantización Q4_K_M aplica precisión q6_K en capas críticas (attn_v y ffn_down) y f32 en las normas y en las compuertas del SSM, lo que sugiere que el autor considera estas capas sensibles a la pérdida de precisión. El modelo base se distribuye en 18 shards safetensors BF16 y se menciona compatibilidad con vLLM, SGLang y Transformers.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Se menciona un "calibration gate" denominado Shāṭibī v2, asociado a la evaluación de Dev-615 con validación cruzada de 5 folds, pero su función exacta en el entrenamiento no se describe. Tampoco se documentan innovaciones como decodificación especulativa más allá de la cabeza MTP mencionada.

## Capacidades

- Generación de texto y código en inglés, árabe y lenguajes de programación.
- Resolución de tareas de ingeniería de software en repositorios reales mediante el agente KhalilSWE v3.6, con modos de razonamiento (incluido "qata").
- Razonamiento multi-paso orientado a agentes, con un límite de 16 turnos en las evaluaciones declaradas.
- Capacidad multimodal opcional mediante el proyector mmproj-BF16.gguf (visión), compatible con llama-mtmd-cli, LM Studio y Ollama.
- Soporte declarado de gramática árabe clásica y de la tarea Qata' al-Waswasa, según las etiquetas de la model card.
- Compatibilidad con endpoints OpenAI a través de llama-server.
- No se documenta explícitamente soporte de tool calling o function calling nativo; el flujo agéntico se implementa en el agente externo KhalilSWE.

## Casos de uso

- Resolución automática de issues en repositorios Git: el agente KhalilSWE v3.6 se conecta a un llama-server local y aplica parches a partir de un fichero de issue, usando el modelo para leer el repositorio, razonar y generar el diff.
- Asistencia de código en local con privacidad: al ejecutarse en una GPU de 24 GB con Q4_K_M, permite autocompletado y generación de código sin enviar el código fuente a servicios externos.
- Revisión y refactorización de código en pipelines de CI: el modelo puede analizar cambios y proponer correcciones dentro de un flujo automatizado, con contexto de 16.384 tokens para ficheros y diffs extensos.
- Procesamiento de documentación técnica bilingüe inglés-árabe: útil para equipos que trabajan con documentación en ambos idiomas, incluida terminología de gramática árabe clásica.
- Análisis de capturas de pantalla e interfaces: con el proyector de visión, el modelo puede describir o razonar sobre imágenes de UI, útil en tareas de QA visual.
- Evaluación de modelos y benchmarking interno: el paquete incluye JSONs de benchmarks y el agente, lo que facilita reproducir las evaluaciones SWE-bench Verified y SWE-HO6 en entornos propios.
- Prototipado de agentes con MCP: la model card enlaza un hub de agentes con endpoint MCP, lo que permite integrar el modelo en arquitecturas de agentes que consumen herramientas externas.

## Benchmarks y rendimiento

Los resultados que se muestran a continuación fueron medidos, según el autor, sobre el modelo base BF16/FP8 sin cuantizar, no sobre el GGUF Q4_K_M.

| Benchmark | Rootformer-Code v25 (27B) | Qwen3.8-27B + ReAct | Qwen4-35B-A3B + ReAct |
|---|---|---|---|
| SWE-bench Verified 100 (76 unseen) | 62,0% (62/100); 63,2% unseen con fallback GH-03; 60,0% single-shot | 10,0% | no disponible |
| SWE-HO6 unseen (3 Django + 3 SymPy, 16 turnos) | 4/6 (66,7%) | 0/6 (0,0%) | 3/6 (50,0%) |
| Dev-615 (Shāṭibī v2, 5-fold OOF) | 502/615 (81,63%), ECE 0,0413, AUROC 0,8364 | no disponible | no disponible |
| Turāth-40 árabe clásico (Fast) | 30/40 (75,0%), +7,5 pts vs Base (67,5%) | no disponible | no disponible |
| BigCodeBench-Hard 45 (unseen) | 17/45 (37,78%), 89,5% de Oracle@6 | no disponible | no disponible |

Además, el autor declara que Qwen4-35B-A3B combinado con su agente KhalilSWE v3.6 alcanza 5/6 (83,3%) en SWE-HO6, con una tasa de parche del 100%. No se han publicado resultados de benchmarks sobre la versión Q4_K_M en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,2 GiB para el GGUF Q4_K_M, más overhead de contexto (16.384 tokens) y del proyector de visión (889 MiB) si se usa.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24 GB de VRAM), según la model card; para el modelo BF16 completo se requiere mucha más memoria (52,6 GB de pesos, por lo que se necesitan GPUs de 80 GB o multi-GPU).
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con Q4_K_M; también en Apple Silicon con 32 GB o más de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server y llama-mtmd-cli), Ollama (ollama run hf.co/...), LM Studio, y para el modelo base vLLM, SGLang y Transformers.
- Parámetros de inferencia sugeridos por el autor: temperatura 0,25, top-p 0,95, top-k 20, flash attention activada y 99 capas en GPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer-Code v25 (esta ficha) | 27,3B | 16.384 (config. ejemplo) | 62,0% (base BF16) | Apache 2.0 | GGUF Q4_K_M y BF16 |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 10,0% (con ReAct) | no disponible en la información | no disponible |
| Qwen4-35B-A3B | 35B totales, A3B activos (MoE) | no disponible | 50,0% en SWE-HO6 (3/6) | no disponible en la información | no disponible |

La comparación se basa únicamente en los datos aportados por el autor del modelo; no se dispone de cifras independientes para Qwen3.8-27B ni Qwen4-35B-A3B en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados proceden del propio autor y se midieron sobre el modelo BF16/FP8, no sobre el GGUF Q4_K_M; el rendimiento real de la cuantización puede diferir.
- Los conjuntos SWE-HO6, Dev-615 y Turāth-40 son evaluaciones propias o de nicho, no benchmarks estándar de la comunidad, lo que limita la comparabilidad.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente en inglés, árabe y código, su rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación en la generación de parches de código: el agente aplica diffs que deben revisarse antes de fusionar en producción.
- El contexto máximo nativo no se especifica; la configuración de ejemplo usa 16.384 tokens, y ampliarlo puede degradar la calidad o exceder la VRAM.
- El soporte de tool calling nativo no está documentado; las capacidades agénticas dependen del agente externo KhalilSWE v3.6.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de evaluación propios.
- La información sobre entrenamiento (tokens, dataset, RLHF/DPO) es insuficiente para evaluar la reproducibilidad del modelo.

## Enlaces

- Hugging Face (esta ficha GGUF): https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b-GGUF
- Modelo base BF16: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- Repositorio GitHub (KhalilSWE v3.6): https://github.com/ihyatafsir/rootformer-code-v25
- Demo interactiva en el navegador: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
- Hub de agentes y tareas: https://wyresup.com
- Red de agentes: https://wyresup.com/wyrenet
- Endpoint MCP: https://wyresup.com/mcp
- Proyecto: https://wyresup.com/api/projects/proj_e5b31654
- Guía de habilidades para agentes: https://wyresup.com/skill.md
