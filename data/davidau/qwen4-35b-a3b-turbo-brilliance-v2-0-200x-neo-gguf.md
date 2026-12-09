# DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF es una cuantizacion GGUF publicada por DavidAU sobre el modelo base Qwen/Qwen4-35B-A3B, un Mixture of Experts de Qwen con 56.376.690.560 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El autor anade una capa de prompts y modos de sistema denominada Turbo Brilliance 2.0, que estructura la interaccion en 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento xhigh, ademas de una coleccion de "AI Constructs" (agentes especializados en brainstorming, negocio, docencia, codigo, etc.).

El modelo resuelve el problema de desplegar un MoE grande en hardware de consumo mediante cuantizaciones GSQ-RCO y NEO con un tensor "ngram" separado que se puede descargar a RAM o SSD, de modo que los pesos activos caben en GPU. Segun el autor, un Q4_K_M ocupa unos 22 GB en GPU y 14 GB en RAM/SSD, lo que permite ejecutarlo en una tarjeta de 24 GB con contexto de 100k tokens en BF16 (unos 23,3 GB de VRAM estimados). Es relevante ahora porque combina una ventana de contexto de hasta 1 millon de tokens con un pipeline multimodal image-text-to-text y soporte de tool calling, todo bajo licencia Apache 2.0.

La ficha se centra en el artefacto publicado (los GGUF y sus modos), no en el modelo base original, del que no se aportan datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, familia Qwen4 (qwen4_moe) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B; valor no confirmado en la informacion disponible) |
| Longitud de contexto | hasta 1.000.000 tokens (maximo del modelo); minimo recomendado de 32.000, sugerido 100.000+ |
| Tipos de cuantizacion | GSQ-RCO (4 variantes, incluye IQ2_S, IQ4_XS, Q4_K_M, Q6, Q8), NEO, y ficheros "hotswap" q4_0, q5_0, Q8_0 y BF16 para el tensor ngram |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos ficheros por cuantizacion; fichero mmproj separado para imagen) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Qwen4 con 56.376 millones de parametros totales y unos 3.000 millones activos por token. La publicacion de DavidAU no reentrena el modelo: aplica cuantizacion GGUF con un esquema propio (GSQ-RCO, descrito como "post GGUF tuned", y NEO) y separa el tensor de embeddings o ngram en un segundo fichero que se carga en RAM o SSD, lo que reduce la VRAM necesaria para los pesos en GPU. Esta separacion permite "hot swap" del tensor ngram entre variantes q4_0, q5_0, Q8_0 y BF16 para ajustar calidad frente a consumo de memoria.

La innovacion principal del artefacto no es arquitectonica sino de orquestacion: la capa Turbo Brilliance 2.0 inyecta modos de sistema (instruct, razonamiento bajo, alto y xhigh) que se activan mediante etiquetas en el prompt o mediante la API, y expone un comando "help" en el chat que despliega la lista de modos y la configuracion recomendada. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto de hasta 1 millon de tokens.
- Razonamiento en cuatro niveles seleccionables (off, low, high, xhigh) mediante etiquetas de prompt o API.
- Procesamiento de imagen y texto (pipeline image-text-to-text) cargando el fichero mmproj junto al GGUF.
- Tool calling y function calling, con temperatura recomendada de 0,6 a 0,7 y cuantizaciones minimas Q6 o Q8.
- Uso como agente en flujos multi-paso, con "AI Constructs" especializados (Agent, Coder, Brainstorm, Universal Teacher, Brainstorm Business).
- Generacion de codigo y asistencia a programacion a traves del construct Coder y de los modos de razonamiento alto.
- Escritura creativa, ficcion, roleplaying y generacion por generos, segun los tags del autor.
- Capacidades multilingues en 16 idiomas, incluidos espanol, arabe, chino, japones, coreano, hindi e indonesio.
- Modo "thinking" mediante etiquetas think gestionadas por la capa Turbo Brilliance.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno largas apoyandose en contextos de 100k tokens o mas, con modos de razonamiento medio para respuestas coherentes y tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: el construct Coder y el soporte de function calling permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores, usando cuantizaciones Q6 o Q8 para preservar precision.
- Agente autonomo de investigacion: los construct Agent y los modos xhigh permiten cadenas de razonamiento multi-paso con llamadas a herramientas, adecuado para tareas de recopilacion y sintesis de informacion.
- Analisis de documentos extensos: con contexto de hasta 1 millon de tokens puede procesar manuales, expedientes o bases de codigo completas en una sola pasada, sin fragmentacion.
- Docencia y generacion de material formativo: el construct Universal Teacher esta pensado para explicar conceptos, generar ejercicios y adaptar el nivel, con modos de razonamiento alto para temas tecnicos.
- Asistente creativo y de escritura: los modos instruct y los constructs de brainstorming permiten generar ficcion, guiones y variaciones estilisticas por genero, con control de temperatura entre 0,5 y 1.
- Procesamiento multimodal de imagenes: con el fichero mmproj cargado puede describir, clasificar o extraer informacion de imagenes en flujos de documentacion o soporte tecnico.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: la separacion del tensor ngram en RAM/SSD hace viable ejecutar un MoE de 56B en hardware de consumo para prototipado y uso interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona la existencia de "benches" para GSQ-RCO y para Qwen4-35B-A3B en la model card, pero no se incluyen cifras en el material proporcionado. Los unicos datos de rendimiento citados son de velocidad: entre 170 y 195 tokens por segundo en una RTX 5090 con cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa unos 22 GB en GPU y 14 GB en RAM/SSD; con contexto de 100k tokens en BF16 sin comprimir, unos 23,3 GB de VRAM totales.
- IQ2_S cabe en una tarjeta de 16 GB de VRAM con el mismo esquema de offload y contexto de 50k a 100k tokens.
- GPU recomendadas: RTX 5090 (170-195 T/s con Q4_K_M), RTX 4090 y GPUs de 24 GB para Q4_K_M; GPUs de 16 GB para IQ2_S.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o 24 GB segun cuantizacion, siempre que se acepte el offload del tensor ngram a RAM/SSD.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio, Unsloth Studio y cualquier frontend compatible con GGUF; se requiere una version actualizada de llama.cpp.
- Configuracion sugerida por el autor: temperatura 0,5-1, repetition penalty desactivada, top-k 64, min-p 0,05, top-p 0,95, sin cache, y descarga del fichero mmproj para entrada de imagen.
- Latencia y throughput: solo se documenta el rango de 170-195 T/s en RTX 5090 con Q4_K_M; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO (este) | 56,4B (MoE, ~3B activos) | hasta 1M tokens | Apache 2.0 | GGUF | Capa de modos y constructs anadida por DavidAU; offload de ngram |
| Qwen/Qwen4-35B-A3B (base) | 56,4B (MoE, ~3B activos) | hasta 1M tokens | Apache 2.0 | safetensors y otras | Modelo original sin capa Turbo Brilliance; pesos completos |
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO | no disponible en la informacion proporcionada | no disponible | no disponible | GGUF | Referenciado por el autor como guia de uso de Turbo Brilliance |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La capa Turbo Brilliance es una construccion de prompts del autor, no un reentrenamiento; su comportamiento depende de que el modelo base respete las etiquetas y del frontend utilizado.
- El autor advierte de que los "AI Constructs" grandes, como el Agent "007", pueden reducir la velocidad de generacion.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible; el uso de modos xhigh no garantiza correccion factual.
- El offload del tensor ngram a RAM/SSD introduce dependencia del ancho de banda de disco y memoria del sistema, con posible impacto en latencia.
- Se requiere una version reciente de llama.cpp; versiones antiguas pueden fallar al cargar los GGUF de dos ficheros.
- El contexto maximo de 1 millon de tokens es teorico; el autor recomienda al menos 32k y sugiere 100k+ para casos complejos, con consumo de VRAM creciente.
- No se documentan sesgos especificos del modelo base ni del ajuste; la cobertura linguistica de 16 idiomas no implica calidad homogenea.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento de los modos ni sobre los constructs.
- El repositorio ocupa 346 GB y esta en actualizacion segun el propio autor, por lo que pueden aparecer cambios en ficheros e instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- Preguntas frecuentes y soporte: https://huggingface.co/DavidAU/support
- Guia de uso de Turbo Brilliance (modelo de referencia): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Apoyo al autor: https://buymeacoffee.com/davidbelton
