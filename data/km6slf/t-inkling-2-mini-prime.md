# km6slf/T-Inkling-2-Mini-Prime

## Resumen

T-Inkling 2 Mini Prime es una reconstruccion ternaria del modelo multimodal Inkling 2 Mini Prime, publicada por el usuario km6slf en formato GGUF para llama.cpp. El modelo combina dos releases previos con licencia Apache 2.0: T-Inkling2-Mini de TernaryNet, que almacena los pesos de los expertos como valores ternarios densos (T3_1) y de cinco niveles (P5_1), e Inkling 2 Mini Prime de nokeep, un fine-tune LoRA de Inkling 2 Mini cuyo adaptador de atencion se ha fusionado en el modelo ternario. El resultado es un fichero de 8,01 GB que cabe en una unica GPU de consumo de 16 GB y que, segun el autor, alcanza unos 89 tokens/s en una RTX 5060 Ti 16 GB.

La relevancia de esta ficha radica en que demuestra que una cuantizacion ternaria agresiva de un modelo MoE de aproximadamente 26.000 millones de parametros totales puede mantener un rendimiento cercano al de la version Q4_K_M (17,8 GB) en tareas de razonamiento, codigo, instrucciones y uso de herramientas. La version 1.1, publicada el 17 de diciembre de 2026, anade destilacion desde Prime sobre escalas de expertos, ganancias de normalizacion y atencion, manteniendo los codigos ternarios sin cambios, y activa por defecto decodificacion especulativa por n-gramas y la opcion LoopCD en las capas de bucle.

El modelo se distribuye como GGUF con pipeline image-text-to-text, lo que implica soporte de vision mediante un adaptador de imagen separado (mmproj-Inkling-2-Mini-Q8_0.gguf, 346 MB). No se dispone de informacion sobre los idiomas soportados ni sobre la longitud exacta de contexto en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con pesos de expertos en ternario denso (T3_1) y cinco niveles (P5_1), con capas de bucle (LoopCD) |
| Parametros totales | 26.072.434.176 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona pruebas con limite de salida de 32K y 64K, no la ventana de contexto del modelo) |
| Tipos de cuantizacion | Ternario denso (T3_1) y cinco niveles (P5_1) para pesos de expertos; GGUF de 8,01 GB; adaptador de imagen en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador de imagen GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini, un transformer de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales. TernaryNet convirtio los pesos de los expertos a representaciones ternarias densas (T3_1) y de cinco niveles (P5_1), reduciendo el tamano del fichero a 8,01 GB. Sobre esa base, km6slf fusiono la parte de atencion del adaptador LoRA de Inkling 2 Mini Prime (nokeep) en el modelo ternario.

En la version 1.1 se aplico destilacion desde Prime: las escalas de expertos, las ganancias de normalizacion y la atencion se entrenaron para igualar las respuestas de Prime, dejando los codigos ternarios sin cambios. El release conserva el 60% de ese cambio mediante una mezcla en el espacio de pesos, que segun el autor puntuo mejor que el cambio completo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Como innovaciones tecnicas destacables, el modelo incluye LoopCD (opcion de decodificacion de las capas de bucle, activada por defecto en el fichero de release) y decodificacion especulativa por n-gramas activada por defecto en la imagen Docker y los scripts de ejecucion, que acelera textos repetitivos como ediciones de codigo, JSON y llamadas a herramientas sin alterar la salida.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento extendido (etiquetas think) que el autor recomienda ampliar a 64K de limite de salida para tareas como GPQA.
- Generacion y edicion de codigo, evaluada con LiveCodeBench v6.
- Matematicas y resolucion de problemas, evaluada con AIME 2026.
- Vision: el modelo responde a entradas de imagen mediante el adaptador Inkling 2 Mini mmproj; el autor verifico 15 preguntas con graficos, texto impreso y formas.
- Soporte de tool calling y function calling, evaluado con BFCL v4.
- Soporte de agentes y tareas multi-paso, evaluado con tau2-bench y un benchmark privado de habilidades de agente con arneses estilo OpenClaw y Freehand.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa por n-gramas y LoopCD para acelerar inferencia en textos repetitivos.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con soporte de tool calling (79,5% en BFCL v4) y puede integrarse en flujos de resolucion de incidencias con llamadas a APIs de backend. Su tamano de 8 GB permite desplegarlo en una sola GPU de 16 GB.
- Generacion de codigo en produccion: con 78,0 en LiveCodeBench v6 y decodificacion especulativa por n-gramas activada por defecto, es adecuado para edicion de codigo y generacion de parches en pipelines de CI/CD, donde la aceleracion en texto repetitivo reduce la latencia.
- Agentes autonomos y automatizacion de tareas: con 92,0 en tau2-bench y 93-100 en el benchmark privado de habilidades de agente, el modelo puede orquestar herramientas y ejecutar tareas multi-paso en entornos controlados.
- Analisis de documentos con imagenes: el adaptador de vision permite extraer informacion de graficos, capturas y texto impreso, util para revision de facturas, informes o formularios escaneados.
- Razonamiento matematico asistido: con 83,3 en AIME 2026 y modo de razonamiento extendido, sirve para tutoria o verificacion de problemas matematicos, aceptando una ligera perdida frente a Prime a cambio de un 55% menos de espacio en disco.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en una RTX 5060 Ti 16 GB (o 12 GB con 64K de salida, u 8 GB con capas de expertos en RAM) y ofrecer unos 89 tokens/s, es viable para prototipado local, asistentes personales y entornos de desarrollo sin acceso a clusters.
- Evaluacion comparativa de cuantizacion ternaria: investigadores pueden usar este modelo como referencia para estudiar la perdida de rendimiento al pasar de Q4_K_M (17,8 GB) a ternario (8,0 GB) en tareas de razonamiento, codigo e instrucciones.

## Benchmarks y rendimiento

Resultados publicados por el autor con el mismo arnes, ajustes, preguntas y semilla para cada modelo (temperatura 0,6, top-p 1,0, limite de salida de 32K, una muestra por pregunta):

| Modelo | Tamano | GPQA Diamond | MMLU-Pro | IFEval | AIME 2026 | LiveCodeBench v6 |
|---|---|---|---|---|---|---|
| Inkling 2 Mini Prime (Q4_K_M) | 17,8 GB | 84,0 | 80,0 | 90,0 | 86,7 | 76,0 |
| T-Inkling 2 Mini Prime v1.1 + LoopCD | 8,0 GB | 84,0 | 81,4 | 93,3 | 83,3 | 78,0 |
| T-Inkling 2 Mini Prime v1.0 + LoopCD | 8,0 GB | 80,0 | 81,0 | 90,0 | 86,7 | 76,0 |
| v1.0, LoopCD off | 8,0 GB | 75,0 | 75,7 | no disponible | no disponible | no disponible |
| v1.0 + LoopCD, 64K cap | 8,0 GB | 85,0 | 77,1 | no disponible | no disponible | no disponible |

Otros resultados reportados:

| Benchmark | T-Inkling 2 Mini Prime v1.1 | Inkling 2 Mini Prime Q4_K_M |
|---|---|---|
| MMLU (1.995 preguntas) | 88,5% | 89,5% (publicado a precision completa: 89,0%) |
| BFCL v4 tool calling (556) | 79,5% | 77,2% |
| tau2-bench agent tasks (100) | 92,0% | 91,0% |
| Benchmark privado de habilidades de agente, arnes estilo OpenClaw (105 ejecuciones) | 93 | 96 |
| Mismo benchmark, arnes Freehand (105 ejecuciones) | 100 | 97 |

El autor advierte que los tamanos de muestra son pequenos (GPQA 100 preguntas, MMLU-Pro 210, IFEval 270, AIME 30, LCB 50) y que cada puntuacion tiene una incertidumbre de aproximadamente ±3-8 puntos, por lo que las diferencias de 1-3 puntos deben leerse como ruido. El limite de salida de 64K mejora GPQA (donde el modelo ternario razona mas tiempo que Prime) pero no MMLU-Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB con el fichero GGUF de 8,01 GB; 12 GB para limite de salida de 64K; 8 GB con capas de expertos en RAM.
- GPU recomendadas: una RTX 5060 Ti 16 GB (unos 89 tokens/s segun el autor); el modelo cabe en una unica GPU de consumo de 16 GB. Prime Q4_K_M requeria dos tarjetas en las pruebas del autor (16 + 12 GB).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (RTX 5060 Ti 16 GB) y, con capas de expertos en RAM, en 8 GB.
- Opciones de despliegue: llama.cpp, imagen Docker del repositorio de GitHub, scripts de ejecucion y un launcher que descarga el modelo y un servidor precompilado y lo arranca con un solo comando. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 89 tokens/s en una RTX 5060 Ti 16 GB; la decodificacion especulativa por n-gramas acelera textos repetitivos (ediciones de codigo, JSON, llamadas a herramientas) sin cambiar la salida.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento (media de cinco benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling 2 Mini Prime v1.1 | 26.072.434.176 | no disponible | 84,0 | Apache 2.0 | GGUF en Hugging Face, 8,0 GB |
| Inkling 2 Mini Prime Q4_K_M | no disponible | no disponible | 83,3 | Apache 2.0 | GGUF en Hugging Face, 17,8 GB |
| T-Inkling2-Mini (TernaryNet) | no disponible | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Inkling 2 Mini Prime (nokeep, LoRA) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa disponible es con Inkling 2 Mini Prime en Q4_K_M: T-Inkling 2 Mini Prime v1.1 ocupa menos de la mitad de espacio (8,0 GB frente a 17,8 GB), requiere una sola GPU de 16 GB frente a dos tarjetas (16 + 12 GB), y obtiene una media de 84,0 frente a 83,3 en los cinco benchmarks. Esta por delante en MMLU-Pro, IFEval, LiveCodeBench v6, BFCL y tau2-bench, iguala en GPQA Diamond y queda por detras en AIME 2026 (83,3 frente a 86,7) y en MMLU (88,5% frente a 89,5%). No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; el autor advierte de que las diferencias de 1-3 puntos en los benchmarks estan dentro del ruido estadistico por los tamanos de muestra reducidos.
- Limitaciones de contexto o idioma: no se dispone de la longitud de contexto oficial ni de la lista de idiomas soportados. El autor observa que el modelo ternario razona mas tiempo que Prime en GPQA, por lo que un limite de salida de 32K puede ser insuficiente en tareas de razonamiento extenso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de dos releases Apache 2.0 (TernaryNet/T-Inkling2-Mini-GGUF y nokeepai/Inkling-2-Mini-Prime) cuyas condiciones deben respetarse.
- Caveats para produccion: el autor solo ha probado en Linux con GPU NVIDIA; las instrucciones para Windows y Docker estan en el repositorio de GitHub pero los pasos de Windows no han sido probados. La version 1.0 sigue disponible bajo la etiqueta v1.0. El soporte de vision depende de un adaptador de imagen separado (mmproj-Inkling-2-Mini-Q8_0.gguf) y se verifico con una prueba pequena de 15 preguntas. El rendimiento en el benchmark privado de habilidades de agente con arnes estilo OpenClaw fue inferior al de Prime (93 frente a 96).

## Enlaces

- Hugging Face: https://huggingface.co/km6slf/T-Inkling-2-Mini-Prime
- Repositorio GitHub: https://github.com/km6slf/T-Inkling-2-Mini-Prime
- Documentacion de construccion: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/HOW-IT-WAS-BUILT.md
- Benchmarks y prueba de vision: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/BENCHMARKS.md
- Modelo base ternario: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Arnes Freehand: https://github.com/microsoft/FreeHand
- Comunidad en Discord: https://discord.gg/weAmrTWFkW
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
