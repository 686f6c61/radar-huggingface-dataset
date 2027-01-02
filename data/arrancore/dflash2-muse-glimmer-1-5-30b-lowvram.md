# ARRANCORE/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM

## Resumen

DFlash2-Muse-Glimmer-1.5-30B-LowVRAM es un modelo borrador (*draft model*) para decodificación especulativa, cuantizado en GGUF y publicado por el usuario ARRANCORE. No es un modelo de lenguaje autónomo: es el asistente oficial DFlash-2 de Muse Glimmer 1.5 30B, recuantizado tensor por tensor para reducir el consumo de VRAM del borrador. Su propósito es acelerar la inferencia del modelo objetivo Muse Glimmer 1.5 30B (dense, 30B) mediante decodificación especulativa, manteniendo la tasa de aceptación de tokens (tau) prácticamente idéntica a la del borrador oficial.

El modelo ocupa 4,6 GB en el repositorio de Hugging Face y declara 2.772.159.744 parámetros en los metadatos del Hub. La tarjeta principal, `LowVRAM-L3.gguf`, reduce la VRAM del borrador de 1.557 MiB (Q4_K oficial) a 849 MiB, un 45,5 % menos, lo que libera unos 708 MiB en tarjetas de 16 GB. Se ejecuta en `llama.cpp` estándar con `--spec-type draft-dflash`, probado en el build 12345, sin necesidad de entrenamiento ni de recompilación especial.

Es relevante porque la decodificación especulativa suele ser inviable en GPUs de consumo cuando el borrador y el modelo principal compiten por la misma VRAM. Esta cuantización mixta permite desplegar el 30B completo más el borrador en una tarjeta de 16 GB sin sacrificar calidad de draft. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (drafter) para decodificacion especulativa DFlash-2; arquitectura no detallada en la informacion disponible |
| Parametros totales | 2.772.159.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica de forma autonoma; en la practica la ventana la fija el modelo objetivo (hasta 327.680 tokens con f16 KV segun la model card) |
| Tipos de cuantizacion | Mixta: FFN en IQ2_XXS (con matriz de importancia propia) o Q2_K/Q3_K segun tarjeta; atencion, fc y conv en Q3_K; selectores en Q6_K, Q8_0 o Q3_K; 81 tensores en total |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Variantes disponibles en el repositorio:

| Tarjeta | VRAM del borrador | Configuracion | Veredicto segun el autor |
|---|---:|---|---|
| LowVRAM-L3.gguf | 849 MiB (-45,5 %) | FFN IQ2_XXS con imatrix, atencion/fc/conv Q3_K, selectores Q6_K | Recomendada; tau +3,4 % vs oficial (ruido) |
| LowVRAM-L1b.gguf | 1.285 MiB (-17,5 %) | FFN Q3_K, selectores Q8_0, sin imatrix | Respaldo sin calibracion |
| LowVRAM-L1a.gguf | 1.223 MiB (-21,5 %) | FFN Q3_K, selectores Q3_K | tau -3,7 % vs oficial (ruido) |
| LowVRAM-L2b.gguf | 986 MiB (-36,6 %) | FFN Q2_K ciego, atencion Q3_K | tau -6,9 %, reemplazada por L3 |

## Arquitectura y entrenamiento

El modelo es un borrador para decodificacion especulativa DFlash-2 asociado a Muse Glimmer 1.5 30B, declarado en los metadatos con `base_model_relation: drafter`. El autor indica explicitamente que no se ha realizado entrenamiento: se trata de los pesos publicados del borrador oficial recuantizados tensor por tensor. Para la FFN de la variante L3 se uso una matriz de importancia (*imatrix*) recopilada por el propio autor, mientras que las capas de atencion, fc y conv_proj se mantienen en 3 bits tras medir que ninguna pierde tau.

Un detalle arquitectonico clave es que el borrador no incluye *token embedding* ni cabeza de salida propios: los toma prestados del modelo objetivo en ejecucion, de modo que el archivo GGUF constituye todo el coste de VRAM del borrador salvo su propia KV cache (unos 45 MiB). La model card senala que las dos tablas de selectores son los grupos sensibles a la precision, mientras que la FFN no lo es; sobre esa base se llego a la asignacion mixta de tipos. La arquitectura concreta del transformer subyacente (numero de capas, dimensiones, atencion) no esta detallada en la informacion disponible.

## Capacidades

- Generacion de tokens candidatos en decodificacion especulativa para acelerar Muse Glimmer 1.5 30B.
- Perfil de decodificacion medido con `n_max 4` y drafting probabilistico, entre un 18 % (codigo) y un 45 % (prosa) mas rapido que con `n_max 15`.
- Compatibilidad con `llama.cpp` estandar mediante `--spec-type draft-dflash` y `--model-draft`; requiere un build que conozca la arquitectura `muse-glimmer` (builds oficiales desde finales de noviembre de 2026).
- Funciona con el modelo objetivo en cuantizacion IQ2_S sobre GPU de 16 GB y tambien en tarjetas mayores para aumentar contexto o *batch*.
- Soporta trayectorias de llamada a herramientas del agente: +1 % / +0,6 % frente al borrador oficial segun la model card.
- Se beneficia de ajustes de contextos: 327.680 tokens con KV f16, 393.216 con KV q8_0 y 524.288 o mas con KV q4_0, manteniendo 4/4 en pruebas de agujas.
- No tiene capacidad conversacional propia; hereda la conducta y el vocabulario del modelo objetivo.

## Casos de uso

- Despliegue de Muse Glimmer 1.5 30B en GPU de consumo de 16 GB: el borrador L3 ocupa 849 MiB y deja espacio para el tronco IQ2_S y KV f16, permitiendo decodificacion especulativa en tarjetas donde el borrador oficial Q4_K (1.557 MiB) no cabria con el contexto deseado.
- Generacion de codigo asistida en local: con `n_max 4` y drafting probabilistico la model card reporta hasta un 18 % de aceleracion en codigo, util para entornos de autocompletado o generacion en lote sobre repositorios.
- Redaccion y resumen de prosa larga: la aceleracion reportada llega al 45 % en prosa, escenario habitual de servidores locales que maximizan tokens por segundo.
- Agentes con llamada a herramientas: el borrador conserva las trayectorias de tool-calling (+1 % / +0,6 % frente al oficial), por lo que encaja en pipelines de agentes de varios pasos que necesitan latencia baja.
- Servidores con contexto extendido: con KV q8_0 o q4_0 se alcanzan ventanas de 393.216 a 524.288 tokens, util en procesamiento de documentos extensos con pruebas de agujas a 4/4.
- Evaluacion de decodificacion especulativa en investigacion: el repositorio publica la asignacion de tipo de los 81 tensores y la imatrix, lo que permite reproducir el proceso de recuantizacion y comparar configuraciones de precision mixta en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta unicamente metricas de la decodificacion especulativa:

| Metrica | Resultado |
|---|---|
| VRAM del borrador (L3) | 849 MiB, -45,5 % frente al Q4_K oficial (1.557 MiB) |
| Tau frente al borrador oficial | +3,4 % sobre 12 pares (9+/3-, considerado ruido) |
| Tau frente a la tarjeta 1.0.0 | -1,2 % |
| Decodificacion frente al oficial | +4,9 % |
| Trayectorias de tool-calling | +1 % / +0,6 % |
| Aceleracion con perfil medido (`n_max 4`) | +18 % en codigo, +45 % en prosa frente a `n_max 15` |
| Pruebas de agujas | 4/4 en todos los tipos de KV probados |

## Requisitos de hardware

- VRAM del borrador: 849 MiB con la tarjeta L3 (mas unos 45 MiB de KV cache propia); 986 a 1.285 MiB con las tarjetas L1a, L1b y L2b.
- Modelo objetivo: Muse Glimmer 1.5 30B cuantizado (IQ2_S, GSQ-RCO) sobre el que se ejecuta el borrador; el autor indica que con esa cuantizacion el conjunto cabe en una GPU de 16 GB.
- GPUs compatibles: cualquier GPU con soporte llama.cpp; la model card cita explicitamente el caso de 16 GB y recomienda dejar al menos medio gigabyte libre tras la carga. No se enumeran modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Ajuste de contexto segun tarjeta: al menos 327.680 tokens con KV f16, 393.216 con `-ctk q8_0 -ctv q8_0` y 524.288 o mas con `q4_0`.
- Herramientas de despliegue: `llama-server` de `llama.cpp` (build 12345 probado; builds estandar con arquitectura `muse-glimmer` desde finales de noviembre de 2026). No se mencionan vLLM, Ollama ni TGI.
- Parametros de ejecucion recomendados: `--spec-draft-n-max 4 --spec-draft-p-min 0 --spec-draft-sampling probabilistic -c 32768 -ub 256 -ctk f16 -ctv f16 --temp 1.0 --top-p 0.95 --top-k 64 --min-p 0 -t 1 --jinja`.
- Latencia y throughput: se reporta +4,9 % de decodificacion frente al borrador oficial y entre un 18 % y un 45 % de mejora con el perfil medido; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de otros borradores comparables (por ejemplo, el borrador oficial Q4_K de Muse Glimmer 1.5 30B) mas alla de las cifras de la propia model card:

| Borrador | VRAM | Tau vs oficial | Licencia | Formato |
|---|---:|---|---|---|
| DFlash2 LowVRAM-L3 (este) | 849 MiB | +3,4 % (ruido) | Apache-2.0 | GGUF |
| DFlash2 oficial Q4_K | 1.557 MiB | referencia | no disponible | no disponible |
| DFlash2 LowVRAM-L1b | 1.285 MiB | -1,3 % (ruido) | Apache-2.0 | GGUF |
| DFlash2 LowVRAM-L1a | 1.223 MiB | -3,7 % (ruido) | Apache-2.0 | GGUF |
| DFlash2 LowVRAM-L2b | 986 MiB | -6,9 % | Apache-2.0 | GGUF |

## Limitaciones y advertencias

- No es un modelo autonoma: requiere el modelo objetivo Muse Glimmer 1.5 30B y un build de `llama.cpp` compatible con la arquitectura `muse-glimmer` y con `--spec-type draft-dflash`.
- Los datos de tau frente al borrador oficial corresponden a 12 pares y el propio autor los califica de ruido; no hay evidencia estadistica solida de mejora ni de perdida.
- Los idiomas soportados no estan declarados en los metadatos ni en la model card.
- La cuantizacion de la FFN a IQ2_XXS (2 bits) con imatrix propia introduce una dependencia de los datos de calibracion del autor; la variante sin imatrix es L1b.
- El borrador carece de embedding y de cabeza de salida propios; si se cambia el modelo objetivo o su tokenizador, el borrador deja de ser valido.
- Se necesita medio gigabyte de VRAM libre tras la carga en el caso de 16 GB; el incumplimiento puede provocar fallos de asignacion o caidas a disco.
- El perfil de flag recomendado no son los valores por defecto de `llama.cpp`: hay que pasarlos explicitamente para obtener el rendimiento medido.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Muse Glimmer 1.5 30B puede tener condiciones propias que no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de codigo y perfil de mediciones: https://github.com/vmfu/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM
- Licencia del repositorio: https://github.com/vmfu/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM/blob/main/LICENSE
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Documentacion del formato GGUF: https://huggingface.co/docs/hub/gguf
