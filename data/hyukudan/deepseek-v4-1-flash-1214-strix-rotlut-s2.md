# hyukudan/DeepSeek-V4.1-Flash-1214-strix-rotlut-S2

## Resumen

DeepSeek-V4.1-Flash-1214-strix-rotlut-S2 es una cuantizacion del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) publicada por el usuario hyukudan en Hugging Face. Se trata de un empaquetado en formato propietario Strix `rot-lut` S2 con un tamano efectivo de 3,0242 bits por peso (bpw), disenado especificamente para el motor `strix-halo-engine-lab` y orientado a ejecucion en hardware AMD Strix Halo y NVIDIA RTX PRO 6000 Blackwell.

El modelo base es una arquitectura MoE (Mixture of Experts) de DeepSeek con 14.225.362.530 parametros segun los metadatos del Hub. La cuantizacion incluye tres clases de matrices diferenciadas por precision: `rot-lut6` para capas densas y de atencion, `rot-lut325` para los expertos enrutados de las capas 0-1 y 34-39, y `rot-lut275` para los expertos de las capas 2-33. El paquete incluye tambien un GGUF base con Engram nativo y un drafter DSpark en MXFP4 para decodificacion especulativa.

Su relevancia radica en que demuestra una tecnica de cuantizacion agresiva (3,02 bpw efectivos) con verificacion SHA-256 de 46.401 matrices y cero valores atipicos, lo que permite ejecutar un modelo MoE de gran tamano en configuraciones de memoria unificada (UMA) de 128 GB o en una unica GPU de 96 GB de VRAM. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | 14.225.362.530 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strix `rot-lut` S2 (3,0242 bpw efectivos); DSpark MXFP4 para el drafter |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rotlut-pack` (empaquetado Strix propietario), GGUF (base slim y drafter DSpark) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con 40 capas identificadas en el informe de cuantizacion. La cuantizacion Strix `rot-lut` S2 aplica tres clases de precision segun el tipo de matriz: `rot-lut6` (321 matrices densas, de atencion, cabeza y compartidas, con un error relativo medio del 0,0474%), `rot-lut325` (21.504 matrices de los expertos `w2` de las 40 capas y `w1/w3` de las capas 0-1 y 34-39, con error relativo medio del 2,7356%) y `rot-lut275` (24.576 matrices `w1/w3` de las capas 2-33, con error relativo medio del 5,3616%). El checkpoint completo tiene un SHA-256 verificado (`8ac07968d1224ad9b07c0f15f7c3eb0035d2d579ce51fc5c849bd5bafaf202ef`) y se verificaron 46.401 de 46.401 matrices sin valores atipicos.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion tecnica destacable de esta publicacion es el formato `rot-lut` S2, que combina rotaciones y tablas de consulta (lookup tables) para lograr una cuantizacion de 2,75/3,25 bpw con errores relativos controlados por clase de matriz. Ademas, se incluye un drafter DSpark en MXFP4 para decodificacion especulativa, lo que acelera la generacion en el motor `strix-halo-engine-lab`.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas del modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan en la informacion disponible.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados en los metadatos).
- Decodificacion especulativa: incluye un drafter DSpark en MXFP4 para acelerar la inferencia.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en hardware Strix Halo: el modelo esta disenado y medido para ejecutarse en configuraciones de 2x AMD Strix Halo con 128 GB de memoria UMA cada una, alcanzando hasta 1.094 tok/s de prefill y 85,8-92,5 tok/s de decode con concurrencia C8. Es adecuado para despliegues en estaciones de trabajo con memoria unificada.
- Inferencia en GPU profesional: en una NVIDIA RTX PRO 6000 Blackwell con 96 GB de VRAM, el modelo alcanza 498-576 tok/s de prefill y 165-179 tok/s de decode en C1, con un tiempo de carga de 41,7 s. Apto para servidores de inferencia de baja latencia.
- Investigacion en cuantizacion: el informe por tensor (`ds41-1214-s2-rotlut-report.tsv`) permite analizar el impacto de diferentes precisiones por clase de matriz, util para estudiar tecnicas de compresion en modelos MoE.
- Evaluacion de decodificacion especulativa: la inclusion del drafter DSpark MXFP4 permite medir el impacto de la decodificacion especulativa en el throughput de generacion.
- Experimentacion con motores de inferencia alternativos: al requerir el motor `strix-halo-engine-lab` (no compatible con llama.cpp estandar), sirve como banco de pruebas para desarrolladores de motores de inferencia.
- Despliegue en entornos con restricciones de memoria: con 3,0242 bpw efectivos, el modelo ocupa 193,92 GiB para el paquete de pesos, lo que permite ejecutar un MoE de 14.225 millones de parametros en configuraciones de memoria que no soportarian el modelo en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las mediciones de throughput del motor `strix-halo-engine-lab`:

| Metrica | 2x AMD Strix Halo (gfx1151) | 1x NVIDIA RTX PRO 6000 Blackwell (sm_120a) |
|---|---|---|
| Prefill | hasta 1.094 tok/s (12K) | 498-576 tok/s (2K/4K) |
| Decode C1 | 36,6-47,2 tok/s (picos 71,4) | 165-179 tok/s |
| Decode C8 | 85,8-92,5 tok/s | no disponible |
| Tiempo de carga | no disponible | 41,7 s |

## Requisitos de hardware

- VRAM/memoria estimada: el paquete `rot-lut` S2 ocupa 193,92 GiB; el GGUF base slim ocupa 198,21 GiB; el drafter DSpark MXFP4 ocupa 7,42 GiB. Se requiere al menos 128 GB de memoria UMA (en 2x Strix Halo) o 96 GB de VRAM (en RTX PRO 6000 Blackwell).
- GPU recomendadas: 2x AMD Strix Halo (gfx1151, 2x 128 GB UMA, USB4) y NVIDIA RTX PRO 6000 Blackwell (sm_120a, 96 GB VRAM).
- Cabe en GPU consumer: no disponible en la informacion proporcionada; los requisitos de memoria (193,92 GiB para el paquete) superan la VRAM de las GPU consumer actuales.
- Opciones de despliegue: exclusivamente el motor `strix-halo-engine-lab`; no es compatible con llama.cpp estandar segun la model card.
- Latencia y throughput: ver tabla de benchmarks. Decode C1 de 165-179 tok/s en RTX PRO 6000 Blackwell y 36,6-47,2 tok/s en 2x Strix Halo; decode C8 de 85,8-92,5 tok/s en 2x Strix Halo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base DeepSeek-V4.1-Flash-1214 no tiene ficha comparativa disponible en esta busqueda, y las alternativas cuantizadas del mismo modelo base no estan documentadas aqui.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; depende del modelo base DeepSeek-V4.1-Flash-1214.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en los metadatos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y distribucion sin restricciones significativas, siempre que se incluya el aviso de copyright.
- Compatibilidad: el modelo requiere el motor `strix-halo-engine-lab` y no funciona con llama.cpp estandar, lo que limita su portabilidad.
- Errores de cuantizacion: las matrices `rot-lut275` (expertos `w1/w3` de capas 2-33) presentan un error relativo medio del 5,3616%, y las `rot-lut325` del 2,7356%, lo que puede degradar la calidad en comparacion con el modelo en precision completa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria.
- El pipeline no esta disponible en los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/hyukudan/DeepSeek-V4.1-Flash-1214-strix-rotlut-S2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Informe de cuantizacion por tensor: `ds41-1214-s2-rotlut-report.tsv` (incluido en el repositorio)
- Motor de inferencia: `strix-halo-engine-lab` (no se proporciona URL en la informacion disponible)
