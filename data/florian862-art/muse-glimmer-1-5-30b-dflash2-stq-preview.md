# florian862-art/Muse-Glimmer-1.5-30B-DFlash2-STQ-Preview

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-STQ-Preview es un parche experimental publicado por el usuario de Hugging Face florian862-art que sustituye el drafter de decodificacion especulativa DFlash 2 de los packs `.basalt` de Muse-Glimmer-1.5-30B. El parche reduce la huella en GPU del drafter de 1,74 GiB (stock NVFP4) a 0,87 GiB mediante una cuantizacion `STQ_PAIR1` aplicada a las 51 proyecciones del drafter original en BF16. No es un modelo generativo completo, sino un binario de 0,87 GiB que se inyecta en un pack `.basalt` existente mediante un script de Python.

El objetivo es permitir pruebas de decodificacion especulativa con menor consumo de VRAM en cualquier pack de Muse-Glimmer-1.5-30B (`NVFP4`, `MXFP8` o `STQ`). Requiere una rama no fusionada del repositorio Basalt (PR #5181, issue #4980), por lo que las versiones publicadas de Basalt no pueden cargarlo todavia.

Su relevancia es acotada pero tecnica: documenta una via comunitaria para cuantizar el drafter de un esquema especulativo manteniendo coherencia de formato en las 85 tensiones (51 proyecciones STQ_PAIR1 y 34 codebooks, normas y kernels de convolucion en BF16). Al ser una preview sin descargas ni evaluaciones publicadas, debe considerarse material de experimentacion, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de drafter para decodificacion especulativa DFlash 2 sobre packs Basalt (no es un modelo completo) |
| Parametros totales | No disponible (binario de 939.642.880 bytes / 0,87 GiB en GPU) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del pack Muse-Glimmer-1.5-30B base) |
| Tipos de cuantizacion | STQ_PAIR1 en las 51 proyecciones del drafter; BF16 en 34 tensiones auxiliares (codebooks, normas, kernels de convolucion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario `.bin` (`drafter_stq_0.87GiB.bin`) aplicable sobre packs `.basalt` (NVFP4, MXFP8, STQ) |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura propia: es un drafter de decodificacion especulativa DFlash 2 destinado a los packs `.basalt` de Muse-Glimmer-1.5-30B. Incluye las 85 tensiones del drafter de `meta-models/Muse-Glimmer-1.5-30B-assistant`: 51 proyecciones cuantizadas en `STQ_PAIR1` y 34 tensores en BF16 (codebooks de selector, normas y kernels base de convolucion). El autor indica que no hay mezcla de formatos de release entre BF16 y NVFP4 y que la huella en GPU se mantiene uniforme en 0,87 GiB.

No hay informacion sobre datos de entrenamiento, tokens, composicion del dataset ni metodos de ajuste (RLHF, DPO). La cuantizacion se aplica sobre los pesos originales del drafter en BF16 de `Muse-Glimmer-1.5-30B-assistant`. Requiere un PR no fusionado del proyecto Basalt (PR #5181, issue #4980) para cargarse; las versiones estables de Basalt no lo soportan. El parche se aplica con `patch_drafter.py` sobre un `.basalt` existente.

## Capacidades

- Decodificacion especulativa dentro de Basalt sobre packs Muse-Glimmer-1.5-30B (NVFP4, MXFP8, STQ).
- Reduccion de huella en GPU del drafter DFlash 2 de 1,74 GiB a 0,87 GiB.
- Compatibilidad consistente de formatos en las 85 tensiones del drafter (sin mezcla BF16/NVFP4).
- Aplicacion mediante script `patch_drafter.py` sobre un pack `.basalt` ya existente.
- Verificacion de integridad con SHA-256 del binario.
- No es un modelo de generacion de texto, codigo, vision ni agentes: esas capacidades dependen del pack Muse-Glimmer-1.5-30B base, no del drafter.

## Casos de uso

- Pruebas de decodificacion especulativa en entornos con VRAM limitada: el drafter ocupa 0,87 GiB frente a 1,74 GiB del stock NVFP4, lo que libera aproximadamente 0,87 GiB para pesos del modelo principal o cache KV.
- Evaluacion comparativa de drafters: permite confrontar calidad de aceptacion entre el drafter NVFP4 stock y el drafter STQ_PAIR1 sobre el mismo pack `.basalt`, midiendo tasa de aceptacion de tokens.
- Integracion en pipelines internos Basalt con rama de desarrollo: util para equipos que ya trabajan sobre el PR #5181 y quieren validar el STQ_PAIR1 antes de que se fusione.
- Despliegue en GPU de 24 GB: con un pack Muse-Glimmer-1.5-30B cuantizado a 4 bits, la reduccion de 0,87 GiB del drafter facilita que modelo, drafter y cache KV quepan simultaneamente.
- Validacion de integridad y reproducibilidad: el SHA-256 publicado permite verificar que el binario descargado coincide con el que el autor ha testeado.
- Investigacion sobre cuantizacion de drafters: sirve como referencia para estudiar el impacto de cuantizar proyecciones de un drafter especulativo sin degradar su tensiones auxiliares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de tasa de aceptacion, latencia ni throughput del drafter STQ_PAIR1 frente al stock NVFP4.

## Requisitos de hardware

- VRAM del drafter: 0,87 GiB en GPU (frente a 1,74 GiB del drafter NVFP4 stock).
- Debe combinarse con el pack Muse-Glimmer-1.5-30B base: la VRAM total depende de la cuantizacion del pack (NVFP4, MXFP8 o STQ) y de la longitud de contexto.
- GPU recomendadas: no especificadas en la model card; el autor menciona solo el PR #5181 de Basalt como requisito.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Despliegue: requiere una build de Basalt con el PR #5181 aplicado y el script `patch_drafter.py` para inyectar el binario en un `.basalt` existente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Huella en GPU | Formato | Licencia | Estado |
|---|---|---|---|---|
| drafter STQ_PAIR1 (este preview) | 0,87 GiB | STQ_PAIR1 + BF16 sobre `.basalt` | Apache 2.0 | Preview experimental (PR #5181 no fusionado) |
| drafter NVFP4 stock DFlash 2 | 1,74 GiB | NVFP4 sobre `.basalt` | No disponible | Incluido en releases actuales de Basalt |
| drafter BF16 original de `Muse-Glimmer-1.5-30B-assistant` | No disponible | BF16 | No disponible | Fuente del parche |

No hay otros drafters comparables publicados en la informacion disponible.

## Limitaciones y advertencias

- Requiere el PR #5181 no fusionado de Basalt (issue #4980); las releases actuales de Basalt no lo cargan.
- Es una preview experimental con 0 descargas y 3 likes en el momento de redactar la ficha; no hay validacion externa publicada.
- No es un modelo completo: no tiene identidad propia de arquitectura, idiomas, contexto ni capacitades generativas; todo ello depende del pack Muse-Glimmer-1.5-30B sobre el que se aplique.
- El autor declara que no esta afiliado ni respaldado por Meta, aunque deriva de pesos de `meta-models/Muse-Glimmer-1.5-30B-assistant`.
- La licencia del artefacto es Apache 2.0, pero el uso de los pesos base de Muse-Glimmer-1.5-30B puede estar sujeto a condiciones adicionales que no estan documentadas en esta model card; revisar `USAGE_POLICY.md` y la licencia del pack base antes de uso comercial.
- Al ser una cuantizacion de un drafter, la tasa de aceptacion de tokens y el rendimiento real de decodificacion especulativa no estan verificados y pueden diferir del stock NVFP4.
- El SHA-256 del binario se proporciona para integridad, pero no hay firma criptografica del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-DFlash2-STQ-Preview
- PR de Basalt #5181: https://github.com/jesdga95/basalt/pull/5181
- Issue de Basalt #4980: https://github.com/jesdga95/basalt/issues/4980
- Organizacion `meta-models/Muse-Glimmer-1.5-30B-assistant`: no disponible como enlace directo en la informacion proporcionada
- Documento `LICENSE` y `USAGE_POLICY.md`: referidos en la model card, sin URL directa incluida
