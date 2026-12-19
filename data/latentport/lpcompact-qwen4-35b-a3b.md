# latentport/LPCompact-Qwen4-35B-A3B

## Resumen

LPCompact-Qwen4-35B-A3B es un selector de compactacion de memoria de atencion entrenado por latentport (Simon P. Villani) para el modelo base Qwen/Qwen4-35B-A3B. No es un modelo de lenguaje independiente: es un artefacto que se acopla al modelo base para comprimir la cache KV durante la inferencia y reducir el consumo de memoria en contextos largos. Se expone a traves de la API `state.compact()` de la libreria LatentPort (version 0.4.17 o superior).

El selector puntua los valores de atencion en las capas 3, 15 y 31, retiene bloques completos de cuatro tokens en las diez capas de atencion dispersa y preserva el estado recurrente, el contexto de n-gramas y el reloj de continuacion logica. Con una ratio de compactacion por defecto de 8, un historial de 65.537 posiciones KV se reduce a 8.189, lo que rebaja la cache de atencion de 1.280 MiB a 160 MiB a 64K tokens y de 2.560 MiB a 320 MiB a 128K tokens, con una mejora de velocidad de decodificacion del 11 % y del 23 % respectivamente.

Su relevancia actual radica en que aborda el cuello de botella de memoria en inferencia de contexto largo sin requerir reentrenamiento del modelo base ni cambios en los pesos, y es compatible con BF16, NF4 y GGUF Q4_K_M. El repositorio tiene 180 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactacion de memoria de atencion sobre transformer Qwen4-35B-A3B (MoE, segun nomenclatura A3B) |
| Parametros totales | 196.865 (parametros de pesos completos segun metadatos del Hub; corresponde al artefacto selector) |
| Parametros activos | No disponible (el modelo base Qwen4-35B-A3B indica 35B totales y 3B activos por nomenclatura, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | Activacion normal a partir de 65.536 posiciones fisicas; evaluado hasta 131.072 tokens |
| Tipos de cuantizacion | BF16, NF4 y GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y codigo LatentPort; el modelo base y dependencias mantienen sus licencias upstream) |
| Formato de pesos | safetensors (`model.safetensors` contiene el selector; `config.json` registra arquitectura, politica y huellas del checkpoint) |

## Arquitectura y entrenamiento

El artefacto es un selector aprendido que opera sobre los tensores de estado del modelo base Qwen4-35B-A3B. Puntua los valores de atencion en las capas 3, 15 y 31, retiene bloques completos de cuatro tokens en las diez capas de atencion dispersa y conserva el estado recurrente, el contexto de n-gramas y el reloj de continuacion logica. La politica preserva las primeras y ultimas 512 posiciones con un suelo de 1.024 posiciones; los historiales cortos no se modifican por defecto. La ratio de compactacion por defecto es 8, configurable a 4 para retener mas memoria.

El entrenamiento se realizo sobre el modelo base Qwen4-35B-A3B congelado en BF16, que suministro todas las caracteristicas y la supervision derivada de la atencion. Un calentamiento de etiquetas de registro uso 16 historiales independientes de 16K y 256 actualizaciones de AdamW. El entrenamiento de utilidad uso 32 historiales adicionales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historial y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada historica. El selector desplegado acepta unicamente tensores de estado.

## Capacidades

- Compactacion de cache KV en inferencia de contexto largo, con reduccion de posiciones fisicas de 65.537 a 8.189 con ratio 8.
- Compatibilidad con tres backends: BF16, NF4 (con PyTorch CUDA) y GGUF Q4_K_M (con llama.cpp b12977).
- Soporte de historiales de al menos 131.072 tokens.
- Preservacion del estado recurrente, contexto de n-gramas y reloj de continuacion logica tras la compactacion.
- Soporte de operaciones de sesion: append, save/load y fork sobre el estado compactado.
- Controles de capacidad a nivel de sesion para reservar espacio a mas entrada.
- No es un modelo generativo autonomo: hereda las capacidades de generacion, razonamiento, codigo y multilingues del modelo base Qwen4-35B-A3B, no detalladas en la informacion proporcionada.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de repositorios extensos: el modelo permite mantener en memoria historiales de codigo de 64K a 128K tokens reduciendo la cache de atencion de 1.280 a 160 MiB (64K) o de 2.560 a 320 MiB (128K), lo que facilita busquedas de funciones y referencias cruzadas en bases de codigo grandes en GPUs con VRAM limitada.
- Asistentes conversacionales de sesion larga: con ratio 8 y preservacion de las primeras y ultimas 512 posiciones, se mantienen el contexto inicial de instrucciones y los turnos recientes, adecuado para atencion al cliente multi-turno donde el historial crece mas alla de 64K tokens.
- Recuperacion de registros estructurados: la evaluacion del autor muestra 32/32 aciertos en busqueda de registros estructurados con compactacion 8x, lo que respalda su uso en consultas sobre tablas o documentos con campos clave.
- Busqueda documental de dos saltos: aunque con 2 perdidas y 2 ganancias sobre 32 casos, el modelo mantiene 30/32 en tareas de lookup de dos saltos, util para pipelines RAG que requieren encadenar referencias entre documentos.
- Despliegue en GPUs de gama media: la reduccion de cache KV a 320 MiB en 128K tokens permite servir contextos largos en tarjetas como la NVIDIA L40S (usada en los benchmarks del autor) sin agotar VRAM.
- Optimizacion de latencia en produccion: la mejora de decodificacion del 11 % a 64K y del 23 % a 128K, junto con la reduccion del tiempo al primer token (2,00 s a 1,91 s y 2,10 s a 1,96 s), justifica su uso en servicios interactivos con ventanas largas.
- Persistencia y bifurcacion de estado: las operaciones save/load y fork permiten guardar un estado compactado y reanudar sesiones o crear ramas de conversacion sin reprocesar el historial completo.

## Benchmarks y rendimiento

Evaluacion de retencion de respuestas con selector congelado y modelo BF16 sin comprimir (ocho sondas por historial, ocho historiales independientes por longitud):

| Tokens de historial | Memoria completa | Compactacion 8x | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 62/64 | 63/64 | 61/62 |
| 131.072 | 64/64 | 63/64 | 63/64 |

Desglose por familia de tarea (ambas longitudes combinadas):

| Tarea | Memoria completa | Compactacion 8x | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Busqueda de funcion en repositorio | 32/32 | 32/32 | 0 | 0 |
| Ultima decision | 32/32 | 32/32 | 0 | 0 |
| Busqueda de registro estructurado | 32/32 | 32/32 | 0 | 0 |
| Busqueda documental de dos saltos | 30/32 | 30/32 | 2 | 2 |

Verificacion de 65.537 tokens en una NVIDIA L40S (lookup exacto de nombre en clave y numero antes y despues de guardar y restaurar el estado compactado):

| Backend | Posiciones KV antes → despues | Memoria completa | Estado compactado restaurado |
| --- | ---: | ---: | ---: |
| BF16 | 65.537 → 8.189 | 2/2 | 2/2 |
| NF4 | 65.537 → 8.189 | 2/2 | 2/2 |
| GGUF Q4_K_M | 65.537 → 8.189 | 2/2 | 2/2 |

Benchmark de velocidad (BF16, una NVIDIA L40S en AWS, LatentPort 0.4.14, mediana de tres ejecuciones emparejadas con 16 tokens de continuacion):

| Tokens de historial | Decodificacion completa → compactada (tok/s) | Aceleracion | Primer token completa → compactada (s) | KV de atencion completa → compactada (MiB) |
| ---: | ---: | ---: | ---: | ---: |
| 65.536 | 3,07 → 3,39 | +11 % | 2,00 → 1,91 | 1.280 → 160 |
| 131.072 | 2,74 → 3,36 | +23 % | 2,10 → 1,96 | 2.560 → 320 |

Prefill inicial: 30,7 s a 64K y 76,7 s a 128K. Aplicacion del selector ya calentado: 14,6 ms y 26,8 ms respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; la cache de atencion compactada ocupa 160 MiB a 64K y 320 MiB a 128K tokens (frente a 1.280 y 2.560 MiB sin compactar). Los pesos del modelo base Qwen4-35B-A3B (35B parametros) requieren VRAM adicional no cuantificada en la informacion proporcionada.
- GPU recomendadas: NVIDIA L40S es la GPU usada en los benchmarks del autor; no se especifican otras.
- Cabe en consumer GPU: no disponible; con 35B parametros en BF16 el modelo base probablemente no cabe en GPUs de consumo, pero no se confirma en la informacion.
- Opciones de despliegue: LatentPort 0.4.17 con `latentport[qwen4]` (BF16), `latentport[qwen4-nf4]` (NF4 con CUDA PyTorch) o `latentport[qwen4-gguf]` (GGUF con llama.cpp b12977). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 3,07 a 3,39 tok/s en decodificacion a 64K y 2,74 a 3,36 tok/s a 128K en BF16 sobre L40S; primer token entre 1,91 y 2,10 s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El artefacto es un selector especifico para Qwen4-35B-A3B y no se documentan alternativas equivalentes de compactacion de cache KV en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Qwen4-35B-A3B | 196.865 (selector) | 131.072 (evaluado) | 61/62 y 63/64 retenidas a 64K y 128K | Apache-2.0 | Hugging Face (180 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La compactacion es con perdida y dependiente de la tarea: se pierden 2 respuestas y se ganan 2 en la tarea de dos saltos sobre 32 casos.
- Reduce el almacenamiento de KV de atencion, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Un origen compactado no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro.
- Los resultados provienen de una sola semilla de entrenamiento y de tareas sinteticas de recuperacion; las respuestas exactas dependen del modelo base y del historial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; heredado del modelo base Qwen4-35B-A3B.
- Restricciones de licencia: el selector y el codigo LatentPort son Apache-2.0; el modelo base Qwen y las dependencias de runtime mantienen sus licencias upstream, que deben verificarse para uso comercial.
- Requiere LatentPort 0.4.17 o superior y, para GGUF, llama.cpp b12977; el checkpoint GGUF Q4_K_M debe obtenerse por separado del repositorio oficial de ggml-org.
- El repositorio tiene un tamano de 0,0 GB en los metadatos del Hub, lo que sugiere que los pesos del modelo base no estan incluidos y deben descargarse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint GGUF Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/06c1bf24df22f0045948928730f4ac8169a81f30
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guia de instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentacion de API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
