# IteraCompute/IteraCoder-4B-v8

## Resumen

IteraCoder-4B-v8 es un modelo multimodal de tipo image-text-to-text de 4.660 millones de parámetros desarrollado por IteraCompute, publicado bajo licencia Apache-2.0. Se trata de un fine-tuning incremental de IteraCoder-4B-v7, que a su vez deriva de la familia Qwen3.5 (base concreta Qwen/Qwen3.5-4B). El problema que aborda es el de codificar y razonar con calidad de modelo mayor dentro de un presupuesto de parámetros de 4B, combinando generación de código, uso de herramientas (tool calling) y razonamiento explícito mediante una receta de destilación y RL.

La versión v8 introduce la receta `hard_swe_distill_rlvr` sobre un dataset mixto de SFT y ORPO y un pool de RL con GRPO con divergencia KL. La innovación destacada es la preservación bit-exacta del codificador visual (`model.visual.*`) y de la cabeza de decodificación especulativa (`mtp.*`) heredados de la v7, de modo que las capacidades multimodales y de decodificación especulativa no se degradan durante el ajuste de texto/código.

Su relevancia actual radica en las cifras reportadas por el autor en benchmarks de terceros: una subida de +32,34 puntos porcentuales en EvalPlus HumanEval+ (de 53,66 % a 86,00 %) frente a la base Qwen3.5-4B, junto con una reducción del 79 % en tokens de razonamiento emitidos (de 2.185,8 a 459,3 de media) y una tasa de cierre de las etiquetas think del 98,8 %. El modelo está publicado con muy poca tracción pública: 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 9,3 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (linea Qwen3.5) con Vision Encoder (`model.visual.*`) y cabeza MTP de decodificacion especulativa (`mtp.*`) |
| Parametros totales | 4.659.865.088 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del repo estan en safetensors; el autor no declara variantes cuantizadas de este modelo) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3.5 y combina un backbone de lenguajede ~4,66B parámetros con un codificador visual y una cabeza MTP (multi-token prediction) para decodificación especulativa. No se trata de un modelo MoE ni híbrido SSM: la arquitectura es transformer denso con módulo de visión. La cadena de linaje documentada es Qwen/Qwen3.5-4B -> IteraCompute/IteraCoder-4B-v7 -> IteraCompute/IteraCoder-4B-v8, todas con relación `finetune`.

El entrenamiento de la v8 sigue la receta `hard_swe_distill_rlvr` sobre un dataset denominado `ds_v5_abstention_mix`, compuesto por 1.525 ejemplos de SFT y 577 pares ORPO, incluyendo 72 pares de abstencion de herramientas disjuntos respecto a la evaluacion. A esto se añade un pool de RL en linea con KL-GRPO-RLVR v5. La innovacion técnica principal es que todos los tensores `model.visual.*` y `mtp.*` se copian sin modificar desde la v7 (preservación bit-exacta), lo que permite entrenar código y tool-use sin tocar el codificador visual ni la cabeza especulativa. Los datos concretos de tokens de entrenamiento, composición detallada del dataset y número de épocas no se han publicado en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), con cierre de estas etiquetas reportado en el 98,8 % de los casos en HumanEval+.
- Generación y evaluación de código, con salto significativo en HumanEval+ (86,00 %) respecto a la base.
- Tool calling y function calling, evaluado mediante BFCL v3 en sus splits de una sola vuelta (simple, multiple, parallel, parallel_multiple, irrelevance).
- Capacidades multimodales de entrada de imagen y texto (pipeline `image-text-to-text`), heredadas bit-exactas de la v7.
- Decodificación especulativa mediante cabeza MTP.
- Razonamiento de varios pasos orientado a agentes, alineado durante el entrenamiento por RLVR con GRPO.
- Multilingüismo limitado a inglés y chino.

## Casos de uso

- Asistencia de codificación en IDE: generación de funciones y parches con un presupuesto de tokens de razonamiento muy reducido (459,3 tokens de media frente a 2.185,8 de la base), lo que resulta adecuado para autocompletado interactivo.
- Agente de herramientas para desarrollo: BFCL v3 en 87,50 % global permite afrontar llamadas de función simples y paralelas, con 85,0 % en el split de irrelevancia, adecuado para decidir cuándo no llamar a una herramienta.
- Revisión y corrección de código en CI/CD: el adecuado desempeño en HumanEval+ (86,00 %) lo hace útil como filtro previo de tests antes de consumir recursos de un modelo mayor.
- Documentación técnica bilingüe inglés-chino: únicamente los dos idiomas declarados, útil para repositorios con documentación en ambos.
- Análisis de capturas de pantalla o diagramas junto a consultas de código, dado el pipeline image-text-to-text con codificador visual preservado.
- Pipeline de destilación interna: útil como modelo docente/estudiante para generar trazas de razonamiento cortas y verificar taxativamente con herramientas.
- Endpoint compatible con OpenAI mediante vLLM, para prototipos accesibles en una sola GPU de 24 GB.

## Benchmarks y rendimiento

Evaluación oficial de terceros, `max_new_tokens=4096`, decodificación greedy (`do_sample=False`), `vllm_bfloat16` en NVIDIA A100-SXM4-80GB, `enable_thinking=True`.

| Benchmark | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v8 | Delta | Tokens think (base -> v8) | Cierre think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 53,66 % | **86,00 %** | +32,34 pp | 2.185,8 -> 459,3 (-79,0 %) | 62,8 % -> 98,8 % |
| BFCL v3 (Tool-Use AST) | 1.240 | 86,45 % | **87,50 %** | +1,05 pp | 160,0 -> 118,8 (-25,8 %) | 99,8 % -> 99,9 % |

Desglose BFCL v3 por split (base -> v8): simple 90,2 % -> 89,8 % (-0,5 pp); multiple 92,0 % -> 91,5 % (-0,5 pp); parallel 84,0 % -> 86,5 % (+2,5 pp); parallel_multiple 82,5 % -> 83,0 % (+0,5 pp); irrelevance 80,8 % -> 85,0 % (+4,2 pp).

Los splits multi-turno de BFCL v3 y LiveCodeBench están en cola y no hay resultados; EvalPlus MBPP+ aparece mencionado como posible pero sin cifras en la información disponible.

## Requisitos de hardware

- Pesos en safetensors de ~4,66B parámetros: 9,3 GB en BF16 sobre disco; inferencia en BF16 estimada entorno a 9,3 GB de VRAM más overhead de activaciones y KV cache.
- GPU de referencia reportada por el autor: NVIDIA A100-SXM4-80GB con vLLM en BF16.
- Con decodificación MTP el modelo puede reducirse a cuantizaciones de 8 bits o 4 bits (no publicadas por el autor para esta versión), lo que lo situaría por debajo de 6 GB y 4 GB respectivamente.
- Cabe con holgura en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) en BF16 y con mayor margen en 16 GB con cuantización de 8 bits.
- Opciones de despliegue compatibles según las etiquetas: vLLM (usado en benchmarks), transformers (librería declarada y disponible). llama.cpp y Ollama no están confirmados ni publicados por el autor; TGI no se declara.
- Throughput y latencia no cuantificados con números; el único dato indirecto es la reducción del 79 % en tokens emitidos en HumanEval+, calculada como señal de velocidad.
- Reproducción de benchmarks: `python3 projects/iteracoder-4b-adaptive/scripts/eval_official_benchmarks.py run --model IteraCompute/IteraCoder-4B-v8 --suites humaneval_plus,bfcl --max-new-tokens 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ / BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | 53,66 % / 86,45 % | Apache-2.0 | Hub |
| IteraCompute/IteraCoder-4B-v7 | ~4,66B | No disponible | No disponible | Apache-2.0 | Hub |
| **IteraCompute/IteraCoder-4B-v8** | 4,66B | No disponible | 86,00 % / 87,50 % | Apache-2.0 | Hub, 0 descargas |
| IteraCompute/IteraCoder-27B-v4 | 27B | No disponible | No disponible | No disponible | Hub |

La comparación más directa es contra su propia base Qwen3.5-4B (misma licencia y linaje), donde gana 32,34 pp en HumanEval+ pero sólo 1,05 pp en BFCL v3. El IteraCoder-27B-v4, de la misma casa, sirve como referencia de gama superior por cantidad de parámetros pero no dispone de cifras comparables en la información disponible. No se han encontrado en la búsqueda modelos de terceros con especificaciones directas para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas declarados únicamente en inglés y chino; no se ha anunciado un rendimiento de calidad posterior en castellano ni en otros idiomas.
- El 100 % de las cifras de benchmark provienen del propio autor; no hay evaluación independiente en el momento de la consulta y el modelo prácticamente no tiene descargas ni likes.
- El split de irrelevancia sube, pero simple y multiple sufren una caída marginal de 0,5 pp en BFCL v3; no es una ganancia uniforme en tool-use.
- La compatibilidad abierta con OpenAI/Anthropic se anuncia; el API (`api.iteracompute.com`) es de terceros y no parece soportado por este modelo concreto, por lo que conviene verificarlo antes de producción.
- Riesgo de alucinación severo en contexto —tanto en la base como en el afinado— con cifra de cierre de etiquetas think del 98,8 %, pero esto no equivale a veracidad; conviene limitar a contextos con recuperación de fuentes.
- Riesgo de jerga mal ajustada en tool calling multirronda: los splits multi-turno de BFCL v3 y LiveCodeBench no están evaluados.
- Licencia Apache-2.0 que permite uso comercial según el texto estándar, pero conviene revisar los `NOTICE` y los términos de los modelos base Qwen; el autor no publica términos específicos de producto, política de responsabilidad ni contrato de servicio.
- Arquitectura con pesos bit-exactos heredados de la v7: cualquier mejora en visión proviene del modelo base, no de esta iteración.
- El repositorio no declara disponibilidad de GGUF, GPTQ, AWQ u otras cuantizaciones optimizadas; quien necesite desplegar en inferior a 16 GB deberá producir su propia cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v7 (v7) y https://huggingface.co/IteraCompute/IteraCoder-4B-v8
- Base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Organización IteraCompute: https://huggingface.co/IteraCompute
- Plataforma y catálogo de modelos: https://iteracompute.com/ · https://iteracompute.com/models/
- Casa de benchmarks: https://evalplus.github.io/ · https://gorilla.cs.berkeley.edu/leaderboard.html
- Repositorio de entrenamiento: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Quantización de terceros: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Recursos de agentes y MCP: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot (escritorio): https://iteracompute.com/harness/ · https://apps.microsoft.com/detail/9MT45W3LQC6N
- Lista de subprocesadores los términos de la plataforma: https://platform.iteracompute.com/subprocessors/
