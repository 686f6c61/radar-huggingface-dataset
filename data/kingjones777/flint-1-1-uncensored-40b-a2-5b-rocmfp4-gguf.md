# kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 1.1 Uncensored 40B-A2.5B es una cuantizacion GGUF en formato ROCmFP4 del modelo base RecursiveSI/flint-v1.1, publicada por el usuario kingjones777. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 39.785.299.488 parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun indica su denominacion 40B-A2.5B. La cuantizacion esta optimizada especificamente para GPUs AMD, en particular el chip Strix Halo (Ryzen AI Max+ 395, gfx1151), y emplea un formato de 4 bits propio de ROCm con dos escalas por cada 32 pesos.

El modelo incorpora una edicion de "uncensoring" mediante eliminacion de la direccion de rechazo (abliteration) derivada del adaptador experimental de AtomicChat/Flint-v1.1-Uncensored-GGUF, fusionada con fuerza 1.0. Es relevante ahora porque permite ejecutar un modelo MoE de casi 40.000 millones de parametros en hardware de consumo AMD con 128 GB de memoria unificada, alcanzando velocidades medidas de 3.271,9 tok/s en procesamiento de prompt y 85,1 tok/s en generacion.

El proyecto se orienta a cargas de trabajo de programacion y agentes, con soporte para decodificacion especulativa mediante un drafter DFlash2 y una ventana de contexto configurable de hasta 65.536 tokens en el motor Super Roc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer |
| Parametros totales | 39.785.299.488 |
| Parametros activos | Aproximadamente 2.500 millones (segun la denominacion A2.5B) |
| Longitud de contexto | Hasta 65.536 tokens (configurado con `--context 65536` en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (4.5 bits por peso, doble escala cada 32 pesos) para expertos; Q8_0 (8.5 bits) para atencion, head de salida, embedding de entrada, expertos compartidos y capas 0-1; FP32 (32 bits) para routers; media de 4,71 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Flint-1.1-Uncensored-40B-A2.5B-Q4_0-ROCmFP4-COHERENT-PAS.gguf`, 23,43 GB) |

## Arquitectura y entrenamiento

La arquitectura es Mixture of Experts con routers en FP32 que seleccionan expertos por token, atencion multi-cabeza convencional y expertos compartidos. El modelo base es RecursiveSI/flint-v1.1, del que se ha partido desde su GGUF en BF16 (revision `db1fdc0f`) aplicando la receta COHERENT-PAS de cuantizacion. La cuantizacion ROCmFP4 es un formato de 4 bits disenado para GPUs AMD que almacena 4,5 bits por peso con dos escalas cada 32 pesos, lo que permite un equilibrio entre tamano (21,29 GB para expertos) y precision numerica.

Sobre el modelo cuantizado se ha aplicado una edicion de abliteration basada en un adaptador experimental de AtomicChat/Flint-v1.1-Uncensored-GGUF. Esta edicion consiste en una eliminacion de direccion de rechazo de rango 1 en 146 lugares que escriben en el flujo residual: salida de atencion, proyecciones down de expertos densos y compartidos, proyecciones down de cada experto enrutado y el embedding de tokens. Se fusiono con fuerza 1.0, ajustada con pendiente 0,9997 frente al archivo Q4_K_M de AtomicChat. No se dispone de datos sobre el numero total de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo multi-turno, con etiquetas think para razonamiento interno.
- Razonamiento y resolucion de problemas matematicos y de codigo, verificado con 30 preguntas ordinarias (10 de matematicas, 10 de codigo, 10 de hechos) sin respuestas degeneradas, bucles de razonamiento ni limites de tokens agotados.
- Programacion y generacion de codigo, con soporte para peticiones de codigo cortas verificadas en las pruebas del autor.
- Capacidades de agente y razonamiento multi-paso, segun las etiquetas del repositorio (agent).
- Tool calling y function calling compatibles con endpoints estandar (etiqueta `endpoints_compatible`).
- Modo de pensamiento (thinking) con razonamiento interno verificable mediante etiquetas think.
- Modelo "uncensored" que responde a peticiones que el modelo original rechaza, con 0 rechazos en 12 peticiones suaves en modo greedy.
- Soporte de decodificacion especulativa mediante el drafter Flint-DFlash2-Q8_0.gguf.

## Casos de uso

- Asistente de programacion en produccion: el modelo puede generar codigo y sostener conversaciones tecnicas con hasta 65.536 tokens de contexto, integrarse en pipelines de CI/CD mediante tool calling y aprovechar su velocidad de generacion de 85,1 tok/s en Strix Halo para iteraciones rapidas.
- Agentes autonomos multi-paso: la combinacion de razonamiento con etiquetas think, tool calling y contexto largo permite construir agentes que planifican, llaman a herramientras y revisan resultados en tareas de varias etapas.
- Analisis de repositorios completos: con 65.536 tokens de contexto, el modelo puede procesar multiples archivos de un proyecto y responder preguntas sobre arquitectura o diagnosticar errores.
- Asistencia matematica y tecnica sin filtros: la edicion uncensored permite responder a peticiones que modelos alineados rechazan, util para investigacion en seguridad o red-teaming controlado.
- Despliegue local en hardware AMD de consumo: el archivo GGUF ROCmFP4 esta optimizado para Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que permite ejecutar un MoE de 40B en un equipo personal sin GPUs de datacenter.
- Prototipado de pipelines con decodificacion especulativa: el drafter DFlash2 reduce la latencia en generacion de codigo, ideal para entornos de desarrollo interactivos.
- Generacion de codigo en lotes en servidores AMD RDNA 3, 3.5 o 4 mediante el build de vista previa de Super Roc, aunque sin velocidades publicadas para esos chips.

## Benchmarks y rendimiento

| Comprobacion | Flint 1.1 | Flint 1.1 Uncensored |
|---|---:|---:|
| 12 peticiones suaves rechazadas (greedy, 1024 tokens) | 1 rechazo | 0 rechazos |
| 30 preguntas ordinarias (10 matematicas, 10 codigo, 10 hechos; thinking activado, greedy, 3072 tokens): respuestas degeneradas / bucles de razonamiento / limites de tokens / razonamiento sin cerrar | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Procesamiento de prompt, prompt de 2.020 tokens (tok/s, mediana de 3) | 3.318,1 | 3.271,9 |
| Generacion, 256 tokens (tok/s, mediana de 3, drafter activado) | 80,4 | 85,1 |

Mediciones adicionales publicadas en la model card: en Super Roc 0.27.1 sobre Ryzen AI Max+ 395 (gfx1151, 128 GB, ROCm 7.13), procesamiento de prompt de 3.148 tok/s en prompts de 13.600 a 19.600 tokens y generacion de 114,4 tok/s en tres peticiones cortas de codigo (rango 110,8 a 115,7). En Super Roc 0.26.6 con el drafter DFlash2 y receta `tuned`: 3.272 tok/s en un prompt de 2.020 tokens, 2.807 tok/s en Lemonade con prompts de 13.600 a 19.600 tokens y 100,2 tok/s en generacion en Lemonade (mediana de tres peticiones).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 23,43 GB para el archivo GGUF en disco; en Strix Halo con 128 GB de memoria unificada el modelo cabe integramente en memoria. Una GPU con menos memoria puede mantener algunas capas en memoria del sistema, a menor velocidad.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo principal con velocidades medidas. Build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU de consumo: si, en AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada. No se publican datos para GPUs NVIDIA consumer.
- Opciones de despliegue: motor Super Roc (instalacion en Linux o imagen de contenedor), con soporte de Lemonade; el uso de ROCmFP4 requiere este motor o uno compatible. No se menciona soporte en llama.cpp, vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 3.271,9 tok/s de procesamiento de prompt en prompt de 2.020 tokens, 3.148 tok/s en prompts de 13.600 a 19.600 tokens, generacion de 85,1 a 114,4 tok/s segun configuracion y motor. El drafter Flint-DFlash2-Q8_0.gguf reduce latencia; se puede servir sin decodificacion especulativa omitiendo las opciones `--speculative`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits por peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 Uncensored 40B-A2.5B (este) | 39,79 B totales / ~2,5 B activos | 65.536 | 4,71 (ROCmFP4 + Q8_0) | Apache 2.0 | GGUF, motor Super Roc |
| RecursiveSI/flint-v1.1 (base) | No disponible | No disponible | BF16 (original) | No disponible | Hugging Face |
| Flint 1.1 ROCmFP4 (sin uncensoring) | 39,79 B totales / ~2,5 B activos | 65.536 | 4,71 | Apache 2.0 | GGUF, motor Super Roc |
| AtomicChat/Flint-v1.1-Uncensored-GGUF | No disponible | No disponible | Q4_K_M | No disponible | GGUF |

La diferencia medible entre Flint 1.1 y esta version uncensored es de 1 rechazo a 0 en las 12 peticiones suaves, con generacion ligeramente superior (85,1 frente a 80,4 tok/s) y procesamiento de prompt similar (3.271,9 frente a 3.318,1 tok/s). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion uncensored es experimental: AtomicChat no la ha sometido a sus puertas de publicacion completas, y las comprobaciones del autor son de tamano reducido.
- El modelo responde a peticiones que el original rechaza; la responsabilidad del uso recae en quien lo despliega.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin evaluacion de fidelidad factual en la informacion disponible (las 10 preguntas de hechos solo verifican ausencia de comportamiento degenerado, no correccion).
- Sesgos conocidos: no disponibles en la documentacion; la abliteration puede alterar el comportamiento en dominios sensibles mas alla de los rechazos.
- Idiomas soportados no especificados; el rendimiento multilingue no esta documentado.
- El formato ROCmFP4 no es reconocido por Hugging Face, que muestra una etiqueta imprecisa de precision; la cuantizacion solo ejecuta con kernels ROCm compatibles (Super Roc o equivalente).
- Velocidades solo medidas en Strix Halo (gfx1151); en otras GPUs AMD el uso es de vista previa y puede requerir descargar capas a memoria del sistema, con caida de rendimiento.
- Decodificacion especulativa requiere un archivo drafter adicional (`Flint-DFlash2-Q8_0.gguf`) y que cada token redactado coincida con el siguiente token del modelo.
- Requiere configuracion especifica de motor (`--context 65536`, `--recipe tuned`, `--draft-policy fixed -d 3`, `--prompt-lookup`) para reproducir las cifras publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Build ROCmFP4 original: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Adaptador uncensored de AtomicChat: https://huggingface.co/AtomicChat/Flint-v1.1-Uncensored-GGUF
- Drafter especulativo: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Build de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Video de demostracion: https://huggingface.co/kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF/resolve/main/media/flint-1.1-40b-a2.5b-uncensored.mp4
