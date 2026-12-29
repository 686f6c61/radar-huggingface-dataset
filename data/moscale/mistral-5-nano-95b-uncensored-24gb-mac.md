# MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac

## Resumen

Mistral-5-Nano-95B-Uncensored-24GB-Mac es una adaptación cuantizada y «sin censura» de un modelo Mixture of Experts (MoE) de Mistral, empaquetada en formato GGUF y optimizada para ejecutarse en Macs con Apple Silicon y 24 GB de memoria unificada. El modelo original tiene 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token (A7B), lo que lo sitúa en la categoría de MoE grandes y eficientes en inferencia.

La contribución del autor, MoScale, consiste en mantener el tronco (los pesos no expertos) residente en memoria en cuantización Q4_K/Q5_K y almacenar los expertos enrutados en 1-2 bits: de los 21 GB totales de expertos, unos 11,5 GB permanecen en memoria y el resto se lee del SSD bajo demanda. Con el motor Splash y decodificación especulativa (draft model), consigue unos 34 tok/s de escritura y 677 tok/s de lectura con 125.000 tokens de contexto llenos en un MacBook Pro con M5 y 24 GB.

Es relevante porque demuestra que un MoE de 95B puede ejecutarse con contexto de 128K-256K en hardware de consumo (un solo equipo portátil), sin GPU dedicada, mediante un esquema híbrido de memoria/SSD. Sus etiquetas incluyen `uncensored`, `apple-silicon`, `metal`, `splash` y `gguf`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) del modelo base NemoChonk-Nano-95B-A7B-Preview; tronco en Q4_K/Q5_K, expertos enrutados en 1-2 bits |
| Parámetros totales | 95B |
| Parámetros activos | A7B (aproximadamente 7B activos por token) |
| Longitud de contexto | 128K configurado como máximo en 24 GB (hasta 256K con `--expert-memory 10.8G` según la model card) |
| Tipos de cuantización | GGUF; tronco Q4_K y Q5_K, expertos 1-2 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (modelo base); los expertos se descargan del repositorio de Omko bajo su propia licencia |
| Formato de pesos | GGUF (`nano-00001-of-00002.gguf` y `nano-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts del linaje Mistral 5 Nano: 95B parámetros totales con 7B activos por token (A7B). Sobre ese modelo, el autor del tronco (CreeJee, con ediciones de detectivevoke, Blackfrost Research, synthetic0x y OpenUncensored) aplicó ediciones de «uncensoring»; el tronco empaquetado aquí procede de una versión anterior de ese repositorio. Además, el tronco incluye «Concise v2», un fine-tune que reduce la verborrea de razonamiento del modelo, algo que el autor reconoce explícitamente como causa probable de la caída de esfuerzo en tareas agénticas.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO del modelo original. La innovación técnica de este paquete está en el esquema de memoria por capas (tronco en RAM, expertos en 1-2 bits con paginación desde SSD) y en la decodificación especulativa con un draft model (DFlash2), que permite leer 677 tok/s y escribir 34 tok/s con 125K tokens de contexto llenos en un M5 con 24 GB. No se ha medido la pérdida de calidad introducida por los expertos en 1-2 bits frente al modelo original.

## Capacidades

- Generación de texto en modo razonamiento, con niveles seleccionables de esfuerzo (`low`, `high`, `max`).
- Razonamiento de varios pasos y uso de herramientas (tool calling), aunque con menor esfuerzo que el original: en la evaluación del autor, media de 261 palabras de razonamiento y 3 llamadas a herramientas por petición frente a 1.683 palabras y 11 llamadas del original.
- Generación y resolución de código: 131 de 210 problemas medio/difíciles de LiveCodeBench resueltos (un intento por problema, llama.cpp en GPU alquilada).
- Capacidad agéntica reducida respecto al original (probablemente por Concise v2, las ediciones de uncensoring o los expertos en 1-2 bits; el autor está estudiando la causa).
- Multilingüe: no disponible.
- Visión y audio: no (modelo solo texto).
- Modo «uncensored»: rechaza mucho menos que el modelo original.
- Plantilla de chat embebida (necesaria la versión de tronco posterior a la actualización del 28 de diciembre de 2026).

## Casos de uso

- Asistentes locales en Mac con 24 GB: ejecutar un MoE de 95B con 128K de contexto directamente en un portátil M5 sin GPU externa, usando la API compatible con OpenAI del motor Splash en `http://127.0.0.1:8000/v1`.
- Análisis de repositorios o documentos extensos: con 125K tokens de contexto llenos, la lectura de un prompt nuevo de ese tamaño tarda unos 3 minutos, y una segunda pregunta sobre el mismo documento tarda unos 10 s (frente a 71 s la primera), lo que permite sesiones de preguntas y respuestas sobre bases documentales largas sin salir del equipo.
- Generación de código en entornos con requisito de privacidad: el modelo no envía datos a terceros; adecuado para pipelines de generación de código y refactorización sobre código propio cuando el rendimiento (131/210 en LiveCodeBench) es aceptable.
- Asistentes agénticos de baja intensidad: útil cuando se quiere minimizar el número de llamadas a herramientas y la verbosidad del razonamiento (3 llamadas y ~261 palabras por petición), por ejemplo agentes de automatización de tareas rutinarias en escritorio.
- Producción de contenido con filtros permisivos: para casos donde el sistema de moderación se gestiona propio y se necesita un modelo que no rechace peticiones sensibles (con la responsabilidad legal sobre el contenido).
- Evaluación y benchmarking de cuantizaciones extremas: el propio repositorio proporciona cifras de referencia (34 tok/s escritura, 677 tok/s lectura, 125K-247K de contexto) que sirven para calibrar el esquema de memoria tronco-RAM/expertos-SSD en otros modelos MoE.
- Pruebas de tareas agénticas con presupuesto de cómputo limitado: útil para medir coste en lecturas de SSD frente a calidad de resolución en Terminal-Bench 2.0 (32 de 24 tareas resueltas en la prueba del autor con dos configuraciones de muestreo distintas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks exhaustivos en la información disponible. Los únicos datos medidos por el autor son:

| Benchmark | Resultado | Condiciones |
|---|---|---|
| LiveCodeBench (medio/difícil) | 131 / 210 problemas resueltos | 1 intento por problema, pesos GGUF en llama.cpp sobre GPU alquilada |
| Terminal-Bench 2.0 (subconjunto de 24 tareas) | 32 resueltas | 40 ejecuciones por configuración de muestreo, dos noches distintas |
| Velocidad de escritura (contexto 125K) | 34,0 tok/s | M5, 24 GB, temperatura 0.8, esfuerzo alto, una petición entre 500 y 700 tokens |
| Velocidad de lectura de prompt nuevo (125K) | 677 tok/s | M5, 24 GB, misma configuración |
| Velocidad de escritura (contexto 247K) | 30,2 / 29,6 / 29,6 tok/s | M5, 24 GB, motor anterior, 10.8 GB de expertos en memoria |

No hay comparación directa con el modelo Mistral original en cuanto a calidad (la pérdida de los expertos en 1-2 bits no está medida).

## Requisitos de hardware

- VRAM/RAM unificada: 24 GB mínimo; el motor ocupa unos 18 GB, por lo que hay que cerrar navegador y aplicaciones de chat. En un MacBook Pro con M5 y 24 GB la configuración recomendada es `--expert-memory 11.5G` para 128K de contexto; con `10.8G` se llega a 256K; con `10G` queda margen para un navegador.
- GPU: Apple Silicon (M5 probado; requisito oficial: Mac con Apple Silicon, macOS 26.4 o posterior, Xcode 26 o posterior, Python 3.12-3.14). No se ha probado en GPU NVIDIA/AMD ni en CUDA.
- Cabe en GPU de consumo: sí, pero en el sentido de memoria unificada del Mac; no se ha validado en RTX 4090 ni similares.
- Opciones de despliegue: motor Splash (rama `nano-24gb`), con decodificación especulativa usando un draft model (`sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code` o `tlwu/NemoChonk-Nano-95B-A7B-DFlash2`); el autor indica que no ha probado los archivos en llama.cpp ni en LM Studio. La API expuesta es compatible con OpenAI.
- Disco: unos 30 GB libres (tronco 3,3 GB + expertos 21 GB + draft).
- Latencia/throughput conocidos: 34 tok/s escritura a 125K (677 tok/s lectura de prompt); 30 tok/s escritura a 247K; una pregunta nueva sobre un documento de 47K tras 10 s cuando ya estaba en memoria, frente a 71 s la primera.
- Se recomienda fijar el nivel de razonamiento al inicio de la conversación: cambiarlo a mitad obliga al motor a releer casi toda la conversación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac | 95B total / 7B activos | 128K-256K (24 GB) | mistral-5-ecosystem-open-weight-license + licencia de Omko para expertos | GGUF en HF (2.262 descargas, 1 like) | Solo Mac Apple Silicon con motor Splash |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B total / 7B activos | no disponible | Mistral 5 ecosystem | HF (modelo base) | Modelo de referencia; rinde mejor en esfuerzo agéntico (1.683 palabras y 11 tool calls por petición frente a 261 y 3) |
| CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF | 95B total / 7B activos | no disponible | no disponible | GGUF en HF | Tronco sin censura con ediciones de varios autores; versión unificada |
| omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF | 95B total / 7B activos | no disponible | licencia propia de Omko | GGUF en HF | Fuente de los expertos que `get_experts.py` descarga |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | no disponible (draft model) | no disponible | no disponible | HF | Draft model alternativo para decodificación especulativa con Splash 1.9.3 |

No hay datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está «sin censura»: rechaza mucho menos que el original. La responsabilidad del contenido generado es del usuario.
- Problema conocido (28 de diciembre de 2026): el modelo rinde con menos esfuerzo que el original, probablemente por la inclusión de «Concise v2» en el tronco; el autor está investigando si la causa es Concise, las ediciones de uncensoring o los expertos en 1-2 bits.
- La pérdida de calidad por cuantizar los expertos en 1-2 bits no está medida frente al modelo original; no se deben esperar las puntuaciones publicadas por Mistral.
- Solo texto, una petición concurrente como máximo (`--max-concurrent-requests 1`); no hay visión ni audio.
- Idiomas soportados no declarados.
- Licencia: Mistral exige un acuerdo separado para negocios de modelo-como-servicio y para grupos con más de 1.000 millones de dólares de ingresos; además, los expertos tienen la licencia de Omko con otras restricciones (por eso no se pueden alojar en el repositorio y se descargan con un script).
- Los archivos no se han probado en llama.cpp ni en LM Studio; el autor solo los ha ejecutado en su M5 con 24 GB.
- Con 24 GB no usar `--expert-memory auto` (subestima la memoria necesaria).
- Riesgo de alucinación: no documentado específicamente; aplica el riesgo habitual de los modelos de la familia.
- Latencia de lectura inicial de prompts largos: alrededor de 3 minutos para 125K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac
- Modelo base (preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio unificado de CreeJee: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Motor Splash (rama nano-24gb): https://github.com/momoha29294324/splash
- Repositorio de expertos de Omko: https://huggingface.co/omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF
- Draft model de sh0wie: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
- Draft model de tlwu: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Fine-tune Concise v2: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
