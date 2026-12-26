# Nanthasit/sakthai-context-0.5b-tools-sft-v3

## Resumen

SakThai Context 0.5B Tools SFT v3 es un adaptador LoRA (con inicialización rsLoRA) entrenado mediante SFT con TRL sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, especializado en tool calling y function calling para tailandés e inglés. Lo publica el usuario Nanthasit dentro de la familia SakThai, una colección de adaptadores y modelos fusionados orientados a agentes ligeros con soporte de herramientas.

El modelo parte de la arquitectura transformer densa de Qwen2.5 de 0,5 mil millones de parámetros, por lo que su huella es mínima y está pensado para despliegue en el borde (edge) o en entornos con recursos muy limitados. Su problema objetivo es dotar a un modelo de 0,5B de capacidad fiable para emitir llamadas a funciones estructuradas en contextos tailandeses, un nicho poco cubierto por los modelos pequeños habituales.

Es relevante ahora como referencia de la técnica: demuestra que es posible ajustar adaptadores de bajo rango sobre un modelo base de 0,5B para tareas de agentes, aunque la propia model card lo marca como DEPRECATED y redirige a versiones posteriores de la familia (0.5b-merged-v8 y 0.5b-tools-sft-v8) con mejores puntuaciones en BFCL v3 AST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), adaptador LoRA/rsLoRA sobre el modelo base |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct); tamaño del adaptador no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos de adaptador en safetensors; no se documentan cuantizaciones GGUF para esta version) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de rango bajo, concretamente LoRA con inicialización rsLoRA, montado sobre Qwen/Qwen2.5-0.5B-Instruct. El modelo base es un transformer denso de 0,5B parámetros con atención estándar y RoPE, entrenado originalmente por el equipo de Qwen. El adaptador se ha entrenado con TRL mediante SFT (supervised fine-tuning) sobre el dataset Nanthasit/sakthai-combined-v12, orientado a conversaciones con llamadas a herramientas.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales más allá del uso de rsLoRA, técnica que escala el factor de rango con la raíz cuadrada del rango para estabilizar el entrenamiento con rangos bajos. Al ser un adaptador, los pesos originales del modelo base permanecen intactos y el adaptador debe cargarse conjuntamente con Qwen/Qwen2.5-0.5B-Instruct.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Tool calling y function calling: emisión de llamadas estructuradas a funciones según el esquema proporcionado.
- Soporte de razonamiento agente multi-paso orientado a invocación de herramientas.
- Capacidad de responder sin llamar a herramientas cuando la consulta es irrelevante (evaluada en BFCL no-call questions en la familia, aunque no se reporta cifra específica para esta versión).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento extendido (thinking).

## Casos de uso

- Atención al cliente en tailandés: el adaptador permite integrar un asistente que consulta APIs internas (estado de pedidos, saldos, reservas) mediante function calling, con un coste de inferencia mínimo al partir de un modelo de 0,5B.
- Automatización de asistentes de voz en el borde: al caber en unos cientos de MB de VRAM, puede desplegarse en dispositivos con recursos limitados para tareas de agendamiento y control de dispositivos.
- Enrutamiento de consultas en un pipeline RAG: usar el modelo como clasificador que decide qué herramienta o base de conocimiento invocar antes de derivar a un modelo mayor.
- Agentes de automatización de tareas internas: generación de llamadas a APIs de gestión (calendario, correo, tickets) con esquemas JSON, útil en prototipos de bajo coste.
- Procesamiento de formularios y extracción estructurada: emisión de JSON con campos extraídos de texto libre en tailandés para sistemas de back-office.
- Filtrado de consultas irrelevantes: decidir si una consulta requiere llamada a herramienta o puede responderse directamente, reduciendo costes de orquestación en entornos de producción.

## Benchmarks y rendimiento

La model card incluye puntuaciones de la familia SakThai en BFCL v3 Non-Live AST (1.240 filas externas) y en bench-v2. Para esta versión concreta (0.5b-tools-sft-v3) no aparece una fila con puntuación propia en las tablas citadas; las versiones cercanas de 0,5B reportadas son:

| Modelo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|
| 0.5b-merged-v4 | 48,1 % | 83,2 % | 29,3 % |
| 0.5b-merged-v8 | 47,6 % | 84,4 % | 32,0 % |
| 0.5b-tools-sft-v8 | 47,6 % | 84,4 % | 32,0 % |
| 0.5b-tools-sft-v5 | 46,2 % | 86,0 % | 35,7 % |
| 0.5b-tools-sft-v9 | 44,2 % | 83,8 % | 30,7 % |
| 0.5b-merged-v9 | 44,2 % | 83,8 % | 30,7 % |
| 0.5b-merged-v6 | 43,4 % | 83,6 % | 34,7 % |

No se han publicado resultados de benchmarks específicos para 0.5b-tools-sft-v3 en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB en FP16 para el modelo base de 0,5B más el adaptador; en cuantización de 4 bits puede bajar a 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM (RTX 3050, RTX 4060, GTX 1660); también funciona en CPU y en Apple Silicon.
- Cabe en GPU consumer sin problemas; de hecho, está diseñado para entornos de borde (edge).
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con transformers + peft, o fusionarse con el modelo base para exportar a safetensors/GGUF y servirse con llama.cpp, Ollama o vLLM (el modelo base Qwen2.5-0.5B-Instruct tiene soporte conocido en estos motores).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0.5b-tools-sft-v3 (este) | 0,5B (adaptador LoRA) | No disponible | No reportado | Apache 2.0 | Adaptador PEFT |
| 0.5b-tools-sft-v8 | 0,5B (adaptador LoRA) | No disponible | 47,6 % | Apache 2.0 | Adaptador PEFT |
| 1.5b-tools-sft-v7 | 1,5B (adaptador LoRA) | No disponible | 65,6 % | Apache 2.0 | Adaptador PEFT |
| 3b-merged-v8.1 | 3B (pesos completos + GGUF) | No disponible | 86,5 % | Apache 2.0 | Pesos completos |

Dentro de la familia, las versiones superiores mejoran sustancialmente la precisión en tool calling a costa de mayor tamaño; 0,5b-tools-sft-v3 queda por debajo de las versiones 0,5B posteriores.

## Limitaciones y advertencias

- Estado DEPRECATED según la propia model card: se recomienda usar 0.5b-tools-sft-v8 o 0.5b-merged-v8 para nuevos despliegues.
- Al ser un adaptador PEFT, requiere cargar Qwen/Qwen2.5-0.5B-Instruct; no es un modelo autocontenido.
- Riesgo de alucinación en llamadas a funciones: por el tamaño de 0,5B, la precisión en esquemas complejos y llamadas paralelas es limitada (BFCL v3 AST de la familia 0,5B por debajo del 50 %).
- Cobertura idiomática limitada a tailandés e inglés; no se garantiza rendimiento en otros idiomas.
- Sesgos no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen2.5-0.5B-Instruct.
- En producción conviene validar el comportamiento en consultas irrelevantes (no-call) y con esquemas de herramientas extensos.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada 0,5B fusionada: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versión recomendada 0,5B adaptador: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Versión recomendada 1,5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
