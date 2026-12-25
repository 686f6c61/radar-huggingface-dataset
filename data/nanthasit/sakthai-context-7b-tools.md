# Nanthasit/sakthai-context-7b-tools

## Resumen

SakThai Context 7B — Tools es un adaptador LoRA sobre Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario Nanthasit dentro de la familia de modelos SakThai (House of Sak). Su propósito es especializar un modelo de 7.000 millones de parámetros en la generación de llamadas a herramientas (tool calling y function calling) dentro de flujos conversacionales y de agentes, devolviendo bloques con etiquetas XML de tipo `tool_call` con nombre de función y argumentos en JSON.

El adaptador se ha entrenado con QLoRA sobre tres conjuntos de datos propios (sakthai-combined-v6, sakthai-combined-v7 y sakthai-irrelevance-supplement) y se distribuye en formato PEFT/safetensors con un tamaño de repositorio de 0,1 GB, lo que implica que solo contiene los pesos del adaptador y requiere cargar por separado el modelo base Qwen2.5-7B-Instruct.

Su relevancia actual es limitada: la propia model card lo marca como DEPRECATED dentro de la familia SakThai, donde el autor recomienda alternativas más pequeñas y con mejores puntuaciones publicadas (por ejemplo, sakthai-context-3b-merged-v8.1 con 86,5 % en BFCL v3 AST o sakthai-context-1.5b-tools-sft-v7 con 65,6 %). Además, sus propios resultados en SakThai Bench v2 muestran una precisión estricta del 12,3 %, muy por debajo de los adaptadores de 1,5B de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT, entrenado con QLoRA) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no declara su número de parámetros entrenables (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-7B-Instruct, no declarada explícitamente en esta ficha) |
| Tipos de cuantizacion | No disponible (el repo contiene solo el adaptador en safetensors; no se publican GGUF ni cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA, 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El adaptador se entrenó mediante QLoRA, técnica que cuantiza el modelo base a baja precisión durante el ajuste fino para reducir el consumo de memoria y entrenar únicamente las matrices de bajo rango insertadas en las capas de atención y proyección. No se publican el rango, el alpha ni el número de módulos objetivo del adaptador.

El entrenamiento se realizó con tres datasets propios del autor: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement, este último orientado a ejemplos donde el modelo debe abstenerse de invocar herramientas (preguntas irrelevantes o sin función aplicable). No se documenta el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO; por las etiquetas de la model card, el ajuste es de tipo SFT conversacional orientado a tool calling y agentes. La innovación técnica principal es el formato de salida específico con etiquetas XML de llamada a herramienta y argumentos JSON, junto con inferencia recomendada a temperatura 0,3, top_p 0,9 y max_new_tokens de 128.

## Capacidades

- Generación de llamadas a herramientas y funciones en formato estructurado (nombre de función y argumentos JSON dentro de etiquetas XML de llamada a herramienta).
- Razonamiento conversacional multi-turno orientado a asistentes y agentes.
- Detección de irrelevancia: el dataset de supplement está diseñado para que el modelo no invoque herramientas cuando la petición no requiere ninguna.
- Soporte de function calling y tool calling con integración en pipelines de agentes de un solo paso.
- Capacidades multilingües limitadas: la model card declara únicamente inglés como idioma soportado.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni matemáticas avanzadas específicas.

## Casos de uso

- Asistente de atención al cliente con acceso a APIs: el modelo puede recibir una consulta en inglés, seleccionar la función adecuada (por ejemplo, consultar un pedido) y generar los argumentos en JSON para que el orquestador ejecute la llamada.
- Enrutamiento de consultas en agentes: gracias al dataset de irrelevancia, puede usarse como primer paso para decidir si una petición debe invocar una herramienta o responderse directamente, reduciendo llamadas innecesarias.
- Integración en pipelines de function calling en producción: el formato de salida en etiquetas XML de llamada a herramienta con JSON permite un parseo determinista y sencillo en cualquier lenguaje.
- Prototipos de agentes sobre Qwen2.5: al ser un adaptador PEFT de 0,1 GB, se puede cargar sobre una instancia ya desplegada de Qwen2.5-7B-Instruct con la librería PEFT y experimentar con especialización en herramientas sin duplicar el modelo base.
- Sistemas de consulta de datos estructurados: el modelo puede mapear preguntas de usuario a funciones de consulta de bases de datos o servicios internos (por ejemplo, get_weather o consultas de catálogo), siempre que las funciones estén bien definidas en el prompt.
- Evaluación comparativa en investigación: sirve como caso de estudio de ajuste QLoRA sobre un modelo base de 7B para tareas de tool calling, incluido en la tabla comparativa del autor dentro de la familia SakThai.
- Despliegue en entornos con memoria limitada de adaptadores: al cargarse sobre el base en cuantización de 4 o 8 bits, es viable en GPUs de consumo para pruebas de concepto (ver sección de hardware).

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| SakThai Bench v2 (500 filas, scorer multiset-selection-v2) | Selection Accuracy | 56,4 | No (declarado por el autor) |
| SakThai Bench v2 | Arguments Accuracy | 12,3 | No (declarado por el autor) |
| SakThai Bench v2 | Strict Accuracy | 12,3 | No (declarado por el autor) |
| Held-Out Tool Accuracy | Held-Out Tool Accuracy | 53,7 | No (declarado por el autor) |
| SakThai Bench v2 | Degenerate Outputs | 0 | No (declarado por el autor) |

Comparación con modelos de la misma familia según la tabla publicada en la model card:

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| sakthai-context-7b-tools (este modelo) | 7B | LoRA | no disponible | 56,4 % | 12,3 % |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | 30,3 % |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA | 65,6 % | 90,6 % | 32,3 % |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | 32,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para el adaptador. Como referencia del modelo base Qwen2.5-7B-Instruct, la inferencia en BF16 requiere aproximadamente 15-16 GB de VRAM, en 8 bits unos 8-9 GB y en 4 bits unos 5-6 GB, más la sobrecarga del adaptador LoRA, que es marginal (repo de 0,1 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16; RTX 4090 (24 GB) permite BF16 con holgura y también cuantizaciones de 8 y 4 bits; RTX 3090, RTX 4080 o RTX 4070 Ti pueden ejecutar el base en cuantización de 8 o 4 bits.
- ¿Cabe en GPU de consumo? Sí, en configuraciones de 8 o 4 bits sobre GPUs de 8-12 GB o superiores, siempre cargando el adaptador PEFT sobre el base cuantizado.
- Opciones de despliegue: la librería nativa es PEFT; para servir el adaptador se puede fusionar con el base (merge_and_unload) y usar vLLM, TGI o llama.cpp con GGUF generado a partir del modelo fusionado. Ollama es viable una vez creado el GGUF.
- Latencia y throughput estimados: no disponibles (no se publican datos de latencia ni throughput en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-7b-tools (este) | 7B (LoRA) | No disponible | 56,4 % selección / 12,3 % estricta (bench-v2) | Apache 2.0 | HF (deprecado según el autor) |
| sakthai-context-3b-merged-v8.1 | 3B (pesos completos) | No disponible | 86,5 % BFCL v3 AST / 86,0 % selección / 30,3 % estricta | Apache 2.0 | HF (flagship) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B (LoRA) | No disponible | 65,6 % BFCL v3 AST / 90,6 % selección / 32,3 % estricta | Apache 2.0 | HF |
| sakthai-context-0.5b-merged-v8 | 0,5B (pesos completos) | No disponible | 47,6 % BFCL v3 AST / 84,4 % selección / 32,0 % estricta | Apache 2.0 | HF |

Los tres modelos alternativos de la tabla pertenecen a la misma familia SakThai, con la misma licencia y autor. No se dispone de comparativas con modelos de fuera de la familia en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED en su propia model card: el autor recomienda los modelos 3b-merged-v8.1, 1.5b-tools-sft-v7 y 0.5b-merged-v8 en su lugar.
- Precisión estricta muy baja (12,3 %) y precisión de argumentos igualmente baja (12,3 %), lo que indica que la generación correcta de argumentos JSON es un punto débil grave para uso en producción.
- El modelo base tiene 7.000 millones de parámetros, por lo que la inferencia requiere un consumo de memoria sustancialmente mayor que los modelos recomendados de 3B, 1.5B o 0.5B de la misma familia, sin obtener mejor rendimiento.
- Riesgo de alucinación y de selección incorrecta de funciones moderado a alto: solo el 56,4 % de selección y el 53,7 % en held-out tool accuracy en las métricas del autor.
- Idioma: solo inglés declarado; no hay garantía de comportamiento en castellano ni en otros idiomas.
- Los resultados de benchmarks no están verificados (verified: false), por lo que proceden del autoinforme del autor.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador sobre Qwen2.5-7B-Instruct conviene revisar también la licencia del base (Apache 2.0 en Qwen2.5-7B-Instruct, no obstante no verificada en la información proporcionada).
- El repositorio contiene solo el adaptador LoRA; no se publican pesos completos ni GGUF, lo que obliga a fusionar o cargar PEFT con el base, y no se documenta el número de parámetros del adaptador ni hiperparámetros de entrenamiento (rango, alpha).

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper referenciado (arXiv 2412.15115, Qwen2.5): https://arxiv.org/abs/2412.15115
- Dataset combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Dataset de evaluación bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado flagship: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo recomendado 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo recomendado edge: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
