# Nanthasit/sakthai-context-1.5b-merged

## Resumen

SakThai Context 1.5B Merged es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por el usuario Nanthasit dentro de la familia SakThai. Su objetivo principal es especializar un modelo de 1.540 millones de parametros en tareas de tool calling y function calling, es decir, la generacion de llamadas estructuradas a herramientas externas en formato JSON a partir de instrucciones en lenguaje natural. El modelo se distribuye en formato safetensors y GGUF, lo que facilita su despliegue en entornos locales mediante llama.cpp u Ollama.

La relevancia de este modelo radica en su enfoque: en lugar de competir en razonamiento general, busca ofrecer una solucion ligera y desplegable en hardware modesto para agentes conversacionales que necesitan invocar funciones de forma fiable. Sin embargo, la propia model card lo marca como DEPRECATED y advierte de que ha sido superado por versiones posteriores de la misma familia (Zero-Leak SakThai Generation, diciembre de 2026), con resultados significativamente mejores en benchmarks externos como BFCL v3. Por tanto, debe considerarse una release historica o de referencia, no una opcion recomendada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); safetensors en BF16/FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,54B parametros con atencion causal estandar y sin mecanismos de mezcla de expertos. Sobre esa base, el autor aplico un proceso de fine-tuning supervisado (SFT) seguido de un merge de pesos, segun indican las etiquetas "finetuned" y "merged". Los datos de entrenamiento provienen de tres datasets propios: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement, orientados presumiblemente a ejemplos de tool calling, conversacion y manejo de consultas irrelevantes.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta de los datasets, ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco documenta innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El unico dato de entrenamiento inferible es el uso de los tres datasets citados y el hecho de que el modelo resultante es un merge, lo que sugiere una combinacion de checkpoints para consolidar capacidades.

## Capacidades

- Generacion de texto conversacional en ingles, con estilo de asistente.
- Tool calling y function calling: genera llamadas a herramientas en formato JSON estructurado, como se muestra en el ejemplo de la model card (`get_weather` con argumentos `location`).
- Soporte de agentes y razonamiento multi-paso: las etiquetas "agent" y "conversational" indican que esta orientado a flujos de agente, aunque no se detallan capacidades especificas de planificacion.
- Capacidades multilingues limitadas: solo se declara ingles, por lo que no se garantiza un rendimiento fiable en castellano u otros idiomas.
- Modo de instrucciones: el modelo es una variante instruct, por lo que responde a prompts de sistema y usuario.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes de agentes con invocacion de funciones: el modelo puede recibir una instruccion en lenguaje natural y emitir una llamada JSON a una herramienta externa, lo que lo hace adecuado para prototipos de agentes que consultan APIs (clima, recordatorios, calendario).
- Prototipado rapido en local: al estar disponible en GGUF y con solo 1,54B parametros, permite probar flujos de tool calling en un portatil sin GPU dedicada, usando llama.cpp u Ollama.
- Educacion y experimentacion: util como ejemplo didactico de como un fine-tuning de Qwen2.5-1.5B puede especializarse en function calling, con datasets y benchmarks publicados por el autor.
- Integracion en pipelines de CI/CD para validacion de formato: el modelo puede usarse como generador de llamadas JSON en tests automatizados que verifican la validez de esquemas de herramientas.
- Chatbots de dominio acotado en ingles: para conversaciones multi-turno donde las respuestas deban combinarse con consultas a funciones internas, siempre que el contexto requerido no exceda la ventana no documentada.
- Evaluacion comparativa de modelos ligeros: sirve como referencia historica en la familia SakThai para comparar la evolucion de resultados en SakThai Bench v2 y BFCL v3 frente a versiones posteriores.

## Benchmarks y rendimiento

Los datos declarados por el autor en el model-index (no verificados externamente, salvo donde se indica) son los siguientes:

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| SakThai Bench v2 | Tool Calling Accuracy (5/5) | 1,0 | No |
| SakThai Bench v2 | Tool Call Rate (3/3 seeds) | 1,0 | No |
| SakThai Bench v2 | JSON Validity Rate (3/3) | 1,0 | No |
| SakThai Bench v2 | Correct Answer Rate (3/3) | 1,0 | No |
| SakThai Bench v2 | Avg Generation Speed (tok/s) | 5,23 | No |

Advertencia importante de la propia model card: en benchmarks BF16 verificados de diciembre de 2026, esta release obsoleta obtuvo **0,0% en sakthai-bench-v2 strict** y **0,2% en BFCL v3 AST**. Es decir, los resultados del model-index (1,0 en todas las metricas) no se sostienen en evaluaciones posteriores, lo que sugiere sobreajuste o fugas en el conjunto de evaluacion original. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,1 GB solo para pesos (1,54B x 2 bytes), mas overhead de activaciones y KV cache; en cuantizacion Q4_K_M de GGUF, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para BF16 (GTX 1660, RTX 3050, RTX 4060); para cuantizaciones Q4, es viable incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; en cuantizacion GGUF Q4 puede ejecutarse en CPU con 8 GB de RAM.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama (etiqueta "ollama" en el repo), text-generation-inference (tag "text-generation-inference"), endpoints compatibles.
- Latencia y throughput estimados: el autor declara 5,23 tok/s de velocidad media de generacion en su entorno de evaluacion (hardware no especificado). No hay datos de latencia ni throughput en GPU concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tool calling | Licencia | Estado |
|---|---|---|---|---|---|
| SakThai Context 1.5B Merged (este) | 1,54B | No disponible | 0,0% bench-v2 strict / 0,2% BFCL v3 AST (verificado dic. 2026) | Apache 2.0 | Deprecado |
| SakThai Context 1.5B Tools SFT v3 | 1,5B (LoRA) | No disponible | 61,4% BFCL v3 AST | Apache 2.0 | Recomendado como "balanced" |
| SakThai Context 3B Merged v3 | 3B | No disponible | 74,3% BFCL v3 AST | Apache 2.0 | Flagship de la familia |
| SakThai Context 0.5B Merged v8 | 0,5B | No disponible | 47,6% BFCL v3 AST | Apache 2.0 | Edge, ~1 GB |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens (segun documentacion de Qwen2.5) | No disponible en esta ficha | Apache 2.0 | Activo |

La comparativa muestra que, dentro de la propia familia SakThai, este modelo ha quedado claramente superado por versiones posteriores tanto en tamano similar (1.5B Tools SFT v3) como en modelos mas grandes (3B) y mas pequenos (0.5B). Frente al Qwen2.5-1.5B-Instruct base, el fine-tuning anadio capacidad de tool calling pero, segun la evaluacion posterior, con problemas de generalizacion.

## Limitaciones y advertencias

- Estado deprecado: la model card lo marca explicitamente como DEPRECATED y recomienda migrar a los modelos Zero-Leak SakThai Generation (diciembre de 2026).
- Resultados de benchmark contradictorios: el model-index declara 1,0 en todas las metricas, pero la evaluacion BF16 verificada de diciembre de 2026 reporta 0,0% en bench-v2 strict y 0,2% en BFCL v3 AST. No debe confiarse en los resultados declarados para produccion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base y de los datasets de entrenamiento, no auditados publicamente.
- Riesgo de alucinacion: en tareas de generacion libre, un modelo de 1,5B presenta riesgo alto de alucinacion; en tool calling, el riesgo se traslada a llamadas con argumentos incorrectos o inventados.
- Limitacion de idioma: solo ingles declarado; no hay garantia de rendimiento en castellano ni en otros idiomas.
- Contexto no documentado: no se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la recomendacion del autor es no usar esta release en produccion por su estado deprecado y sus resultados verificados.
- Caveat de produccion: el autor indica que para tool calling en produccion se usen los modelos Zero-Leak entrenados con Nanthasit/sakthai-cycle-suite-v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset de entrenamiento v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de suplemento de irrelevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Dataset Zero-Leak (recomendado para versiones nuevas): https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Modelo recomendado 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Modelo recomendado 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Modelo recomendado 1.5B Tools SFT v3: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Paper de Qwen2.5 referenciado (arxiv:2412.15115): https://arxiv.org/abs/2412.15115
