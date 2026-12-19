# axonis22/muse-glimmer-1.5-legacy-gpu-patches

## Resumen

Muse Glimmer 1.5 legacy GPU patches es un conjunto de parches y scripts publicados por Axonis Pty Limited para hacer funcionar el modelo Muse Glimmer 1.5 30B con decodificacion especulativa DFlash2 y `--split-mode tensor` en servidores multi-GPU NVIDIA Pascal y Volta. No es un modelo de lenguaje en si, sino un repositorio de parches sobre `llama.cpp` que corrige un fallo (`GGML_ASSERT` en `ggml_top_k`) que se produce al usar el modelo borrador DFlash2 junto con tensor split en la version upstream `b13499`.

El repositorio incluye dos lineas de trabajo: un parche de tres ficheros para `llama.cpp` upstream `b13499` (probado en Tesla V100 y Tesla P4) y un backport completo de Muse Glimmer 1.5 sobre el fork `qr0n/p100-llama-cpp` (`b10660`), orientado a Tesla P100 (`sm_60`), que anade el pre-tokenizador `inkling2`, sincroniza el motor de plantillas Jinja y aplica el mismo arreglo de tensor split. Los resultados publicados por el autor muestran ganancias de 2x a 2,5x en velocidad de generacion en P100 y de 2x a 3x en P4.

El interes actual del repositorio radica en que permite ejecutar un modelo de 30B con decodificacion especulativa en hardware legacy (Pascal y Volta) que no recibe soporte de primera clase en el ecosistema, con licencia MIT y scripts de lanzamiento listos para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de parches para `llama.cpp`); el modelo objetivo es Muse Glimmer 1.5 30B |
| Parametros totales | No disponible para el modelo objetivo en la informacion proporcionada (el nombre indica 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K en el script de P100, 131K en el de P4, 128K en el de V100 (segun los scripts incluidos) |
| Tipos de cuantizacion | INT4 Q4_K GGUF (usado en los benchmarks); KV cache f16 y q8_0 mencionados |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo y draft DFlash); parches en formato `.patch` para `llama.cpp` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido tecnico son parches sobre el codigo fuente de `llama.cpp` que afectan a la ruta de decodificacion especulativa DFlash2. El fallo original se produce en `build_dflash2_selector()`, que construye un grafo con `ggml_top_k` sobre un tensor dividido por el eje 0 cuando se activa `LLAMA_SPLIT_MODE_TENSOR`. El parche de tres ficheros hace que el selector solo se construya cuando el modo de split no es tensor; en ese caso `llama_model_dflash_selector_top_k()` devuelve 0 y el driver de borrador muestrea directamente los logits del draft. La pasada de denoising del modelo borrador DFlash2 (5 capas convolucionales mas atencion) se mantiene intacta en todos los modos.

El backport para `qr0n/p100-llama-cpp` (`b10660`) anade cuatro cambios: reconocimiento del pre-tokenizador `inkling2` en `src/llama-vocab.cpp` (estilo GPT-4o, sin BOS, ignorando merges), el mismo fallback de tensor split en `src/llama-model.cpp` y `src/models/dflash.cpp`, la aceptacion del tipo de proyector `muse-glimmer-1.5` y su embedding temporal en `tools/mtmd/clip-impl.h` y `tools/mtmd/models/muse-glimmer.cpp`, y la sincronizacion de 13 ficheros de `common/jinja/` desde upstream `b13499` para que la plantilla de chat de Muse Glimmer 1.5 se renderice correctamente.

## Capacidades

- Ejecucion de Muse Glimmer 1.5 30B en GPUs NVIDIA Pascal (`sm_60`, `sm_61`) y Volta (`sm_70`) mediante `llama.cpp`.
- Decodificacion especulativa DFlash2 con modelo borrador emparejado y `n-max` configurable (los benchmarks usan `n-max 2`).
- Tensor split multi-GPU (`--split-mode tensor`) con el fix aplicado, y otros modos de split (por ejemplo `layer`) sin cambios respecto a upstream.
- Soporte de vision (`mmproj`) en la ruta upstream `b13499` parcheada, probado en 2x Tesla P100 con vision completa y en 3x Tesla P4 con vision en CPU.
- Soporte de plantillas de chat Jinja para Muse Glimmer 1.5 en el backport de P100.
- Pre-tokenizacion `inkling2` (estilo GPT-4o, sin BOS, ignorando merges).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Despliegue de Muse Glimmer 1.5 30B en servidores con Tesla P100 16 GB: el backport sobre `qr0n/p100-llama-cpp` permite cargar el modelo (que el fork original no reconocia por el pre-tokenizador `inkling2`) y alcanzar 44,3-56,3 tok/s con DFlash2 `n-max 2` en 2x P100, frente a 21,5-22,1 tok/s de upstream sin DFlash.
- Aceleracion de inferencia en granjas de Tesla P4 8 GB: el parche de tres ficheros sobre `b13499` levanta la velocidad de 7,6-15,3 tok/s a 20,6-23,7 tok/s en 3x P4 con vision en CPU y 131K de contexto, lo que hace viable el servicio en hardware de bajo consumo.
- Aprovechamiento de Tesla V100 32 GB en modo tensor split: con el parche se pasa de 48,9 tok/s de media a 52,8 tok/s (+8%) manteniendo vision completa y 128K de contexto, util para entornos que ya tienen V100 y quieren exprimirlas sin migrar a Ampere.
- Generacion de codigo en P100: el benchmark del autor reporta 54,9 tok/s en codigo con DFlash2, el mejor resultado de la tabla de P100, adecuado para asistentes de autocompletado en entornos con GPUs legacy.
- Investigacion sobre decodificacion especulativa en hardware antiguo: el repositorio documenta el fallo exacto (`GGML_ASSERT` en `ggml_top_k` bajo tensor split) y la solucion, sirviendo como referencia para otros modelos con draft DFlash2.
- Pruebas de vision en P100 con upstream `b13499` parcheado: el script `run_p4_b13499.sh` y la ruta de vision completa permiten validar `mmproj` en Pascal, aunque el backport de P100 es solo texto.
- Reproduccion de benchmarks: los scripts `run_p100_qr0n.sh`, `run_p4_b13499.sh` y `run_v100_b13499.sh` permiten replicar las cifras publicadas con el GGUF INT4 Q4_K y el draft GGUF correspondiente.

## Benchmarks y rendimiento

Los datos publicados por el autor son velocidades de generacion en un solo stream (tokens por segundo) medidas el 19 de diciembre de 2026 con Muse Glimmer 1.5 30B INT4 Q4_K GGUF y su draft DFlash emparejado.

| Rig | Upstream sin DFlash | Parcheado + DFlash2 `n-max 2` | Ganancia |
|---|---|---|---|
| 2x Tesla P100 16 GB (`sm_60`, backport qr0n) | 21,5-22,1 tok/s | 44,3-56,3 tok/s | 2x-2,5x |
| 3x Tesla P4 8 GB (`sm_61`, upstream b13499) | 7,6-15,3 tok/s | 20,6-23,7 tok/s | 2x-3x |
| 2x Tesla V100 32 GB (`sm_70`, upstream b13499) | 48,9 tok/s de media | 52,8 tok/s de media | +8% |

Detalle de 2x Tesla P100 16 GB (`sm_60`), backport qr0n, 32K de contexto, KV f16, solo texto:

| Configuracion | Velocidad | Notas |
|---|---|---|
| Fork qr0n estandar | No puede cargar Muse 1.5 | Pre-tokenizador `inkling2` / plantilla desconocidos |
| Upstream `b13499` sin DFlash, KV q8_0 | 21,5-22,1 tok/s | Crashea con DFlash2 + tensor split |
| qr0n parcheado sin DFlash | 40,0-40,5 tok/s | 7,9 GB por GPU |
| qr0n parcheado + DFlash2 `n-max 2` | 44,3 tok/s prosa, 54,9 tok/s codigo, 52,1-56,3 tok/s matematicas/geo/haiku | 53%-88% de aceptacion de draft, 9,6-10,2 GB por GPU |

En 2x Tesla P100 con upstream `b13499` y el parche de tres ficheros, con vision completa (`mmproj`), la tabla del autor muestra 21,6 tok/s en generacion de texto sin DFlash; el resto de la tabla (generacion con vision y VRAM por GPU) no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: en 2x Tesla P100 16 GB con el backport qr0n, 7,9 GB por GPU sin DFlash y 9,6-10,2 GB por GPU con DFlash2 `n-max 2` (contexto 32K, KV f16).
- GPUs probadas: Tesla P100 16 GB (`sm_60`), Tesla P4 8 GB (`sm_61`) y Tesla V100 32 GB (`sm_70`).
- Configuraciones de referencia: 2x P100 (solo texto, 32K), 3x P4 (vision en CPU, 131K) y 2x V100 (vision completa, 128K).
- No cabe en GPU consumer moderna por la ruta de parches, que esta orientada a Pascal y Volta; no se proporcionan datos para RTX 4090, A100 ni H100.
- Despliegue: `llama.cpp` (upstream `b13499`, commit `79513e8fb`, o fork `qr0n/p100-llama-cpp` en `b10660`), con scripts de lanzamiento incluidos en `scripts/`.
- Throughput: 44,3-56,3 tok/s en 2x P100, 20,6-23,7 tok/s en 3x P4 y 52,8 tok/s de media en 2x V100, en un solo stream.

## Comparativa con modelos similares

| Aspecto | Este repositorio (parches Muse Glimmer 1.5) | Upstream `llama.cpp` `b13499` sin parche | Fork `qr0n/p100-llama-cpp` sin parche |
|---|---|---|---|
| Funcion | Parches DFlash2 + tensor split y backport P100 | Inferencia base de Muse Glimmer 1.5 | Inferencia optimizada para Tesla P100 |
| Soporte Muse 1.5 en P100 | Si (con backport) | Si, pero crashea con DFlash2 + tensor split | No carga (falta `inkling2` y plantilla) |
| Velocidad en 2x P100 | 44,3-56,3 tok/s | 21,5-22,1 tok/s | No aplica |
| Vision en P100 | No verificada en el backport; si en upstream parcheado | Si | No disponible |
| Licencia | MIT | MIT (proyecto `llama.cpp`) | No disponible |
| Mantenimiento | Repositorio de parches, 0 descargas y 0 likes en el momento de la consulta | Activo | Fork especifico |

No se dispone de datos comparativos frente a otros modelos de 30B en hardware equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- El backport para P100 (`qr0n/p100-llama-cpp`) es solo texto: los refactors de vision `mtmd` entre `b10660` y `b13499` no se backportearon y la vision no se verifico en esa build; para vision en P100 hay que usar upstream `b13499` parcheado.
- El parche de tres ficheros solo se aplica a la version upstream `b13499` (commit `79513e8fb`); otras versiones de `llama.cpp` requeriran adaptacion manual.
- Con tensor split, el selector de candidatos DFlash2 se desactiva y se sustituye por muestreo directo de logits del draft; la calidad puede diferir ligeramente respecto a un split por capas, aunque el autor no reporta metricas de calidad.
- Los benchmarks son de un solo stream y con un GGUF INT4 Q4_K concreto; no hay datos de throughput agregado, latencia bajo carga ni calidad en tareas de razonamiento.
- La licencia MIT del repositorio cubre los parches y scripts, no necesariamente la del modelo Muse Glimmer 1.5 subyacente, que no se especifica en la informacion disponible.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones de uso comercial del modelo objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el autor es un tercero (Axonis Pty Limited) y los parches no forman parte de upstream.
- La fecha de creacion y actualizacion indicada es 2026-12-19, la misma que la de los benchmarks; conviene verificar la vigencia de los commits referenciados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/axonis22/muse-glimmer-1.5-legacy-gpu-patches
- Fork `qr0n/p100-llama-cpp`: no disponible como URL en la informacion proporcionada
- `llama.cpp` upstream (commit `79513e8fb`, build `b13499`): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
