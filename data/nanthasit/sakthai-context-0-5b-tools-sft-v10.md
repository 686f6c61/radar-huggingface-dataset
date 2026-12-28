# Nanthasit/sakthai-context-0.5b-tools-sft-v10

## Resumen
sakthai-context-0.5b-tools-sft-v10 es un adaptador LoRA (entrenado con QLoRA y RS-LoRA mediante TRL) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el autor Nanthasit dentro de la familia SakThai Context. Su propósito es especializar un modelo de 0,5 mil millones de parámetros en tool calling y function calling estructurado, un caso de uso crítico para agentes ligeros que deben caber en hardware modesto.

El adaptador se sitúa como la versión v10 de la variante de 0,5 B y, según la propia model card, fue descartado ("rejected at 0.5B") por su autor al no superar a versiones anteriores de la misma gama (por ejemplo, 0.5b-tools-sft-v8, con 47,6 % en BFCL v3 AST). Aun así, mantiene una puntuación de selección de herramientas del 83,6 % en SakThai Bench v2 y un 77,25 % de selección no-live en BFCL v3.

Su relevancia actual es acotada pero interesante: demuestra hasta dónde puede llegar la especialización por SFT con LoRA sobre un modelo sub-mil millones en tareas de tool calling, un ámbito donde los modelos grandes dominan pero los despliegues en edge o entornos con GPUs consumer exigen alternativas mínimas.

## Especificaciones tecnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen2.5-0.5B-Instruct) + adaptador LoRA |
| Parámetros totales | ~0,5 mil millones en el modelo base; tamaño del adaptador no disponible (repo de 0,0 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (entrenado con QLoRA); al ser adaptador LoRA, la cuantización depende del modelo base y del runtime (GGUF, bitsandbytes, etc.) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (con variantes RS-LoRA y QLoRA) entrenado por SFT con la librería TRL sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. Al estar distribuido como adaptador PEFT, no incluye los pesos completos y requiere cargar el modelo base junto con el adaptador mediante la librería peft.

El entrenamiento se realizó sobre el dataset Nanthasit/sakthai-cycle-suite-v1, con foco en tool calling y function calling estructurado. No se detalla el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La model card advierte de que la versión de datos de entrenamiento (v1.8.0) puede tener solapamiento parcial con preguntas y nombres de funciones de BFCL, lo que podría inflar la métrica de "no-call" reportada (65,8 %) aunque, según el autor, no afecta a las puntuaciones de tool-call ni de bench-v2.

## Capacidades
- Generación de texto conversacional en inglés, heredada del modelo base.
- Tool calling y function calling estructurado, con salida en formato JSON compatible con esquemas de herramientas.
- Selección de herramientas entre un conjunto dado (overall selection del 83,6 % en SakThai Bench v2 y 77,25 % en BFCL v3 Non-Live Selection).
- Generalización a herramientas no vistas durante el entrenamiento (73,2 % en Held-Out Tools, n=41).
- Manejo de llamadas paralelas de herramientas (la variante v10 incluye el sufijo "parallel_complete").
- No dispone de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al inglés; no se declara soporte de otros idiomas.

## Casos de uso
- **Asistentes de voz o chat en edge**: el modelo puede desplegarse en dispositivos con recursos limitados para decidir qué herramienta invocar (calendario, clima, búsqueda) en inglés, gracias a su tamaño de 0,5 B y su entrenamiento en selección de herramientas.
- **Enrutado de intenciones en pipelines RAG**: usar la puntuación de selección de herramientas (83,6 % en bench v2) para elegir entre distintas APIs o fuentes de datos en un sistema de recuperación aumentada.
- **Prototipado rápido de agentes de funciones**: sustituir temporalmente un modelo grande por este adaptador durante el desarrollo de un agente, para validar el formato de las llamadas y el flujo de herramientas antes de pasar a un modelo de mayor tamaño.
- **Automatización de consultas estructuradas**: generar llamadas JSON a APIs internas (CRM, inventario, bases de datos) en entornos donde no se puede desplegar un modelo mayor por restricciones de hardware.
- **Filtros de decisión en pipelines de mensajería**: analizar mensajes entrantes en inglés y decidir si requieren invocar una herramienta o responder directamente, reduciendo coste frente a modelos grandes.
- **Investigación educativa sobre SFT y LoRA**: el modelo sirve como referencia reproducible de cómo un adaptador LoRA sobre un modelo muy pequeño afecta al rendimiento de tool calling en benchmarks públicos como BFCL v3.
- **Despliegues con presupuesto computacional mínimo**: escenarios donde la latencia y el coste importan más que la precisión estricta, y donde el modelo puede actuar como enrutador o pre-filtro antes de un modelo mayor.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo (no verificados por Hugging Face ni por terceros):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83,6 |
| SakThai Bench v2 | Overall Strict | 31,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 73,2 |
| BFCL v3 (n=1240) | Non-Live Selection | 77,25 |
| BFCL v3 (n=1240) | Non-Live AST | 44,44 |
| BFCL v3 (n=1240) | Overall AST | 50,65 |

Nota de la model card: la puntuación "no-call" de BFCL (65,8 %) podría estar inflada por el solapamiento parcial entre el dataset de entrenamiento y las preguntas de BFCL. El autor indica que las puntuaciones de tool-call y de bench-v2 no estarían afectadas.

## Requisitos de hardware
- VRAM estimada para inferencia: al ser un modelo de 0,5 B, la inferencia en FP16 requiere aproximadamente 1 GB de VRAM más el overhead del runtime; en cuantización de 8 bits o 4 bits el consumo baja a menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna puede ejecutarlo; GTX 1660, RTX 3060, RTX 4060, RTX 4090 o superiores no suponen ningún problema.
- Cabe sin problemas en GPUs consumer, así como en GPUs integradas o incluso en CPU con cuantización adecuada.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse el modelo base Qwen/Qwen2.5-0.5B-Instruct con la librería `peft`, o fusionarse con el base antes de exportar a vLLM, llama.cpp, Ollama o TGI. El formato cuantizado no está publicado en el repo; hay que generarlo localmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el modelo base de 0,5 B permite en la práctica inferencia en milisegundos por token en GPU consumer y en CPU moderna.

## Comparativa con modelos similares
| Modelo | Tamaño | Formato | BFCL v3 AST | SakThai Bench v2 Selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v10 (este) | 0,5 B | LoRA adapter | 44,4 % | 83,6 % | Apache-2.0 |
| sakthai-context-0.5b-tools-sft-v8 | 0,5 B | LoRA adapter | 47,6 % | 84,4 % | Apache-2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5 B | Pesos completos | 47,6 % | 84,4 % | Apache-2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5 B | LoRA adapter | 65,6 % | 90,6 % | Apache-2.0 |
| sakthai-context-3b-merged-v8.1 | 3 B | Pesos completos | 86,5 % | 86,0 % | Apache-2.0 |

La versión v10 queda por detrás de la v8 dentro de la misma gama de 0,5 B, motivo por el que el autor la marcó como rechazada. Frente a la variante de 1,5 B (v7) la diferencia es notable (+21 puntos en BFCL AST para la 1,5 B), y frente a la familia de 3 B la brecha se amplía a más de 40 puntos. No se comparan aquí modelos externos a la familia por no disponer de datos comparables en la información proporcionada.

## Limitaciones y advertencias
- Es un adaptador LoRA, no un modelo listo para usar: requiere cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar el adaptador con PEFT.
- El propio autor lo marca como descartado en la gama de 0,5 B ("rejected at 0.5B"); en rendimiento de tool calling lo superan versiones anteriores de la misma familia (v8, 47,6 % BFCL AST).
- Riesgo de alucinación de nombres de herramientas y de argumentos en JSON, habitual en modelos de este tamaño; el Overall Strict de bench-v2 (31,0 %) refleja la dificultad de cumplir estrictamente los esquemas.
- Posible contaminación parcial del benchmark BFCL v3 en la métrica de "no-call" (65,8 %), según advierte la propia model card.
- Solo soporta inglés; no hay evaluación de rendimiento en otros idiomas.
- La longitud de contexto heredada del modelo base no se documenta en esta ficha; conviene consultar la del Qwen2.5-0.5B-Instruct.
- Licencia Apache-2.0 permite uso comercial, pero el modelo depende del cumplimiento de la licencia del modelo base.
- No existe versión GGUF ni pesos completos fusionados publicados para esta v10 en la información disponible; habría que hacer la fusión localmente para despliegue estándar.

## Enlaces
- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Versión recomendada de 0,5 B en la familia (sft-v8): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo "flagship" de la familia (3B): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
