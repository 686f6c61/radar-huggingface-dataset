# ConwayResearch/woof-selector-4B-4bit-v2.1

## Resumen

Woof Selector 4B 4-bit v2.1 es un modelo compacto especializado en automatizacion de navegador (browser-use), desarrollado por ConwayResearch (Loyal AI). Su funcion no es generar texto libre, sino seleccionar la siguiente accion y su objetivo dentro de una tarea de navegacion: recibe la tarea, las observaciones de la pagina actual y una lista de acciones candidatas, y devuelve cual ejecutar y sobre que elemento. Para rellenar texto en campos concretos se combina con los modelos complementarios Woof textfiller (4B o 0.8B).

El modelo parte de Qwen3.5-4B y se ha sometido a post-entrenamiento orientado a navegacion y a entrenamiento con conciencia de cuantizacion (quantization-aware training, QAT) para despliegue en 4 bits. Con 4.205.751.296 parametros, se distribuye en dos formatos: MLX (Apple Silicon, computo en BF16) y GGUF (pesos Q4_K_M). Su relevancia actual radica en que demuestra que un modelo local de 4B puede superar a alternativas mayores en tareas reales de navegador: alcanza un 48,1% de exito en 54 tareas web en vivo frente al 33,3% de un 9B post-entrenado para navegador.

La licencia es CC BY-NC 4.0, por lo que el uso comercial requiere una licencia separada de Conway. El modelo solo soporta ingles segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; base Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: MLX (computo BF16) y GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (MLX) y GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B mediante post-entrenamiento centrado en navegacion web. La innovacion principal es el entrenamiento con conciencia de cuantizacion (QAT), que adapta los pesos para el despliegue en 4 bits sin perder capacidad de decision; la model card reporta un 96,6% de aceptacion de decisiones (516/534) en validacion con estados de navegador fijos, evaluado con un juez LLM y aceptando acciones alternativas validas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

El diseno separa dos responsabilidades: el selector decide que hacer y donde, mientras que un text filler complementario (Woof-4B o Woof-0.8B) genera el contenido a escribir. El flujo de uso requiere un harness compatible de Loyal que aporte la tarea, las observaciones de la pagina y las opciones candidatas, ejecute la accion elegida y vuelva a consultar al modelo con el estado actualizado. Para GGUF se recomienda activar Flash Attention y conservar la configuracion, el tokenizer y la plantilla de chat suministrados.

## Capacidades

- Seleccion de la siguiente accion en tareas de navegador: dado un objetivo, el contexto de la pagina y acciones candidatas, elige operacion y objetivo.
- Razonamiento de un paso orientado a agentes: encaja en bucles de decision iterativos donde cada paso se valida contra el estado actualizado de la pagina.
- Integracion con text fillers para acciones que requieren texto generado (formularios, busquedas).
- Ejecucion local tras la descarga, sin dependencia de APIs externas.
- Compatibilidad con endpoints (tag endpoints_compatible) y con runtimes GGUF.
- Capacidades conversacionales basicas segun los tags del Hub.
- No se reportan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de busquedas de vuelos y alojamiento: el selector decide filtros, fechas y resultados a abrir en sitios de reserva; en la evaluacion de 54 tareas en vivo obtuvo 26/54 exitos en dominios de vuelos, alojamiento, compras y restaurantes.
- Compras online asistidas: el modelo elige productos, tallas y opciones de carrito a partir de la lista de acciones disponibles, delegando el texto en el text filler.
- Busqueda de restaurantes y reservas: selecciona resultados y acciones de formulario en paginas con estructura DOM variable.
- Agentes de navegador en local para privacidad: al ejecutarse integramente en el dispositivo (MLX en Apple Silicon o GGUF en otros runtimes), los datos de la sesion no salen del equipo.
- Evaluacion y benchmarking de agentes web: el repositorio incluye definiciones de tareas y criterios de evaluacion reutilizables para medir selectores alternativos.
- Prototipado de pipelines browser-use en investigacion: combinado con Woof-0.8B textfiller mantiene el 70% de exito en las 10 tareas publicas con un filler de menos de mil millones de parametros.
- Automatizacion de tareas repetitivas de back-office sobre portales web con DOM accesible, donde la latencia mediana de 10,68 s por tarea es aceptable.

## Benchmarks y rendimiento

Validacion de un solo paso: 96,6% de aceptacion de decisiones (516/534) con juez LLM sobre estados de navegador fijos.

10 tareas publicas (evaluacion end-to-end):

| Modelo | Tareas exitosas | Tasa de exito | Tiempo mediano por tarea |
|---|---:|---:|---:|
| Astra | 9/10 | 90% | 18,30 s |
| Gemini 3.8 Flash | 9/10 | 90% | 12,60 s |
| Woof-4B selector + Woof-4B textfiller | 7/10 | 70% | 10,68 s |
| Woof-4B selector + Woof-0.8B textfiller | 7/10 | 70% | 10,94 s |
| Jev 1.13 | 5/10 | 50% | 6,45 s |
| Kev-9B | 5/10 | 50% | 43,40 s |
| Solar Decide | 5/10 | 50% | 22,90 s |
| Qwen3.5-4B selector + Qwen3.5-4B textfiller | 4/10 | 40% | 16,29 s |
| Qwen3.5-4B selector + Qwen3.5-0.8B textfiller | 4/10 | 40% | 15,01 s |
| Kev-4B | 3/10 | 30% | 7,15 s |
| Kev-4B via OpenRouter | 2/10 | 20% | 3,80 s |
| Bespoke Nimble 9B | 1/10 | 10% | 2,55 s |
| Tev1-4B | 1/10 | 10% | 4,80 s |
| Tev1-0.8B | 0/10 | 0% | 1,80 s |
| CLM-v0.1-8B | 0/10 | 0% | 8,45 s |
| Laya | 0/10 | 0% | 21,35 s |
| GLiNER2.5-Decide | 0/10 | 0% | 0,35 s |

54 tareas web en vivo (solo DOM):

| Modelo | Tareas exitosas | Tasa de exito | Tasa excluyendo bloqueos anti-bot |
|---|---:|---:|---:|
| Woof-4B | 26/54 | 48,1% | 51,0% |
| Kev-9B Browser Post-trained | 18/54 | 33,3% | 38,3% |
| Qwen3.5-4B | 9/54 | 16,7% | 18,4% |
| Kev-9B | 8/54 | 14,8% | 16,0% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 7,8 GB en total porque incluye ambas variantes; descargando solo una (MLX o GGUF 4-bit) el peso ronda los 2-3 GB para un modelo de 4B en 4 bits.
- Apple Silicon: variante MLX con computo BF16, disenada para ejecucion local en Macs con memoria unificada.
- GPU consumer: la cuantizacion 4-bit permite inferencia en GPUs consumer con 8 GB o mas de VRAM mediante runtimes GGUF; no se detallan modelos concretos.
- Despliegue: MLX (Apple Silicon) o cualquier runtime compatible con GGUF. Para GGUF se recomienda activar Flash Attention.
- Latencia y throughput: en las 10 tareas publicas, el tiempo mediano por tarea es de 10,68 s con textfiller 4B y 10,94 s con textfiller 0.8B, en Apple Silicon. No se reportan tokens por segundo.
- No se mencionan soporte para vLLM, TGI ni Ollama en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tasa de exito (54 tareas) | Tasa de exito (10 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Woof Selector 4B 4-bit v2.1 | 4,2B | 48,1% | 70% (con textfiller) | CC BY-NC 4.0 | Hugging Face (MLX y GGUF) |
| Kev-9B Browser Post-trained | 9B | 33,3% | no evaluado en la tabla de 10 | no disponible | no disponible |
| Qwen3.5-4B (base) | 4B | 16,7% | 40% (con textfiller) | no disponible | no disponible |
| Kev-9B | 9B | 14,8% | 50% | no disponible | no disponible |

Woof Selector supera a su modelo base Qwen3.5-4B en ambas evaluaciones (48,1% frente a 16,7% en 54 tareas; 70% frente a 40% en 10 tareas) y a Kev-9B post-entrenado para navegador pese a tener menos de la mitad de parametros. Los modelos propietarios evaluados (Astra, Gemini 3.8 Flash) logran mayor tasa de exito en las 10 tareas publicas (90%) pero se ejecutan en la nube, mientras Woof corre en local.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: el uso comercial esta prohibido sin licencia separada de Conway (license@conway.tech); los componentes upstream conservan sus licencias originales.
- Solo ingles: los metadatos declaran unicamente el idioma en.
- Modelo especializado: no es un asistente general; su uso previsto es la seleccion de acciones en un harness de navegador compatible con Loyal.
- Dependencia de un text filler externo para generar texto en formularios.
- Evaluaciones con juez LLM: las tasas de exito dependen del criterio del juez y de las tareas definidas por el autor.
- Bloqueos anti-bot: en las 54 tareas en vivo, parte de los fallos se deben a saltos por anti-bot (la tasa sube de 48,1% a 51,0% excluyendolos).
- Contexto maximo no documentado: no se especifica la longitud de contexto soportada.
- Riesgo de alucinacion en la seleccion de acciones no cuantificado en la informacion disponible.
- Debe conservarse la configuracion, el tokenizer y la plantilla de chat originales; no se debe mezclar archivos de las variantes MLX y GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/woof-selector-4B-4bit-v2.1
- Loyal AI: https://loyal.ai/
- Text filler 4B: https://huggingface.co/ConwayResearch/woof-textfiller-4B-4bit-v2.1
- Text filler 0.8B: https://huggingface.co/ConwayResearch/woof-textfiller-0.8B-4bit-v2.1
- Tareas de evaluacion (10 publicas): https://huggingface.co/datasets/AIMultiple/aimultiple-decision-models-browser/blob/223c792c4e26d144c91e5ddd1137ff7da6cc8e45/tasks.jsonl
- Resultados de evaluacion de terceros: https://huggingface.co/datasets/AIMultiple/aimultiple-decision-models-browser/blob/223c792c4e26d144c91e5ddd1137ff7da6cc8e45/results.jsonl
- Definiciones de las 54 tareas y criterios: evaluation/woof-54-tasks.json (en el repositorio del modelo)
- Metodologia de evaluacion: evaluation/README.md (en el repositorio del modelo)
