# IteraCompute/IteraCoder-2B-v6-GGUF

## Resumen

IteraCoder-2B-v6-GGUF es la publicacion cuantizada en formato GGUF del modelo IteraCoder-2B-v6, un modelo de generacion de texto y codigo de 1,94 mil millones de parametros desarrollado por IteraCompute. Se trata de un ajuste fino derivado de Qwen/Qwen3.5-2B, orientado a tareas de programacion y uso de herramientas (tool calling) en entornos de recursos limitados: la model card lo posiciona como un "agente de codigo adaptable" pensado para ejecutarse en una GPU de 2-4 GB o en un portatil.

El modelo llega en tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) con tamanos de entre 1,23 GiB y 1,93 GiB, lo que facilita su despliegue local mediante Ollama, llama.cpp o LM Studio. Su propuesta diferencial es reducir de forma drastica la longitud de las cadenas de razonamiento, con etiquetas think mas cortas (la model card reporta una reduccion del 73,1 % en HumanEval+ y del 44,1 % en BFCL v3) y una tasa alta de cierre de dichas etiquetas, manteniendo o mejorando la precision en generacion de codigo.

Es relevante ahora porque combina licencia Apache 2.0, soporte para los formatos de ejecucion local mas extendidos y mejoras verificadas frente a su modelo base en HumanEval+ (+9,10 puntos porcentuales) y BFCL v3 (+0,24 pp), evitando la friccion de una dependencia de nube para tareas de generacion de codigo y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-2B (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (1261,7 MiB), Q6_K (1531,9 MiB), Q8_0 (1980,5 MiB) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base IteraCompute/IteraCoder-2B-v6 esta en formato no especificado en la informacion disponible |

## Arquitectura y entrenamiento

La informacion disponible es escasa en cuanto a la arquitectura interna. Se sabe que el modelo deriva de Qwen/Qwen3.5-2B y que IteraCompute lo sometio a un proceso de ajuste formalizado en un pipeline de tres etapas: SFT + ORPO + KL-RLVR, segun se describe en el repositorio iteracoder-4b-adaptive de la organizacion. No se detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se empezo por un preentrenamiento adicional.

La innovacion tecnica destacada por la model card es el control del presupuesto de razonamiento: el modelo reduce la longitud de las etiquetas think en comparacion con el base y mejora la probabilidad de cerrarlas correctamente (de 57,9 % a 95,7 % en HumanEval+ y de 99,7 % a 99,9 % en BFCL v3), lo que se traduce en menores tiempos de respuesta y menos generaciones colgadas sin cerrar la fase de razonamiento. Las evaluaciones se realizaron en modo greedy, con `max_new_tokens=4096` y `enable_thinking=True` por defecto, sobre NVIDIA A100-SXM4-80GB con vLLM en BF16.

## Capacidades

- Generacion de codigo en lenguajes de programacion (la model card se centra en Python mediante EvalPlus HumanEval+, sin detallar otros lenguajes).
- Uso de herramientas y function calling (evaluado con BFCL v3: llamadas simples, multiples, paralelas, paralelas multiples e irrelevancia).
- Modo de razonamiento con etiquetas think (activado por defecto), con cierre correcto del bloque de pensamiento en el 95,7 % de los casos en HumanEval+.
- Razonamiento en varios pasos compatible con flujos de agente, segun los tags `tool-use` y `conversational`.
- Capacidades multilingues limitadas a ingles y chino.
- No se mencionan capacidades de vision, audio ni multimodalidad; la model card no las anuncia.

## Casos de uso

- Autocompletado y generacion de codigo en el IDE local: el modelo cabe en una GPU de 2-4 GB en Q4_K_M y se puede servir con Ollama o llama.cpp, por lo que es adecuado para asistentes offline integrados en editores.
- Gestion de function calling en agentes de escritorio: la model card referencia su uso dentro de IteraBot, un asistente local con soporte MCP y Skills, donde el modelo selecciona y encadena herramientas con una tasa de acierto en BFCL v3 del 83,63 %, similar al base.
- Asistentes en portatil o equipos sin GPU dedicada: las cuantizaciones Q4_K_M (1,23 GiB) y Q6_K (1,50 GiB) permiten ejecucion en CPU con llama.cpp para tareas de generacion de codigo de baja latencia en prototipado.
- Pipelines de revision de codigo y generacion de tests en local: se puede desplegar con vLLM o TGI y automatizar llamadas via API compatible con OpenAI para revisar diffs o generar pruebas unitarias.
- Evaluacion comparativa en entornos educativos o de investigacion: los modelos GGUF facilitan la reproduccion de los benchmarks EvalPlus HumanEval+ y BFCL v3 sobre hardware asequible, con las scripts `eval_official_benchmarks.py` publicadas en el repositorio del autor.
- Chat conversacional en ingles o chino sobre temas de programacion: los tags `conversational` y los idiomas en/zh indican soporte para dialogos tecnicos bilingues, aunque la documentacion no rellena un caso de uso especifico de soporte al cliente.

## Benchmarks y rendimiento

| Benchmark | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v6 | Delta | Tokens think (base -> candidato) | Cierre de etiquetas think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 42,70 % | 51,80 % | +9,10 pp | 2128,5 -> 572,7 (-73,1 %) | 57,9 % -> 95,7 % |
| EvalPlus HumanEval (base) | 164 | 43,90 % | 55,50 % | +11,60 pp | no disponible | no disponible |
| BFCL v3 (tool-use AST) | 1240 | 83,39 % | 83,63 % | +0,24 pp | 167,0 -> 93,4 (-44,1 %) | 99,7 % -> 99,9 % |

Desglose por categorias de BFCL v3 (base -> IteraCoder-2B-v6): simple 86,8 % -> 83,2 % (-3,5 pp), multiple 90,5 % -> 88,5 % (-2,0 pp), parallel 80,5 % -> 80,0 % (-0,5 pp), parallel_multiple 78,0 % -> 77,0 % (-1,0 pp), irrelevance 78,8 % -> 88,8 % (+10,0 pp).

Condiciones de evaluacion: decodificacion greedy (`do_sample=False`), `max_new_tokens=4096`, `enable_thinking=True` por defecto, vLLM en BF16 sobre NVIDIA A100-SXM4-80GB. Los datos de HumanEval+ corresponden al modelo sin cuantizar; no se publican benchmarks especificos para las versiones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,8 GB en Q4_K_M (1,23 GiB de pesos + margen de contexto), 1,6-2,2 GB en Q6_K y 2,1-2,8 GB en Q8_0.
- GPU objetivo segun el autor: "1x 2-4 GB GPU / laptop", es decir, segmentos de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090 sobrada); tambien cabe en iGPUs con memoria compartida y en portatiles actuales con 8 GB de RAM unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-2B-v6-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf IteraCompute/IteraCoder-2B-v6-GGUF:Q4_K_M -cnv`), LM Studio y, para el modelo base sin cuantizar, vLLM (usado en los benchmarks del autor).
- Throughput y latencia: no se publica una medicion de tokens por segundo para las cuantizaciones GGUF; la model card menciona "17,12x faster" en su titular, pero no detalla la metrica subyacente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo (HumanEval+) | Tool use (BFCL v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCoder-2B-v6-GGUF | ~1,94 B | No disponible | 51,80 % | 83,63 % | Apache 2.0 | GGUF en HF; Ollama, llama.cpp, LM Studio |
| Qwen/Qwen3.5-2B | ~2 B (no disponible en la info) | No disponible | 42,70 % | 83,39 % | No disponible en la informacion | BF16 en HF |
| IteraCoder-4B-v4 | 4 B | No disponible | No disponible en la info | "100 % tight-budget" (segun model card) | No disponible en la informacion | GGUF (5,43 GiB segun la informacion) |
| IteraCoder-9B-v3 | 9 B | No disponible | No disponible en la info | "100 % tight-budget" (segun model card) | No disponible en la informacion | GGUF (5,43 GiB segun la informacion) |

Nota: la comparativa con modelos externos no puede completarse con los datos disponibles; la model card solo ofrece el base Qwen3.5-2B y otros modelos de la misma familia IteraCoder.

## Limitaciones y advertencias

- El rendimiento en BFCL v3 es casi identico al base (+0,24 pp), y empeora en las subcategorias simple (-3,5 pp), multiple (-2,0 pp), parallel (-0,5 pp) y parallel_multiple (-1,0 pp); la mejora agregada procede sobre todo de la categoria irrelevance (+10,0 pp).
- Solo se evalúan ingles y chino; no hay datos de rendimiento en espanol u otros idiomas.
- El autor no publica la longitud de contexto del modelo ni el numero de tokens de entrenamiento, lo que dificulta estimar su comportamiento en contextos largos en produccion.
- Los benchmarks se han medido con el modelo base en BF16; no se reportan resultados para las versiones GGUF, por lo que puede existir degradacion por cuantizacion que el autor no documenta.
- La model card contiene abundante material promocional de la plataforma comercial IteraCompute; las cifras de tamaño y benchmarks son las declaradas por el propio autor y no estan verificadas de forma independiente en la informacion disponible.
- Riesgo de alucinacion: no se aportan tasas ni evaluaciones de factualidad; el modelo no ha sido evaluado en tareas de conocimiento abierto.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3.5-2B, cuya licencia no se detalla en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/IteraCompute/IteraCoder-2B-v6-GGUF
- Modelo base sin cuantizar: https://huggingface.co/IteraCompute/IteraCoder-2B-v6
- Perfil de la organizacion IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma y API: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/ y https://github.com/IteraCompute/IteraBot-Releases
- Repositorio del pipeline de entrenamiento y benchmarks: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Agent Skills MCP: https://github.com/IteraCompute/agent-skills-mcp
- Documentacion de la API: https://iteracompute.com/docs.html
