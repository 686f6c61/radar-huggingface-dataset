# kindlingai/mistral-5-nano-95b-dense-exlr8

## Resumen

`kindlingai/mistral-5-nano-95b-dense-exlr8` no es un modelo completo, sino un overlay de pesos cuantizados en formato EXLR8 (`k4 pmcgx`) publicado por kindlingai sobre el checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revision fijada `734979ee6f2e51b194a223139ce58b00f7a6dde2`). El repositorio contiene 44 shards `safetensors` que cubren las 44 capas densas del cuerpo del modelo (~1,4 GiB en total, 1,5 GB de repositorio), junto con un fichero `SHA256SUMS` para verificar integridad y la licencia heredada del modelo base.

La propuesta es sustituir, mediante el flag `--dense-overlay` del runtime Tessera (seccion `[weights.extra] dense_overlay` en las recetas), las capas densas del checkpoint original por estas versiones cuantizadas de 4 bits, manteniendo la cabeza LM y el vocabulario en el checkpoint base sin modificar (con `--head-dtype int4_g32` y `--kv-dtype fp8`). Es relevante porque permite reducir el peso en disco y memoria de las capas densas de un modelo de la familia Mistral 5 Nano sin reentrenar ni redistribuir el checkpoint completo, aunque exige un runtime especifico (Tessera) y la coexistencia con el modelo base.

El nombre del repositorio sugiere un modelo de 95B, pero la model card no confirma parametros totales ni activos del checkpoint base; la etiqueta del base model (`95B-A7B`) apunta a una arquitectura MoE con aproximadamente 95B totales y 7B activos, dato que debe verificarse en la ficha del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del base `mistralai/NemoChonk-Nano-95B-A7B-Preview`; el nombre sugiere MoE 95B-A7B) |
| Parametros totales | no disponible (el nombre del base indica 95B) |
| Parametros activos | no disponible (el nombre del base indica A7B, ~7B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 `k4 pmcgx` (4 bits) en las 44 capas densas; cabeza LM con `int4_g32`; KV cache con `fp8` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`, `LICENSE.md`) |
| Formato de pesos | safetensors (44 shards `dense/exlr8-dense-*.safetensors`, ~1,4 GiB) como overlay; requiere el checkpoint base completo |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del modelo base, solo el mecanismo de overlay. El checkpoint base es `mistralai/NemoChonk-Nano-95B-A7B-Preview` en la revision `734979ee6f2e51b194a223139ce58b00f7a6dde2`; su nomenclatura (`NemoChonk-Nano-95B-A7B`) sugiere un transformer de tipo mixture-of-experts con del orden de 95B parametros totales y 7B activos, pero la informacion proporcionada no detalla numero de capas, dimensiones, atencion ni datos de entrenamiento.

Lo especifico de este repositorio es la cuantizacion: 44 shards que reemplazan las 44 capas densas del cuerpo con pesos EXLR8 en esquema `k4 pmcgx`, mientras el vocabulario y la cabeza LM permanecen en el checkpoint base (la receta de ejemplo usa `--head-dtype int4_g32` y `--kv-dtype fp8`). No hay informacion sobre tokens de entrenamiento, dataset, RLHF/DPO ni innovaciones de decodificacion; el unico componente tecnico documentado es el propio formato EXLR8 y su carga via Tessera.

## Capacidades

- El repositorio no documenta capacidades propias; estas dependen integramente del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Generacion de texto: no disponible en la informacion proporcionada.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Lo unico verificable es la capacidad de servir el modelo base con las capas densas cuantizadas a 4 bits mediante Tessera.

## Casos de uso

- Despliegue de bajo consumo de memoria del modelo base: usar el overlay con `tesserax --model hf:mistralai/NemoChonk-Nano-95B-A7B-Preview@734979ee... serve --dense-overlay ./mistral-5-nano-95b-dense-exlr8 --head-dtype int4_g32 --kv-dtype fp8` para servir el modelo con las capas densas en 4 bits y reducir el peso en disco y VRAM respecto al checkpoint original.
- Distribucion ligera de actualizaciones de cuantizacion: al ocupar ~1,4 GiB en 44 shards, el overlay se puede versionar y distribuir por separado del checkpoint base, facilitando probar distintas cuantizaciones sin mover decenas de GB.
- Verificacion de integridad en pipelines de MLOps: el fichero `SHA256SUMS` permite comprobar los 44 shards antes de cargarlos en produccion, util en entornos con descargas automatizadas.
- Experimentacion con cuantizacion de 4 bits en capas densas: investigadores que quieran medir el impacto de EXLR8 `k4 pmcgx` frente al checkpoint sin cuantizar, comparando calidad y throughput en el mismo runtime.
- Evaluacion en entornos con GPU de memoria limitada: al reducir las capas densas a 4 bits y la KV cache a fp8, el modelo puede servirse en GPUs donde el checkpoint completo no cabria (siempre que el runtime Tessera soporte el overlay).
- Integracion en recetas reproducibles: la seccion `[weights.extra] dense_overlay` permite fijar la revision del base y el overlay en una receta versionada, garantizando despliegues reproducibles.
- Benchmarking de latencia: comparar el rendimiento de Tessera con y sin `--dense-overlay` para decidir si la cuantizacion compensa la perdida de calidad en una carga concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El overlay ocupa ~1,4 GiB en disco, pero la VRAM total depende del checkpoint base (nombre sugiere 95B totales / 7B activos) y del runtime Tessera; no hay cifras en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin datos del checkpoint base y del runtime.
- Opciones de despliegue: exclusivamente Tessera (`tesserax ... serve --dense-overlay`), segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: es imprescindible descargar el checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview` en la revision `734979ee6f2e51b194a223139ce58b00f7a6dde2`; el overlay por si solo no es ejecutable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kindlingai/mistral-5-nano-95b-dense-exlr8` (overlay) | no disponible (base ~95B/A7B segun nombre) | no disponible | safetensors EXLR8 (overlay) | mistral-5-ecosystem-open-weight-license | HF, 0 descargas, 0 likes |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | no disponible (nombre: 95B totales, A7B activos) | no disponible | safetensors | mistral-5-ecosystem-open-weight-license | HF (checkpoint completo) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros overlays comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint base en la revision exacta `734979ee6f2e51b194a223139ce58b00f7a6dde2` no se puede cargar.
- Dependencia de runtime: solo funciona con Tessera y su flag `--dense-overlay`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Cuantizacion agresiva: las 44 capas densas pasan a 4 bits (EXLR8 `k4 pmcgx`), lo que puede degradar calidad frente al checkpoint original; no se publican evaluaciones que lo cuantifiquen.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-18; no hay evidencia de uso en produccion.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` con `license: other`; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- Idiomas no declarados: no se puede asumir soporte multilingue sin consultar el modelo base.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; dependen del modelo base.
- Sin datos de contexto: se desconoce la ventana maxima, relevante para casos de uso con documentos largos.
- El nombre del repositorio ("95b-dense") puede inducir a confusion: el overlay solo contiene capas densas cuantizadas, no el modelo completo.

## Enlaces

- Repositorio del overlay: https://huggingface.co/kindlingai/mistral-5-nano-95b-dense-exlr8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision fijada del base: `734979ee6f2e51b194a223139ce58b00f7a6dde2`
- Licencia: `LICENSE.md` dentro del repositorio del overlay
- Runtime Tessera (`tesserax`): no se proporciona URL en la informacion disponible
