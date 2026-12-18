# gump2049/APUS-Reflex-2.2-Think

## Resumen

APUS Reflex 2.2 Think es un ajuste fino (finetune) del modelo base apus-ailab/APUS_Reflex2.2, publicado por el usuario gump2049 en Hugging Face. Su particularidad es que no se plantea como un modelo de generacion de texto al uso, sino como un motor de decision: puntua las opciones disponibles de una pregunta y decide si responder directamente, hacer una comprobacion cruzada reordenando las opciones o redactar una solucion breve y releerla para verificar consistencia. El servicio expone esa decision junto con las probabilidades de cada opcion.

La arquitectura declarada en los tags es `qwen3_5_text` (familia Qwen 3.5 de texto) con pesos en safetensors y runtime PyTorch. El modelo esta orientado a tareas de seleccion entre opciones (estilo benchmark de opcion multiple) y se distribuye con un paquete HTTP propio (`di_engine`, `decision-index`) que incluye endpoints `/v1/systemone` y `/v1/decide`. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

Su relevancia actual es acotada pero concreta: propone un patron de inferencia con enrutado adaptativo (respuesta directa, verificacion o borrador con relectura) y publica un resultado agregado en un indice publico propio (Decision Index 0.3), con latencias medidas en una RTX PRO 6000. El repositorio ocupa 108,2 GB y el snapshot completo requiere unos 101 GiB de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de texto, familia `qwen3_5_text` (segun tag del repo); no se detalla si es denso o MoE |
| Parametros totales | no disponible (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

Datos adicionales del repo: tamano 108,2 GB, 44 descargas, 0 likes, creado el 2026-12-15 y actualizado el 2026-12-16. Modelo base: `apus-ailab/APUS_Reflex2.2`. Dataset de evaluacion asociado: `gump2049/APUS-Reflex-2.2-Think-Eval`.

## Arquitectura y entrenamiento

La model card describe un flujo de decision en tres ramas sobre las opciones de una pregunta: puntuacion inicial de opciones, enrutado y, segun el caso, respuesta inmediata, comprobacion cruzada (reordenar opciones y volver a puntuar) o borrador de solucion breve seguido de relectura y comprobacion de consistencia. El esquema textual es: peticion, puntuaciones iniciales, enrutado, y desde ahi respuesta directa, verificacion cruzada o borrador con relectura. El servicio devuelve la decision final y las probabilidades de las opciones.

El modelo es un finetune de `apus-ailab/APUS_Reflex2.2` y se carga mediante `di_engine.load_reflex22_causal_lm`, que devuelve un modelo causal de lenguaje estandar de Hugging Face (`AutoTokenizer` + `generate`). La ruta de generacion de texto libre existe pero, segun el autor, no ejecuta el flujo de decision. Para reproducir los resultados publicos hay que usar la ruta por defecto `leaderboard_fast` del motor de decision.

No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion. El repo incluye un fichero `observed-versions.txt` con el entorno de evaluacion original y un `verify_files.py` para validar la integridad del snapshot.

## Capacidades

- Puntuacion y seleccion entre opciones: el modelo asigna puntuaciones a las opciones de una pregunta y devuelve probabilidades por opcion.
- Enrutado adaptativo de decision: decide entre responder directamente, hacer comprobacion cruzada reordenando opciones o redactar un borrador y releerlo.
- Comprobacion de consistencia: la rama de borrador con relectura compara la respuesta con la lectura posterior.
- Generacion de texto causal convencional mediante `model.generate` (ruta opcional, sin motor de decision).
- Servicio HTTP con endpoints `/livez`, `/health`, `/v1/models`, `/v1/systemone` y `/v1/decide`, con autenticacion Bearer en todas las rutas salvo `/livez`.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion automatizada de preguntas de opcion multiple: el modelo puntua cada opcion y devuelve probabilidades, lo que permite calcular metricas de acierto y calibracion sobre conjuntos de evaluacion como el dataset asociado `APUS-Reflex-2.2-Think-Eval`.
- Sistemas de triaje con verificacion: en preguntas donde la primera puntuacion es ambigua, la rama de comprobacion cruzada reordena las opciones para reducir decisiones erroneas antes de responder.
- Servicio local de decision via HTTP: el paquete `deploy.sh` levanta un servicio en 127.0.0.1:8000 con `/v1/decide` y `/v1/systemone`, util para integrar el motor en un pipeline interno con autenticacion Bearer.
- Investigacion sobre enrutado adaptativo de inferencia: la arquitectura de tres ramas permite medir el coste y la ganancia de verificar o releer frente a responder directamente, comparando latencias por rama.
- Generacion de texto acotada como utilidad secundaria: la ruta `load_reflex22_causal_lm` + `generate` permite usar el modelo como LM causal para continuaciones cortas, aunque sin el flujo de decision.
- Reproduccion de resultados de benchmark: con el kit fijado de `decision-index` (commit `25c6ec7b...`) y `run.sh smoke` / `run.sh full` se puede reproducir el indice publico de 74,45 sobre el conjunto de 140.620 peticiones.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la ejecucion archivada de Decision Index 0.3 sobre el conjunto publico, no a benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), de los que no hay resultados en la informacion disponible.

| Metrica | Valor |
|---|---|
| Decision Index publico | 74,45 |
| Raw | 80,55 |
| Peticiones procesadas | 140.620 |
| Peticiones puntuadas tras exclusiones estandar | 140.178 (442 exclusiones) |
| Latencia mediana | 76,01 ms |
| Latencia media | 575,79 ms |
| Latencia P80 | 287,30 ms |
| Latencia P95 | 3.046,34 ms |
| Hardware de medida | 1 x RTX PRO 6000 |
| Ruta de decision | `leaderboard_fast` |

El autor advierte que el paquete HTTP actual solo ha pasado pruebas de interfaz con un motor simulado y no se ha vuelto a evaluar de extremo a extremo en GPU. La puntuacion privada (Full) y la latencia oficial las evaluan los mantenedores por separado.

## Requisitos de hardware

- Disco: unos 101 GiB para el snapshot completo (el repo figura con 108,2 GB).
- VRAM: no disponible de forma explicita. El snapshot completo en safetensors implica pesos sin cuantizar; no se publican requisitos de VRAM ni opciones de cuantizacion.
- GPU recomendada: NVIDIA compatible; la evaluacion publicada se hizo en una RTX PRO 6000.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; el entorno de referencia es Linux x86-64 con Python 3.12 y GPU NVIDIA.
- Despliegue: runtime propio `di_engine` / `decision-index` con `deploy.sh` (servicio HTTP en 127.0.0.1:8000, `PORT` configurable) y `run.sh` para demo, smoke y full. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana 76,01 ms, media 575,79 ms, P80 287,30 ms, P95 3.046,34 ms en una RTX PRO 6000 segun la ejecucion archivada.
- Throughput: no disponible.

## Comparativa con modelos similares

No hay datos de benchmarks estandar ni comparativas publicadas por el autor frente a otros modelos. La informacion disponible solo permite comparar con el modelo base del que deriva.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| APUS Reflex 2.2 Think (este) | no disponible | no disponible | Apache 2.0 | Hugging Face, 44 descargas | Finetune con motor de decision y servicio HTTP propio |
| apus-ailab/APUS_Reflex2.2 (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base declarado del finetune |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- El modelo esta disenado para seleccionar entre opciones; la generacion de texto libre no ejecuta el flujo de decision y no debe esperarse el mismo comportamiento por esa ruta.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- No se publican datos de entrenamiento, alineacion ni sesgos conocidos.
- Riesgo de alucinacion no evaluado en la informacion disponible; las ramas de comprobacion cruzada y relectura mitigan pero no eliminan errores de seleccion.
- El paquete HTTP actual solo ha sido validado con un motor simulado; no hay evaluacion end-to-end en GPU del paquete vigente.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Requiere un snapshot de unos 101 GiB de disco y Linux x86-64 con Python 3.12 y GPU NVIDIA compatible.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse el fichero LICENSE del repo para los terminos de atribucion.
- El resultado de Decision Index 0.3 corresponde a una ejecucion archivada con el kit fijado a un commit concreto; los resultados pueden variar con otras versiones del kit o del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex-2.2-Think
- Dataset de evaluacion: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.2-Think-Eval
- Guia de evaluacion: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.2-Think-Eval
- Kit de evaluacion (decision-index, commit fijado): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Modelo base: apus-ailab/APUS_Reflex2.2 (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
