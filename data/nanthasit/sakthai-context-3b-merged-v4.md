# Nanthasit/sakthai-context-3b-merged-v4

## Resumen

SakThai Context 3B Merged v4 es un ajuste fino completo (full-weight merge) de Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario Nanthasit dentro del proyecto SakThai (House of Sak). El modelo está especializado en tool calling y function calling para agentes conversacionales en inglés, y se distribuye con pesos completos en safetensors además de cuantizaciones GGUF para llama.cpp y Ollama.

La versión v4 es el resultado de fusionar el modelo base con el adaptador QLoRA `sakthai-context-3b-tools-sft-v4` (rango 16, 2 épocas) entrenado sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` v1.6.0. La fusión se realizó en CPU en precisión fp16. Su relevancia radica en que ofrece una alternativa de 3B parámetros para pipelines de agentes con herramientas, con métricas declaradas de 75,40 % AST en BFCL v3 y 92,7 % en herramientas no vistas.

No obstante, la propia model card marca el modelo como obsoleto y recomienda migrar a `sakthai-context-3b-merged-v8.1`, y advierte de que no supera a su modelo base en BFCL v3 cuando este último usa su propia plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 3B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF: Q4_K_M y Q8_0; pesos completos en fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atención estándar y RoPE, y añade un ajuste fino mediante QLoRA de rango 16 durante 2 épocas sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` en su versión 1.6.0, solo en inglés y con comprobación de fugas (leak-checked). El entrenamiento se realizó en una Kaggle T4, con sobremuestreo (×2) de las categorías `irrelevance_no_tool` e `irrelevance_near_miss`.

Posteriormente, el adaptador se fusionó con los pesos base en CPU y precisión fp16 para producir un modelo de pesos completos. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. El foco del ajuste es exclusivamente el formato y la selección de llamadas a herramientas y funciones, no el razonamiento general ni el multilingüismo.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-3B-Instruct.
- Tool calling y function calling: selección de herramientas, generación de argumentos en formato estructurado y manejo de llamadas paralelas.
- Detección de irrelevancia: capacidad de abstenerse de llamar a una herramienta cuando la consulta no lo requiere (con reservas, ver limitaciones).
- Uso en agentes conversacionales multi-turno con seguimiento de instrucciones de sistema.
- Capacidad de generalización a herramientas no vistas en entrenamiento (92,7 % en held-out tools según el autor).
- No se documentan capacidades de visión, audio, razonamiento extendido ni otros modos especiales.

## Casos de uso

- Asistentes de atención al cliente con integración de APIs: el modelo selecciona la función adecuada (consultar pedido, crear ticket, escalar) y genera los argumentos en JSON; su buen resultado en selección (93,31 % en BFCL Non-Live Selection) lo hace adecuado para enrutamiento de intenciones a herramientas.
- Agentes de automatización interna: en pipelines donde el modelo decide entre varias acciones disponibles (enviar correo, actualizar CRM, programar reunión), el formato de salida estructurado permite encadenar llamadas con validación posterior.
- Prototipado rápido de agentes en local: al caber en una GPU de consumo con cuantización Q4_K_M, permite desarrollar y depurar flujos de tool calling sin depender de APIs externas.
- Evaluación comparativa de modelos de 3B para function calling: sirve como referencia dentro de investigaciones sobre ajuste fino de modelos pequeños para agentes, dado que el autor publica resultados reproducibles en BFCL v3 y su propio bench v2.
- Enrutamiento de consultas en sistemas RAG con herramientas: el modelo puede decidir si una pregunta requiere búsqueda en base vectorial, consulta a base de datos o respuesta directa, reduciendo llamadas innecesarias.
- Clasificación y extracción estructurada en inglés: a partir de una consulta y un esquema de funciones, el modelo puede generar el JSON correspondiente para procesos ETL o integración con workflows (n8n, Airflow) mediante nodos de decisión.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 |
| SakThai Bench v2 | Overall Strict | 34,3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 92,7 |
| BFCL v3 (n=1240) | Non-Live Selection | 93,31 |
| BFCL v3 (n=1240) | Non-Live AST | 73,81 |
| BFCL v3 (n=1240) | Overall AST | 75,4 |
| BFCL v3, irrelevance | (mencionado en la model card) | 73,3 (probablemente inflado) |
| BFCL v3, base Qwen2.5-3B-Instruct con plantilla propia | AST | 84,1 |

Nota del autor: el modelo **no supera a su modelo base** en BFCL v3 AST cuando Qwen2.5-3B-Instruct usa su propia plantilla de chat (84,1 % frente a 73,8 %). Además, la puntuación de irrelevancia (73,3 %) está probablemente inflada por contaminación del dataset de entrenamiento con nombres de funciones de BFCL.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el recuento de parámetros no está verificado. Como referencia cualitativa, un modelo de 3B en fp16 requiere aproximadamente 6 GB solo para pesos, y las cuantizaciones Q4_K_M y Q8_0 reducen ese requisito.
- GPU recomendadas: el autor entrenó y evaluó en Kaggle T4 (16 GB), lo que indica que una T4 es suficiente para inferencia y evaluación.
- GPU de consumo: con GGUF Q4_K_M es previsible que quepa en GPUs de consumo con 8 GB o más, si bien no hay datos oficiales de consumo de VRAM en la información proporcionada.
- Opciones de despliegue: transformers, text-generation-inference, endpoints compatibles, llama.cpp y Ollama (mediante el repositorio GGUF `Nanthasit/sakthai-context-3b-merged-v4-GGUF`, con comando `ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v4-GGUF`). vLLM no está mencionado explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | Licencia | BFCL v3 AST | Estado |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v4 (este) | 3B | Pesos completos | Qwen Research (no comercial) | 73,8 % (no verificado) | Obsoleto |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | No comercial | 86,5 % | Recomendado como mejor 3B |
| SakThai-4B-V9 | 4B | Adaptador LoRA + GGUF | Apache 2.0 | 91,1 % | Flagship |
| Qwen2.5-3B-Instruct (base) | 3B | Pesos completos | Qwen Research | 84,1 % con plantilla propia | Base |

El propio autor indica que v4 está superado por v8.1 dentro de la misma familia y que queda por detrás del modelo base Qwen2.5-3B-Instruct cuando este usa su plantilla nativa.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial. La model card advierte que versiones previas de la ficha indicaban Apache 2.0 por error.
- Modelo marcado como obsoleto (deprecated) por el autor; se recomienda usar `sakthai-context-3b-merged-v8.1`.
- No supera a Qwen2.5-3B-Instruct en BFCL v3 AST cuando el base usa su propia plantilla de chat.
- La métrica de irrelevancia (73,3 %) está probablemente inflada por contaminación del dataset de entrenamiento con nombres de funciones de BFCL (19 de 33 nombres de herramientas coinciden, 15 solo presentes en el test de irrelevancia, y 92 preguntas muy similares a las de BFCL).
- Todos los resultados de benchmarks están sin verificar (`verified: false`).
- Solo inglés: no hay soporte documentado de castellano ni de otros idiomas.
- Evaluado solo en tool calling; no hay datos de MMLU, HumanEval, GSM8K u otras tareas, por lo que su comportamiento en razonamiento general o código no está documentado.
- El tamaño del repositorio es de 16,6 GB, lo que incluye artefactos de entrenamiento o pesos en varias precisiones además del modelo en sí; no debe inferirse el tamaño real de pesos a partir de esta cifra.
- Riesgo de alucinación en la generación de argumentos de funciones: la métrica overall strict (34,3 %) es baja en comparación con la selección (90,6 %), lo que sugiere que los argumentos generados no siempre son exactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4
- Cuantizaciones GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4-GGUF
- Adaptador origen (QLoRA): https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
