# ivp5/Hy4-flash-ds4-m1

## Resumen

Hy4-flash-ds4-m1 es un paquete de pesos cuantizados en formato GGUF del modelo Hy4-flash de Tencent, preparado por el usuario ivp5 para su ejecución local en Apple Silicon mediante el motor ds4-m1. No es un modelo nuevo: es una redistribución optimizada del modelo base tencent/Hy4-flash, combinando un primer shard convertido con un segundo shard sin modificar procedente de AngelSlim/Hy4-flash-GGUF, con un total de cinco ficheros y 110,69 GB en disco.

El objetivo del paquete es permitir ejecutar un agente de programación local sobre un Mac con 64 GB de memoria unificada (probado en un M1 Max), con un contexto por defecto de 4.096 tokens y soporte de decodificación especulativa. El repositorio de Hugging Face ocupa 47,3 GB e incluye el primer shard convertido, dos listas de proyección y una máscara de tokens; el segundo shard se descarga directamente desde AngelSlim.

Su relevancia radica en que demuestra inferencia de un modelo de gran tamaño en hardware de consumo Apple con velocidades medidas y verificadas (hasta 59 tok/s en decodificación y 226 tok/s en prefill en tareas cortas), además de incluir un agente y un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy4-flash; el paquete usa GGUF con expertos enrutados y cache compartida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por defecto |
| Tipos de cuantizacion | GGUF cuantizado (el shard de AngelSlim es IQ2_AH; el primer shard es convertido por el autor) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (5 ficheros, 110.688.786.542 bytes en total) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base tencent/Hy4-flash en la información proporcionada. Los datos del paquete indican que el motor ds4-m1 lee filas de n-gramas bajo demanda, emplea una caché compartida para los expertos enrutados y solapa el cómputo en Metal con lecturas de SSD, lo que sugiere una arquitectura con mezcla de expertos (MoE) y decodificación especulativa.

El paquete incluye un mecanismo de decodificación especulativa con borradores (drafts) y pases de verificación: en las tareas medidas se aceptaron entre 1.094 y 1.255 borradores de 2.191 a 2.413 propuestos, con 2,57 a 3,01 tokens generados por pase de verificación en las reparaciones difíciles y 5,75 en la edición corta. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y edición de código dentro de un agente local que modifica ficheros de proyecto directamente.
- Reparación de problemas de programación competitiva (LiveCodeBench Hard) con verificación contra tests públicos y ocultos.
- Modo de razonamiento extendido mediante la opción `--propose --think`, que reserva espacio para una edición propuesta.
- Servidor local con API compatible con OpenAI en `http://127.0.0.1:8000/v1`, con streaming, tool calling y stop strings verificados (ocho comprobaciones en vivo superadas).
- Decodificación especulativa nativa para acelerar la generación.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Agente de programación local en Mac: ejecutando `./ds4-agent --hy4 --chdir /path/to/project`, el modelo edita ficheros de un proyecto real; en las pruebas superó las 157.781 comprobaciones de una tarea de reservas y 27-28 tests en tres problemas de LiveCodeBench Hard.
- Revisión de parches propuestos: con `--propose --think`, el agente genera una propuesta de edición que se valida contra el checker del usuario sin modificar el fichero original, útil en revisiones de código asistidas.
- Servidor de chat local para aplicaciones: `./ds4-server --hy4` expone una API compatible con OpenAI con streaming y tool calling, adecuada para integrar un asistente en una aplicación de escritorio o web local.
- Asistencia en tareas de programación competitiva: el modelo resolvió reparaciones con 1.775-1.878 tokens generados por tarea en 62-66 segundos de decodificación, un escenario donde la verificación automática contra tests es viable.
- Automatización de ediciones cortas y repetitivas: en la tarea de reserva generó 138 tokens en 2,34-2,44 segundos con 59 tok/s, apropiado para ediciones pequeñas con comprobación inmediata.
- Prototipado de agentes multi-paso en investigación: el paquete permite experimentar con decodificación especulativa, caché de expertos y solapamiento Metal/SSD en hardware de consumo sin depender de GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos por el autor en un M1 Max de 64 GB son los siguientes:

| Tarea | Resultado | Decode (tok/s) | Prefill (tok/s) | Borradores aceptados | Tokens/pase | Tiempo total |
|---|---|---|---|---|---|---|
| Booking | tests PASS 157.781/157.781 | 56,6 (138 en 2,44 s) | 197,4 (464 en 2,35 s) | 114/162 | 5,75 | 6,67 s |
| Booking, lanzador final | tests PASS 157.781/157.781 | 59,0 (138 en 2,34 s) | 226,3 (464 en 2,05 s) | 114/162 | 5,75 | 9,63 s |
| Subsequence powers (3345) | tests PASS 28/28 | 28,0 (1.775 en 63,30 s) | 240,0 (948 en 3,95 s) | 1.158/2.191 | 2,88 | 69,83 s |
| Subarray boundaries (3382) | tests PASS 28/28 | 27,0 (1.791 en 66,33 s) | 134,1 (1.073 en 8,00 s) | 1.094/2.227 | 2,57 | 77,94 s |
| Staircase paths (3414) | tests PASS 27/27 | 30,0 (1.878 en 62,67 s) | 259,9 (998 en 3,84 s) | 1.255/2.413 | 3,01 | 70,06 s |

Las reparaciones duras generaron 5.444 tokens en total. Las tres reparaciones difíciles promediaron 2,81 tokens por pase de verificación; la edición corta, 5,75. El problema 3414 se extrajo de un concurso nuevo tras congelar código y evaluador.

## Requisitos de hardware

- Almacenamiento: 110,69 GB en SSD local para los cinco ficheros del modelo, más espacio para la compilación.
- Memoria: probado en un Apple M1 Max con 64 GB de memoria unificada; el runner decide cuánto mantener residente al arrancar.
- GPU: exclusivamente Apple Silicon (arm64 macOS con Xcode Command Line Tools y Python 3); no se documenta soporte para GPUs NVIDIA o AMD.
- Contexto: 4.096 tokens por defecto.
- Despliegue: motor nativo ds4-m1 con dos comandos (`ds4-agent` y `ds4-server`); el servidor expone una API compatible con OpenAI. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 27-59 tok/s en decodificación y 134-260 tok/s en prefill según la tarea; entre 6,67 y 77,94 segundos de tiempo total por tarea incluyendo arranque y comprobaciones del agente.
- Recomendación operativa: ejecutar un solo proceso de modelo a la vez; otras aplicaciones y páginas de fichero en caché pueden alterar los resultados.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia interna es la comparación del propio autor entre dos builds experimentales del mismo paquete con el mismo presupuesto de memoria (una asignaba caché por capa y otra compartía slots entre capas), cuyos tiempos no se detallan completamente en el fragmento disponible.

## Limitaciones y advertencias

- Licencia tencent-hy-1.0: es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial; la etiqueta "other" no aclara los términos.
- El modelo puede generar código incorrecto: el propio autor recomienda revisar el código generado antes de usarlo y emplear checkouts desechables o el modo de propuesta verificada.
- Contexto limitado a 4.096 tokens por defecto, insuficiente para repositorios grandes o conversaciones muy largas.
- Requiere 110,69 GB de SSD libre y un Mac con 64 GB de memoria unificada; no es viable en equipos con menos memoria.
- Un solo proceso de modelo simultáneo; el rendimiento depende de la carga del sistema y de la caché de ficheros.
- El paquete depende de un segundo shard alojado en otro repositorio (AngelSlim/Hy4-flash-GGUF), lo que introduce una dependencia externa para la instalación.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- Los benchmarks presentados son mediciones del autor en tareas concretas, no resultados estándar comparables con otros modelos.
- El repositorio tiene 0 likes y 995 descargas, con fecha de creación en diciembre de 2026; se trata de un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ivp5/Hy4-flash-ds4-m1
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Repositorio GGUF de origen: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Motor ds4-m1: https://github.com/ivp5/ds4-m1/tree/28eb8ce956ee1baf78e09080697e1f6953ad0000
- Documentación de instalación y resolución de problemas: https://github.com/ivp5/ds4-m1/blob/28eb8ce956ee1baf78e09080697e1f6953ad0000/HY4.md
- Tabla completa de mediciones: https://github.com/ivp5/ds4-m1/blob/28eb8ce956ee1baf78e09080697e1f6953ad0000/docs/PERFORMANCE.md#hy4-on-m1-max
