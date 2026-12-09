# Delamain21/Qwen4-35B-A3B-benthecarman-Uncensored-NVFP4-Basalt

## Resumen

Delamain21/Qwen4-35B-A3B-benthecarman-Uncensored-NVFP4-Basalt es un empaquetado en formato Basalt v2 de una variante "uncensored" (abliterated) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen. El pack convierte el checkpoint NVFP4 de benthecarman (que a su vez combina la edición "uncensored" de la atención con los pesos NVFP4 de expertos y la tabla PLE en FP8 de RadixArk) a un único fichero `.basalt` de 46.583.468.499 bytes (43,38 GiB), pensado para el motor de inferencia Basalt v0.7.0 o superior sobre GPUs NVIDIA Blackwell (sm_120).

La relevancia de este artefacto es doble. Por un lado, demuestra un flujo de cuantización mixta: los expertos enrutados conservan sus códigos y escalas NVFP4, la tabla PLE se re-redondea a Q8_0, las proyecciones densas pasan a int8 con escalas FP32 por fila y el drafter DFlash 2 se almacena en formato pre-redondeado Q8_0/BF16. Por otro, incluye tanto la torre de visión como el drafter MTP integrado, lo que permite decodificación especulativa en una sola GPU.

El modelo base Qwen4-35B-A3B es un MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidades multimodales (image-text-to-text). Esta variante elimina deliberadamente los rechazos y los pivotes de "safe-completion", por lo que puede generar contenido dañino, ofensivo, falso o que infrinja derechos de autor. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, con drafter MTP y drafter DFlash 2 para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible (el benchmark usa una ventana de 16.720 tokens, pero no se especifica el maximo del modelo) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 con escalas FP32 por fila (proyecciones densas), Q8_0 (tabla PLE y proyecciones del drafter DFlash 2), BF16 (convolucion, selector, norm y otros tensores del drafter), FP8 (tabla PLE en el checkpoint origen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, 19 secciones), para Basalt v0.7.0+ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por token a la vez que mantiene una capacidad de representación propia de un modelo denso mucho mayor. Incorpora una torre de visión (pipeline image-text-to-text) y un drafter MTP (multi-token prediction) integrado en el checkpoint. Sobre esta base, el pack añade el drafter DFlash 2 de RadixArk en formato pre-redondeado Q8_0/BF16, que actúa como decodificador especulativo de bloques.

El proceso de conversión no realiza una nueva abliteración: parte del checkpoint NVFP4 de benthecarman, que ya combina la edición "uncensored" de las capas de atención con los pesos NVFP4 de expertos y la tabla PLE en FP8 de RadixArk. Basalt preserva los códigos y escalas NVFP4 de los expertos enrutados, re-redondea la tabla PLE a Q8_0, redondea las proyecciones densas a int8 con escalas FP32 por fila y almacena DFlash 2 en el formato redondeado de v0.7.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto y razonamiento general en un modelo MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida en el pack.
- Decodificación especulativa mediante DFlash 2 y MTP, con aceptación de borradores medida entre el 61,4% y el 94,5% según el tipo de tarea.
- Generación de código y salida estructurada: el benchmark reporta 464,5 tok/s en decodificación de salida estructurada, el mejor resultado de los tres modos medidos.
- Conversación multi-turno con contexto de hasta 16.720 tokens en las pruebas realizadas.
- Modo "uncensored": el checkpoint elimina los rechazos y los pivotes de safe-completion, lo que cambia el comportamiento por defecto del modelo.
- Soporte de tool calling y razonamiento multi-paso: no verificado en este repack (el autor indica explícitamente que no se evaluó tool-calling).
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de código en producción: el modelo alcanza 464,5 tok/s en decodificación de salida estructurada con una aceptación de borradores del 94,5%, lo que lo hace adecuado para pipelines que generan JSON, código o parches de forma masiva y necesitan baja latencia por token.
- Asistentes de conversación multi-turno: con 185,9 tok/s en modo conversación y una ventana de 16K tokens verificada, puede gestionar diálogos con historial largo en una sola GPU de 16 GB con expertos desbordados a RAM.
- Procesamiento de documentos con imagen: la torre de visión incluida permite tareas de image-text-to-text, como extracción de información de capturas, formularios o diagramas combinada con generación de texto.
- Redacción y generación de prosa: 151,1 tok/s en modo prosa con una aceptación de borradores del 61,4%, útil para generación de contenido largo donde prima el throughput sobre la precisión estructurada.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos, medir tasas de cumplimiento de peticiones dañinas y comparar con el modelo base original.
- Despliegue en estaciones de trabajo con GPU Blackwell de consumo: el pack está pensado para una RTX 5080 Laptop de 16 GB con 8,9 GiB de expertos en VRAM y 8,0 GiB en RAM, lo que permite ejecutar un MoE de 35B en hardware no enterprise.
- Evaluación de motores de inferencia: al requerir Basalt v0.7.0+ y usar secciones `dense_i8` y `dflash2` pre-redondeadas, es un banco de pruebas para comparar decodificación especulativa entre drafters (DFlash 2 frente a MTP).

## Benchmarks y rendimiento

Mediciones del autor sobre el pack exacto (SHA-256 `a3d1133e...`), en una NVIDIA GeForce RTX 5080 Laptop GPU (16 GB), Intel Core Ultra 9 275HX, 32 GB RAM, Windows 11 Pro, Basalt v0.7.0, `--kv int8`, una petición a la vez, seed 1, tres repeticiones (la primera en frío) y contexto de 16.720 tokens:

| Test | tok/s, media ± desv. tip. | Aceptacion de borradores | Longitud media de borrador |
|---|---:|---:|---:|
| Lectura de prompt (16.676 tokens) | 10.608 ± 3.054 | — | — |
| Decodificacion, conversacion | 185,9 ± 7,2 | 65,8% | 2,49 |
| Decodificacion, salida estructurada | 464,5 ± 9,6 | 94,5% | 6,79 |
| Decodificacion, prosa | 151,1 ± 7,6 | 61,4% | 1,49 |

La fila de lectura de prompt es la media de las tres ejecuciones e incluye la primera en frío (7.081 tok/s); las dos en caliente fueron 12.362 y 12.380 tok/s. Son mediciones de motor con una sola petición, no throughput agregado de servidor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el autor indica que no se realizaron evaluaciones de KLD/top-1, recuperación en contexto largo, tool-calling, multi-GPU ni tasa de rechazos.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 43,38 GiB en disco; en la prueba con 16 GB de VRAM se colocaron 8,9 GiB de expertos en VRAM (53%) y 8,0 GiB en RAM (47%). En tarjetas de 32 GB, la guía de Basalt indica que todos los expertos caben en VRAM y las filas PLE se leen desde SSD.
- GPU recomendadas: NVIDIA Blackwell (sm_120) es el objetivo declarado. La guía del motor menciona tarjetas de 32 GB (todos los expertos residentes) y de 16 GB (expertos desbordados a RAM del sistema).
- Cabe en GPU de consumo: sí, en una RTX 5080 Laptop de 16 GB, con parte de los expertos en RAM y kernels de CPU AVX2 (el CPU de la prueba no tenía AVX-512).
- Opciones de despliegue: Basalt v0.7.0 o superior, compilado con `-DBASALT_MODELS=qwen4exp`. Las versiones anteriores de Basalt no soportan este pack. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10.608 tok/s de lectura de prompt (media, con la ejecución en frío incluida), 185,9 tok/s en conversación, 464,5 tok/s en salida estructurada y 151,1 tok/s en prosa, con `--kv int8` y una sola petición. Los límites térmicos y de potencia del portátil y el nivel de expertos en RAM afectan a los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Delamain21/Qwen4-35B-A3B-benthecarman-Uncensored-NVFP4-Basalt | 35B totales, 3B activos | no disponible (16K verificado en benchmark) | Apache 2.0 | Basalt v2, requiere Basalt v0.7.0+ | Variante uncensored, multimodal, con DFlash 2 y MTP |
| benthecarman/Qwen4-35B-A3B-uncensored-NVFP4 | 35B totales, 3B activos | no disponible | no disponible | NVFP4 (checkpoint origen) | Misma edicion uncensored, sin empaquetar en Basalt |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | no disponible | pesos originales | Modelo base con alineacion estandar |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | no disponible | NVFP4 | Aporta pesos NVFP4 de expertos y tabla PLE FP8 |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, por lo que no es posible comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo uncensored: el checkpoint elimina deliberadamente los rechazos y los pivotes de safe-completion, por lo que puede producir contenido dañino, ofensivo, falso o que infrinja derechos de autor. La responsabilidad de uso recae en el desplegador.
- Los drafters DFlash 2 y MTP no añaden filtrado de seguridad; solo aceleran la decodificación.
- Riesgo de alucinación: no se realizaron evaluaciones de KLD/top-1 ni de recuperación en contexto largo sobre este repack, y las evaluaciones del checkpoint origen no se transfieren automáticamente.
- Tool-calling y razonamiento multi-paso no verificados en este pack.
- Compatibilidad restringida: requiere Basalt v0.7.0 o superior compilado con `-DBASALT_MODELS=qwen4exp`; versiones anteriores no soportan el formato `dense_i8` ni el `dflash2` pre-redondeado.
- Hardware objetivo limitado a NVIDIA Blackwell (sm_120); no se documenta soporte para otras arquitecturas de GPU.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Longitud máxima de contexto no disponible; el benchmark solo valida 16.720 tokens.
- Rendimiento medido en una sola petición y en un portátil con límites térmicos; no representa throughput agregado de servidor ni despliegues multi-GPU (no evaluados).
- La licencia Apache 2.0 se declara en el repositorio, pero el uso comercial del contenido generado por un modelo sin alineación puede contravenir normativa aplicable; conviene revisar las licencias de los checkpoints origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Delamain21/Qwen4-35B-A3B-benthecarman-Uncensored-NVFP4-Basalt
- Checkpoint origen NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Checkpoint origen uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Pesos NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Guia Qwen4 de Basalt: https://github.com/jesdga95/basalt/blob/11507703842ac85afd945351f0f5f563d051fd63/docs/models/qwen4-35b-a3b.md
- Commit de conversion: https://github.com/jesdga95/basalt/commit/11507703842ac85afd945351f0f5f563d051fd63
