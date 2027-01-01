# IteraCompute/IteraCoder-0.8B-v4

## Resumen
IteraCoder-0.8B-v4 es un modelo de 0,8B parametros desarrollado por IteraCompute, ajustado a partir de Qwen3.5-0.8B (via IteraCoder-0.8B-v3) mediante un pipeline de tres etapas: SFT, ORPO y KL-GRPO-RLVR. El objetivo es mejorar las capacidades de generacion de codigo y de uso de herramientas (tool calling) en un modelo compacto, manteniendo intactos los tensores del codificador visual y del cabezal MTP de decodificacion especulativa heredados de la version anterior (copia bit-exacta de `model.visual.*` y `mtp.*`).

El modelo declara el pipeline `image-text-to-text` en el Hub, es compatible con transformers y soporta despliegue en vLLM. Su relevancia actual radica en que es una alternativa pequena (menos de mil millones de parametros) capaz de ejecutarse en GPU consumer o incluso en entornos limitados, con licencia Apache-2.0, idiomas ingles y chino, y un contexto (no especificado) que hereda el de la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5 (no se detalla la variante concreta) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan cuantizadores NVFP4, OCP MXFP4 y FP8 en el ecosistema del autor, pero no para este modelo) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo 1,8 GB) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Qwen3.5 y es de tipo multimodal (`image-text-to-text`), con un codificador visual (`model.visual.*`) y un cabezal de decodificacion especulativa (`mtp.*`) que se copian bit-exactos desde IteraCoder-0.8B-v3. La linea base es Qwen/Qwen3.5-0.8B, que ya incorpora capacidades de razonamiento con etiquetas think.

El ajuste se realizo con la receta `tpu_v4_08b_micro_orpo_r24_absmix_sft2e6_orpo5e7_b015`, que combina SFT, ORPO (preferencia directa) y KL-GRPO-RLVR (aprendizaje por refuerzo con recompensas verificables). El conjunto de datos de entrenamiento se identifica como `ds_v5_08b_32`, segregado para evaluación (eval-disjoint). No se proporcionan detalles publicos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros concretos.

## Capacidades
- Generacion de codigo en Python (y otros lenguajes no especificados), con mejora clara en HumanEval+ frente al modelo base.
- Razonamiento con etiquetas think, activado por defecto (`enable_thinking=True`), con reduccion significativa de la longitud media de razonamiento respecto al base.
- Tool calling y function calling, evaluado en BFCL v3 con resultados similares al base en splits de una sola vuelta.
- Razonamiento multi-paso y uso de agentes: los datos de BFCL v3 incluyen splits `parallel` y `parallel_multiple`.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidades visuales (image-text-to-text) preservadas sin cambios del codificador visual, aunque no se reportan benchmarks visuales en la model card.
- Compatibilidad con vLLM y despliegue servido como API con endpoints compatibles con OpenAI.

## Casos de uso
- Asistente de programacion en IDE: el modelo puede autocompletar y generar fragmentos de codigo en Python con un presupuesto de 4096 tokens de salida, adecuado para un flujo de edicion asistida en local sobre GPU consumer.
- Agentes de automatizacion con tool calling: el soporte BFCL v3 permite invocar funciones estructuradas en pipelines de agentes pequenos, por ejemplo para consultar APIs o ejecutar operaciones en un escritorio.
- Generacion de codigo en CI/CD: integrable via vLLM como microservicio para generar pruebas unitarias o parchear errores en tickets de bajo riesgo, con coste reducido por su tamano.
- Análisis de imagenes con texto asociado (documentos, capturas): el pipeline image-text-to-text permite extraer informacion de capturas de pantalla o diagramas y generar codigo o explicaciones en ingles o chino.
- Razonamiento con trazas verificables: la reduccion de longitud de las etiquetas think y la tasa de cierre mejorada (64% frente a 20,7% del base) lo hacen mas fiable en produccion de agentes que dependen de razonamiento explicito.
- Prototipado rapido de asistentes conversacionales bilingues (en/zh) en entornos con VRAM limitada, desplegando con Ollama o llama.cpp si se generan cuantizaciones compatibles.
- Evaluacion e investigacion en RLVR: la receta abierta (`iteracoder-4b-adaptive`) permite reproducir el entrenamiento y comparar con modelos base de la misma familia.

## Benchmarks y rendimiento

| Benchmark | Tareas | Qwen/Qwen3.5-0.8B (base) | IteraCoder-0.8B-v4 | Delta |
|---|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 11,60% | 26,80% | +15,20 pp |
| EvalPlus HumanEval (base 164) | 164 | 12,80% | 29,30% | +16,50 pp |
| BFCL v3 (Tool-Use AST) | 1240 | 70,40% | 70,00% | -0,40 pp |

Desglose por split de BFCL v3: `simple` 79,0% -> 78,0% (-1,0 pp); `multiple` 79,5% -> 80,5% (+1,0 pp); `parallel` 67,5% -> 72,0% (+4,5 pp); `parallel_multiple` 64,0% -> 66,0% (+2,0 pp); `irrelevance` 56,2% -> 49,6% (-6,7 pp). Los splits multi-turno en vivo y LiveCodeBench no se han publicado todavia.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 2 GB en BF16/FP16 (873M parametros) y aproximadamente 1 GB en cuantizacion de 8 bits; no hay cuantizaciones publicadas para este modelo en la informacion disponible.
- GPU recomendadas: el autor reporta evaluaciones en Tesla T4 con `vllm_half` (FP16), lo que indica viabilidad en GPUs de 16 GB o menos.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM en precision completa y en GPUs de 8 GB incluso con margen amplio; tambien es viable en CPU con cuantizacion adecuada.
- Opciones de despliegue: vLLM (recomendado y usado en las evaluaciones), transformers, y potencialmente llama.cpp/Ollama/TGI si se generan conversiones no publicadas.
- Latencia y throughput estimados: no disponibles; las evaluaciones se hicieron con decodificacion greedy (`do_sample=False`, `max_new_tokens=4096`) en T4, pero no se reportan metricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ / HumanEval | BFCL v3 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| IteraCoder-0.8B-v4 | 873,4M | no disponible | 26,8% / 29,3% | 70,0% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | 11,6% / 12,8% | 70,4% | Apache-2.0 | Hugging Face |
| IteraCoder-0.8B-v3 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita a la linea base y a la version anterior del propio modelo.

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado en la model card; al entrenarse sobre datos que heredan la distribucion de Qwen3.5 y de los conjuntos de RLVR, pueden aparecer sesgos propios del idioma ingles y del codigo Python.
- Riesgo de alucinacion: los modelos de 0,8B tienen capacidad limitada de razonamiento y en tareas fuera de dominio pueden generar codigo o llamadas a funciones plausibles pero incorrectas; conviene validar las salidas en produccion.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el contexto maximo no se especifica en la model card. Las capacidades visuales estan presentes pero no se han evaluado en benchmarks publicos.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, aunque se debe verificar el cumplimiento de la licencia de Qwen3.5-0.8B (tambien Apache-2.0 segun la model card).
- Caveat de produccion: el split `irrelevance` de BFCL v3 empeora 6,7 puntos, lo que sugiere mayor tendencia a responder cuando no se debe ante consultas fuera de proposito; los splits multi-turno de BFCL y LiveCodeBench aun no estan evaluados. El modelo no tiene descargas ni likes en el Hub, lo que indica que no se ha validado aun por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v4
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version anterior: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v3
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- API: https://api.iteracompute.com/v1
- Documentacion de API: https://iteracompute.com/docs.html
- Repositorio de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Skills de agentes: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot (escritorio): https://iteracompute.com/harness/ y https://github.com/IteraCompute/IteraBot-Releases
- EvalPlus HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
