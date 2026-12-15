# HenryLa/CommerceLM-MPF-Qwen3-4B-LoRA

## Resumen

CommerceLM-MPF-Qwen3-4B-LoRA es un adaptador LoRA de PEFT, desarrollado por HenryLa, que transforma el modelo base Qwen/Qwen3-4B en un agente de tool calling especializado en una unica tarea: Merchant Product Finder (MPF). Dada una peticion de un comerciante (por ejemplo, "hasta 5 esterillas de yoga por debajo de 30 dolares, material TPE, primero los mas vendidos"), el agente invoca cuatro herramientas de solo lectura (busqueda de productos, detalles de producto, metricas de ventas y metricas de creadores) y entrega una lista ordenada de identificadores de producto, cada uno acompanado de los identificadores de los resultados de herramienta que lo respaldan.

El adaptador es un artefacto de investigacion sobre post-entrenamiento guiado por verificador. Se entrena y evalua exclusivamente con datos sinteticos y no es un asistente de compras general. El modelo base Qwen3-4B aporta una arquitectura transformer con 4.000 millones de parametros y una ventana de contexto de 32.768 tokens, sobre la que el LoRA (r=32, alpha=64, 66 millones de parametros entrenables) anade la capacidad de seguir un formato de trabajo explicito y emitir evidencias verificables.

Su relevancia actual radica en los resultados: con decodificacion greedy y sin modo thinking, el adaptador alcanza un 96,8% de exito estricto (484/500) frente al 21,6% del Qwen3-4B sin ajustar en el mismo conjunto de evaluacion. Es un ejemplo de como un LoRA pequeno, entrenado con rollouts de un modelo profesor filtrados por un verificador deterministico, puede especializar un modelo de 4B en una tarea agentica concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con adaptador LoRA sobre proyecciones q, k, v, o, gate, up y down |
| Parametros totales | 4B en el modelo base; 66M en el adaptador LoRA (r=32, alpha=64, dropout 0,05) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado con `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en bfloat16 segun la configuracion de ejemplo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), tamano del repo 0,3 GB |
| Modelo base | Qwen/Qwen3-4B, revision 1cfa9a7208912126459214e8b04321603b3df60c |
| Libreria | peft / transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B (revision 1cfa9a7208912126459214e8b04321603b3df60c) mediante LoRA con rango 32, alpha 64 y dropout 0,05 en las proyecciones q, k, v, o, gate, up y down, lo que suma 66 millones de parametros entrenables. El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje 1e-4 y decaimiento coseno, calculando la perdida solo sobre los turnos del asistente y usando la plantilla de chat sin modo thinking.

Los datos son completamente sinteticos: tablas de productos, ventas y creadores con 384 productos por snapshot y tres snapshots de entrenamiento. Las tareas las genera un generador que calcula primero la respuesta correcta. Los rollouts del profesor los produjo un modelo frontera (gpt-6-astra a traves de Codex CLI) y solo se conservaron los que el verificador acepto; el "trabajo escrito" se genero a partir de las observaciones del profesor, no lo redacto el propio profesor. En total, 2.378 rollouts reescritos en un formato explicito de tres fases: antes de la primera llamada a herramienta el modelo escribe las condiciones, la regla de ordenacion y las herramientas que usara; en el turno final escribe una linea de comprobacion por producto candidato, la lista conservada, un ranking y una linea que compara cada par adyacente del ranking (si un par esta fuera de orden, escribe una correccion y vuelve a ordenar); por ultimo llama a `submit_answer`.

## Capacidades

- Tool calling estructurado: invoca cuatro herramientas de solo lectura (busqueda de productos, detalles de producto, metricas de ventas y metricas de creadores) y cierra la tarea con `submit_answer`.
- Razonamiento multi-paso con trabajo explicito: planifica antes de la primera llamada, verifica cada candidato y comprueba el orden del ranking antes de responder.
- Evidencia trazable: cada producto de la respuesta cita los `obs_id` de los resultados de herramienta que lo respaldan.
- Manejo de errores reintentables: si una herramienta devuelve un error reintentable, el modelo la vuelve a llamar.
- Limite de llamadas: respeta un presupuesto maximo de 12 llamadas a herramienta por tarea, incluida la llamada final a `submit_answer`.
- Generacion de texto conversacional en ingles con plantilla de chat de Qwen3 (modo thinking desactivado en la evaluacion).
- No soporta vision, audio ni otros dominios fuera de la tarea MPF.

## Casos de uso

- Seleccion de productos para un comerciante: dado un conjunto de condiciones (categoria, precio maximo, material, criterio de ordenacion), el agente consulta el catalogo, filtra, ordena y devuelve los identificadores con la evidencia de cada uno; es adecuado porque el formato de trabajo explicito reduce los errores de ordenacion y de filtrado.
- Auditoria de respuestas de un asistente de compras: al exigir que cada producto cite los `obs_id` de las herramientas que lo justifican, la salida se puede pasar por un verificador deterministico que comprueba la fidelidad de la evidencia.
- Prototipado de agentes con presupuesto de herramientas: el limite de 12 llamadas y el esquema de `submit_answer` sirven como plantilla para disenar agentes con coste acotado por tarea.
- Evaluacion de post-entrenamiento guiado por verificador: el adaptador y sus cifras (96,8% frente a 21,6% del base) son un punto de referencia para comparar tecnicas de post-entrenamiento en tareas agenticas de 4B.
- Generacion de datos de entrenamiento con formato de trabajo: el esquema de tres fases (planificacion, comprobacion por candidato, comparacion de pares adyacentes) se puede reutilizar para producir rollouts etiquetados en otras tareas de busqueda y ranking.
- Integracion en un pipeline de comercio electronico interno: servido con vLLM mediante un endpoint compatible con OpenAI y tool calling, el adaptador puede atender peticiones de busqueda de producto sobre un snapshot de mercado fijo, siempre que las herramientas y el esquema de `obs_id` los proporcione el entorno.
- Analisis de metricas de creadores y ventas: cuando la peticion depende de metricas de ventas o de creadores, el agente llama a las herramientas correspondientes y cita esos resultados en la evidencia, lo que permite construir informes de seleccion de producto con trazabilidad.

## Benchmarks y rendimiento

Exito estricto = lista ordenada exactamente esperada, con evidencia valida para cada producto, juzgado por un verificador deterministico. Decodificacion greedy, thinking desactivado, como maximo 12 llamadas a herramienta por tarea.

| Conjunto de evaluacion | Qwen3-4B, thinking | Este adaptador |
|---|---|---|
| 500 tareas reservadas (nuevo snapshot, mitad parafraseadas) | 21,6% | 96,8% (484/500) |
| 500 tareas reservadas, segundo conjunto | no ejecutado | 96,4% (482/500) |
| 200 tareas, primer conjunto | 26,0% | 95,5% (191/200) |

Una sola semilla de entrenamiento. En entre el 98,8% y el 100% de los episodios, cada valor que el modelo cita en su trabajo escrito es un valor que una herramienta devolvio en ese episodio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 4B parametros en bfloat16 el modelo base ocupa en torno a 8 GB de pesos; el adaptador anade 0,3 GB. La configuracion de ejemplo usa `--dtype bfloat16` y `--max-model-len 32768`, lo que incrementa el consumo de memoria KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada. La configuracion de referencia es vLLM con `--enable-lora --max-lora-rank 64`, habitual en GPU de datacenter (A100, H100) y viable en GPU de consumo con memoria suficiente para 4B en bfloat16.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; por tamano del modelo base (4B) es esperable en GPU de 16 GB o mas en bfloat16, y en menos con cuantizacion, pero no hay datos publicados en la ficha.
- Opciones de despliegue: vLLM con soporte LoRA y parsers `hermes` (tool calling) y `qwen3` (reasoning). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia de coste, se esperan aproximadamente 2.100 tokens generados por tarea con `max_tokens=6144` y `temperature=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en MPF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CommerceLM-MPF-Qwen3-4B-LoRA | 4B + 66M LoRA | 32.768 | 96,8% (484/500) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-4B (base) | 4B | 32.768 | 21,6% (500 tareas reservadas) / 26,0% (200 tareas) | Apache 2.0 | Hugging Face |
| Otros adaptadores o modelos para MPF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria (agentes de busqueda de producto con verificador). La unica comparacion disponible es frente al modelo base Qwen3-4B.

## Limitaciones y advertencias

- Solo tipos de tarea vistos en entrenamiento: en experimentos de hold-out, una capacidad eliminada de los datos de entrenamiento no se adquirio a partir de las descripciones de las herramientas; con las tareas de atributos eliminadas, el modelo puntuo un 1% en ellas, por debajo del modelo base sin ajustar. Una condicion nueva sobre una herramienta conocida alcanzo alrededor del 78% y los errores de herramienta nunca vistos en entrenamiento, alrededor del 81%. No cabe esperar que el adaptador maneje otras herramientas u otras tareas.
- Datos sinteticos de un unico generador: no se ha probado ningun catalogo real; los nombres de producto, precios y metricas son inventados.
- Las parafrasis de evaluacion provienen de un solo modelo y un solo prompt.
- Una respuesta correcta no garantiza un trabajo fiel: en una pequena proporcion de episodios exitosos el trabajo contiene un valor que ninguna herramienta devolvio.
- Instrucciones solo en ingles, campos de mercado de EE. UU. y precios exclusivamente en dolares.
- El entorno que respalda las herramientas no forma parte del repositorio; cada resultado de herramienta debe ser un objeto JSON con un `obs_id` ("o1", "o2", ...) porque la respuesta cita esos identificadores.
- El adaptador es un artefacto de investigacion, no un asistente de compras general.
- Licencia Apache 2.0 en el adaptador; el uso comercial del modelo base queda sujeto a la licencia de Qwen/Qwen3-4B.
- Resultados obtenidos con una sola semilla de entrenamiento y con ajustes de decodificacion concretos (`temperature=0`, `max_tokens=6144`, thinking desactivado); otros ajustes pueden degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/HenryLa/CommerceLM-MPF-Qwen3-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B (revision 1cfa9a7208912126459214e8b04321603b3df60c)
- Definiciones de herramientas: `mpf_tools_v1.json` en el repositorio del adaptador
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
