# flintglass/PrismVerify-8B

## Resumen

PrismVerify-8B es un modelo de verificacion de groundedness y deteccion de alucinaciones disenado para pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla flintglass y parte de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros (8B) con licencia Apache-2.0. Su funcion es comparar una afirmacion (claim) contra un contexto recuperado y emitir un veredicto estructurado en JSON con tres posibles valores: FAITHFUL, UNSUPPORTED o CONTRADICTION, ademas de un campo booleano de alucinacion y una justificacion breve.

El modelo se ha afinado mediante RLVR on-policy (GRPO con clipping estilo PPO, 40 pasos, K=8 rollouts, LoRA r=64 fusionado en pesos BF16 nativos) sobre el corpus propio PrismVerify-Corpus, de 63.806 ejemplos y sin solapamiento con los conjuntos de evaluacion. Su relevancia practica esta en que mejora de forma medible la deteccion de alucinaciones frente a su modelo base: +7,97 puntos de F1 de alucinacion en un agregado de cinco benchmarks (8.857 tareas) y +21,20 puntos en RAGTruth Test.

El punto diferencial es su perfil de despliegue: con contexto de 8K tokens y cuantizaciones GGUF disponibles, esta pensado para ejecutarse en GPUs de consumo de 8 GB o portatiles de 16 GB, lo que permite incorporar una capa de verificacion de fidelidad en arquitecturas RAG sin depender de infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8K tokens (perfil de uso declarado: 8K RAG) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0; BF16 nativo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parametros en BF16. El ajuste no anade cabezas nuevas ni cambia la tokenizacion: se entrena como generador de texto condicionado por un system prompt estricto que fija el esquema JSON de salida (verdict, hallucinated, reason). El entrenamiento consiste en RLVR on-policy con GRPO de clipping PPO, 40 pasos y K=8 rollouts por prompt, aplicado mediante LoRA de rango 64 que posteriormente se fusiona de forma limpia en los pesos BF16 nativos.

Los datos de entrenamiento provienen de flintglass/PrismVerify-Corpus, con 63.806 ejemplos construidos a partir de fuentes con licencias permisivas para uso comercial y con verificacion explicita de cero filtracion hacia RAGTruth, HaluEval, DocNLI, FinQA-OOD y LongRAG-8K. No se documentan en la informacion disponible el numero total de tokens de entrenamiento ni una fase separada de RLHF o DPO. La innovacion tecnica destacable es el uso de RL con recompensa verificable para forzar simultaneamente precision del veredicto y cumplimiento estricto de JSON: el modelo alcanza un 99,84% de JSON valido y reduce la longitud media de veredicto de 50,2 a 43,8 tokens (-13%).

## Capacidades

- Verificacion de groundedness: clasifica una claim frente a un contexto en FAITHFUL, UNSUPPORTED o CONTRADICTION.
- Deteccion de alucinaciones: campo booleano hallucinated con justificacion basada en evidencia del contexto (hasta 30 palabras).
- Salida JSON estricta: 99,84% de cumplimiento de esquema en las evaluaciones declaradas.
- Razonamiento acotado al contexto: el system prompt prescribe no usar conocimiento externo, lo que reduce la dependencia de conocimiento parametrico.
- Manejo de contextos largos de recuperacion: evaluado en LongRAG-8K con 1.000 tareas.
- Modo thinking desactivable: la evaluacion se realiza con enable_thinking=False; la plantilla de chat de Qwen3 admite la etiqueta think, aunque el uso recomendado es sin ella.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes multi-paso: no documentado como tal; el modelo esta pensado como verificador dentro de un pipeline, no como planificador.

## Casos de uso

- Verificacion post-generacion en RAG: tras recuperar documentos y generar una respuesta, se pasa cada claim junto con el contexto al modelo para descartar o marcar afirmaciones no soportadas antes de mostrarlas al usuario. Es adecuado por su F1 de 0,7323 en RAGTruth y su salida JSON parseable.
- Moderacion de contenido factual en atencion al cliente: el modelo comprueba que las respuestas generadas sobre politicas, precios o plazos se ajustan a la base de conocimiento, evitando respuestas inventadas en conversaciones multi-turno con contexto de hasta 8K tokens.
- Auditoria de resumenes y respuestas largas: en LongRAG-8K obtiene F1 de 0,9039, por lo que sirve para validar resumenes de documentos extensos claim por claim.
- Control de calidad en generacion de informes financieros: con FinQA-OOD como referencia, se puede usar para marcar afirmaciones no respaldadas por los estados financieros recuperados, aunque su rendimiento en ese dominio es el mas flojo del conjunto (F1 0,2519).
- Filtrado de datos sinteticos: verificar pares contexto-respuesta generados por otro modelo antes de incorporarlos a un dataset de entrenamiento, usando el veredicto como criterio de aceptacion.
- Inferencia de entailment documental: con DocNLI como benchmark de referencia (F1 0,7542), el modelo puede emplearse para tareas de inferencia entre premisa y hipotesis en documentacion tecnica o legal.
- Despliegue en edge o portatil: con cuantizacion Q4_K_M y 8 GB de VRAM, se puede integrar como paso de validacion local en herramientas de escritorio o en un espacio de Hugging Face con CPU (existe demo publica).

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluacion determinista con temperature=0.0 y enable_thinking=False sobre conjuntos estrictamente held-out (8.857 tareas en total):

| Benchmark (tareas) | Qwen3-8B base F1 / Macro | PrismVerify-8B F1 / Macro | Delta F1 |
|---|---:|---:|---:|
| RAGTruth (2.700) | 0,5203 / 0,6760 | 0,7323 / 0,7847 | +21,20 |
| HaluEval (1.500) | 0,7210 / 0,7259 | 0,7382 / 0,7224 | +1,72 |
| DocNLI (2.000) | 0,6515 / 0,7112 | 0,7542 / 0,7594 | +10,27 |
| FinQA-OOD (1.657) | 0,2582 / 0,3939 | 0,2519 / 0,3339 | -0,63 |
| LongRAG-8K (1.000) | 0,8311 / 0,8448 | 0,9039 / 0,9030 | +7,28 |
| Agregado 5 benchmarks | 0,5964 / 0,6704 | 0,6761 / 0,7007 | +7,97 |

Cumplimiento de JSON valido: 99,84% (frente a 99,96% del base). Longitud media de veredicto: 43,8 tokens (frente a 50,2 del base). El unico benchmark con regresion es FinQA-OOD, donde el F1 baja 0,63 puntos y el macro F1 cae 6,00 puntos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,4 GB de pesos, por lo que requiere del orden de 18-20 GB de VRAM incluyendo cache KV para contexto moderado.
- VRAM estimada en Q8_0: en torno a 9 GB; en Q6_K, unos 7 GB; en Q5_K_M, unos 6 GB; en Q4_K_M, unos 5 GB (estimaciones a partir del tamano de pesos, sin margen de cache KV).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para BF16; RTX 4090 (24 GB) para BF16 con contexto corto o Q8_0 con contexto amplio.
- GPU de consumo: cabe en GPUs de 8 GB con cuantizacion Q4_K_M o Q5_K_M, tal como declara el autor; tambien en portatiles con 16 GB de RAM usando llama.cpp en CPU.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama mediante los GGUF publicados, y text-generation-inference (el repo incluye el tag text-generation-inference y endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| flintglass/PrismVerify-8B | 8B | 8K | Verificador RAG con RLVR | Apache-2.0 | HF + GGUF + demo CPU |
| Qwen/Qwen3-8B (base) | 8B | 32K (Qwen3) | Generacion general | Apache-2.0 | HF |
| flintglass/PrismGuard-8B | 8B | no disponible | Guardarrailes de seguridad | Apache-2.0 | HF (misma familia) |
| flintglass/PrismAgent-8B | 8B | no disponible | Agente | Apache-2.0 | HF (misma familia) |

La comparacion mas directa y con datos verificables es contra Qwen3-8B, su propio modelo base: PrismVerify-8B mejora el F1 agregado de alucinacion en 7,97 puntos y el de RAGTruth en 21,20 puntos, a costa de una ligera regresion en FinQA-OOD. Frente a alternativas especializadas de deteccion de alucinaciones de otros autores no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al entrenar sobre fuentes permisivas en ingles, el comportamiento fuera de ese dominio linguistico no esta caracterizado.
- Alucinacion: el modelo es un verificador, no una fuente de verdad; puede marcar como FAITHFUL una claim incorrecta si el contexto recuperado ya contiene el error, y su rendimiento cae en dominios numericos (FinQA-OOD, F1 0,2519).
- Contexto: el perfil declarado es de 8K tokens; claims o contextos mas largos pueden degradar la precision o truncarse segun la configuracion de despliegue.
- Idioma: solo se declara soporte de ingles; el uso en castellano no esta validado.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento y del modelo base Qwen3-8B, tambien Apache-2.0.
- Formato de salida: el rendimiento en JSON valido (99,84%) no es del 100%; en produccion es necesario un parser tolerante a fallos y una politica de reintento.
- Modo thinking: el uso recomendado desactiva la etiqueta think; activarla puede alterar el formato JSON esperado.
- Madurez: el modelo tiene 80 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es practicamente inexistente y los benchmarks son autodeclarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismVerify-8B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Coleccion Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
