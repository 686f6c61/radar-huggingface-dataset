# kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF es una cuantizacion GGUF en formato ROCmFP4/MXFP4 del modelo NemoChonk Nano 95B A7B Uncensored de AtomicChat, a su vez una edicion experimental del NemoChonk Nano de Mistral AI. Lo publica el usuario kingjones777 dentro de su ecosistema de herramientas "Super Roc", orientadas a ejecutar modelos de lenguaje de gran tamano en hardware AMD con memoria unificada, en concreto el Ryzen AI Max+ 395 (arquitectura Strix Halo, gfx1151) con hasta 128 GiB de memoria. Se trata de un modelo de tipo mixture-of-experts con 98.492.739.727 parametros en total y un bloque de prediccion multi-token (MTP) embebido que permite decodificacion especulativa sin modelo borrador independiente.

El modelo esta pensado para chat de texto en local, con una ventana de contexto configurada de 65.536 tokens en la receta incluida y un perfil de razonamiento reducido ajustable via `reasoning_effort`. La variante "Uncensored" procede de una modificacion experimental de AtomicChat sobre proyecciones del modelo. El repositorio pesa 53,4 GB y los pesos ocupan 49,70 GiB, repartidos en dos ficheros GGUF que deben descargarse juntos.

Su relevancia radica en que demuestra inferencia de un MoE de cerca de 100.000 millones de parametros en una APU AMD de consumo con memoria unificada, alcanzando 2.601-2.614 tok/s de prefill sobre prompts de 16.384 y 32.768 tokens y 79,0 tok/s de generacion en modo greedy. No obstante, requiere un lector GGUF especifico (Super Roc 0.26.6 o superior), ya que los lectores GGUF genericos pueden rechazar estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) de tipo transformer con bloque de prediccion multi-token (MTP) embebido; detalles de capas y atencion no disponibles |
| Parametros totales | 98.492.739.727 (segun metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica configuracion A7B, pero no se detalla el numero exacto en la informacion disponible) |
| Longitud de contexto | 65.536 tokens (configurado en la receta incluida) |
| Tipos de cuantizacion | ROCmFP4 y MXFP4 (tipo GGUF 101 de Super Roc); conserva pesos de mayor precision donde aplica |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF dividido en dos partes (44.412.962.112 bytes y 8.953.957.568 bytes) |

## Arquitectura y entrenamiento

Arquitectura mixture-of-experts con cerca de 98.500 millones de parametros totales, publicada originalmente por Mistral AI como NemoChonk Nano 95B A7B Preview. La conversion de kingjones777 reconvierte la edicion de AtomicChat (que omitia el bloque de prediccion multi-token) anadiendo de nuevo ese bloque MTP a partir del modelo base de Mistral, lo que permite decodificacion especulativa con el preajuste suministrado para peticiones greedy, sin necesidad de un modelo borrador separado. Las peticiones con muestreo usan decodificacion estandar en la build probada.

No hay informacion disponible en la model card sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones adicionales de atencion o entrenamiento. La modificacion "Uncensored" corresponde a una edicion experimental de AtomicChat sobre las proyecciones del modelo, cuyos detalles tecnicos y de procedencia no se especifican. La cuantizacion ROCmFP4/MXFP4 es propia del ecosistema Super Roc y requiere un runtime compatible con el tipo 101 de GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en ventana de 65.536 tokens.
- Razonamiento explicito con control de esfuerzo (`reasoning_effort`), aunque la receta incluida fija esfuerzo bajo por defecto.
- Aritmetica, calculo de tiempos, logica, operaciones bit a bit, generacion de JSON, Python y SQLite, segun la bateria corta de nueve comprobaciones publicada por el autor.
- Traduccion, segun la misma bateria de comprobaciones.
- Decodificacion especulativa mediante bloque MTP embebido en peticiones greedy.
- Compatibilidad con API OpenAI (`/v1/chat/completions`) a traves del servidor `superroc serve`.
- Sin capacidades de vision: el runner de Super Roc no acepta imagenes y no se incluye proyector visual.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Chat local en un Ryzen AI Max+ 395: el modelo cabe en 128 GiB de memoria unificada y se sirve con `superroc serve` exponiendo una API compatible con OpenAI, lo que permite usar clientes existentes sin nube ni envio de datos a terceros.
- Procesamiento de documentos largos en local: con 65.536 tokens de contexto y prefill de 2.601-2.614 tok/s en prompts de 16k-32k, es viable resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Prototipado de asistentes conversacionales multi-turno: el contexto largo permite mantener historicos extensos y el control de `reasoning_effort` ajusta el coste de tokens de razonamiento segun la tarea.
- Generacion de codigo y consultas SQL en entornos privados: la bateria de comprobaciones del autor cubre Python y SQLite, y el perfil de esfuerzo bajo reduce el gasto de tokens de razonamiento antes de la respuesta final.
- Extraccion estructurada con salida JSON: util para pipelines internos que necesitan respuestas en formato estricto sin depender de servicios externos.
- Investigacion sobre cuantizacion de baja precision en hardware AMD: el repositorio sirve como referencia reproducible de ROCmFP4/MXFP4 y de decodificacion especulativa con MTP embebido (compatibilidad con RDNA 3, RDNA 3.5 y RDNA 4 en build de vista previa).
- Evaluacion de modelos sin filtros de seguridad: para estudios de comportamiento de rechazo y sesgos, con la advertencia de que el autor senala que el modelo puede seguir rechazando peticiones o generar material inseguro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente mediciones de velocidad y una bateria cualitativa de nueve comprobaciones cortas (aritmetica, tiempo, logica, JSON, Python, SQLite, traduccion y operacion bit a bit) resueltas correctamente con y sin drafting, con mensajes identicos entre modos. El propio autor advierte que esa muestra no establece precision general ni comportamiento de rechazo.

| Carga de trabajo | Mediana tok/s |
|---|---:|
| Prompt sin cache de 16.384 tokens | 2.614 |
| Prompt sin cache de 32.768 tokens | 2.601 |
| Razonamiento greedy en dos prompts de programacion | 79,0 |
| Razonamiento con muestreo en los mismos prompts | 74,2 |
| Prompt de 2.048 tokens (paquete inicial, perfil equilibrado) | 1.831 |
| Prompt de 8.192 tokens (paquete inicial, perfil equilibrado) | 1.817 |
| Generacion (paquete inicial, perfil equilibrado) | 44,36 |

Condiciones: Ryzen AI Max+ 395 (gfx1151), 128 GiB de memoria unificada, Linux, perfil de energia de rendimiento, Super Roc construido con ROCm 10.2, una sesion, medianas de tres ejecuciones. El prefill es frio y con drafting desactivado. El modelo original NemoChonk Nano midio 2.639 tok/s de prefill y 79,5 tok/s de generacion en las mismas condiciones.

## Requisitos de hardware

- VRAM/memoria: 49,70 GiB solo para los pesos, mas memoria de runtime y contexto; con contexto de 65.536 tokens el requisito total supera ampliamente los 50 GiB.
- Hardware de referencia: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, probado con Super Roc 0.26.6 y ROCm 10.2.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 adicional (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). Sin velocidades publicadas para esos chips.
- GPUs con menos memoria que el modelo pueden mantener algunas capas en memoria del sistema, con menor velocidad.
- GPU NVIDIA o Apple: no disponible; el formato ROCmFP4 tipo 101 es especifico de Super Roc.
- Despliegue: `superroc serve` con la receta `superroc-recipe.json` incluida; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y los lectores GGUF genericos pueden rechazar los pesos.
- Latencia y throughput: ver tabla de benchmarks (hasta 2.614 tok/s de prefill y 79,0 tok/s de generacion en una sesion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF (este) | 98.492.739.727 | 65.536 | GGUF ROCmFP4/MXFP4, 2 partes | mistral-5-ecosystem-open-weight-license | Incluye bloque MTP; requiere Super Roc 0.26.6+ |
| AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | no disponible | no disponible | GGUF | mistral-5-ecosystem-open-weight-license | Modelo base de esta conversion; omite el bloque de prediccion multi-token |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible | no disponible | no disponible | licencia de Mistral | Modelo original de Mistral; 2.639 tok/s de prefill y 79,5 tok/s de generacion en el mismo hardware |

No se dispone de datos de benchmarks que permitan comparar calidad con modelos de la misma categoria (por ejemplo, otros MoE abiertos de ~100.000 millones de parametros).

## Limitaciones y advertencias

- "Uncensored" es el nombre que AtomicChat da a una modificacion experimental: el modelo puede seguir rechazando peticiones, dar respuestas incorrectas o generar material inseguro. Deben revisarse las salidas antes de usarlas.
- Solo texto: el runner de Super Roc para NemoChonk no acepta imagenes y no se incluye proyector visual.
- Compatibilidad restringida: los pesos ROCmFP4 (tipo GGUF 101) necesitan Super Roc 0.26.6 o superior; lectores GGUF genericos pueden fallar. Dependencia fuerte de la build de Super Roc (ROCm 10.2) y del perfil de energia para alcanzar las velocidades publicadas.
- La receta por defecto fija esfuerzo de razonamiento bajo y 65.536 tokens de contexto, lo que puede limitar tareas que requieran razonamiento intensivo.
- Riesgo de alucinacion no evaluado: la unica evaluacion publicada son nueve comprobaciones cortas, sin medicion de precision general.
- Sesgos y comportamiento de rechazo no medidos en la informacion disponible.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Licencia "mistral-5-ecosystem-open-weight-license" (etiquetada como "other" en el Hub): deben revisarse los terminos exactos del fichero LICENSE.md antes de cualquier uso comercial.
- Despliegue en GPU AMD distintas de Strix Halo solo en vista previa y sin velocidades publicadas; con memoria insuficiente el rendimiento cae al descargar capas a memoria del sistema.
- El autor pide para la primera prueba verificar que la respuesta a "23 por 14 menos 29" contiene 293; los tokens de razonamiento pueden consumir parte del presupuesto de salida antes de la respuesta final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF
- Modelo fuente (AtomicChat): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF/blob/2d97c7fa3125be8cd9be881d815518bfcdbe8d71/LICENSE.md
- Repositorio de Super Roc: https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias sobre GPUs AMD: https://github.com/kingjones30/superroc/issues/4
