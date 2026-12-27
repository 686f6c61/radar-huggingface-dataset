# kingjones777/Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF es una cuantizacion GGUF de 4 bits publicada por el usuario kingjones777 a partir del modelo base issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer, una variante de Qwen3.5-4B con tokenizador optimizado para kazajo. El repositorio no contiene un modelo nuevo entrenado desde cero, sino una conversion a formato ROCm-FP4 destinada al motor de inferencia local Super Roc y a las GPU AMD Strix Halo (Ryzen AI Max+ 395, gfx1151).

El paquete declara 4.246.383.616 parametros en metadatos del Hub y un unico archivo GGUF de 2.468.916.448 bytes (2.46 GB), con una precision media de 4.63 bits por peso. La model card documenta metricas de rendimiento medidas en un Ryzen AI Max+ 395 con 128 GB de memoria: 3.198,9 tok/s de procesamiento de prompt (p1k), 3.262,9 tok/s (p8k) y 66,45 tok/s de generacion (p1k) frente a 96,67 tok/s (p8k), con 131.072 tokens de contexto cargados.

Su relevancia es practica: permite ejecutar un modelo conversacional de 4B con contexto de 128K en hardware AMD de gama integrada, con cuantizacion mixta 4/6 bits y soporte de tool calling (7/8 llamadas correctas en modo required, 6/8 en auto). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.246.383.616 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion de Super Roc) |
| Tipos de cuantizacion | GGUF mixto: ROCmFP4 (4,25 bits/peso) en capas feed-forward, atencion y recurrentes; Q6_K (6,56 bits/peso) en embedding de entrada; Q8_0 (8,5 bits/peso) en capas recurrentes; FP32 en normas y escalas. Media: 4,63 bits/peso |
| Idiomas soportados | no disponible (el nombre indica tokenizador optimizado para kazajo; la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo: Qwen3.5-4B-Kazakh-OptimizedTokenizer-Q4_0-ROCmFP4-FAST-imatrix.gguf) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base: la model card de esta cuantizacion no especifica si Qwen3.5-4B emplea transformer denso, arquitectura hibrida o componentes recurrentes. La tabla de precision del autor menciona "capas recurrentes" almacenadas en Q8_0 y FP32, lo que sugiere la presencia de componentes recurrentes en el modelo base, aunque no se detalla su naturaleza ni su proporcion.

Respecto al entrenamiento, no hay datos disponibles sobre volumen de tokens, composicion del dataset, ni si hubo RLHF o DPO. La unica informacion tecnica del paquete se refiere al proceso de cuantizacion: el archivo se genero con ROCmFP4, un formato de 4 bits disenado para GPU AMD con una escala por cada 32 pesos, combinado con capas selectivas en Q6_K, Q8_0 y FP32. El autor indica que la etiqueta de precision del Hub puede no coincidir con la real porque Hugging Face no reconoce aun esos tipos de tensor. El sufijo "imatrix" indica cuantizacion guiada por matriz de importancia.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Modo de razonamiento activable por peticion mediante chat_template_kwargs.enable_thinking; la orden de ejemplo lo desactiva con --think off.
- Tool calling / function calling: la model card reporta 7/8 llamadas correctas en modo requerido y 6/8 en modo automatico.
- Contexto largo de hasta 131.072 tokens, con cache de prompt (6.961 de 6.986 tokens reutilizados en el segundo turno).
- Generacion de codigo medida (67,1 tok/s de media en dos prompts de codigo).
- Tokenizador optimizado para kazajo segun el nombre del modelo base; no se detallan capacidades multilingues adicionales.
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla del tool calling.

## Casos de uso

- Asistente conversacional local en kazajo y otras lenguas: el tokenizador optimizado para kazajo reduce el coste de tokenizacion en ese idioma y el modelo cabe en 2,46 GB, lo que permite ejecutarlo en un portatil o mini-PC AMD.
- Procesamiento de documentos tecnicos extensos: con 131.072 tokens de contexto y cache de prompt, encaja en tareas de resumen y preguntas sobre manuales largos; el autor midio una perplejidad de 9,29 sobre un documento tecnico en ingles de 11.000 tokens.
- Automatizacion de agentes con herramientas: el soporte de tool calling (7/8 en modo requerido) permite conectar el modelo a funciones locales como busqueda, ejecucion de comandos o consultas a bases de datos en un entorno sin nube.
- Copiloto de codigo en IDE sobre Strix Halo: con 67,1 tok/s de generacion de codigo y 3.198 tok/s de preprocesado, es viable para autocompletado y generacion de funciones en local.
- Atencion al cliente en varios turnos: la reutilizacion de cache de prompt (mas del 99% en el turno 2 del ejemplo) abarata las conversaciones largas con historial estable.
- Backend compatible con OpenAI: el tag endpoints_compatible y la orden "superroc serve" con --served-model-name permiten sustituir llamadas a una API remota por este modelo en pruebas de integracion y desarrollo.
- Inferencia en GPU AMD de gama de escritorio: la model card indica un build de vista previa para RDNA 3, RDNA 3.5 y RDNA 4 (gfx1100-gfx1201), aunque sin velocidades publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son de inferencia y calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Perplejidad (documento tecnico ingles de 11K tokens, contexto 4096) | 9,29 (Q4_K_M de referencia del mismo modelo: 9,11) |
| Prompt tok/s (p1k) | 3.198,9 |
| Prompt tok/s (p8k) | 3.262,9 |
| Generacion tok/s (p1k) | 66,45 |
| Generacion tok/s (p8k) | 96,67 |
| Generacion de codigo tok/s | 67,1 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 6/8 |
| Cache de prompt, turno 2 (cached / prompt) | 6.961 / 6.986 tokens |
| Tiempo de carga | 2 s |
| Drafter (decodificacion especulativa) | desactivado |

Medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3, una peticion a la vez, el 2026-11-24. No se reportan velocidades para otras GPU AMD ni para NVIDIA.

## Requisitos de hardware

- VRAM estimada: 2,46 GB para los pesos en ROCmFP4 mas el espacio de la cache KV; el ejemplo carga 131.072 tokens de contexto, cuyo consumo de cache no se detalla.
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151), chip para el que Super Roc esta optimizado.
- Vista previa en otras GPU AMD: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), a traves de "AMD Preview 1"; sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener capas en memoria del sistema con menor velocidad.
- No se confirma ejecucion en GPU NVIDIA ni el uso con llama.cpp estandar: el formato ROCmFP4 es propio del motor Super Roc, aunque este se basa en llama.cpp/ggml.
- Opciones de despliegue: servidor local con "superroc serve" en el puerto 8080 y cliente Lemonade (configuracion previa de llamacpp.rocm_bin hacia /opt/superroc/lemonade).
- Latencia y throughput: los valores de la tabla de benchmarks anteriores, medidos con una sola peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF (este) | 4,25B | 131.072 tokens (cargado) | ROCmFP4 mixto, 4,63 bits/peso, 2,46 GB | 66,45-96,67 tok/s generacion en Strix Halo; perplejidad 9,29 | Apache 2.0 |
| issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer (base sin cuantizar) | no disponible | no disponible | pesos originales | no disponible | no disponible en la informacion | 
| Q4_K_M del mismo modelo (referencia del autor) | 4,25B | no disponible | Q4_K_M | perplejidad 9,11 | Apache 2.0 |

No se dispone de datos de otros modelos comparables de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ROCmFP4 esta pensada para GPU AMD y depende del motor Super Roc; Hugging Face no reconoce los tipos de tensor, por lo que la etiqueta de precision del Hub puede inducir a error.
- La perplejidad de esta cuantizacion (9,29) es ligeramente peor que la de un Q4_K_M estandar del mismo modelo (9,11) en el documento de prueba publicado.
- El rendimiento de tool calling no es perfecto: 1 de 8 llamadas fallo en modo requerido y 2 de 8 en modo automatico.
- Las velocidades publicadas corresponden exclusivamente a un Ryzen AI Max+ 395 con 128 GB y una sola peticion; no hay datos de concurrencia, de otras GPU AMD ni de NVIDIA.
- La arquitectura, el entrenamiento, los idiomas y los sesgos del modelo base no estan documentados en esta ficha; no se puede verificar el comportamiento fuera del kazajo y el ingles.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de veracidad ni de seguridad publicadas.
- Aunque la licencia declarada es Apache 2.0, debe verificarse la licencia y las condiciones del modelo base issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer antes de uso comercial, ya que la informacion disponible no las detalla.
- El repo tiene 0 likes y 626 descargas: es una publicacion reciente (creada el 2026-11-24) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Kazakh-OptimizedTokenizer-SuperRoc-GGUF
- Modelo base: https://huggingface.co/issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
