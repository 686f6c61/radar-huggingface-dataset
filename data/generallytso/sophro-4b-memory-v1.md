# GenerallyTso/Sophro-4B-memory-v1

## Resumen

Sophro-4B-memory-v1 es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por GenerallyTso (Matt Skillman, Contain AI) para Zynkbot, un asistente personal de IA que mantiene la memoria del usuario en sus propios dispositivos. El modelo está especializado en una tarea concreta: la extracción y vinculación de memorias a partir de los mensajes del usuario, almacenando exactamente lo que se dijo y nada más. El nombre proviene de *sophrosyne*, el término griego para la cordura y el autocontrol.

Se distribuye únicamente como un archivo GGUF cuantizado en Q4_0 de 2,37 GB, pensado para ejecutarse con llama.cpp en teléfonos y ordenadores sin necesidad de clave de API ni envío de datos a servidores externos. El modelo base cuenta con 4.022.468.096 parámetros y hereda la ventana de contexto de Qwen3-4B-Instruct-2507; Zynkbot la limita a 4096 tokens en móviles y 8192 en ordenadores.

Su relevancia radica en que demuestra que un ajuste fino ligero (LoRA entrenado en unos diez minutos en una única GPU de consumo) puede mejorar de forma medible una tarea acotada de extracción de memoria sin degradar las capacidades generales del modelo base, manteniendo además la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | La del modelo base; Zynkbot usa 4096 tokens en moviles y 8192 en ordenadores |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado) |
| Idiomas soportados | Ingles (declarado); el modelo base soporta mas idiomas, pero el ajuste esta orientado a ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Sophro-4B-memory-v1-Q4_0.gguf, 2,37 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer de 4.022 millones de parametros, y se obtiene mediante un adaptador LoRA entrenado en una unica GPU de consumo (aproximadamente diez minutos por ejecucion). El conjunto de entrenamiento combina dos fuentes: 933 mensajes reales de usuario etiquetados por Claude con el prompt exacto de extraccion de memoria que envia Zynkbot, y 349 casos de relaciones entre memorias escritos por el mismo modelo, todos filtrados por las reglas de aprobacion del benchmark del proyecto. El adaptador se fusiono en el modelo base y el resultado se cuantizo a Q4_0. La perdida se calculo unicamente sobre la respuesta.

La eleccion de Q4_0 responde a la necesidad de que un mismo archivo sirva para las rutas de CPU, GPU y NPU en telefonos Snapdragon. El modelo utiliza la plantilla de chat de Qwen3 tal como se declara en el archivo GGUF y no dispone de modo de razonamiento (no hay etiquetas think). Los mensajes de entrenamiento son conversaciones privadas de una persona y no se han publicado.

## Capacidades

- Extraccion de memoria: identifica y almacena los hechos contenidos en los mensajes del usuario sin anadir informacion inventada.
- Vinculacion de memorias: clasifica relaciones entre memorias (actualizacion, contradiccion, relacion, ninguna).
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Seguimiento de instrucciones (IFEval) practicamente intacto respecto al base.
- Razonamiento aritmetico y matematico (GSM8K) ligeramente mejorado respecto al base.
- Conocimiento general (MMLU) sin cambios apreciables.
- Sin soporte declarado de tool calling ni function calling en la model card.
- Sin capacidades de vision ni audio.
- Multilingue limitado: el ajuste esta pensado para ingles; en hindi, marathi, nepali y bengali tiende a caer en repeticiones.

## Casos de uso

- Asistente personal con memoria local: Zynkbot descarga este archivo en la primera ejecucion y lo usa para chat, extraccion de memoria y vinculacion de memorias en telefonos y ordenadores, sin clave de API y sin enviar datos a ningun servidor. El modelo es adecuado porque su tarea principal es precisamente esa y su tamano Q4_0 de 2,37 GB cabe en dispositivos moviles.
- Extraccion de hechos en conversaciones multi-turno: dado un mensaje del usuario, el modelo devuelve los hechos que deben almacenarse de forma literal, con una tasa de invencion de 1 sobre 69 hechos encontrados en el benchmark del proyecto, frente a 7 del modelo base.
- Deteccion de contradicciones y actualizaciones de memoria: clasifica si una memoria nueva actualiza, contradice o se relaciona con una existente, con 38 aciertos sobre 44 casos en el benchmark del proyecto y un tiempo de 0,21 s frente a 0,99 s del base.
- Asistente offline en dispositivos de gama alta Snapdragon: al estar cuantizado en Q4_0, el mismo archivo sirve para las rutas de CPU, GPU y NPU, lo que permite desplegarlo en telefonos sin conexion.
- Chat privado en escritorio: con 8192 tokens de contexto en ordenadores, puede gestionar conversaciones con historial de memoria sin salir del equipo local.
- Filtrado de ruido en memorias: el modelo no genero ningun resultado basura (0 de 26) en el benchmark del proyecto, lo que lo hace util para pipelines que necesitan descartar informacion irrelevante antes de almacenarla.
- Prototipado de agentes con memoria persistente: al estar basado en Qwen3-4B-Instruct-2507 y mantener IFEval y MMLU, puede usarse como componente de extraccion en arquitecturas de agentes que separan el modelo de chat del modelo de memoria.

## Benchmarks y rendimiento

Benchmark de memoria de Zynkbot, 128 casos reservados no presentes en entrenamiento, prompt de movil, 2026-10-28:

| Modelo | Hechos encontrados (de 69) | Inventados | Basura (de 26) | Relaciones (de 44) | Tiempo extraccion | Tiempo relaciones |
|---|---|---|---|---|---|---|
| Base Qwen3-4B Q4_0 | 66 | 7 | 0 | 28 | 0,30 s | 0,99 s |
| Sophro-4B-memory-v1 | 68 | 1 | 0 | 38 | 0,31 s | 0,21 s |

Benchmarks estandar, ambos modelos en los mismos archivos Q4_0, llama.cpp en una GPU, temperatura 0, lm-evaluation-harness 0.4.13, 2026-11-02/03:

| Benchmark | Base Qwen3-4B Q4_0 | Sophro-4B-memory-v1 |
|---|---|---|
| IFEval, prompt-level strict | 81,3% | 81,2% |
| IFEval, prompt-level loose | 84,8% | 85,4% |
| GSM8K, 8-shot CoT, strict match | 80,0% | 83,8% |
| MMLU, 25 por asignatura, puntuado por la primera letra | 71,6% | 71,4% |

Notas del autor: el scorer estandar de MMLU del harness espera la letra sola y Sophro tiende a escribir "D. 0,4" en lugar de "D", lo que el scorer cuenta como error (esa linea marca 54,7% frente a 24,0%; la puntuacion por primera letra es la que mide conocimiento). En los 31 prompts de IFEval que piden respuesta en otro idioma, Sophro aprueba 23 frente a 30 del base, con tendencia a la repeticion en hindi, marathi, nepali y bengali; en los 510 prompts en ingles esta en 81,6% frente a 80,4%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB para el archivo Q4_0, mas el overhead del contexto (4096-8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor lo ejecuta en una unica GPU de consumo para los benchmarks.
- Cabe en GPU de consumo: si, en modelos con 4 GB o mas de VRAM; tambien en CPU.
- Despliegue: llama.cpp y cualquier herramienta construida sobre el (Ollama, entre otras). El autor no menciona vLLM ni TGI.
- Latencia: 0,31 s para extraccion y 0,21 s para relaciones en el benchmark del proyecto (GPU unica, Q4_0).
- NPU: el formato Q4_0 se eligio para servir tambien la ruta NPU en telefonos Snapdragon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria (hechos/inventados/relaciones) | IFEval strict | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Sophro-4B-memory-v1 | 4.022 M | Base; 4096/8192 en Zynkbot | 68 / 1 / 38 | 81,2% | 83,8% | Apache-2.0 | GGUF Q4_0 |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | La del base | 66 / 7 / 28 | 81,3% | 80,0% | Apache-2.0 | Multiples; Q4_0 disponible |
| Alternativas especializadas en memoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con conversaciones privadas de una sola persona: puede heredar sesgos y estilo de ese usuario concreto.
- Riesgo de alucinacion reducido pero no nulo: 1 hecho inventado de 69 en el benchmark del proyecto.
- Multilingue debil: en hindi, marathi, nepali y bengali tiende a la repeticion; el autor lo usa en ingles.
- Sin modo de razonamiento (no hay etiquetas think).
- El scorer estandar de MMLU penaliza su formato de respuesta ("D. 0,4" en lugar de "D"), lo que puede infravalorar su conocimiento en evaluaciones automaticas.
- Solo se publica un archivo GGUF Q4_0; no hay safetensors ni otras cuantizaciones en el repositorio.
- El contexto efectivo depende de la configuracion del cliente (4096 en moviles, 8192 en ordenadores), no del maximo del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero Qwen3 es copyright de Alibaba Cloud y el ajuste es de Matt Skillman (Contain AI); conviene conservar las atribuciones.
- El benchmark de memoria es propio del proyecto (128 casos) y no un estandar externo, por lo que la comparabilidad con otros modelos es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GenerallyTso/Sophro-4B-memory-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Zynkbot: https://github.com/MSkill1/zynkbot
- Metodologia y benchmarks completos: https://github.com/MSkill1/zynkbot/blob/main/docs/BENCHMARKS.md
