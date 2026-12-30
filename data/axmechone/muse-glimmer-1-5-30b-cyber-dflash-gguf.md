# axmechone/Muse-Glimmer-1.5-30B-cyber-DFlash-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del cabezal "drafter" DFlash2 para el modelo base Muse-Glimmer-1.5-30B, publicado por el usuario axmechone. No es un modelo conversacional autonomo: es un modelo borrador (draft model) pensado para decodificacion especulativa en llama.cpp, que se apoya en los embeddings y en la cabeza de salida del modelo objetivo en ejecucion.

El aporte principal es la re-cuantizacion tensor a tensor del cabezal oficial DFlash2 de Meta para reducir su huella en disco y en VRAM por debajo de 1 GiB de pesos (849,1 MiB en la variante LowVRAM), frente a los 1,88-2,96 GB de las cuantizaciones oficiales Q4_K_M y Q8_0. En tarjetas de 32 GB de VRAM esto libera aproximadamente 1 GiB que puede dedicarse a contexto o a margen de ejecucion.

Su relevancia actual es practica: reduce el coste marginal de la decodificacion especulativa sobre objetivos Muse-Glimmer-1.5-30B, con ganancias medidas de hasta ~3x en generacion de codigo y 1,5-2x en prosa y dominios ciberseguridad, sin necesidad de reentrenar el drafter entre fine-tunes distintos del mismo modelo base. Los parametros totales declarados en metadatos del Hub son 2.772.159.744, muy por debajo de los 30B nominales del modelo objetivo, lo que confirma que se trata del cabezal borrador y no del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (drafter de decodificacion especulativa con capas de atencion no causal; metadata: `general.architecture = dflash`, `block_size = 16`, `conv_kernel_size = 2`, `conv_group_size = 16`, `selector_rank = 256`, `selector_top_k = 16`, `target_layers = [2, 14, 26, 38, 50]`, `attention.causal = false`, sliding window 2048 en las 5 capas del drafter) |
| Parametros totales | 2.772.159.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible como valor propio del drafter; depende del modelo objetivo (en el ejemplo de uso se configura `-c 131072` en el servidor) |
| Tipos de cuantizacion | GGUF. LowVRAM: FFN `IQ2_XXS` con matriz de importancia calibrada, attention/fc/conv `Q3_K`, `selector_hidden` `Q4_K`, tablas del selector `Q6_K`, norms `F32`. Balanced: FFN `Q3_K`, attention/fc/conv `Q4_K`, tablas del selector `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |
| Tamano de los ficheros | LowVRAM: 861,6 MiB (903.472.896 B); Balanced: 1297,5 MiB (1.360.567.552 B) |
| Tamano del repositorio | 2,3 GB |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-assistant` |
| Pipeline | text-generation |
| SHA-256 | LowVRAM: `722a35b8367806dc56641aee092eba343f1472d9efc09ce6e32cf1fae4003de8`; Balanced: `9e56fe0a2600f82e13b33a278f1aed0a03f25818529446ba8a51248a0d023a38` |

## Arquitectura y entrenamiento

El drafter sigue el diseno DFlash2 del cabezal asistente oficial de Meta: 5 capas de borrador con atencion no causal y ventana deslizante de 2048 tokens, que consumen las salidas de las capas 2, 14, 26, 38 y 50 del modelo objetivo (`target_layers`). Incorpora convoluciones con kernel 2 y agrupacion 16, y un mecanismo de seleccion con rango 256 y top-k 16, mas un `selector_hidden` dedicado. El bloque de entrenamiento es de 16 tokens, por lo que en inferencia se recomienda `--spec-draft-n-max 15` (bloque completo menos el token ancla); el servidor lo limita a `block_size - 1`.

El autor no entrena el modelo: re-cuantiza tensor a tensor el cabezal oficial para minimizar el coste en VRAM. La variante LowVRAM usa una matriz de importancia calibrada para los tensores FFN en `IQ2_XXS`, mientras que la variante Balanced prescinde de esa matriz. Las tablas del selector se mantienen en mayor precision (`Q6_K`/`Q8_0`) porque concentran la mayor parte de la calidad util, segun las mediciones del autor. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO propios, ya que el entrenamiento corresponde al cabezal oficial de Meta.

## Capacidades

- Decodificacion especulativa como drafter para objetivos Muse-Glimmer-1.5-30B en llama.cpp, aceptando hasta bloques de 15 tokens candidatos por ronda de verificacion.
- Generacion de prosa, codigo y texto de dominio ciberseguridad (los tres dominios medidos en la model card).
- Compatible con servidores con endpoint (`endpoints_compatible`) y con `llama-server --jinja`.
- Funciona con multiples fine-tunes del mismo modelo base, incluida una variante abliterada, sin reentrenar el drafter.
- No soporta conversacion autonoma: necesita siempre el modelo objetivo para generar tokens (toma prestados embeddings y cabeza de salida).
- No dispone de capacidades de vision, audio ni tool calling propias; dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en GPU de 32 GB: emplear la variante LowVRAM (~849 MiB de pesos) junto con un objetivo Muse-Glimmer-1.5-30B en `Q6_K` permite decodificacion especulativa con un coste marginal de ~1,5 GiB de VRAM total (pesos + KV + buffers), obteniendo entre 1,5x y 2x de velocidad en prosa y ciberseguridad, y hasta ~3x en codigo.
- Asistente de programacion autohospedado: con `--spec-draft-n-max 15` y bloques de 16 tokens, el drafter acelera completados de codigo de forma destacada (mean len 5,45 y 111 tok/s en la prueba de codigo con L40S frente a 30,7 tok/s sin drafter), adecuado para pipelines de edicion de codigo con latencia interactiva.
- Analisis y generacion de texto de ciberseguridad: el cabezal se midio sobre un fine-tune de ciberseguridad, aunque el autor indica que no es especifico de ese dominio; funciona con cualquier objetivo Muse-Glimmer-1.5-30B, lo que permite usarlo en informes tecnicos de seguridad o triaje de logs.
- Servidores multi-slot con contexto largo: la model card incluye una configuracion medida a 786.432 tokens de contexto con `--parallel 3 --kv-unified` y cache KV `q8_0`, en la que el drafter anade solo ~1509 MiB a un presupuesto de 32 GB. Util para despliegues de atencion al cliente o analisis de documentos extensos en una sola GPU.
- Optimizacion de coste en GPU profesionales de gama media (L40S, V100): al liberar ~1 GiB respecto a las cuantizaciones oficiales, se puede aumentar la ventana de contexto o el tamano de lote (`--batch-size 4096`, `--ubatch-size 1024`) sin superar la VRAM disponible.
- Integracion en despliegues llama.cpp existentes: basta sustituir las opciones de drafter por `-md <fichero>`, `--spec-type draft-dflash2`, `--spec-draft-n-max 15` y `--spec-draft-p-min 0`, sin modificar el objetivo ni la configuracion de cache.
- Evaluacion de fine-tunes propios: el autor verifico que el mismo drafter LowVRAM funciona igual con dos fine-tunes distintos de la misma base sin reentrenamiento (mean len 8,74 / 2,66 / 2,37 en el segundo objetivo), lo que simplifica el despliegue de variantes personalizadas.

## Benchmarks y rendimiento

Mediciones del autor en una sola NVIDIA L40S, llama.cpp `1d113fe`, contexto 8192, `-ub 512`, flash attention activado, KV en f16, `temp 1.0 / top_p 0.95 / top_k 64 / min_p 0`, semilla 42, 300 tokens generados y tres prompts (codigo, prosa, ciberseguridad). `mean len` es 1 + tokens aceptados por ronda de verificacion (metrica independiente del hardware).

| Drafter | mean len (codigo / prosa / cyber) | Aceptacion | tok/s (codigo / prosa / cyber) |
|---|---|---|---|
| Ninguno (solo objetivo) | 1 / 1 / 1 | — | 30,7 / 30,8 / 30,8 |
| Este repo, LowVRAM | 5,45 / 3,32 / 2,55 | 29,7% / 15,9% / 10,5% | 111,0 / 74,1 / 56,8 |
| Este repo, Balanced | 4,18 / 3,11 / 2,35 | 21,2% / 14,2% / 9,2% | 88,6 / 69,3 / 52,2 |
| Oficial Q4_K_M (1,88 GB) | 6,41 / 2,93 / 2,51 | 36,0% / 13,1% / 10,3% | 128,8 / 64,6 / 55,4 |
| Oficial Q8_0 (2,96 GB) | 4,50 / 2,79 / 2,46 | 23,3% / 12,0% / 9,9% | 91,5 / 59,4 / 52,7 |

Segundo objetivo medido (fine-tune abliterado en `Q6_K`) con la version LowVRAM: mean len 8,74 / 2,66 / 2,37 a 134 / 54 / 49 tok/s. En una tarjeta limitada por memoria de 32 GB (sin drafter, ~25 tok/s en una V100 a `Q6_K`) el autor estima mejoras de 1,5-2x en prosa y ciberseguridad y hasta ~3x en codigo.

Presupuesto de VRAM estimado por el autor a 786.432 tokens de contexto, `--parallel 3 --kv-unified`, KV `q8_0`, `--batch-size 4096 --ubatch-size 1024`: pesos del drafter 849 MiB, KV del drafter 140 MiB, buffer de entrada de capas del objetivo (5 x 6656 x 4096, F32) 520 MiB; total anadido por el borrador ~1509 MiB. El presupuesto completo en 32 GB es: pesos objetivo 20,7 GiB, KV objetivo 5,2 GiB, buffers de computo 2,4 GiB, drafter 1,5 GiB, total ~30,6 GiB. El coste de KV en `q8_0` es de ~6,74 MiB por 1000 tokens en este objetivo (13 capas de atencion completa).

## Requisitos de hardware

- VRAM del drafter: 849,1 MiB de pesos en LowVRAM y 1285,1 MiB en Balanced; coste marginal total medido de ~1509 MiB (incluye KV de 140 MiB y buffer de capas de 520 MiB) con la configuracion indicada a 786K de contexto.
- VRAM del conjunto objetivo + drafter: ~30,6 GiB a 786K de contexto con cache KV `q8_0`; con proyector de vision se recomienda ~512K de contexto en 32 GB y 768K sin proyector.
- GPU recomendadas: NVIDIA L40S (mediciones de referencia), V100 32 GB (estimacion del autor de ~25 tok/s sin drafter), H100 y A100 pueden ejecutar el conjunto con mayor contexto y paralelismo; AMD/Apple no se mencionan en la documentacion disponible.
- Consumer GPU: no cabe el conjunto completo (objetivo 30B + drafter) en tarjetas consumer de 24 GB. El drafter por si solo (~0,85 GiB) cabe, pero necesita el objetivo, por lo que el despliegue conjunto queda fuera del rango de consolas consumer; no se indican configuraciones de cuantizacion del objetivo para 24 GB en la informacion disponible.
- Opciones de despliegue: llama.cpp con soporte DFlash2 (`draft-dflash2` en `llama-server --help`); se usa `--spec-type draft-dflash2 --spec-draft-n-max 15 --spec-draft-p-min 0 --spec-draft-sampling probabilistic`. `--spec-type draft-dflash` tambien funciona (detecta el driver segun el cabezal) y sin `--spec-type` se autodetecta a partir de los metadatos.
- Latencia/throughput: ver tabla de benchmarks; en L40S con contexto 8192 y LowVRAM, 56,8-111,0 tok/s segun dominio. `LLAMA_DFLASH_DEV=0` desactiva el buffer de entrada de capas (copias desde host) y `--batch-size 2048` lo reduce a la mitad.
- Nota de servidor: `--spec-draft-n-max 15` corresponde al bloque entrenado de 16 menos el ancla; bloques mas cortos quedan fuera de distribucion.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | mean len (codigo / prosa / cyber) | tok/s en L40S (codigo / prosa / cyber) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo, LowVRAM | 849,1 MiB | 5,45 / 3,32 / 2,55 | 111,0 / 74,1 / 56,8 | Apache 2.0 | GGUF en HF |
| Este repo, Balanced | 1285,1 MiB | 4,18 / 3,11 / 2,35 | 88,6 / 69,3 / 52,2 | Apache 2.0 | GGUF en HF |
| Oficial DFlash2 Q4_K_M | 1,88 GB | 6,41 / 2,93 / 2,51 | 128,8 / 64,6 / 55,4 | no disponible en la informacion | Cuantizacion oficial de Meta |
| Oficial DFlash2 Q8_0 | 2,96 GB | 4,50 / 2,79 / 2,46 | 91,5 / 59,4 / 52,7 | no disponible en la informacion | Cuantizacion oficial de Meta |
| Objetivo Muse-Glimmer-1.5-30B-GGUF (sin drafter) | pesos del modelo 30B (no disponible el detalle) | 1 / 1 / 1 | 30,7 / 30,8 / 30,8 | no disponible | Referenciado en SummFlow |

No se han encontrado en la busqueda web otros drafters DFlash2 alternativos para Muse-Glimmer-1.5-30B ademas de las cuantizaciones oficiales comparadas en la model card.

## Limitaciones y advertencias

- El modelo no puede generar texto por si solo: es exclusivamente un borrador y requiere el objetivo Muse-Glimmer-1.5-30B cargado en el mismo servidor.
- Quality trade-off: la variante LowVRAM sacrifica 0,9 tokens de mean len en completados de codigo respecto al Q4_K_M oficial a cambio de ~1 GiB de VRAM; en prosa y ciberseguridad es ligeramente superior.
- Requiere una version de llama.cpp con soporte DFlash2 (`draft-dflash2` en la ayuda de `llama-server`); versiones anteriores no cargaran el drafter.
- Configuracion sensible: `--spec-draft-n-max` debe ser 15 (bloque entrenado de 16 menos el ancla); bloques mas cortos estan fuera de distribucion y degradan la aceptacion.
- El nombre "cyber" proviene del fine-tune objetivo con el que se midio, pero el cabezal no es especifico de ciberseguridad; aun asi, no hay datos de rendimiento fuera de los tres dominios medidos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluacion de alucinacion en la documentacion proporcionada; el comportamiento en idiomas distintos del implicito en el objetivo target no esta verificado.
- Presupuesto de VRAM muy ajustado en 32 GB: con vision projector se recomiendan ~512K de contexto y 768K sin proyector; configuraciones mayores exigen reducir lote, slots o tipo de cache KV.
- Licencia Apache 2.0 del repositorio; la licencia y condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-29, por lo que no hay validacion de la comunidad ni auditoria externa de las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-DFlash-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Referencia de configuracion de ejecucion (SummFlow): https://www.summflow.com/models/
- Repositorio de llama.cpp: no disponible en la informacion proporcionada (no se cita la URL concreta)
