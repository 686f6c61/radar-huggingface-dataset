# InternScience/Sage-A1.5-27B-Q4_K_M-GGUF

## Resumen

Sage-A1.5-27B es un modelo denso de 27.000 millones de parametros desarrollado por Shanghai AI Laboratory (InternScience) para tareas cientificas que requieren multiples pasos de investigacion, analisis y verificacion. Se construye sobre Qwen3.8-27B y la generacion anterior Sage-A1.5, y esta orientado a flujos agenticos: descompone una pregunta de investigacion en subtareas independientes, las delega en subagentes con ventanas de contexto propias y contrasta los hallazgos con la evidencia disponible.

La relevancia de esta publicacion concreta es que se trata de la cuantizacion Q4_K_M en formato GGUF del checkpoint original, publicada por el mismo autor (InternScience) dos dias despues del modelo base. Esto permite ejecutar el modelo en llama.cpp con pesos de aproximadamente 17,7 GB en disco, incluyendo inferencia de texto e imagen, sin necesidad de GPUs de centro de datos.

El modelo combina capacidades de vision, uso de herramientas, razonamiento agentico y generacion de codigo, con un modo de verificacion que le permite revisar su propio progreso y corregir el plan dentro del mismo turno. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3.8-27B); detalles finos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (esta publicacion); otras variantes no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, llama.cpp) |

## Arquitectura y entrenamiento

Sage-A1.5-27B es un modelo denso de 27,3 B de parametros que parte de Qwen3.8-27B y de la generacion previa Sage-A1.5. La model card no detalla el numero de capas, dimensiones de atencion ni el mecanismo exacto de atencion; lo que si se documenta es su orientacion agentica: orquestacion de subagentes con contextos independientes, modo de verificacion para revisar evidencia y revisar el plan, razonamiento agentico para descomponer tareas y adaptar el plan, y uso de herramientas mediante funciones proporcionadas por el usuario (buscadores, interpretes de codigo, APIs).

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detallan innovaciones de decodificacion o atencion. El informe tecnico referenciado (arXiv 2610.28578) es la fuente indicada por el autor para esos detalles.

Esta publicacion es unicamente la cuantizacion Q4_K_M del checkpoint original; los resultados de benchmarks que aparecen en la model card corresponden a Sage-A1.5-27B sin cuantizar.

## Capacidades

- Generacion de texto conversacional y de investigacion multi-paso.
- Vision: el modelo es un VLM y la model card incluye instrucciones para inferencia de imagen con llama.cpp.
- Razonamiento agentico: descomposicion de tareas, adaptacion del plan ante nuevos resultados.
- Orquestacion de subagentes: delegacion de preguntas independientes en paralelo, cada subagente con su propia ventana de contexto.
- Modo de verificacion: revision del progreso, comprobacion de evidencia y revision del enfoque dentro del mismo turno.
- Uso de herramientas y function calling: conexion con motores de busqueda, interpretes de codigo y APIs.
- Generacion de codigo, con tareas de ingenieria evaluadas en los benchmarks (DeepSWE, ALE-CLI, MLE-Lite).
- Seguimiento de instrucciones con multiples restricciones de alcance y formato (evaluado en IFBench).
- Descubrimiento cientifico abierto: conocimiento de dominio combinado con herramientas para explorar preguntas de investigacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Revision bibliografica automatizada: el modelo delega busquedas en subagentes con contextos separados, contrasta resultados entre fuentes y marca contradicciones antes de redactar la sintesis, lo que reduce el riesgo de mezclar evidencia de documentos distintos.
- Analisis de articulos cientificos con figuras: al ser un VLM cuantizado en GGUF, puede procesar PDFs convertidos a imagen y extraer datos de graficas y tablas en un portatil con GPU de consumo mediante llama.cpp.
- Asistente de laboratorio para tareas de ingenieria: los benchmarks de ingenieria (ALE-CLI, DeepSWE) y su capacidad de tool calling lo hacen adecuado para ejecutar scripts, interpretar resultados y proponer la siguiente iteracion experimental.
- Agente de busqueda profunda para inteligencia competitiva: con 85,6 en BrowseComp y soporte de herramientas de navegacion, puede rastrear informacion dispersa en la web y verificarla antes de emitir conclusiones.
- Generacion y depuracion de codigo en pipelines: puede integrarse como paso de revision en CI/CD, usando el modo de verificacion para comprobar sus propias propuestas contra los tests antes de devolver el parche.
- Analisis de datos con interprete de codigo: el modelo combina el interprete como herramienta con su razonamiento multi-paso para responder preguntas cuantitativas sobre un dataset y verificar los calculos intermedios.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (~17,7 GB) permite servir el modelo en una unica GPU de 24 GB, algo inviable con el checkpoint original en precision completa.

## Benchmarks y rendimiento

Los resultados corresponden a Sage-A1.5-27B sin cuantizar, segun indica la model card. No hay datos de rendimiento especificos para la version Q4_K_M.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | no disponible | no disponible | no disponible |
| MatTools | 59,1 | no disponible | 34,9 (derivado de +24,2) | no disponible | 53,2 (derivado de 5,9 de margen) | no disponible |
| MLE-Lite | 77,3 | no disponible | 65,9 (derivado de +11,4) | no disponible | no disponible | 77,3 |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | 59,0 (derivado de +21,0) | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | 10,0 (derivado de +33,4) | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | 12,0 (derivado de +64,0) | no disponible | no disponible | no disponible |
| HLE con herramientas | no disponible | no disponible | no disponible (+26,2) | no disponible | no disponible | no disponible |
| DeepSWE | no disponible | no disponible | no disponible (+18,9) | no disponible | no disponible | no disponible |
| ALE-CLI | no disponible | no disponible | no disponible (+10,2) | no disponible | no disponible | no disponible |

Notas de la model card: Sage-A1.5-27B lidera en MatTools con 59,1 puntos (5,9 por delante de GLM-5.3) y empata con GPT-5.6-sol en MLE-Lite con 77,3. Queda primero entre modelos comparables en 10 de los 18 benchmarks evaluados, y supera a los tres modelos de mayor escala en seis de ellos. Supera a Qwen3.8-27B en 16 de 18 benchmarks. La tabla completa de 18 benchmarks no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 17,7 GB solo para pesos; con overhead de contexto y KV cache, se recomienda partir de 20-24 GB para contextos moderados (la longitud de contexto no esta disponible, por lo que no puede acotarse la KV cache).
- GPU de centro de datos: A100 (40/80 GB), H100 (80 GB), L40S o similares, con amplio margen.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs de 24 GB como la RTX 3090; en tarjetas de 16 GB es necesario reducir contexto o usar cuantizaciones mas agresivas (no publicadas en este repo).
- Despliegue: llama.cpp (formato nativo de esta publicacion), con soporte de inferencia de texto e imagen segun la model card; Ollama y otros wrappers de GGUF son compatibles a nivel de formato; vLLM y TGI requeririan el checkpoint original o variantes con pesos safetensors (no disponibles en esta publicacion).
- Latencia y throughput: no disponibles; dependen de la GPU y de la implementacion, y el autor no publica cifras para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad en GGUF |
|---|---|---|---|---|---|
| Sage-A1.5-27B (Q4_K_M) | 27,3 B densos | No disponible | 93,2 GAIA, 85,6 BrowseComp, 77,3 MLE-Lite (checkpoint base) | Apache 2.0 | Si, este repo |
| Qwen3.8-27B | 27 B (aprox.) | No disponible | 87,4 GAIA, 80,3 BrowseComp, 65,9 MLE-Lite derivado | No disponible | No disponible en la informacion |
| Sage-A1.5 | No disponible | No disponible | 95,2 GAIA, 81,7 BrowseComp | No disponible | No disponible en la informacion |

Los modelos de mayor escala citados en la evaluacion (Kimi-K3, GLM-5.3, GPT-5.6-sol) no son comparables en tamano y, para los dos primeros, no se dispone de datos de parametros, licencia ni disponibilidad en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al checkpoint original sin cuantizar; la cuantizacion Q4_K_M introduce perdida de precision y sus efectos en tareas agenticas de razonamiento y vision no estan medidos en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineacion.
- Riesgo de alucinacion: presente en cualquier modelo generativo; el modo de verificacion y el contraste con evidencia lo mitigan parcialmente, pero no lo eliminan.
- Longitud de contexto no disponible, lo que impide planificar el consumo de KV cache y el coste de la orquestacion de subagentes en produccion.
- Idiomas soportados no disponibles; no hay garantia documentada de rendimiento fuera del ingles y el chino.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no impone restricciones de campo de uso, pero conviene revisar los terminos del modelo base (Qwen3.8-27B), cuya licencia no se detalla en esta informacion.
- La model card no documenta el mecanismo de subagentes ni las plantillas de prompt necesarias para activarlo; su reproducibilidad fuera del entorno del autor no esta garantizada.
- El soporte de vision desde GGUF depende de la version de llama.cpp y de los archivos de proyector multimodal, que no se detallan en la informacion proporcionada.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/InternScience/Sage-A1.5-27B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Generacion anterior: https://huggingface.co/InternScience/Sage-A1.5
- Informe tecnico: https://arxiv.org/abs/2610.28578
- Pagina del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- Repositorio GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-Q4_K_M-GGUF
