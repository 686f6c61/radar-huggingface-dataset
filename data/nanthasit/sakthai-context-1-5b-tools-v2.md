# Nanthasit/sakthai-context-1.5b-tools-v2

## Resumen

`sakthai-context-1.5b-tools-v2` es un adaptador LoRA publicado por el usuario Nanthasit sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, afinado mediante SFT para especializarlo en tool calling y function calling en entornos conversacionales y de agentes. Forma parte de la familia SakThai (House of Sak), una colección de modelos de distintos tamanos (0.5B, 1.5B y 3B) orientada a la generacion de llamadas a herramientas con formato estructurado.

El modelo resuelve un problema muy concreto: obtener llamadas a funciones fiables y con sintaxis correcta en un modelo pequeno (1,5B parametros) que pueda desplegarse en GPU de consumo o incluso en el borde. Se distribuye como adaptador PEFT en safetensors (0,4 GB de repositorio), no como pesos completos, por lo que requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el adaptador.

Es relevante porque los modelos de tool calling de gran tamano tienen costes de inferencia elevados, y esta variante demuestra que un modelo de 1,5B puede alcanzar metricas competitivas en evaluaciones de llamadas a funciones (BFCL v3 AST) cuando se afina especificamente para ello.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1,5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; el adaptador PEFT no se cuantiza como tal) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1,5B parametros de la familia Qwen2.5. El entrenamiento se realizo mediante SFT (supervised fine-tuning) con TRL, sobre el dataset `Nanthasit/sakthai-combined-v7`. La model card etiqueta el modelo con `sft`, `trl`, `lora` y `peft`, y menciona evaluaciones sobre casos multi-turno y edge cases.

No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. El objetivo del afinamiento es ensenar al modelo a emitir llamadas a herramientas con sintaxis estructurada, como se muestra en el ejemplo de la model card: `<tool>get_flights(origin='Bangkok', destination='Phuket')</tool>`. La temperatura recomendada de inferencia es 0.3, con `top_p` 0.9 y `max_new_tokens` 128.

## Capacidades

- Generacion de llamadas a herramientas y funciones con sintaxis estructurada (formato de etiquetas tool).
- Soporte de function calling y tool calling orientado a agentes.
- Razonamiento multi-turno y manejo de casos limite (edge cases), segun las etiquetas de la model card.
- Generacion de texto conversacional en ingles como asistente.
- Capacidad de encadenar varias llamadas a herramientas en una misma respuesta (llamadas paralelas), como muestra el ejemplo de la model card.
- Capacidades multilingues: solo ingles segun el campo `language`.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Agentes de planificacion de viajes: el modelo genera llamadas como `get_flights(origin=..., destination=...)` y `book_hotel(...)` a partir de una peticion en lenguaje natural, integrándose en un orquestador que ejecuta las funciones y devuelve resultados.
- Asistentes de atencion al cliente con APIs: puede traducir consultas de usuario en llamadas a funciones de consulta de pedidos, estado de cuenta o tickets, manteniendo conversaciones multi-turno.
- Automatizacion de tareas internas (RPA con LLM): invocar herramientas de calendario, correo o bases de datos desde un pipeline donde el modelo decide que funcion llamar y con que argumentos.
- Enrutamiento de consultas en un backend: usar el modelo como clasificador/despachador que decide que herramienta o endpoint invocar para cada peticion entrante, con coste bajo por su tamano de 1,5B.
- Prototipado rapido de agentes en local: al ser un adaptador PEFT ligero (0,4 GB), permite iterar sobre flujos de tool calling en una estacion de trabajo con GPU de consumo antes de pasar a modelos mayores de la familia (3B).
- Evaluacion y benchmarking de pipelines de function calling: util como modelo de referencia barato para comparar tasas de acierto de llamadas (BFCL v3 AST) frente a alternativas de mayor tamano.
- Despliegue en el borde o entornos con recursos limitados: su tamano permite ejecutarlo en GPUs modestas o CPU con cuantizacion del modelo base, gestionando tareas de invocacion de herramientas sencillas.

## Benchmarks y rendimiento

La model card publica resultados de la familia SakThai en BFCL v3 Non-Live AST (conjunto externo de 1.240 filas) y en una evaluacion interna `bench-v2` (seleccion y strict). Para este modelo concreto (`1.5b-tools-sft-v2`) no se incluye una fila especifica en las tablas de la informacion disponible: la tabla de la familia lista versiones v3, v4, v5, v6, v7 y v8 del adaptador de 1,5B, pero no v2. Por tanto, los datos de rendimiento de este modelo concreto no estan disponibles.

Como referencia de la familia 1,5B (adaptadores LoRA), los datos publicados son:

| Modelo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|
| 1.5b-tools-sft-v7 | 65.6% | 90.6% | 32.3% |
| 1.5b-tools-sft-v3 | 61.4% | 90.2% | 31.7% |
| 1.5b-tools-sft-v4 | 61.3% | 90.0% | 31.3% |
| 1.5b-tools-sft-v5 | 59.6% | 88.4% | 31.3% |
| 1.5b-tools-sft-v6 | 57.8% | 88.8% | 31.0% |
| 1.5b-tools-sft-v8 | 55.3% | 90.4% | 31.0% |

No se han publicado resultados de benchmarks especificos para `sakthai-context-1.5b-tools-v2` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, la memoria necesaria es la del modelo base. En FP16/BF16, aproximadamente 3-4 GB de VRAM (1,5B parametros x 2 bytes mas margen para KV cache y activaciones); en cuantizacion de 4 bits del modelo base, del orden de 1-2 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para FP16 (RTX 3050 8GB, RTX 4060, RTX 3060, T4); en cuantizacion 4 bits puede ejecutarse en GPUs de 2 GB o incluso en CPU.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer modernas (RTX 30/40 series, incluso portatiles con 6-8 GB). El adaptador en si ocupa 0,4 GB.
- Opciones de despliegue: al ser PEFT, requiere cargar el modelo base con la libreria `peft`/`transformers`. Para serving de produccion puede fusionarse el adaptador con el base (merge) y servirse con vLLM o TGI; para local, convertir el modelo fusionado a GGUF y usar llama.cpp u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card sugiere `temperature: 0.3`, `max_new_tokens: 128`, `top_p: 0.9` como parametros de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-v2 (este) | 1,5B | LoRA sobre Qwen2.5-1.5B | no disponible | no disponible | apache-2.0 | adaptador en HF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA sobre Qwen2.5-1.5B | no disponible | 65,6% | apache-2.0 | adaptador en HF |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B | LoRA sobre Qwen2.5-1.5B | no disponible | 61,4% | apache-2.0 | adaptador en HF |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | pesos completos | no disponible | no disponible en la info | apache-2.0 | HF |
| sakthai-context-3b-merged-v8.1 | 3B | pesos completos (+GGUF) | no disponible | 86,5% | apache-2.0 | HF |

La alternativa mas directa dentro de la misma familia es `1.5b-tools-sft-v7`, marcada como el mejor adaptador de 1,5B, con 65,6% en BFCL v3 AST. Para mayor calidad en tool calling existe la variante de 3B fusionada (`3b-merged-v8.1`, 86,5%), a costa de mayor huella de memoria. El modelo base sin afinar (Qwen2.5-1.5B-Instruct) no esta especializado en tool calling y no se dispone de sus metricas en la informacion dada.

## Limitaciones y advertencias

- Requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el adaptador PEFT; no es un checkpoint autonomo listo para servir sin fusionar o cargar via `peft`.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado y es probablemente deficiente.
- Es una version temprana (v2) dentro de una familia con iteraciones posteriores (v3-v8); las versiones posteriores de 1,5B publican metricas superiores, por lo que v2 puede estar por debajo en calidad de tool calling.
- No se han publicado metricas de BFCL ni de `bench-v2` para esta version concreta, lo que dificulta comparar su rendimiento real.
- La longitud de contexto efectiva no esta documentada en la ficha; debe asumirse la del modelo base.
- Riesgo de alucinacion en la generacion de argumentos de llamadas (nombres de parametros o valores inventados), inherente a un modelo de 1,5B; se recomienda validacion de esquemas en produccion.
- Licencia apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct (tambien apache-2.0).
- Al ser un adaptador SFT sin fases de alineacion documentadas (RLHF/DPO no mencionados), el comportamiento en dominios fuera del tool calling puede ser menos controlado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-v2
- Tokenizador en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-v2 (tokenizador)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Mejor adaptador 1,5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo flagship 3B de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
