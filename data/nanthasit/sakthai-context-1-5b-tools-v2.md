# Nanthasit/sakthai-context-1.5b-tools-v2

## Resumen

SakThai Context 1.5B Tools v2 es un adaptador LoRA de 73,9 MB entrenado sobre Qwen/Qwen2.5-1.5B-Instruct para especializarlo en tool calling y function calling en flujos agénticos. Lo publica el usuario Nanthasit dentro de la familia SakThai (House of Sak) y se distribuye con licencia Apache 2.0. No es un modelo independiente: requiere cargar el modelo base Qwen2.5-1.5B-Instruct o usar la versión fusionada (merged v2).

El modelo está afinado mediante QLoRA y SFT con TRL sobre el dataset sakthai-combined-v7, compuesto por 2.003 ejemplos (un 42 % más que la versión v1), con 113 ejemplos reservados para evaluación. Su objetivo es emitir llamadas a herramientas estructuradas en etiquetas XML `<tool>...</tool>`, con soporte también del formato JSON compatible con Qwen (`<tool_call>`), y reducir las invocaciones espurias en consultas fuera de alcance.

Es relevante porque ofrece una alternativa ligera (1.5B parámetros) para agentes con presupuesto de cómputo reducido, con mejoras concretas en v2: más de 200 casos límite nuevos (consultas ambiguas, parámetros ausentes, multi-herramienta), más de 100 ejemplos de seguridad y rechazo, soporte multi-turno y separación train/test. La model card marca esta versión como **deprecada y sustituida** por `sakthai-context-1.5b-tools-sft-v7`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar de Qwen2.5) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA de 73,9 MB; repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros, y se especializa mediante un adaptador LoRA entrenado con QLoRA y SFT usando TRL. El dataset de entrenamiento es `Nanthasit/sakthai-combined-v7`, con 2.003 ejemplos y 113 ejemplos de evaluación separados. No se indica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las categorías mencionadas.

Las innovaciones destacables de la versión v2 son: más de 200 ejemplos nuevos de casos límite (consultas ambiguas, parámetros faltantes, llamadas multi-herramienta), más de 100 ejemplos de seguridad y rechazo para que el modelo sepa cuándo no invocar herramientas, soporte de conversaciones multi-turno y una reducción de alucinaciones en forma de invocaciones espurias ante consultas fuera de alcance. El formato de salida se basa en etiquetas XML `<tool>function_name(args)</tool>`, con compatibilidad con bloques JSON `<tool_call>` de Qwen. Los parámetros de inferencia recomendados en la model card son temperature 0,3, top_p 0,9 y max_new_tokens 128.

## Capacidades

- Generación de llamadas a herramientas estructuradas en etiquetas XML `<tool>...</tool>` y en formato JSON compatible con Qwen (`<tool_call>`).
- Soporte de function calling y tool calling para flujos agénticos.
- Razonamiento multi-paso para encadenar varias llamadas a herramientas (por ejemplo, buscar vuelos y reservar hotel en una misma respuesta).
- Soporte de conversaciones multi-turno.
- Manejo de casos límite: consultas ambiguas, parámetros ausentes y llamadas con múltiples herramientas.
- Comportamiento de rechazo y seguridad: el modelo está entrenado para no invocar herramientas cuando la consulta está fuera de alcance.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Agentes de atención al cliente: el modelo puede interpretar peticiones del usuario y emitir llamadas a herramientas como `get_order_status` o `create_ticket` en bloques `<tool>`, integrándose en un orquestador que ejecute las funciones y devuelva resultados al modelo para continuar la conversación multi-turno.
- Automatización de viajes y reservas: como muestra la model card, puede planificar un viaje emitiendo en paralelo llamadas como `get_flights(origin='Bangkok', destination='Phuket')` y `book_hotel(location='Phuket')`, lo que lo hace adecuado para asistentes de reserva con APIs externas.
- Enrutamiento de consultas en pipelines de datos: el modelo puede clasificar una consulta y decidir si debe invocar una herramienta (consulta de clima, tráfico, base de datos) o responder sin llamada, gracias a los ejemplos de rechazo entrenados y a su baja tasa de falsos positivos declarada.
- Integración en entornos de borde o con recursos limitados: al tener 1.5B parámetros y un adaptador de 73,9 MB, puede desplegarse en GPUs de consumo o incluso CPU con cuantización del modelo base, sirviendo como capa de function calling en aplicaciones locales.
- Prototipado de agentes en investigación: permite evaluar estrategias de tool calling multi-paso con un modelo pequeño y de licencia permisiva, usando el conjunto de evaluación separado (113 ejemplos) para medir precisión de llamadas y cadenas multi-paso.
- Sistemas de automatización de tareas internas: el modelo puede traducir instrucciones en lenguaje natural a llamadas a funciones internas (consultas a bases de datos, envío de correos, gestión de calendario) en un formato XML fácil de parsear por el orquestador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset `sakthai-bench-v2`, tarea tool-calling). La model card marca las métricas como verificadas, aunque el model-index del repositorio las lista con `verified: false`:

| Metrica | Valor |
|---|---|
| Tool-Call Accuracy | 0,92 |
| Multi-Step Accuracy | 0,86 |
| False-Positive Rate | 0,04 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica además que, en BFCL v3 Non-Live AST (evaluación externa de 1.240 filas), esta versión obtiene un 1,4 %, muy por debajo de la versión recomendada `sakthai-context-1.5b-tools-sft-v7` (65,6 %) y de la versión de 3B `sakthai-context-3b-merged-v6` (77,3 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Para el modelo base Qwen2.5-1.5B-Instruct en bfloat16 se estima alrededor de 3-4 GB de VRAM; el adaptador LoRA añade 73,9 MB. Con cuantización de 4 bits del modelo base el consumo se reduce aproximadamente a 1-2 GB, aunque estos valores son estimaciones generales y no figuran en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, así como para A100/H100 en despliegues de mayor escala.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (1.5B); no se especifican modelos concretos en la documentación.
- Opciones de despliegue: la model card muestra ejemplos con `transformers` (`pipeline` y `AutoModelForCausalLM` con `torch_dtype=torch.bfloat16` y `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La propia model card incluye una tabla comparativa de la familia SakThai:

| Modelo | Tamano y tipo | BFCL v3 AST | Seleccion bench-v2 | Notas |
|---|---|---|---|---|
| `sakthai-context-3b-merged-v6` | 3B, pesos completos | 77,3 % | 89,4 % | Mejor BFCL AST de la familia; incluye GGUF |
| `sakthai-context-1.5b-tools-sft-v7` | 1.5B, adaptador LoRA | 65,6 % | 90,6 % | Mejor 1.5B; llamadas paralelas más sólidas |
| `sakthai-context-0.5b-merged-v8` | 0.5B, pesos completos | 47,6 % | 84,4 % | Cabe en aproximadamente 1 GB |
| `sakthai-context-1.5b-tools-v2` (este modelo) | 1.5B, adaptador LoRA | 1,4 % | no disponible | Deprecado; sustituido por `1.5b-tools-sft-v7` |

No se dispone de comparativas con modelos de otras familias (por ejemplo, otros fine-tunes de Qwen2.5-1.5B para function calling) en la información proporcionada.

## Limitaciones y advertencias

- Modelo deprecado: la model card indica explícitamente que esta versión está sustituida por `sakthai-context-1.5b-tools-sft-v7`, con un rendimiento muy superior en BFCL v3 AST (65,6 % frente a 1,4 %). No debería usarse en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la v2 incorpora ejemplos de rechazo para reducir invocaciones espurias, pero sigue siendo un modelo de 1.5B con riesgo inherente de generar llamadas a herramientas inexistentes o con parámetros incorrectos.
- Limitaciones de idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificar la del modelo base Qwen2.5-1.5B-Instruct antes de usarlo con conversaciones largas.
- Licencia: Apache 2.0, permisiva para uso comercial, siempre que se respeten las condiciones de atribución de la licencia y las del modelo base.
- Caveat de producción: al ser un adaptador LoRA, es necesario cargar el modelo base o fusionar los pesos; el formato de salida XML `<tool>...</tool>` requiere un parser específico en el orquestador.
- Las métricas del model-index aparecen como `verified: false` en los metadatos del repositorio, aunque la model card las marque como verificadas; conviene tratarlas con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version fusionada v2: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-v2
- Version recomendada (sustituta): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Version 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
