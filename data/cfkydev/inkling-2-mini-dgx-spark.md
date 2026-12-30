# cfkydev/Inkling-2-Mini-DGX-Spark

## Resumen

Inkling-2-Mini-DGX-Spark es un paquete de despliegue (serving stack) publicado por el usuario cfkydev sobre el modelo base thinkingmachines/Inkling-2-Mini, orientado a ejecutar inferencia con SGLang en hardware NVIDIA DGX Spark (arquitectura GB10, SM121, Blackwell) en configuraciones de 1 y 2 nodos. No se trata de pesos nuevos: la model card indica que se utilizan los pesos oficiales NVFP4/MXFP8 sin modificar, junto con una caché KV en BF16 exacta, y que el conjunto se ha verificado hasta un contexto de aproximadamente 1 millón de tokens en ambas topologias.

El repositorio pesa 1,5 GB y los metadatos del Hub declaran 494.983.424 parámetros. La model card no describe la arquitectura interna del modelo base mas alla de las etiquetas que asocian el proyecto con Qwen3, decodificacion especulativa DFlash2, SAM y contexto de 1M. La libreria declarada es sglang y la licencia apache-2.0.

Su relevancia radica en que documenta rendimiento medido en dos configuraciones de DGX Spark con precision "strictly lossless" (NLL 1.095354 en 1 nodo y 1.095394 en 2 nodos sobre una mezcla corta de 29.490 tokens, con cero valores no finitos), lo que resulta util para quien necesita evaluar despliegues de contexto largo en hardware Blackwell de gama compacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (etiquetas: qwen3, inkling-2-mini); pesos NVFP4/MXFP8 oficiales sin modificar, caché KV BF16 |
| Parametros totales | 494.983.424 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | Verificado hasta aproximadamente 1M tokens en 1x y 2x DGX Spark |
| Tipos de cuantizacion | NVFP4, MXFP8 (pesos oficiales); BF16 para caché KV |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base thinkingmachines/Inkling-2-Mini ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Las etiquetas del repositorio apuntan a una base de la familia Qwen3 con soporte de niveles de esfuerzo de razonamiento (none, minimal, low, medium, high y xhigh) mediante chat_template_kwargs.reasoning_effort, lo que sugiere un modelo con modo de razonamiento configurable, pero no se aportan especificaciones tecnicas adicionales.

La aportacion tecnica del paquete se centra en el stack de servicio: despliegue SGLang con paralelismo TP=1/EP=1 en un nodo y TP=2/EP=2 sobre 2x200GbE RoCE v2 en dos nodos; decodificacion especulativa DFlash2; el modo SAM (con opcion INKLING2_SAM_HYBRID); y optimizaciones de reutilizacion de prefijo (REHIT y TokTier) que la model card cifra en una mejora de 10,0x en 1 nodo y 6,6x en 2 nodos en warm replay, y 428x en re-tokenizacion a 256K (de 205 ms a 0,48 ms). La fidelidad se comprueba con teacher forcing: NLL 0,82694 en 1 nodo y 0,83204 en 2 nodos sobre 404 tokens, con deriva 0,00000.

## Capacidades

- Generacion de texto en ingles con ventana de contexto verificada de hasta aproximadamente 1M tokens.
- Razonamiento configurable en seis niveles de esfuerzo (none, minimal, low, medium, high, xhigh).
- Tool calling y function calling: la model card indica que la evaluacion RigMark Quality (12 tareas) supera 10/12 en 1 nodo y 11/12 en 2 nodos con el razonamiento y el tool calling del modelo sin modificar.
- Recuperacion de informacion en contexto largo: 21/24 (87,5%) en pruebas de 2 saltos entre 16K y 128K en 1 nodo y 22/24 (91,7%) en 2 nodos; 100% de needle recall declarado en la prueba de decodificacion de contexto largo.
- Edicion verbatim de repositorios de codigo con el modo SAM + DFlash2 (275,8 tok/s de decodificacion en 2 nodos, 169,2 tok/s extremo a extremo en 1.024 tokens).
- Decodificacion especulativa DFlash2 para acelerar la generacion.
- Capacidad de ejecucion en paralelo tensor y experto (TP=2, EP=2) sobre red RoCE v2.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Analisis de repositorios completos: el modelo procesa trazas SWE de hasta aproximadamente 1M tokens con prefill en frio de 1.407 tok/s (1 nodo) y 2.432 tok/s (2 nodos), lo que permite cargar codebases enteras y hacer preguntas sobre ellas sin trocear el contexto.
- Edicion de codigo verbatim en produccion: el modo SAM + DFlash2 aplica cambios sobre repositorios reales a 275,8 tok/s de decodificacion en 2 nodos, adecuado para automatizar tareas de refactorizacion o parcheo en pipelines de CI.
- Asistentes de programacion con tool calling: la evaluacion RigMark con 10/12 y 11/12 tareas superadas y el soporte de function calling lo hacen apto para agentes que invocan herramientas y ejecutan razonamiento en varios pasos.
- Atencion al cliente o soporte tecnico multi-turno: la combinacion de contexto de hasta 1M tokens y TTFT de 209 ms (1 nodo) y 197 ms (2 nodos) en warm replay a 256K permite mantener historiales largos con baja latencia de primer token.
- Procesamiento por lotes en 1 nodo DGX Spark: con concurrencia C=16 alcanza 376,6 tok/s en tareas de codigo, util para servidores de inferencia de baja escala con hardware compacto.
- Razonamiento matematico y generacion estructurada: la model card reporta 123,5 tok/s en decodificacion de matematicas y 73,1 tok/s en JSON en 1 nodo (194,9 y 123,6 tok/s en 2 nodos), lo que cubre generacion de salidas estructuradas y calculos con modo de razonamiento.
- Monitorizacion de contexto largo con reutilizacion de prefijos: las optimizaciones REHIT y TokTier reducen el TTFT en 10,0x en 1 nodo, habilitando sesiones interactivas sobre documentos extensos.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del stack de servicio recogidas en la model card (SparkModelBench y pruebas extendidas), no benchmarks academicos estandar.

| Prueba | 1x DGX Spark (TP=1, EP=1) | 2x DGX Spark (TP=2, EP=2) |
|---|---|---|
| Decodificacion RigMark Code (mediana) | 105,3 tok/s (pico 107,8) | 140,3 tok/s (pico 144,5) |
| Decodificacion RigMark Prose | 61,0 tok/s (pico 61,7) | 86,7 tok/s (pico 88,3) |
| Decodificacion RigMark Struct | 150,6 tok/s (pico 154,2) | 193,5 tok/s (pico 195,2) |
| Prefill en frio 8K / 32K / 64K / 128K / 256K | 6.447 / 6.232 / 5.358 / 4.507 / 3.362 tok/s | 7.722 / 7.669 / 7.002 / 6.199 / 5.002 tok/s |
| Warm replay TTFT 8K a 256K | 118 / 124 / 136 / 160 / 209 ms | 96 / 95 / 107 / 146 / 197 ms |
| Decodificacion contexto largo (HiDraft) 48K / 96K / 128K / 256K | 68,6 / 57,5 / 61,8 / 40,6 tok/s | 73,9 / 80,4 tok/s (48K/96K); 256K no disponible |
| Concurrencia C=1/2/4/8 (Code) | 72,8 / 100,2 / 158,0 / 227,0 tok/s | 100,9 / 148,1 / 226,1 / 338,1 tok/s |
| Concurrencia C=1/2/4/8/16 (Code) | 80,7 / 111,4 / 182,0 / 256,1 / 376,6 tok/s | 121,3 / 168,7 / 263,4 / 408,2 / 596,7 tok/s |
| RigMark Quality (12 tareas) | 10/12 | 11/12 |
| 2-Hop Needles 16K a 128K | 21/24 (87,5%) | 22/24 (91,7%) |
| Fidelidad (NLL / PPL) | 1,095354 / 2,9902 | 1,095394 / 2,9904 |
| Capacidad KV BF16 exacta | 1,12M tokens | 2,70M tokens |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo especifico: NVIDIA DGX Spark (GB10, SM121, Blackwell), en 1 o 2 nodos.
- Interconexion para 2 nodos: 2x200GbE RoCE v2, con ejecucion TP=2 y EP=2.
- VRAM estimada: no disponible; el repositorio ocupa 1,5 GB, sin que la model card indique memoria total requerida para inferencia.
- Capacidad de contexto en memoria: 1,12M tokens de KV BF16 exacta en 1 nodo y 2,70M en 2 nodos.
- Compatibilidad con GPU de consumo: no disponible; solo se documenta hardware DGX Spark.
- Opciones de despliegue: SGLang (libreria declarada), con scripts serve_2x.sh para el modo de dos nodos; se mencionan DFlash2, SAM y las utilidades REHIT/TokTier.
- Rendimiento a 1M de contexto: prefill en frio de 1.407 tok/s en 1 nodo y 2.432 tok/s en 2 nodos; decodificacion posterior al TTFT de 81,2 tok/s (1 nodo, 31,7K) y 106,5 tok/s (2 nodos, 31,7K).
- Throughput maximo reportado: 596,7 tok/s en tareas de codigo con C=16 en 2 nodos.

## Comparativa con modelos similares

La informacion disponible solo incluye comparaciones contra otros stacks de despliegue, no contra otros modelos.

| Alternativa | Tipo | Dato comparado | Resultado de Inkling-2-Mini-DGX-Spark |
|---|---|---|---|
| knapcio v2.9.8 | Stack de despliegue (1x Spark) | Decode Code 98,1 tok/s; prefill 8K 5.771 tok/s; C1/C2/C4 69,4 / 99,1 / 151,3 | 105,3 tok/s (+7,3%); 6.447 tok/s (+11,7%); 72,8 / 100,2 / 158,0 |
| Tessera v0.8.0 | Stack de despliegue (1x Spark) | Decode Code 103,0 tok/s | 105,3 tok/s |
| HC6B (anterior) | Stack de despliegue (2x Spark) | Decode Prose 74,1 tok/s; TTFT staggered C4 10,13 s | 86,7 tok/s (+17,0%); 7,93 s (-2,2 s) |
| Vade v0.4.0 TP=2 | Stack de despliegue (2x Spark) | C8 Code 276,3 tok/s | 338,1 tok/s (+22,4%) |

No se dispone de comparativa con modelos base alternativos de tamano o tarea equivalentes.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay informacion sobre otros idiomas.
- La arquitectura, los datos de entrenamiento y las metodologias de alineacion del modelo base no estan documentados en la model card, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- Todas las cifras de rendimiento corresponden a hardware DGX Spark (GB10) y al stack SGLang; no son extrapolables a otras GPU.
- La configuracion de 2 nodos requiere red 2x200GbE RoCE v2; sin ella no es aplicable TP=2/EP=2.
- La decodificacion especulativa DFlash2 se presenta como optimization opt-in; el modo SAM hibrido requiere INKLING2_SAM_HYBRID=1 y el modo B=16 es opt-in.
- La prueba de 2-Hop Needles obtiene 21/24 (87,5%) y 22/24 (91,7%): no hay recall perfecto en recuperacion multi-salto.
- RigMark Quality no supera el total: 10/12 en 1 nodo y 11/12 en 2 nodos.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de producción.
- El autor del repositorio es un usuario individual (cfkydev), no el desarrollador del modelo base, y las mediciones provienen del propio repositorio sin verificacion independiente declarada.
- Metadatos del Hub: 392 descargas y 1 like en la fecha de consulta, con actualizacion el 2026-12-27.

## Enlaces

- Hugging Face: https://huggingface.co/cfkydev/Inkling-2-Mini-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- SparkModelBench: https://github.com/Enntity/sparkmodelbench
