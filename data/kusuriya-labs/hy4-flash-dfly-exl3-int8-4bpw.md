# kusuriya-labs/Hy4-flash-DFly-EXL3-INT8-4bpw

## Resumen

Hy4-flash DFly2 EXL3-INT8 4bpw es un drafter de decodificacion especulativa cuantizado, derivado del modelo base tencent/Hy4-flash y publicado por kusuriya-labs. No es un modelo de lenguaje autonomo: se trata de un modelo auxiliar (drafter) que se empareja con la version cuantizada del modelo objetivo (Hy4-flash-EXL3-INT8-4bpw) para acelerar la generacion mediante decodificacion especulativa con 5 tokens especulativos y capas objetivo en los indices 25, 29, 33, 37 y 41.

El repositorio contiene pesos en formato EXL3-INT8 a 4 bits por peso (bpw) con un tamano aproximado de 406 MiB, generado mediante la herramienta `tools/hy4_flash` del proyecto `rocm_exl3_forme`. La calibracion empleo el corpus mixto estandar incluido en EXL3 (c4, codigo, multilingue, tecnico, wiki, tiny y tokens aleatorios) con 128 filas de 1024 tokens, y 128 filas con 16 anchors para el drafter.

Su relevancia es practica: permite incrementar el throughput de inferencia del modelo Hy4-flash cuantizado en configuraciones ROCm multi-GPU, con incrementos medidos de hasta 3,2x en decode con entradas largas (de 39,0 a 126,3 tok/s con entrada de 2048 tokens en EP=1, TP=4). El repositorio esta marcado para migracion al repositorio unificado `kusuriya-labs/Hy4-flash-EXL3-INT8` (revision `dfly-4bpw`) y sera eliminado despues del 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa sobre transformer (modelo base tencent/Hy4-flash); 5 tokens especulativos, capas objetivo [25, 29, 33, 37, 41] |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 a 4 bpw; tensores excluidos de cuantizacion mantienen precision original |
| Idiomas soportados | no disponibles |
| Licencia | Tencent Hy License 1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (EXL3-INT8) |
| Tamano del repositorio | 0,4 GB (drafter aproximadamente 406 MiB) |
| Modelo base | tencent/Hy4-flash (revision `d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959`) |
| Relacion con el modelo base | cuantizado (derivado modificado) |
| Requiere modelo objetivo | Si: Hy4-flash-EXL3-INT8-4bpw |

## Arquitectura y entrenamiento

El drafter DFly2 es un componente auxiliar de decodificacion especulativa disenado para el modelo tencent/Hy4-flash. Opera prediciendo hasta 5 tokens especulativos que el modelo objetivo verifica en paralelo, extrayendo representaciones de las capas 25, 29, 33, 37 y 41 del transformer objetivo. No se dispone de informacion sobre el numero de parametros del drafter ni sobre su arquitectura interna detallada mas alla de su funcion como modelo de borrador.

La conversion a EXL3-INT8 4 bpw se realizo con `tools/hy4_flash` del proyecto `rocm_exl3_forme`. La calibracion utilizo el corpus mixto estandar de EXL3 (c4, codigo, multilingue, tecnico, wiki, tiny y tokens aleatorios) con 128 filas de 1024 tokens; la calibracion especifica del drafter empleo 128 filas y 16 anchors. Los detalles completos de la conversion se documentan en `conversion_report.json`. No hay informacion sobre datos de entrenamiento del modelo base ni sobre tecnicas de RLHF/DPO aplicadas.

## Capacidades

- Decodificacion especulativa: acelera la generacion del modelo objetivo Hy4-flash mediante la propuesta y verificacion paralela de hasta 5 tokens especulativos.
- Integracion con capas objetivo: utiliza representaciones de las capas 25, 29, 33, 37 y 41 del modelo objetivo para condicionar sus predicciones.
- Compatibilidad con decodificacion greedy: las mediciones publicadas se realizaron con temperatura 0 y decodificacion greedy.
- Soporte multi-requisito: en configuracion EP=4, TP=1 con K adaptativo se midio un rendimiento agregado de 4 peticiones simultaneas.
- No es un modelo autonomo: no genera texto por si solo ni soporta tool calling, agentes, vision, audio ni capacidades multilingues propias.
- No se ha evaluado su calidad (PPL ni benchmarks de calidad); solo se han medido metricas de velocidad y tasa de aceptacion.

## Casos de uso

- Aceleracion de inferencia en produccion con Hy4-flash: el drafter se empareja con el modelo objetivo cuantizado a 4 bpw para aumentar el throughput de generacion. En EP=1, TP=4 con entrada de 2048 tokens se paso de 39,0 a 126,3 tok/s (3,2x), lo que reduce coste por token en despliegues ROCm.
- Servicio de chat de baja latencia: con entradas cortas (128 tokens) el decode sube de 48,1 a 77,1 tok/s en EP=1, TP=4, adecuado para asistentes conversacionales donde la latencia percibida es critica.
- Despliegue multi-GPU en hardware AMD: las mediciones se realizaron en 4 R9700 (32 GiB) con ROCm 10.1, lo que lo hace adecuado para entornos con GPUs AMD donde no hay soporte optimizado de otras alternativas de aceleracion.
- Procesamiento por lotes de alta concurrencia: en EP=4, TP=1 con 4 peticiones concurrentes de 64 tokens se alcanzo 149,3 tok/s en modo normal y 152,6 tok/s con DFly2, util para pipelines batch donde el throughput agregado importa mas que la latencia individual.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia para medir tasas de aceptacion (1,98 en BetterBench code, 1,78 en chat) y comparar configuraciones de K fijo frente a K adaptativo.
- Integracion en entornos de investigacion con shelf: para equipos que trabajan con las implementaciones no fusionadas de shelf (PR #39, #50, #51) y quieren reproducir o extender las mediciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, PPL) en la informacion disponible. Las unicas metricas publicadas son de velocidad y tasa de aceptacion:

| Configuracion | Entrada / salida | Normal | Con DFly2 | Mejora |
|---|---|---|---|---|
| shelf PR #51, EP=1, TP=4, greedy 127 tok, 2a ejecucion | 128 tok entrada | 48,1 tok/s | 77,1 tok/s | 1,60x |
| shelf PR #51, EP=1, TP=4, greedy 127 tok, 2a ejecucion | 2048 tok entrada | 39,0 tok/s | 126,3 tok/s | 3,24x |
| shelf PR #50, EP=4, TP=1, K=4 / adaptativo | 128 tok entrada, 256 tok salida | 50,4 tok/s | 49,3 tok/s | 0,98x |
| shelf PR #50, EP=4, TP=1, K=4 / adaptativo | 4 req x 64 tok salida (agregado) | 149,3 tok/s | 152,6 tok/s | 1,02x |
| Build inicial no fusionado, EP=3 (R9700 + 2x V620), temperatura 0 | 2048 tok ingles fijo | no disponible | 50,65 tok/s | no disponible |
| Build inicial no fusionado, BetterBench code | no disponible | no disponible | 14,22 tok/s, 1,98 aceptados/ronda | no disponible |
| Build inicial no fusionado, BetterBench chat | no disponible | no disponible | 12,31 tok/s, 1,78 aceptados/ronda | no disponible |

Nota: las cifras de PR #50 son anteriores al cambio en los umbrales de conmutacion adaptativa de K.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 406 MiB en EXL3-INT8 4 bpw, mas el modelo objetivo Hy4-flash-EXL3-INT8-4bpw que debe residir en memoria simultaneamente.
- GPU recomendadas: AMD Radeon R9700 (32 GiB) en configuraciones de 1 a 4 unidades; tambien se probo con R9700 + 2x V620 en EP=3.
- Entorno de ejecucion: ROCm 10.1; las mediciones se realizaron sobre GPUs AMD, no hay datos de ejecucion en NVIDIA.
- Cabe en GPU consumer: no hay informacion disponible sobre GPUs consumer; el modelo objetivo completo requiere multiples GPUs profesionales de 32 GiB.
- Opciones de despliegue: exclusivamente mediante la implementacion de shelf (PR #39, no fusionada a 2026-11-25; PR #50 y PR #51 para configuraciones multi-GPU). Transformers por si solo no puede cargar estos pesos. No hay soporte conocido de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,65 tok/s en EP=3 con entrada de 2048 tokens; 126,3 tok/s en EP=1, TP=4 con DFly2 y entrada de 2048 tokens; 152,6 tok/s agregados en EP=4, TP=1 con 4 peticiones concurrentes.

## Comparativa con modelos similares

No se dispone de informacion sobre otros drafters de decodificacion especulativa comparables en la documentacion proporcionada. La comparativa mas directa es con el propio modelo objetivo sin drafter:

| Configuracion | Normal (sin drafter) | Con DFly2 | Licencia |
|---|---|---|---|
| Hy4-flash EXL3-INT8 4bpw, EP=1, TP=4, entrada 2048 tok | 39,0 tok/s | 126,3 tok/s | Tencent Hy License 1.0 |
| Hy4-flash EXL3-INT8 4bpw, EP=4, TP=1, 4 req concurrentes | 149,3 tok/s | 152,6 tok/s | Tencent Hy License 1.0 |

No hay datos disponibles de alternativas como EAGLE, Medusa o drafters propios de otros modelos.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse sin el modelo objetivo Hy4-flash-EXL3-INT8-4bpw; Transformers por si solo no carga estos pesos.
- Dependencia de implementaciones no fusionadas: requiere shelf PR #39 (sin fusionar a 2026-11-25), PR #50 o PR #51; el soporte puede cambiar o romperse.
- Sin evaluacion de calidad: no se han medido PPL ni benchmarks de calidad; solo velocidad y tasa de aceptacion. No hay garantia de que la salida coincida con la del modelo objetivo sin drafter.
- Beneficio dependiente de la carga: en EP=4, TP=1 con peticiones concurrentes el drafter no aporta mejora (0,98x y 1,02x); el beneficio aparece con entradas largas y configuraciones EP=1, TP=4.
- Restricciones de licencia: Tencent Hy License 1.0 no equivale a Apache 2.0. La seccion 10 exige licencia escrita adicional para negocios MaaS con ingresos totales superiores a 50 millones de USD en 12 meses o mas de 100 millones de usuarios activos mensuales, con excepcion para uso interno (seccion 10.3). La redistribucion requiere incluir la licencia, indicar cambios y mantener avisos.
- Repositorio en migracion: sera eliminado despues del 31 de diciembre de 2026; las descargas nuevas deben usar `kusuriya-labs/Hy4-flash-EXL3-INT8` con `--revision dfly-4bpw`.
- Hardware restringido: solo hay mediciones en GPUs AMD con ROCm 10.1; no hay datos de rendimiento en NVIDIA ni en GPUs consumer.
- Idiomas: no hay informacion sobre idiomas soportados; las mediciones publicadas usan entradas en ingles y BetterBench.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Hy4-flash-DFly-EXL3-INT8-4bpw
- Repositorio unificado (migracion): https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8/tree/dfly-4bpw
- Modelo objetivo 4 bpw: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- shelf PR #39 (implementacion Hy4-flash): https://github.com/kusuriya-labs/shelf/pull/39
- shelf PR #50: https://github.com/kusuriya-labs/shelf/pull/50
- shelf PR #51: https://github.com/kusuriya-labs/shelf/pull/51
