# fazinahamed/Qwen4-35B-A3B-MSC-Unified

## Resumen
Qwen4-35B-A3B-MSC-Unified es una distribucion comunitaria (no oficial) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario fazinahamed el 15 de diciembre de 2026 y actualizada el 25 de diciembre de 2026 bajo la etiqueta de revision "Window 9.6". El repositorio empaqueta el modelo en formatos GGUF para ejecucion local en Linux, Windows nativo, macOS (MLX) y GPUs AMD (Vulkan/HIP), con el objetivo de permitir inferencia de un modelo de 56.376.690.560 parametros totales en hardware de consumo mediante un esquema de pesos divididos en dos ficheros: el modelo principal y una tabla de busqueda de expertos leida bajo demanda. Ademas incluye utilidades propias (HyperStream para Apple silicon, Relay para documentos largos con presupuesto de entrada fijo, y razonamiento matematico adaptativo) que no forman parte del modelo base.

La relevancia de esta publicacion radica en que, pese a estar construida sobre un modelo grande de tipo mezcla de expertos, propone un diseno de despliegue orientado a maquinas con 12-16 GB de VRAM y a Apple silicon de 16 GB, con cifras medidas de 51,52 tokens/s en una RTX 3060 a 8K de contexto y 60,53-70,63 tokens/s en una A10G a 128K. La licencia heredada es Apache 2.0. No hay informacion sobre idiomas soportados, arquitectura del modelo base ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el nombre del modelo sugiere mezcla de expertos, 35B activos de 56,4B totales, pero no se documenta la arquitectura) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | No disponible |
| Longitud de contexto | Configurable; se documentan ajustes de 4K, 8K, 32K y 128K segun hardware |
| Tipos de cuantizacion | GGUF (con ficheros imatrix), MLX Q4 afín (affine Q4), pesos compactos Metal; no se detallan los niveles exactos disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo principal y tabla de busqueda), MLX (separados) |

## Arquitectura y entrenamiento
No se documenta la arquitectura interna del modelo base Qwen4-35B-A3B en la informacion proporcionada. Los metadatos del Hub registran 56.376.690.560 parametros totales y el identificador "A3B" sugiere un modelo de mezcla de expertos con unos 3.000 millones de parametros activos, pero esto es una inferencia a partir del nombre y no un dato confirmado en la ficha.

El autor no ofrece informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. Las innovaciones tecnicas descritas pertenecen al runtime de despliegue, no al entrenamiento: HyperStream procesa prompts largos capa a capa reutilizando pesos de expertos entre fragmentos de 128 filas, lo que segun el autor reduce las lecturas modeladas del fichero de expertos entre un 85% y un 87% al reproducir dos prompts de 8.192 tokens; la ventana 9.2 anade razonamiento matematico adaptativo (la aritmetica simple omite el modo de razonamiento y los problemas largos pueden consumir mas tokens); la 9.3 anade una cache CUDA de expertos para decodificacion en serie; la 9.4 introduce Relay, que sigue entidades entre registros de un documento UTF-8 y conserva los offsets de origen; y la 9.5-9.6 anaden un selector de pasajes entrenado y el seguimiento de nombres en archivos titulados grandes. El estudio de matematicas incluido no hallo mejora consistente, por lo que los pesos originales no se modificaron.

## Capacidades
- Generacion de texto conversacional multirrurno con decodificacion especulativa opcional (MTP) y verificacion de IDs de token.
- Procesamiento de prompts largos: se han medido ejecuciones con 130.560 tokens de entrada en una A10G y ajustes de contexto de hasta 128K.
- Razonamiento matematico adaptativo en el servidor GGUF: omite el razonamiento en operaciones simples y amplia el presupuesto de tokens en problemas largos.
- Consulta de documentos largos mediante Relay, con presupuesto de entrada fijo, seguimiento de enlaces entre nombres y registros y conservacion de offsets de fuente.
- Seleccion de pasajes relevantes en documentos con titulos (ventana 9.5) y comparacion de evidencias en archivos extensos (ventana 9.6).
- Ejecucion multiplataforma: CUDA (Linux y Windows/WSL2), ROCm/HIP y Vulkan (AMD RDNA, Linux y Windows), Metal/MLX y modo compacto Metal en Apple silicon.
- Compatibilidad con endpoints de tipo conversacional y flags experimentales desactivados por defecto.
- No se documentan capacidades de vision, audio, tool calling, agentes multi-paso ni multilingue en la informacion proporcionada.

## Casos de uso
- Asistente local en estaciones de trabajo con RTX 3060 de 12 GB: el modelo cabe con contexto de 8K y entrega 51,52 tokens/s medidos, adecuado para chat privado sin dependencias de nube.
- Analisis de contratos o documentacion extensa con Relay: el usuario formula preguntas sobre un documento UTF-8 con presupuesto de entrada fijo, el sistema sigue referencias entre nombres y conserva offsets de origen para auditar cada afirmacion; util cuando el documento excede el contexto del modelo.
- Revision de codigo en un IDE en modo escritorio: el modo Desktop (descrito por el autor) reduce los presupuestos de memoria y descarga los pesos cuando estan inactivos, lo que permite convivir con un editor sin agotar la VRAM.
- Servicio de chat en produccion sobre A10G a 128K: se midieron 60,53-70,63 tokens/s con entradas de 130.560 tokens, lo que encaja con asistentes que mantienen conversaciones muy largas y costosas de reindexar.
- Auditoria de archivos titulados y comparativas documentales: el selector de pasajes entrenado y Relay 9.6 conservan sentencias junto a sus titulos y evidencias de ambos lados de una comparacion, adecuado para procesos legales o tecnicos con trazabilidad.
- Despliegue off-line en Linux o Windows nativo sin WSL: el lanzador mosaic.cmd para Windows y las guias CUDA para Linux permiten montar el servidor en localhost con contexto corto (8K) en maquinas compartidas.
- Prototipado en Apple silicon de 16 GB: HyperStream ejecuta chat de texto con pesos MLX Q4 entre 8 y 20 tokens/s estimados a 4K-8K, suficiente para pruebas de investigador sobre portatiles M4.
- Servidores AMD RDNA: con builds experimentales Vulkan o HIP se puede arrancar a 8K de contexto, aunque no hay benchmarks de dispositivo; util para equipos con GPUs AMD no soportadas por CUDA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica medidas de rendimiento del runtime:

| Hardware | Contexto | Tokens/s (decodificacion) | Base de la medida |
|---|---:|---:|---|
| GTX 1050 Ti (4 GB) | 4K | 2-8 | Estimacion con offload a CPU |
| RTX 3060 (12 GB) | 8K | 51,52 | Medido con seis prompts de 49-65 tokens |
| RTX 3060 (12 GB) | 128K | 43,30 | Medido con 6.144 tokens de entrada |
| RTX 5060 Ti (16 GB) | 32K | 122,8-142,3 | Informe de comunidad, 34-3.729 tokens de entrada; ejecucion de codigo separada a 165,7 |
| A10G | 128K | 60,53-70,63 | Medido con 130.560 tokens de entrada en tres perfiles |
| M4 Air (16 GB, Metal compacto) | 8K | 20-35 | Estimacion a partir de un informe de propietario |
| M4 Air (16 GB, MLX Q4 en streaming) | 4K-8K | 8-20 | Estimacion de baja confianza |
| AMD RDNA | 8K o mas | No disponible | Sin benchmark de dispositivo |

## Requisitos de hardware
- VRAM minima practica: 4 GB en configuracion "small" con offload a CPU y borrador desactivado; se recomienda 4K de contexto en GPUs de 4 GB. El tamano del repositorio es de 33,5 GB, por lo que se necesita espacio en disco equivalente o superior (el autor recomienda 40 GB libres en macOS).
- GPU recomendadas segun datos del autor: RTX 3060 de 12 GB (51,52 tokens/s a 8K), RTX 5060 Ti de 16 GB (122,8-142,3 tokens/s a 32K), A10G (60,53-70,63 tokens/s a 128K). La GTX 1050 Ti funciona con 2-8 tokens/s en 4K con offload.
- GPU de consumo compatibles: RTX 3060 de 12 GB y RTX 5060 Ti de 16 GB con cifras medidas; el modelo cabe en tarjetas de 4-6 GB solo recurriendo a offload a CPU.
- Apple silicon: M4 Air de 16 GB con Metal compacto (20-35 tokens/s estimados a 8K) o con MLX Q4 en streaming (8-20 tokens/s estimados a 4K-8K). Se recomienda Python arm64 nativo 3.11 o 3.12, Git y Xcode Command Line Tools.
- AMD RDNA: arranque recomendado a 8K con builds experimentales Vulkan o HIP; sin benchmarks de dispositivo.
- Opciones de despliegue: servidor GGUF propio del proyecto con lanzadores CUDA, mosaic.cmd para Windows nativo y modo escritorio; HyperStream y motor "air" para Apple silicon con MLX; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se publican las cifras de decodificacion de la tabla anterior; no se documentan latencias de prefill ni tiempos hasta primer token.

## Comparativa con modelos similares
| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MSC-Unified | 56.376.690.560 | Hasta 128K en entornos medidos | Apache 2.0 | Hugging Face, runtime propio multiplataforma | Distribucion comunitaria con GGUF, MLX, Vulkan, ROCm |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face | Modelo base oficial; sin datos adicionales en la informacion proporcionada |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No se identifican modelos comparables con datos en la informacion suministrada |

## Limitaciones y advertencias
- La ficha no documenta sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion no cuantificado; las utilidades Relay y el selector de pasajes devuelven segmentos del documento, pero no verifican la correccion semantica de la respuesta.
- No se informa de los idiomas soportados; no se puede asumir un rendimiento fiable en castellano sin una evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero la publicacion es no oficial y el autor no ofrece garantias sobre los pesos; conviene contrastar los checksums disponibles, que segun el propio autor verifican solo la integridad de la descarga.
- El autor advierte de que un ZIP antiguo para macOS fue marcado como inseguro por Hugging Face y no debe abrirse; hay que usar la revision actual con ficheros fuente individuales y selector JSON.
- Las medidas de rendimiento de M4 Air son estimaciones (una de ellas de baja confianza) y las de AMD RDNA no existen todavia; los flags experimentales CUDA, Vulkan y ROCm no deben activarse en produccion segun la guia.
- El estudio matematico del proyecto no encontro mejoras consistentes, por lo que no se esperan ganancias en tareas de matematicas frente a los pesos originales.
- Las cifras de A10G y de la serie RTX provienen de prompts relativamente cortos en algunos casos; el rendimiento a contextos muy largos puede degradarse por el esquema de lectura bajo demanda de la tabla de expertos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-MSC-Unified
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de rendimiento por dispositivo (ruta relativa en el repo): evidence/device-guide.md
- Benchmarks de razonamiento (ruta relativa): evidence/effort/README.md
- Guia de instalacion y Relay (ruta relativa): GUIDE.md
- Builds portables Vulkan/HIP (ruta relativa): PORTABLE.md
- HyperStream para Apple silicon (ruta relativa): mlx/HYPERSTREAM.md
- Modo escritorio (ruta relativa): DESKTOP.md
- Cache CUDA de expertos (ruta relativa): multicast/README.md
- Comparativa Relay 9.5 y 9.6 (rutas relativas): evidence/relay/README.md, evidence/relay95/README.md, evidence/relay96/README.md
