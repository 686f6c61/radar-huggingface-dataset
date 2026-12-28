# Nanthasit/sakthai-context-7b-tools

## Resumen

SakThai Context 7B — Tools es un adaptador LoRA entrenado sobre Qwen/Qwen2.5-7B-Instruct, publicado por el autor Nanthasit dentro de la familia de modelos SakThai (House of Sak). Su proposito es especializar al modelo base en tool calling y function calling para agentes conversacionales, generando llamadas a herramientas en un formato estructurado de etiquetas `tool_call` con nombre y argumentos en JSON. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se distribuye unicamente como pesos de adaptador PEFT (safetensors) y no como pesos fusionados.

El modelo deriva de la arquitectura Qwen2.5 de 7.000 millones de parametros, con la longitud de contexto heredada del modelo base. La model card lo marca explicitamente como DEPRECATED y recomienda otros modelos de la misma familia: el flagship de 3B (`sakthai-context-3b-merged-v8.1`, 86,5 % en BFCL v3 AST), el mejor adaptador de 1,5B (`sakthai-context-1.5b-tools-sft-v7`, 65,6 %) y el modelo edge de 0,5B (`sakthai-context-0.5b-merged-v8`, 47,6 %).

Su relevancia actual es limitada: sirve como referencia historica de la evolucion de la familia SakThai y como ejemplo de un adaptador especializado en tool calling con resultados publicados mediante model-index, pero para despliegue nuevo el propio autor remite a versiones posteriores de menor tamano y mejor puntuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA / PEFT sobre Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7.000 millones en el modelo base; adaptador LoRA adicional (repo de 0,1 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (se menciona QLoRA como tecnica de entrenamiento, no cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); no se distribuyen pesos fusionados ni GGUF |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, entrenado con QLoRA segun las etiquetas y datos de la model card, montado sobre Qwen/Qwen2.5-7B-Instruct. El modelo base Qwen2.5-7B-Instruct es un transformer denso de 7.000 millones de parametros con soporte nativo de tool calling en el ecosistema Qwen (referencia arxiv:2412.15115). El adaptador modifica unicamente los pesos (o matrices) de bajo rango, de modo que la inferencia requiere cargar el modelo base completo y aplicar el adaptador PEFT.

Los datos de entrenamiento declarados son tres conjuntos del propio autor: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO; si aparece la etiqueta `qlora`, que indica cuantizacion de 4 bits durante el entrenamiento. La evaluacion declarada se realizo sobre SakThai Bench v2 (500 filas) con el scorer multiset-selection-v2.

## Capacidades

- Generacion de texto conversacional y de asistente, heredada de Qwen2.5-7B-Instruct.
- Tool calling y function calling: emite llamadas en formato de etiquetas `tool_call` con objeto JSON de `name` y `arguments`, como muestra el widget de la model card con el ejemplo `get_weather` para Tokio.
- Soporte de agentes y razonamiento de varios pasos, segun las etiquetas `agent` y `function-calling`.
- Conversacion multiturno en ingles.
- Capacidades multilingues: solo se declara ingles (`language: en`).
- Capacidad especial destacada: gestion de irrelevancia y preguntas sin llamada a herramienta, mediante el dataset complementario `sakthai-irrelevance-supplement` y la metrica `held-out tool accuracy`.
- Recomendacion de parametros de inferencia: temperatura 0,3, top_p 0,9, max_new_tokens 128.

## Casos de uso

- Integracion en chatbots de atencion al cliente con herramientas internas: el adaptador permite que el modelo decida si llamar a una funcion (por ejemplo, consulta de pedido o estado de cuenta) y construya los argumentos en JSON, aunque la precision de argumentos declarada (12,3 %) limita su uso a prototipos o entornos controlados.
- Prototipado rapido de asistentes con function calling en entornos de investigacion: al ser un adaptador LoRA de 0,1 GB, se puede montar sobre una copia ya cacheada de Qwen2.5-7B-Instruct sin duplicar pesos y comparar comportamiento frente al modelo base.
- Evaluacion de pipelines de agentes: sirve como linea base dentro de la familia SakThai para medir seleccion frente a argumentos en herramientas, replicando el SakThai Bench v2.
- Enrutado de consultas con herramientas y deteccion de preguntas irrelevantes: el suplemento de irrelevancia apunta a escenarios donde el asistente debe abstenerse de llamar a una funcion; util en agentes con muchas herramientas pero pocas invocaciones reales.
- Pruebas de investigacion sobre LoRA aplicado a tool calling: permite reproducir experimentos de ajuste fino de bajo rango sobre un base instruido y comparar con las versiones 1,5B y 3B de la misma familia.
- Entornos educativos y demos de formato de llamada a funciones: el ejemplo de la model card y el formato `tool_call` documentado facilitan mostrar a desarrolladores como se estructura una llamada a herramienta generada por un LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index sobre SakThai Bench v2 (500 filas, scorer multiset-selection-v2):

| Metrica | Valor | Verificado |
|---|---|---|
| Selection accuracy | 56,4 | No |
| Arguments accuracy | 12,3 | No |
| Strict accuracy | 12,3 | No |
| Held-out tool accuracy | 53,7 | No |
| Degenerate outputs | 0 | No |

Para contexto dentro de la familia SakThai, la model card ofrece las siguientes cifras de otros modelos (BFCL v3 Non-Live AST externo, 1.240 filas, y bench-v2 selection):

| Modelo | Tamano y tipo | BFCL v3 AST | Bench-v2 selection | Bench-v2 strict |
|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 | 3B, pesos completos | 86,5 % | 86,0 % | 30,3 % |
| sakthai-context-3b-merged-v6 | 3B, pesos completos | 77,3 % | 89,4 % | 34,0 % |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B, LoRA | 65,6 % | 90,6 % | 32,3 % |
| sakthai-context-0.5b-merged-v8 | 0,5B, pesos completos | 47,6 % | 84,4 % | 32,0 % |
| sakthai-context-7b-tools (este modelo) | 7B, LoRA | no disponible | 56,4 % | 12,3 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Al ser un adaptador LoRA sobre Qwen2.5-7B-Instruct, el requisito principal es cargar el modelo base de 7B en FP16/BF16: aproximadamente 15-16 GB de VRAM para pesos, mas memoria para la cache KV segun contexto.
- GPU recomendadas: A100 40 GB o H100 en despliegue de servidor; en consumo, RTX 4090 (24 GB) para Inferencia en BF16 y RTX 3090 por la misma razon.
- Cabe en GPU de consumo de 24 GB en BF16 con contexto moderado; con cuantizacion 4/8 bits del modelo base (no publicada como artefacto por el autor) podria bajar al rango de 6-8 GB, aunque esa conversion debe realizarla el usuario.
- Opciones de despliegue: PEFT + Transformers o vLLM con soporte de adaptadores LoRA; llama.cpp/Ollama requeririan fusionar el adaptador y convertir a GGUF, proceso no proporcionado.
- Latencia y throughput estimados: no disponible; se recomienda max_new_tokens 128 y temperatura 0,3 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | BFCL v3 AST | Bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|---|
| sakthai-context-7b-tools | 7B | LoRA sobre Qwen2.5-7B-Instruct | No disponible | No disponible | 56,4 % | Apache 2.0 | Deprecated |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | No disponible | 86,5 % | 86,0 % | Apache 2.0 (familia) | Flagship |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA | No disponible | 65,6 % | 90,6 % | Apache 2.0 (familia) | Best 1.5B |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | No disponible | 47,6 % | 84,4 % | Apache 2.0 (familia) | Best 0.5B |

## Limitaciones y advertencias

- Estado deprecated declarado explicitamente en la model card: el autor recomienda modelos mas pequenos y con mejor puntuacion.
- Argument accuracy muy baja (12,3 %): la generacion de argumentos JSON correctos es debil, con riesgo alto de llamadas a herramientas invalidas.
- Solo ingles declarado; no hay evidencia de comportamiento en castellano u otros idiomas.
- Riesgo de alucinacion en nombre de herramienta y argumentos, dado que el adaptador puede generar llamadas a funciones no presentes en el esquema.
- Requiere cargar Qwen2.5-7B-Instruct y aplicar PEFT; no hay GGUF, no hay pesos fusionados y no hay cuantizaciones publicadas, lo que complica el despliegue en entornos sin Transformers/PEFT.
- Los resultados de benchmark no estan verificados (`verified: false`) y provienen de un banco propio del autor (`Nanthasit/sakthai-bench-v2`), no de evaluaciones independientes.
- Licencia Apache 2.0 en el adaptador; conviene revisar las condiciones del modelo base Qwen2.5-7B-Instruct antes de uso comercial.
- El repo tiene apenas 0,1 GB: cualquier olvido en cargar el base model produce cargas fallidas o comportamiento no definido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de Qwen2.5 (arxiv:2412.15115): https://arxiv.org/abs/2412.15115
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
  - https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
  - https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelos recomendados de la familia:
  - https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
  - https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
  - https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
