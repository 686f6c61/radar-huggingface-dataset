# kingjones777/Player-1-35B-A3B-SuperRoc-GGUF

## Resumen

Player-1-35B-A3B-SuperRoc-GGUF es una cuantizacion en formato GGUF del modelo yyyang/Player-1-35B-A3B, publicada por el usuario kingjones777. Se trata de un build con quantizacion ROCm-FP4 de 4 bits disenado especificamente para GPUs AMD, con enfasis en el chip Strix Halo (Ryzen AI Max+ 395, gfx1151), y pensado para ejecutarse con el motor de inferencia Super Roc, un fork de llama.cpp/ggml para hardware AMD.

El modelo base es multimodal (pipeline image-text-to-text), de arquitectura con mezcla de expertos segun su denominacion 35B-A3B (35.000 millones de parametros totales, aproximadamente 3.000 millones activos), e incluye un proyector visual separado en BF16. El repositorio pesa 19,7 GB y contiene el fichero cuantizado principal de 18,79 GB mas el `mmproj` de 0,9 GB.

Su relevancia radica en que proporciona un formato de 4 bits optimizado para GPUs AMD (ROCmFP4, 4,25 bits por peso) que permite cargar un modelo de 35B con ventana de contexto de 131.072 tokens en un chip con memoria unificada de 128 GB, con velocidades medidas de hasta 1.860 tok/s en preprocesado y 170 tok/s en generacion segun la longitud del prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas recurrentes y atencion (segun los tipos de tensor descritos en la model card; no se detalla la arquitectura completa del modelo base) |
| Parametros totales | Indicado por el nombre como 35B; el recuento de parametros no esta verificado |
| Parametros activos | Indicado por el nombre como A3B (aproximadamente 3B activos); sin verificar |
| Longitud de contexto | 131.072 tokens (contexto cargado segun la model card del build GGUF) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) en expertos, atencion, capas recurrentes y expertos compartidos; Q6_K en cabeza de salida y embeddings; FP32 en routers y algunas capas recurrentes; Q8_0 en otras capas recurrentes; media de 4,34 bits/peso; proyector visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas los `mmproj` en GGUF; el modelo base en safetensors y/o formatos originales) |

## Arquitectura y entrenamiento

El modelo base yyyang/Player-1-35B-A3B es un modelo multimodal de tipo mezcla de expertos (MoE), segun su nomenclatura de parametros (35B totales, ~3B activos). La model card del GGUF no proporciona detalles del entrenamiento del modelo base: no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. Tampoco se documenta la arquitectura completa (atencion, tipo de capas, ventana de contexto nativa).

La contribucion del build de kingjones777 es la cuantizacion ROCmFP4, un formato de 4 bits disenado para GPUs AMD que usa una escala por cada 32 pesos. La distribucion de precision es mixta: los tensores grandes (expertos, atencion, capas recurrentes, expertos compartidos) se guardan en ROCmFP4; la cabeza de salida y los embeddings en Q6_K; los routers y parte de las capas recurrentes permanecen en FP32 para preservar la precision en la seleccion de expertos; y otras capas recurrentes en Q8_0. El proyector visual se mantiene en BF16 para preservar la calidad de la vision.

El build usa un metodo de cuantizacion imatrix (importancia de los pesos) y la model card reporta que la perplejidad en un documento tecnico en ingles de 11.000 tokens, con contexto de 4096, es de 7,99, frente a 8,06 de un control no protegido del mismo modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de hasta 131.072 tokens.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector `mmproj` en BF16; la model card reporta "Vision: pass".
- Ejecucion de tool calling / function calling: en las pruebas del autor se obtuvo 7/8 en tool calls requeridos y 7/8 en modo automatico.
- Modo de razonamiento opcional ("thinking"), controlable por peticion mediante `chat_template_kwargs.enable_thinking`; la model card lo muestra desactivado en el comando de ejemplo.
- Generacion de codigo (medida la velocidad especifica en el benchmark del autor con dos prompts de codigo).
- Razonamiento multi-paso y uso como agente, dada la ventana de contexto y el soporte de tool calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en estaciones de trabajo con GPU AMD: carga el modelo y el proyector visual en memoria unificada (chip tipo Strix Halo con 128 GB) para tareas de descripcion de imagenes, VQA y chat sobre capturas o documentos escaneados, sin depender de la nube.
- Soporte a desarrolladores con contexto muy largo: con 131.072 tokens de ventana puede analizar repositorios, ficheros de configuracion y documentacion extensa en una sola pasada para responder preguntas o generar resumenes tecnicos.
- Asistente de programacion en IDE o CLI: la generacion de codigo medida a 71,3 tok/s en la placa del autor permite completar y revisar codigo con feedback de baja latencia, integrable en flujos locales de desarrollo.
- Agente automatizado con tool calling: el soporte de function calling (7/8 en pruebas) permite encadenar llamadas a herramientas en pipelines de automatizacion (busqueda, lectura de ficheros, ejecucion de comandos) ejecutandose completamente en local.
- Analisis de documentos tecnicos extensos: la perplejidad reportada de 7,99 en un documento tecnico de 11K tokens sugiere una calidad de modelado aceptable para resumen, extraccion de datos y respuestas sobre manuales o papers.
- Evaluacion y experimentation de quantizaciones para AMD: como build de referencia ROCmFP4 con imatrix, sirve a investigadores que quieren comparar calidad (perplejidad) y velocidad frente a otros formatos (Q4_0, Q6_K) en GPUs RDNA.
- Asistente de atencion tecnica con historial largo: la ventana de 131K tokens permite mantener conversaciones extendidas con tickets o logs completos sin truncados agresivos.

## Benchmarks y rendimiento

Datos medidos por el autor en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.3, una peticion a la vez, 2026-11-24:

| Metric | Value |
|---|---|
| Prompt tok/s (p1k) | 1771,2 |
| Prompt tok/s (p8k) | 1860,6 |
| Generation tok/s (p1k) | 71,5 |
| Generation tok/s (p8k) | 170,33 |
| Code generation tok/s | 71,3 (media de 2 prompts de codigo) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turn 2 (cached / prompt tokens) | 6961 / 6986 |
| Context loaded | 131.072 tokens |
| Vision | pass |
| Load time (s) | 2 |

| Metrica de calidad | Valor |
|---|---|
| Perplejidad en documento tecnico en ingles de 11K tokens (contexto 4096) | 7,99 |
| Perplejidad control STRIX_LEAN no protegido (mismo modelo) | 8,06 |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria necesaria: ~18,79 GB para el fichero GGUF principal + ~0,9 GB para el proyector visual; ~19,7 GB totales en disco. Con capas en memoria del sistema es posible ejecutar en GPUs con menos memoria, a menor velocidad.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151, 128 GB) es el objetivo principal. Preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- Cabe en consumer GPU: no con memoria dedicada estandar de 24 GB (p. ej. RTX 4090) sin descarga a memoria del sistema; si cabe en GPUs AMD con memoria unificada de 32 GB o mas, y en Strix Halo de 128 GB.
- Opciones de despliegue: Super Roc (`superroc serve ...`), Lemonade (`lemonade pull kingjones777/Player-1-35B-A3B-SuperRoc-GGUF`), y servidores basados en llama.cpp/ggml (el proyecto deriva de llama.cpp); tecnicamente puede servir con cualquier frontend compatible con GGUF, aunque ROCmFP4 puede no ser reconocido por otros backends (la model card advierte de que Hugging Face aun no reconoce esos tipos de tensor).
- Latencia y throughput: 2 s de carga; 1.771–1.860 tok/s en prompt; 71–170 tok/s en generacion segun longitud del prompt; 69,6K de tokens cacheados frente a 69,8K en la segunda vuelta de prompt cache. No se publican velocidades para RDNA 3/4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Player-1-35B-A3B-SuperRoc-GGUF (este) | 35B totales / ~3B activos (sin verificar) | 131.072 | Apache 2.0 | Hugging Face, Motor Super Roc / Lemonade | Cuantizacion ROCmFP4 optimizada para AMD; multimodal |
| yyyang/Player-1-35B-A3B (base) | 35B totales / ~3B activos | No disponible en esta ficha | Apache 2.0 (heredada) | Hugging Face | Pesos originales sin cuantizar; sin detalles de arquitectura en la info disponible |
| No disponible | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El formato ROCmFP4 es especifico de GPUs AMD y no es reconocido por todas las herramientas; la model card advierte de que Hugging Face no reconoce esos tipos de tensor y puede mostrar una precision incorrecta.
- Las velocidades publicadas estan medidas exclusivamente en Strix Halo (gfx1151); no hay datos de rendimiento para RDNA 3/3.5/4, donde el soporte esta en preview.
- La cuantizacion de 4 bits introduce perdida de precision frente al modelo base; la perplejidad medida (7,99) es indicativa de esa degradacion, pero no se comparan benchmarks de tareas.
- El recuento de parametros (35B / A3B) proviene del nombre del modelo y no esta verificado; no se deben inferir requisitos de VRAM a partir de el.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en contextos largos o con documentos ambiguos; no hay datos publicados de tasas de alucinacion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia (tambien Apache 2.0 segun los metadatos); verificar condiciones de atribucion al distribuir derivados.
- El modo "thinking" esta desactivado por defecto en el comando de ejemplo; debe activarse explicitamente por peticion.
- El proyecto Super Roc y el formato ROCmFP4 son relativamente recientes (release 0.20.3); conviene validar el comportamiento en produccion.
- No hay reporte de calidad en tareas de vision mas alla de "pass".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Player-1-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/yyyang/Player-1-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build preview AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Issue de pruebas en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
