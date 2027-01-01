# IteraCompute/IteraCoder-2B-v8

## Resumen

IteraCoder-2B-v8 es un modelo de lenguaje multimodal de 2.274 millones de parametros desarrollado por IteraCompute, especializado en generacion de codigo, razonamiento y uso de herramientas (tool calling). Deriva de Qwen/Qwen3.5-2B y de la version anterior IteraCompute/IteraCoder-2B-v7 mediante un pipeline de tres etapas: ajuste supervisado (SFT), optimizacion de preferencias (ORPO) y aprendizaje por refuerzo con recompensa verificable (KL-GRPO-RLVR). El modelo conserva intactos los tensores del codificador visual (`model.visual.*`) y del cabezal de decodificacion especulativa MTP (`mtp.*`) respecto a v7.

La relevancia de esta version radica en dos mejoras medibles frente a su modelo base Qwen/Qwen3.5-2B: un incremento de 13,40 puntos porcentuales en HumanEval+ (del 42,70% al 56,10%) y una reduccion del 71,3% en los tokens de razonamiento consumidos (de 2.128,5 a 610,5 tokens de media), manteniendo un rendimiento practicamente identico en llamadas a funciones (BFCL v3: +0,96 pp). Su licencia Apache 2.0 y su tamano compacto lo hacen adecuado para despliegues en GPU de consumo y entornos de produccion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador visual y cabezal MTP (decodificacion especulativa), derivado de Qwen3.5-2B |
| Parametros totales | 2.274.069.824 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 4,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura multimodal de Qwen/Qwen3.5-2B, que incluye un codificador de vision y un cabezal MTP para decodificacion especulativa. Sobre esa base se aplico una cadena de ajuste en tres fases identificada como `tpu_v8_2b_from_v7_r32_bal24_sft25e7_orpo12e7_b03`: primero SFT, despues ORPO (optimizacion de preferencias) y finalmente KL-GRPO-RLVR, una variante de aprendizaje por refuerzo con recompensas verificables y regularizacion KL. El dataset empleado se denomina `ds_v5_2b_36`, disjunto respecto a los conjuntos de evaluacion.

Una caracteristica tecnica destacable es la preservacion bit-exacta de los tensores `model.visual.*` y `mtp.*` heredados de IteraCoder-2B-v7, lo que garantiza que las capacidades de vision y la infraestructura de decodificacion especulativa no sufren regresiones durante el reentrenamiento. No se han publicado detalles sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de codigo en lenguajes de programacion con evaluacion verificable (HumanEval+).
- Razonamiento con etiquetas think: el modelo expone un modo de razonamiento interno, activado por defecto (`enable_thinking=True`), con cierre de etiqueta mejorado del 57,9% al 93,3% frente al base.
- Uso de herramientas y llamadas a funciones (BFCL v3, un 84,35% de precision en AST), incluyendo llamadas simples, multiples, paralelas y deteccion de irrelevancia (84,2%, +5,4 pp).
- Capacidades multimodales de imagen a texto (`pipeline_tag: image-text-to-text`) con codificador visual preservado bit-exacto.
- Soporte de razonamiento multiturno y orientado a agentes, segun las etiquetas del modelo (`tool-use`, `reasoning`).
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa mediante cabezal MTP integrado.

## Casos de uso

- Generacion de codigo asistida en IDE: el modelo completa funciones y resuelve problemas de programacion con un 56,1% en HumanEval+ y consume menos tokens de razonamiento (-71,3%), lo que reduce latencia y coste en cada sugerencia.
- Agentes con llamadas a funciones: su 84,35% en BFCL v3 en AST lo hace apto para orquestar APIs, con buena tasa de deteccion de llamadas irrelevantes (84,2%), evitando invocaciones innecesarias.
- Pipelines de CI/CD con generacion de pruebas: puede integrarse via vLLM para generar tests o parches candidatos a partir de descripciones, aprovechando la naturaleza verificable de su entrenamiento RLVR.
- Analisis de capturas y diagramas con generacion de codigo: al heredar el codificador visual, puede recibir imagenes de interfaz o diagramas de arquitectura y producir codigo correspondiente.
- Despliegue en entornos con GPU limitada: con unos 4,6 GB de pesos en safetensors, cabe en GPUs de consumo domesticas y en instancias Tesla T4, donde el autor publico sus benchmarks.
- Asistente de codigo offline en escritorio: puede ejecutarse en local dentro de herramientas como IteraBot, con soporte de MCP y trabajo multi-agente.
- Prototipado rapido de copilotos bilingues ingles-chino para equipos con documentacion en ambos idiomas.

## Benchmarks y rendimiento

| Benchmark | Tareas | Qwen3.5-2B (base) | IteraCoder-2B-v8 | Delta |
|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 42,70% | 56,10% | +13,40 pp |
| EvalPlus HumanEval | 164 | 43,90% | 58,50% | +14,60 pp |
| BFCL v3 (AST) | 1.240 | 83,39% | 84,35% | +0,96 pp |

Detalle por split de BFCL v3 (base -> v8): simple 86,8% -> 85,2%; multiple 90,5% -> 89,0%; parallel 80,5% -> 83,0%; parallel_multiple 78,0% -> 79,5%; irrelevance 78,8% -> 84,2%.

Condiciones de evaluacion: decodificacion greedy determinista (`do_sample=False`), `max_new_tokens=4096`, `vllm_half` sobre Tesla T4, `enable_thinking=True`. Tokens medios de etiqueta think: HumanEval+ de 2.128,5 a 610,5 (-71,3%); BFCL v3 de 167,0 a 100,5 (-39,8%). Cierre de etiqueta think: HumanEval+ de 57,9% a 93,3%; BFCL v3 de 99,7% a 99,9%. No se han publicado resultados de LiveCodeBench ni de los splits multiturno de BFCL.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,6 GB en precision completa a partir del tamano del repo; con cuantizacion a 8 bits o 4 bits se situaria en torno a 2,3-3 GB y 1,5-2 GB respectivamente (estimacion, no confirmada por el autor).
- GPU recomendadas: Tesla T4 (el autor evaluo sobre esta GPU con `vllm_half`); cabe tambien en RTX 3090, RTX 4090 y GPUs de gama media con 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en semi-precision; en 4 bits, tarjetas de 4-6 GB.
- Opciones de despliegue: vLLM (usado en los benchmarks oficiales), transformers de Hugging Face; el etiquetado menciona `vllm`. No se confirma soporte explicito de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ahorro del 71,3% en tokens de razonamiento frente al base sugiere una reduccion significativa de latencia en tareas de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia |
|---|---|---|---|---|---|
| IteraCoder-2B-v8 | 2,27B | no disponible | 56,10% | 84,35% | Apache-2.0 |
| Qwen/Qwen3.5-2B | 2B | no disponible | 42,70% | 83,39% | Apache-2.0 |
| IteraCoder-2B-v7 | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |

Frente a Qwen3.5-2B, la mejora principal es en generacion de codigo (+13,40 pp) con un consumo de razonamiento mucho menor. No hay datos publicados para v7 ni para otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento en tool calling con ligeras regresiones en los splits simple y multiple (-1,5 pp cada uno) frente al base, aunque compensado por la mejora en parallel e irrelevance.
- La etiqueta think se cierra el 93,3% de las veces en HumanEval+, lo que implica un 6,7% de casos con razonamiento mal terminado que puede degradar la respuesta.
- Evaluacion limitada a HumanEval+ y BFCL v3 en modo greedy y `max_new_tokens=4096`; no se han publicado LiveCodeBench ni splits multiturno de BFCL, relevantes para agentes en produccion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Sesgos conocidos: no documentados por el autor; al derivar de un base Qwen, heredaria los sesgos de este.
- Riesgo de alucinacion: no cuantificado, pero tipico de modelos de 2B en generacion libre.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas.
- Modelo con 0 descargas y 0 likes en el momento de la ficha, recien publicado; la madurez en produccion no esta contrastada por terceros.
- No se especifican la longitud de contexto ni los esquemas de cuantizacion soportados, lo que dificulta planificar despliegues con contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v8
- Modelo base v7: https://huggingface.co/IteraCompute/IteraCoder-2B-v7
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma y catalogo de modelos: https://iteracompute.com/models/
- API compatible: https://api.iteracompute.com/v1
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Habilidades de agente MCP: https://github.com/IteraCompute/agent-skills-mcp
- Benchmark EvalPlus: https://github.com/evalplus/evalplus
- Benchmark BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
