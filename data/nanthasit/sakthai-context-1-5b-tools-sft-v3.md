# Nanthasit/sakthai-context-1.5b-tools-sft-v3

## Resumen

SakThai Context 1.5B — Tool-Calling QLoRA v3 es un adaptador LoRA (PEFT) entrenado sobre Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Nanthasit (House of Sak) y orientado exclusivamente a tool calling en inglés. El modelo se entrenó con QLoRA (4-bit NF4, rango 16) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con una política declarada de "zero-leak" (sin contaminación de datos de evaluación). Su repo ocupa 0,1 GB, lo que refleja que solo se distribuyen los pesos del adaptador, no el modelo base.

El modelo resuelve el problema de selección e invocación de herramientas (function calling) en entornos con muchas funciones candidatas, un caso habitual en agentes y pipelines de automatización. Su relevancia radica en que un adaptador de 1,5B parámetros puede alcanzar métricas competitivas de selección de herramientas (90,88% en BFCL v3 Non-Live Selection) con un coste de cómputo muy bajo, lo que lo hace apto para despliegues en GPU de gama media o incluso consumer.

Es importante señalar que el propio autor marca esta versión como obsoleta ("Deprecated / Superseded") y recomienda migrar a sakthai-context-1.5b-tools-sft-v7, que declara 65,6% en BFCL v3 AST frente al 61,4% de esta v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) + adaptador LoRA (PEFT) |
| Parametros totales | 1,5B (modelo base Qwen2.5-1.5B-Instruct; el adaptador añade un subconjunto de parámetros entrenables con rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Adaptador entrenado con QLoRA 4-bit NF4; el adaptador en sí se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (rsLoRA) entrenado con QLoRA en precisión 4-bit NF4 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, que emplea una arquitectura transformer decoder-only con atención causal estándar. El entrenamiento se realizó en una Kaggle T4 con cómputo fp16, tamaño de batch 1x16, longitud de secuencia 1024, 2 épocas y tasa de aprendizaje 2e-4, usando TRL para el SFT.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con una política declarada de "zero-leak" que busca evitar filtración de datos de evaluación en el conjunto de entrenamiento. El autor indica que esta versión reemplaza a un modelo legacy contaminado (sakthai-context-1.5b-merged) que obtenía un 0% en métrica estricta. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling: selección de herramientas y generación de argumentos en formato estructurado.
- Manejo de conjuntos grandes de herramientas candidatas, con métricas específicas de selección multiset.
- Razonamiento multi-paso orientado a agentes (soporte de cadenas de llamadas a herramientas).
- Capacidad de generalización a herramientas no vistas durante el entrenamiento (métrica Held-Out Tools con n=41).
- No se declaran capacidades de visión, audio ni modo "thinking" explícito.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Agentes de automatización de tareas con APIs: el modelo selecciona la función adecuada entre un catálogo amplio y genera los argumentos en JSON, integrándose en frameworks de agentes que requieren un planificador ligero con bajo coste de inferencia.
- Asistentes de atención al cliente con integración de herramientas: gestión de conversaciones multi-turno donde el modelo decide cuándo invocar funciones de consulta de pedidos, estado de cuenta o tickets, aprovechando su entrenamiento específico en tool calling.
- Pipelines de CI/CD con invocación de acciones: el modelo puede traducir instrucciones en lenguaje natural a llamadas a herramientas de despliegue, consulta de logs o ejecución de tests, con la ventaja de caber en GPUs modestas.
- Enrutamiento de consultas en sistemas RAG: selección de la herramienta de recuperación o del endpoint de búsqueda más adecuado entre múltiples fuentes, usando las métricas de selección como indicador de fiabilidad.
- Prototipado rápido de agentes en entornos con recursos limitados: al ser un adaptador de 1,5B, permite iterar sobre diseños de herramientas y prompts en una sola GPU consumer antes de escalar a modelos mayores.
- Evaluación comparativa de estrategias de tool calling: su publicación de métricas en BFCL v3 y SakThai Bench v2 lo convierte en una referencia reproducible para comparar adaptadores LoRA frente a modelos completos en tareas de function calling.
- Despliegue en edge o entornos con presupuesto de VRAM reducido: el adaptador puede combinarse con el base cuantizado a 4-bit para inferencia en GPUs de 8-12 GB.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 90,2 |
| SakThai Bench v2 | Overall Strict / Args | 31,7 |
| SakThai Bench v2 | Partial Arguments | 47,5 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live Selection (macro) | 90,88 |
| BFCL v3 | Non-Live AST (macro) | 61,38 |
| BFCL v3 | Overall Selection (micro) | 85,32 |
| BFCL v3 | Overall AST (micro) | 61,69 |

La brecha entre selección (~90%) y AST estricto (~61%) indica que el modelo elige bien la herramienta pero tiene margen de mejora en la exactitud de los argumentos generados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para el modelo base de 1,5B más el adaptador; alrededor de 1,5-2 GB si el base se carga en 4-bit.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090); para producción en lote, A10G, L4 o A100.
- Cabe en GPU consumer: sí, en RTX 3060/4060/4070/4090 y GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: el adaptador PEFT se carga con la librería `peft` sobre el base; para servir en producción puede fusionarse (merge) con el base y desplegarse con vLLM, TGI o llama.cpp tras conversión a GGUF. Ollama es viable si se fusiona y cuantiza previamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento se realizó en Kaggle T4 con batch 1x16 y secuencia 1024, lo que sugiere que la inferencia es viable en GPUs de gama media, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v3 (este) | 1,5B | Adaptador LoRA | 61,38% | 90,2% | Apache 2.0 | HF (obsoleto, sustituido por v7) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | Apache 2.0 | HF (recomendado por el autor) |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos + GGUF | 77,3% | 89,4% | Apache 2.0 | HF (flagship de la familia) |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Apache 2.0 | HF (edge, ~1 GB) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | Pesos completos | No disponible | No disponible | Apache 2.0 | HF (modelo base) |

Dentro de la propia familia SakThai, la v7 mejora a la v3 en AST (+4,2 puntos) con selección similar; el flagship de 3B añade +15,9 puntos de AST a cambio de duplicar el tamaño. Frente al modelo base Qwen2.5-1.5B-Instruct no se publican métricas comparativas de tool calling en la información disponible.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: se recomienda usar sakthai-context-1.5b-tools-sft-v7 en su lugar.
- Solo inglés: no hay soporte declarado para otros idiomas, lo que limita su uso en entornos multilingües.
- Exactitud de argumentos baja: 31,7% en Overall Strict y 47,5% en Partial Arguments en SakThai Bench v2; el modelo puede seleccionar la herramienta correcta pero fallar en los parámetros.
- Métricas no verificadas: todos los resultados de benchmarks están marcados como `verified: false` en el model-index, por lo que deben tratarse como declaraciones del autor.
- Riesgo de alucinación en la generación de argumentos y en la selección de herramientas ante catálogos muy grandes o ambiguos.
- Es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct y aplicar el adaptador; no es un modelo autocontenido.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen2.5-1.5B-Instruct (también Apache 2.0 según la información disponible).
- No se dispone de información sobre sesgos específicos, longitud de contexto efectiva ni comportamiento en conversaciones largas.
- El entrenamiento se realizó con secuencia 1024 y 2 épocas en una T4, lo que puede limitar la generalización a contextos más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
