# enver/rootformer-code-v25-khalilswe-27b-GGUF

## Resumen

Rootformer-Code v25 (KhalilSWE) es un modelo de lenguaje especializado en ingeniería de software y generación de código, desarrollado por el usuario enver y publicado bajo licencia Apache 2.0. Esta ficha corresponde concretamente a la cuantización oficial Q4_K_M en formato GGUF del modelo base `enver/rootformer-code-v25-khalilswe-27b`, pensada para inferencia local en una única GPU de 24 GB de VRAM o en Apple Silicon con 32 GB o más de memoria unificada. El modelo base cuenta con 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y está orientado a tareas agénticas de resolución de issues en repositorios reales, evaluación tipo SWE-bench y generación de código en inglés, árabe y lenguajes de programación.

La propuesta diferencial del modelo no es solo el peso, sino el paquete agéntico asociado: el autor distribuye junto al modelo base el agente `KhalilSWE v3.6` y una puerta de calibración denominada Shāṭibī v2, además de un conjunto de benchmarks propios (SWE-bench Verified 100, SWE-HO6, Dev-615, Turāth-40 y BigCodeBench-Hard 45). La model card reporta métricas destacadas frente a Qwen3.8-27B y Qwen4-35B-A3B en resolución de issues reales, aunque conviene tratar esos números con cautela porque proceden de evaluaciones internas del autor y no de un leaderboard independiente.

Esta cuantización Q4_K_M ocupa 16,2 GiB (4,98 bits por peso) e incluye un proyector multimodal BF16 opcional de 889 MiB para capacidades de visión. El modelo base sin cuantizar (BF16, 52,6 GB) se distribuye aparte para su uso con vLLM, SGLang o Transformers. La relevancia actual del artefacto radica en que permite ejecutar un modelo de 27B especializado en código agéntico en hardware de consumo, algo que hasta hace poco requería infraestructura de servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas SSM Gated DeltaNet (según referencias del autor a gates SSM); detalles completos no disponibles |
| Parámetros totales | 27.320.697.856 (≈27,3B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens recomendados en la configuración de llama.cpp; máximo no disponible |
| Tipos de cuantización | GGUF Q4_K_M (4,98 BPW) en este repo; BF16 sin cuantizar en el modelo base |
| Idiomas soportados | Inglés (en), árabe (ar) y código; árabe clásico con gramática árabe clásica |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors BF16 en el modelo base |
| Tamaño del repo | 17,9 GB |
| Modelo base | enver/rootformer-code-v25-khalilswe-27b |
| Cuantizado por | enver |
| Fecha de creación | 2026-12-05 |

## Arquitectura y entrenamiento

La información disponible describe un transformer con componentes híbridos: la model card menciona capas SSM Gated DeltaNet y una cabeza MTP (multi-token prediction) en el bloque 64 (`blk.64.nextn.*`), que se preserva explícitamente en la cuantización. También se mencionan capas críticas `attn_v` y `ffn_down` tratadas con precisión q6_K dentro del esquema Q4_K_M, y normas y gates SSM en f32. No se detallan el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

El autor asocia al modelo un pipeline agéntico propio (`KhalilSWE v3.6`) y una puerta de calibración (`Shāṭibī v2`) que, según la model card, se usan durante la evaluación y la resolución de issues. También se menciona un modo de razonamiento denominado `qata` (probablemente relacionado con el árabe clásico y la etiqueta `qata-al-waswasa`). No se especifica si estas técnicas afectan al entrenamiento del modelo o solo al andamiaje de inferencia. La cuantización Q4_K_M se validó localmente con `llama-cli` antes de su publicación.

## Capacidades

- Generación de código en múltiples lenguajes, con especial énfasis en tareas de ingeniería de software real (resolución de issues en repositorios Git).
- Razonamiento agéntico multi-paso mediante el agente `KhalilSWE v3.6`, con modos de razonamiento configurables (`--reasoning-mode qata`).
- Soporte de tool calling y function calling a través de la API compatible con OpenAI de `llama-server`.
- Capacidad multimodal de visión opcional mediante el proyector `mmproj-BF16.gguf` (889 MiB), utilizable en `llama-mtmd-cli`, LM Studio y Ollama.
- Capacidades multilingües en inglés y árabe, incluyendo árabe clásico y gramática árabe clásica (benchmark Turāth-40).
- Generación de aplicaciones HTML5 interactivas (demos de física, UI glassmorphism, animaciones) según los ejemplos publicados por el autor.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`) y con el ecosistema llama.cpp, Ollama y LM Studio.
- Modo conversacional (`conversational` según los tags).

## Casos de uso

- Resolución automática de issues en repositorios Git: el modelo, combinado con el agente `KhalilSWE v3.6`, recibe un repositorio y un issue en Markdown y genera un parche. Es adecuado porque el autor reporta un 62,0% en SWE-bench Verified 100 y un 66,7% en SWE-HO6, métricas pensadas exactamente para este escenario.
- Asistente de código en IDE o CLI: con 16K de contexto y tool calling, puede integrarse en flujos de autocompletado, refactorización y explicación de código en local sin enviar datos a la nube.
- Generación de código en producción con CI/CD: al exponer una API compatible con OpenAI mediante `llama-server`, puede conectarse a pipelines que ejecuten tests automáticos y validen parches antes de fusionar.
- Atención al cliente técnica en inglés y árabe: el soporte de árabe clásico y gramática árabe clásica permite atender consultas lingüísticamente sensibles, aunque la especialización principal es el código.
- Generación de aplicaciones web interactivas: los ejemplos del autor (hexágono con física, dashboard glassmorphism, pelícano animado) demuestran capacidad para producir HTML5 y JavaScript autocontenido, útil en prototipado rápido.
- Procesamiento de documentación técnica y textos en árabe clásico: el benchmark Turāth-40 sugiere uso en digitalización, análisis o generación de contenido en registros árabes formales.
- Evaluación y benchmarking interno: investigadores pueden reproducir las pruebas del autor (SWE-bench, BigCodeBench-Hard) en local con la cuantización Q4_K_M para validar la degradación frente al BF16.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y fueron medidos, según indica, sobre el modelo BF16/FP8 sin cuantizar, no sobre esta cuantización Q4_K_M. No hay resultados independientes publicados.

| Benchmark | Resultado | Comparativa reportada |
|---|---|---|
| SWE-bench Verified 100 | 62,0% (62/100); 63,2% en 76 no vistos | Qwen3.8-27B + ReAct: 10,0% |
| SWE-HO6 (3 Django + 3 SymPy, 16 turnos) | 4/6 (66,7%) | Qwen4-35B-A3B + ReAct: 3/6 (50,0%); Qwen3.8-27B + ReAct: 0/6 |
| Dev-615 (Shāṭibī v2, 5-fold OOF) | 502/615 (81,63%), ECE 0,0413, AUROC 0,8364 | No disponible |
| Turāth-40 (árabe clásico, Fast) | 30/40 (75,0%) | Base: 67,5% (+7,5 puntos) |
| BigCodeBench-Hard 45 (no visto) | 17/45 (37,78%), 89,5% de Oracle@6 | No disponible |

Advertencia: el autor también reporta que Qwen4-35B-A3B combinado con su propio agente `KhalilSWE v3.6` alcanza 5/6 (83,3%) en SWE-HO6, lo que sugiere que parte de la ventaja atribuida al modelo podría deberse al andamiaje agéntico y no solo a los pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,2 GiB para los pesos Q4_K_M, más overhead de contexto KV; con 16K de contexto se recomienda reservar 18-22 GB en total.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (24 GB de VRAM) según el autor; también válido en A100/H100 si se busca mayor throughput.
- Apple Silicon: 32 GB o más de memoria unificada.
- Cabe en GPU de consumo de 24 GB; no cabe en GPUs de 16 GB o menos sin offloading a CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (`ollama run hf.co/enver/rootformer-code-v25-khalilswe-27b-GGUF:Q4_K_M`), LM Studio. Para BF16 completo, vLLM, SGLang o Transformers.
- Configuración recomendada por el autor: `--ctx-size 16384 --n-gpu-layers 99 --flash-attn on --temp 0.25 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer-Code v25 (este) | 27,3B | 16K recomendado | 62,0% (autor) | Apache 2.0 | GGUF + safetensors |
| Qwen3.8-27B | 27B (aprox.) | No disponible | 10,0% con ReAct (autor) | No disponible | No disponible |
| Qwen4-35B-A3B | 35B totales, 3B activos (MoE) | No disponible | 50,0% en SWE-HO6 (autor) | No disponible | No disponible |

La comparativa procede exclusivamente de la model card del autor; no se han verificado de forma independiente ni los resultados ni las especificaciones de los modelos competidores. Qwen4-35B-A3B es un MoE con muchos menos parámetros activos, lo que lo hace más eficiente en inferencia, pero el autor reporta que Rootformer de 27B lo supera en SWE-HO6.

## Limitaciones y advertencias

- Los benchmarks son autopublicados por el autor, sin verificación independiente ni aparición en leaderboards públicos; deben interpretarse con cautela.
- Parte de la ventaja reportada podría deberse al agente `KhalilSWE v3.6` y a la puerta Shāṭibī v2, no solo a los pesos del modelo.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al BF16; el autor afirma preservar capas críticas, pero no se publican métricas de degradación específicas para esta cuantización.
- Riesgo de alucinación en generación de código y en referencias a APIs o librerías, habitual en modelos de este tamaño.
- El contexto recomendado es de 16K; usos que requieran ventanas mayores pueden degradar el rendimiento o no estar soportados.
- Cobertura lingüística limitada a inglés, árabe y código; el rendimiento en otros idiomas no está documentado.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del agente `KhalilSWE v3.6` y de los datos de calibración, que se distribuyen por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación por parte de la comunidad.
- No hay información sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de contaminación en los benchmarks.

## Enlaces

- Repositorio GGUF: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b-GGUF
- Modelo base BF16: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- Código del agente KhalilSWE: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b/tree/main/khalil_swe
- Demo interactiva: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
