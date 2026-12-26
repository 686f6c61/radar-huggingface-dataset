# Nanthasit/sakthai-context-1.5b-tools-sft-v3

## Resumen
SakThai Context 1.5B — Tool-Calling QLoRA v3 es un adaptador LoRA para tool calling desarrollado por Nanthasit (House of Sak), entrenado sobre Qwen/Qwen2.5-1.5B-Instruct. Se centra en la selección correcta de herramientas y la emisión de llamadas estructuradas con argumentos, un componente crítico para agentes basados en LLM y automatización de flujos.

El modelo v3 está entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con una política declarada de zero-leak, y se distribuye como adaptador PEFT en safetensors (repo de 0,1 GB). Es relevante porque ofrece resultados publicados tanto en una evaluación externa (BFCL v3 Non-Live AST: 61,38) como en un bench propio (sakthai-bench-v2 selection: 90,2), aunque el autor lo marca como deprecated y recomienda usar sakthai-context-1.5b-tools-sft-v7.

La información disponible no detalla la arquitectura interna de Qwen2.5-1.5B-Instruct ni el número de tokens de entrenamiento; esta ficha refleja solo los datos declarados y deja explícitamente como "no disponible" aquello que no se ha publicado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4-bit NF4, r=16) sobre Qwen/Qwen2.5-1.5B-Instruct; arquitectura del base no detallada en la información disponible |
| Parametros totales | 1.5B (modelo base Qwen/Qwen2.5-1.5B-Instruct); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud de entrenamiento declarada: seq 1024) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; cuantizaciones publicadas del adaptador: no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA adapter) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA en 4 bits NF4 sobre Qwen/Qwen2.5-1.5B-Instruct. El entrenamiento se realizó con precisión de cómputo fp16, batch de 1x16, longitud de secuencia 1024 y durante 2 épocas con una tasa de aprendizaje de 2e-4. El autor indica que se ejecutó en Kaggle T4 y que el dataset utilizado es Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con una política declarada de zero-leak.

La información disponible no especifica el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El objetivo declarado del adaptador es mejorar el tool calling sobre el modelo base, y el autor señala que esta versión sustituye a un modelo legacy contaminado (sakthai-context-1.5b-merged) que obtenía un 0% en strict.

## Capacidades
- Generación de texto y conversación en inglés sobre el modelo base Qwen2.5-1.5B-Instruct.
- Tool calling / function calling: selección de herramientas y emisión de llamadas con argumentos estructurados.
- Soporte de llamadas paralelas y selección multiconjunto, según la evaluación multiset-selection-v2 declarada por el autor.
- Evaluación frente a herramientas no vistas (held-out tools) con un 85,4 en el bench declarado.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Atención al cliente automatizada: integrado en un pipeline con un ORQUESTADOR sobre Qwen2.5-1.5B-Instruct para decidir qué herramienta invocar (consulta de pedidos, cambios de dirección, reembolsos) con una tasa declarada de selección del 90,2 en sakthai-bench-v2.
- Agentes de automatización de flujos internos: el adaptador puede seleccionar y encadenar funciones de negocio (crear tickets, consultar inventario, enviar notificaciones) en entornos con catálogos de herramientas amplios, aprovechando el 85,4 en held-out tools.
- Asistentes de desarrollo en IDE: emisión de llamadas a herramientas de compilación, búsqueda o formateo de código desde el editor, con validación de argumentos posterior en el cliente.
- Integración en pipelines CI/CD: usar el modelo para elegir acciones de despliegue o consultas a APIs de monitorización mediante function calling, con validación estricta de argumentos en el lado servidor.
- Enrutador de herramientas en sistemas RAG: selección de la herramienta de búsqueda o base de datos adecuada antes de recuperar información, reduciendo llamadas innecesarias gracias a la métrica de selección reportada.
- Evaluación y filtrado de consultas irrelevantes: BFCL v3 incluye evaluación de irrelevancia; el adaptador puede emplearse para decidir cuándo no invocar ninguna herramienta, con un 85,32 de selección global en BFCL v3.

## Benchmarks y rendimiento
Los siguientes datos son los declarados por el autor en el model-index (no verificados).

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 90,2 |
| SakThai Bench v2 (multiset-selection-v2) | Overall Strict / Args | 31,7 |
| SakThai Bench v2 (multiset-selection-v2) | Partial Arguments | 47,5 |
| SakThai Bench v2 (multiset-selection-v2) | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 Non-Live (AST + Irrelevance, n=1240) | Non-Live Selection | 90,88 |
| BFCL v3 Non-Live (AST + Irrelevance, n=1240) | Non-Live AST | 61,38 |
| BFCL v3 (n=1240) | Overall Selection | 85,32 |
| BFCL v3 (n=1240) | Overall AST | 61,69 |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni otros no listados en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador requiere el modelo base Qwen2.5-1.5B-Instruct. En fp16, la estimación es de aproximadamente 3-4 GB de VRAM; con cuantización de 4 bits, alrededor de 1-2 GB. No se publican estimaciones oficiales del autor.
- GPU recomendadas: el autor indica que el entrenamiento se realizó en una Kaggle T4, lo que sugiere que una T4 (16 GB) es suficiente para el adaptador. No se publican recomendaciones para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más en fp16; con cuantización 4-bit, en GPUs de 4-6 GB. No hay datos oficiales.
- Opciones de despliegue: el repo es un adaptador PEFT (librería peft), por lo que requiere cargar el modelo base y aplicar el adaptador. No se publican instrucciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict | Licencia | Estado |
|---|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v3 (este) | 1.5B | LoRA adapter | 61,4% | 90,2% | 31,7% | apache-2.0 | Deprecated |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | LoRA adapter | 65,6% | 90,6% | no disponible | no disponible | Recomendado por el autor |
| sakthai-context-3b-merged-v8.1 | 3B | Full weights + GGUF | 86,5% | 86,0% | 30,3% | no disponible | Flagship |
| sakthai-context-0.5b-merged-v8 | 0.5B | Full weights | 47,6% | 84,4% | no disponible | no disponible | Edge |

No se dispone de datos de modelos comparables fuera de la familia SakThai en la información proporcionada.

## Limitaciones y advertencias
- Estado deprecated: el autor indica explícitamente que esta versión está superseded y recomienda usar sakthai-context-1.5b-tools-sft-v7.
- Idiomas: solo inglés; no hay soporte declarado para otros idiomas, incluido el castellano.
- Argumentos: la métrica de Overall Strict / Args es 31,7, muy inferior a la de selección (90,2), lo que indica que la generación exacta de argumentos es el punto débil del modelo. En BFCL v3, Non-Live AST es 61,38.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el fallo en argumentos estrictos sugiere riesgo de llamadas mal formadas o con parámetros incorrectos.
- Licencia: apache-2.0 en el adaptador; las condiciones del modelo base Qwen2.5-1.5B-Instruct deben verificarse por separado antes de uso comercial.
- Sesgos conocidos: no disponibles.
- Modelo base: al ser un adaptador, el rendimiento final depende de aplicar correctamente el base Qwen/Qwen2.5-1.5B-Instruct y de la versión de la librería peft.
- Métricas no verificadas: todos los resultados del model-index están marcados como verified: false.

## Enlaces
- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
