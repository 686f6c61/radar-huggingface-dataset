# ARRANCORE/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM

## Resumen

DFlash2-Muse-Glimmer-1.5-30B-LowVRAM es un conjunto de tres tarjetas GGUF de cuantizacion mixta que contienen el modelo borrador (draft model) oficial de decodificacion especulativa DFlash-2 para el modelo denso Muse Glimmer 1.5 30B de meta-models. Lo publica el usuario ARRANCORE en Hugging Face bajo licencia Apache 2.0 y no implica ningun entrenamiento ni ajuste: son los pesos oficiales del drafter re-cuantizados tensor a tensor para reducir su huella de VRAM.

El problema que resuelve es de memoria en tarjetas de 16 GB. Con el tronco Muse Glimmer 1.5 30B en IQ2_S, el drafter oficial Q4_K anade 1 557 MiB de VRAM, cantidad que en este modelo equivale directamente a ventana de contexto (el KV cache solo crece en las 13 capas globales, a 13,3 KiB por token en f16). Las tres variantes publicadas reducen esa huella a 1 285, 1 223 y 986 MiB respectivamente, sacrificando entre 0 % y un 6,9 % de la tasa de aceptacion (tau) del borrador.

El repositorio incluye ademas un perfil de inferencia medido sobre el tronco denso: `n_max 4` con muestreo probabilistico resulta entre un 18 % (codigo) y un 45 % (prosa) mas rapido que el valor habitualmente citado de `n_max 15`. El drafter tiene 2,66 B de parametros, de los cuales el 75 % corresponde al FFN de sus cinco bloques, y no dispone de embedding de tokens ni de cabeza de salida propios: los toma prestados del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (draft model) para decodificacion especulativa DFlash-2; 5 bloques con atencion SWA-2048 y 81 tensores en total |
| Parametros totales | 2,66 B (drafter) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Depende del tronco; el drafter usa SWA 2048. Perfil medido con `-c 32768` y margen para 294 912 tokens con KV f16 y la tarjeta oficial, al menos 327 680 con las variantes LowVRAM |
| Tipos de cuantizacion | Q4_K oficial; variantes L1b (FFN Q3_K, selectores Q8_0), L1a (FFN Q3_K, selectores Q3_K) y L2b (FFN Q2_K, atencion Q3_K) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El drafter DFlash-2 es un modelo auxiliar de decodificacion especulativa de 2,66 B de parametros distribuidos en cinco bloques. Su composicion interna es: 75 % del computo en los FFN de los cinco bloques, 13 % en las proyecciones de atencion, 8 % en la proyeccion de caracteristicas y 4 % en las dos tablas de selectores. No tiene embedding de tokens ni cabeza de salida propios; ambos se reutilizan del modelo objetivo en ejecucion, de modo que el archivo GGUF constituye el coste completo del drafter, mas 45 MiB de su propio KV cache con ventana SWA de 2048.

No hay entrenamiento involucrado en este repositorio: las tres tarjetas son re-cuantizaciones tensor a tensor de los pesos oficiales publicados por meta-models, sin matriz de importancia ni fine-tuning. El autor partio de la asignacion oficial Q4_K (con dos tensores FFN-down y dos atencion-V en Q6_K) y fue modificando un grupo de tensores cada vez para medir hasta donde puede degradarse la precision antes de que el borrador deje de predecir. El resultado son tres compromisos documentados: L1b (FFN Q3_K, selectores Q8_0) con paridad de tau y 1 285 MiB; L1a (FFN Q3_K, selectores Q3_K) con tau -3,7 % y 1 223 MiB; y L2b (FFN Q2_K, atencion Q3_K) con tau -6,9 % y 986 MiB. El tipo de cada uno de los 81 tensores esta documentado en el directorio `tensor-allocation/`.

## Capacidades

- Decodificacion especulativa (drafting) para acelerar la generacion del modelo objetivo Muse Glimmer 1.5 30B en llama.cpp.
- Aceleracion medida del 18 % en codigo y hasta el 45 % en prosa con `n_max 4` y muestreo probabilistico frente a `n_max 15`.
- No es un modelo autonomo de generacion: no produce respuestas por si mismo, sino propuestas de tokens que el tronco verifica.
- Reutiliza el embedding de tokens y la cabeza de salida del modelo objetivo, por lo que no anade tablas propias.
- Compatible con el perfil de inferencia documentado: `--spec-type draft-dflash`, `--spec-draft-n-max 4`, `--spec-draft-p-min 0`, `--spec-draft-sampling probabilistic`.
- Soporte de contexto largo condicionado al tronco: el autor reporta 294 912 tokens con KV f16 y la tarjeta oficial, al menos 327 680 con las LowVRAM, 393 216 con KV q8_0 y 524 288 o mas con q4_0, manteniendo 4/4 en pruebas de aguja.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento propios; dependen integramente del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en GPU de 16 GB: sustituir el drafter oficial Q4_K por la variante L1b libera 272 MiB de VRAM a paridad de tasa de aceptacion, lo que permite ampliar la ventana de contexto en unos 20 000 tokens con KV f16 o unos 39 000 con q8_0.
- Despliegue de contexto largo en una sola tarjeta: con L2b se liberan 571 MiB, equivalentes a unos 43 000 tokens de contexto f16 o 82 000 con q8_0, a cambio de un 6,9 % menos de tau, adecuado para tareas de resumen o recuperacion sobre documentos extensos donde el contexto pesa mas que la velocidad de decodificacion.
- Servicio de generacion de codigo con llama-server: el perfil medido con `n_max 4` y muestreo probabilistico rinde un 18 % mas que `n_max 15` en codigo, por lo que es la configuracion recomendada para asistentes de programacion autohospedados.
- Generacion de prosa y chat conversacional: en prosa la mejora del perfil alcanza el 45 %, lo que convierte al drafter en la opcion indicada para bots conversacionales de turnos largos sobre el tronco denso.
- Ajuste de presupuesto de VRAM en entornos con escritorio activo: las mediciones del autor se tomaron en una RTX 4070 Ti SUPER con aproximadamente 1 GiB ocupado por el escritorio; las variantes LowVRAM dejan 4 271 MiB libres tras la carga con L1b, margen que el autor recomienda mantener en al menos 500 MiB.
- Evaluacion comparativa de cuantizaciones de drafters: el directorio `tensor-allocation/` documenta los 81 tensores de la tarjeta oficial, cuatro layouts propios y una mezcla comunitaria, util para reproducir el analisis de sensibilidad por grupo de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente metricas internas de tasa de aceptacion (tau) y de VRAM:

| Variante | Tamano | VRAM drafter | Ahorro | Tau relativo |
|---|---:|---:|---:|---:|
| Oficial Q4_K | no disponible | 1 557 MiB | referencia | referencia |
| LowVRAM-L1b | 1,36 GB | 1 285 MiB | -17,5 % | paridad |
| LowVRAM-L1a | 1,30 GB | 1 223 MiB | -21,5 % | -3,7 % |
| LowVRAM-L2b | 1,05 GB | 986 MiB | -36,6 % | -6,9 % |

Perfil de inferencia medido (tronco denso, `n_max 4` con muestreo probabilistico frente a `n_max 15`): +18 % en codigo y +45 % en prosa.

## Requisitos de hardware

- VRAM del drafter: 1 557 MiB (oficial), 1 285 MiB (L1b), 1 223 MiB (L1a), 986 MiB (L2b), mas 45 MiB de KV cache propio con SWA 2048, independiente del contexto.
- Presupuesto completo medido en tarjeta de 16 GB con tronco IQ2_S, 32k de contexto, KV f16 y `-ub 256`: pesos del tronco 8 681 MiB, KV de las 13 capas globales 416 MiB por 32k tokens (234 MiB con q8_0, 124 MiB con q4_0), KV de las 39 capas locales SWA-2048 98 MiB constantes, buffers de computo 102 + 239 MiB.
- VRAM libre tras la carga: 4 271 MiB con L1b, 4 020 MiB con la tarjeta oficial y 4 569 MiB con L2b.
- GPU de referencia del autor: RTX 4070 Ti SUPER con aproximadamente 1 GiB de escritorio activo. El proyecto esta dimensionado explicitamente para tarjetas de 16 GB; no se proporcionan datos para A100, H100 ni otras GPU de datacenter.
- Despliegue: llama.cpp con soporte de la arquitectura `muse-glimmer` (builds estandar desde finales de noviembre de 2026; todas las cifras del autor proceden del build 12345), mediante `llama-server` con `--model-draft` y `--n-gpu-layers-draft 99`.
- Ajustes recomendados: `-ub 256` libera 341 MiB con una diferencia de prefill dentro del ruido entre ejecuciones; `-ub 512` mejora un 2,5 % el prefill a costa de 204 + 478 MiB de buffers; `-t 1` es suficiente porque el tronco corre integramente en GPU.
- Latencia y throughput absolutos: no disponibles. Solo se publican mejoras relativas del perfil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Muse-Glimmer-1.5-30B-LowVRAM (L1b) | 2,66 B (drafter) | Segun tronco; SWA 2048 propio | Tau en paridad con el oficial; 1 285 MiB | Apache 2.0 | Hugging Face, GGUF |
| Drafter oficial DFlash-2 de Muse Glimmer 1.5 30B | 2,66 B (drafter) | Segun tronco | Tau de referencia; 1 557 MiB | Apache 2.0 | Hugging Face, Q4_K |
| Mezcla comunitaria comparada por el autor | no disponible | no disponible | no disponible | no disponible | Documentada en `tensor-allocation/` |

No se dispone de datos de otros drafters alternativos para el mismo tronco en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es autonomo: sin el tronco Muse Glimmer 1.5 30B y un build de llama.cpp con soporte de `muse-glimmer` no puede ejecutarse.
- Las variantes L1a y L2b degradan la tasa de aceptacion (-3,7 % y -6,9 %); el autor describe la tendencia de L2b como visiblemente negativa, por lo que L1b es la opcion recomendada para produccion.
- El perfil de inferencia (`n_max 4`, muestreo probabilistico, `-ub 256`, `-t 1`) procede de mediciones sobre un tronco denso concreto y una GPU concreta; no son valores por defecto y pueden no transferirse a otros troncos o configuraciones.
- El recuento de parametros del repositorio figura como no verificado en los metadatos de Hugging Face; las cifras de VRAM proceden de las mediciones del autor, no de una validacion independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.
- No se declaran idiomas soportados; las capacidades linguisticas dependen del tronco.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un drafter, cualquier sesgo del tronco se hereda en la generacion final.
- Licencia Apache 2.0 en este repositorio, pero el uso del tronco base queda sujeto a los terminos de meta-models/Muse-Glimmer-1.5-30B, que no se detallan aqui.
- El autor advierte de mantener al menos 500 MiB libres tras la carga para evitar fallos por falta de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio del proyecto (licencia): https://github.com/vmfu/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM
- Perfil de inferencia completo: `profile.md` en el repositorio de Hugging Face
- Asignacion de tensores: directorio `tensor-allocation/` en el repositorio de Hugging Face
- Diagrama de VRAM: `diagrams/vram.svg` en el repositorio de Hugging Face
