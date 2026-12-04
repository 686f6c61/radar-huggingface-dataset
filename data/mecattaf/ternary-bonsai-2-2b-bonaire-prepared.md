# mecattaf/Ternary-Bonsai-2-2B-Bonaire-Prepared

## Resumen

Ternary-Bonsai-2-2B-Bonaire-Prepared es un artefacto de preparacion offline publicado por el usuario mecattaf a partir del modelo prism-ml/Ternary-Bonsai-2-2B-gguf. No se trata de un modelo nuevo ni de un reentrenamiento: el repositorio conserva los pesos completos del modelo original en un formato reversible denominado `BONAIRE-PREPARED-WEIGHTS-1`, pensado para el toolchain gfx704 (arquitectura Bonaire) de la GPU Liverpool de la PlayStation 4 original de 2013. El autor lo describe explicitamente como un artefacto de preparacion, no como un modelo listo para inferencia.

El modelo subyacente es un transformer de 2B parametros con cuantizacion ternaria (codecs PTQ1_0 y PQ2_0), distribuido originalmente en formato GGUF. La preparacion verifica la reconstruccion bit a bit del GGUF original: cada tensor, metadatos, cabecera, huecos de alineacion y byte final, con hashes SHA256 registrados por variante. Los pesos conservan la licencia Apache-2.0 del modelo upstream, mientras que las herramientas de ingenieria asociadas son GPL-3.0.

La relevancia de este repositorio es acotada y experimental: demuestra un flujo de preservacion y verificacion de pesos para hardware de consola no convencional, con un payload reducido (429 MB en PTQ1_0 y 517 MB en PQ2_0) que lo convierte en candidato a futuras pruebas de cualificacion. No obstante, no incluye grafo ejecutable, implementacion de tokenizer ni integracion de chat template, y no se ha medido en la consola objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ternary-Bonsai-2-2B); el repositorio solo contiene pesos preparados, no grafo ejecutable |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona un "16K validation floor" para admision en runtime, no un contexto de modelo confirmado) |
| Tipos de cuantizacion | Ternaria: PTQ1_0 (429.183.456 bytes) y PQ2_0 (517.312.992 bytes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); herramientas de ingenieria GPL-3.0 |
| Formato de pesos | `BONAIRE-PREPARED-WEIGHTS-1` (weights.bin + weights.index.json `BNR-WEIGHT-IDX-1`, source.header.bin, source.padding.bin, manifest.json); origen GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base mas alla de su naturaleza transformer y su tamano de 2B parametros. Lo que si describe con detalle es el proceso de preparacion: los pesos se extraen del GGUF original (fijado en el commit `a6032a5089ac27e96be3a80c7b42d1ad0bd89887` de prism-ml/Ternary-Bonsai-2-2B-gguf) y se reorganizan en un formato reversible que preserva codecs, valores de tensor y bits de escala. La verificacion reconstruye el GGUF completo, incluyendo metadatos, cabecera, huecos de alineacion y byte final, y cada variante incluye un `verification.json` con el resultado real y los hashes de las herramientas usadas.

La innovacion tecnica del repositorio no esta en el entrenamiento (no hay entrenamiento ni recuantizacion: el autor lo indica explicitamente) sino en el empaquetado para hardware Bonaire gfx704. Las matrices PTQ1_0 pueden usar un layout de preparacion verificado de 64 filas; Maple TQ1_0 tiene su propio codec e interleave; otros codecs conservan los bloques fuente exactos. Las acciones de importacion de convencion o de fila de cabecera solo se aplican si estan explicitamente vinculadas en el indice. No se documentan datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- El repositorio no soporta inferencia (`inference_supported: false`); no hay grafo ejecutable ni comando de inferencia listo para PS4.
- No incluye implementacion de tokenizer: los bytes retenidos del tokenizer no constituyen una implementacion funcional.
- No incluye integracion de chat template.
- No esta cualificado para consola (`console_qualified: false`): faltan comprobaciones numericas end-to-end y cualificacion por consola.
- Las capacidades del modelo base (generacion de texto, razonamiento, codigo, etc.) no se detallan en la informacion proporcionada.
- No se documenta soporte de tool calling, agentes, modo thinking, vision ni audio.
- El indice offline `BNR-WEIGHT-IDX-1` no sustituye al indice ejecutable `BNR-MODEL-IDX-1`.

## Casos de uso

- Preservacion y archivo de pesos: el repositorio conserva el modelo completo en un formato reversible con verificacion bit a bit, util para mantener una copia auditable del GGUF original con hashes SHA256 por variante.
- Investigacion en hardware de consola retro: sirve como material de partida para estudiar el despliegue de modelos ternarios en la GPU Liverpool (gfx704) de la PS4 de 2013.
- Desarrollo de toolchains gfx704: los pesos preparados permiten probar pipelines de compilacion y empaquetado para Bonaire sin depender del GGUF original.
- Verificacion de integridad en pipelines CI: el comando `python3 packages/prepare_weights.py verify` y los ficheros `checksums.json`, `manifest.json` y `verification.json` permiten automatizar comprobaciones de reconstruccion.
- Base para cualificacion futura: al ser un payload reducido (429-517 MB), es un candidato manejable para futuras pruebas de ajuste de memoria, termica y recuperacion en la consola objetivo.
- Estudio de codecs de cuantizacion ternaria: las variantes PTQ1_0 y PQ2_0 con sus layouts e interleaves documentados permiten comparar estrategias de empaquetado ternario.
- Referencia para ingenieria de formatos reversibles: el diseno `BONAIRE-PREPARED-WEIGHTS-1` puede servir de modelo para otros proyectos que necesiten preservar pesos con reconstruccion exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay ninguna afirmacion de throughput, comportamiento termico, ajuste de memoria ni ejecucion en la consola original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no soporta inferencia.
- GPU objetivo: GPU Liverpool de la PlayStation 4 original de 2013 (arquitectura Bonaire, gfx704).
- GPU recomendadas: no disponible; no se documentan alternativas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no hay comando de inferencia listo para PS4; el unico flujo documentado es la verificacion en el host de preparacion con `packages/prepare_weights.py verify`.
- Latencia y throughput: no disponibles; el autor no hace ninguna afirmacion al respecto.
- Admision en runtime: se mantiene un umbral de validacion de 16K, KV en FP16, estado recurrente en FP32 y las puertas propias de refrigeracion, memoria y recuperacion de la unidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-Bonaire-Prepared (este repo) | 2B | no disponible | Ternaria PTQ1_0 / PQ2_0 | Apache-2.0 (pesos) | Artefacto de preparacion, sin inferencia |
| prism-ml/Ternary-Bonsai-2-2B-gguf (modelo base) | 2B | no disponible | Ternaria PTQ1_0 / PQ2_0 | Apache-2.0 | GGUF publicado |
| Otros modelos ternarios de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo ejecutable: `inference_supported: false`; no hay grafo, tokenizer ni chat template funcionales.
- No esta cualificado para consola: `console_qualified: false`; faltan comprobaciones numericas end-to-end y cualificacion por consola.
- No se ha medido en la consola objetivo: sin datos de throughput, termica, ajuste de memoria ni ejecucion real.
- El indice offline `BNR-WEIGHT-IDX-1` no sustituye al indice ejecutable `BNR-MODEL-IDX-1`.
- Los bytes retenidos del tokenizer no constituyen una implementacion de tokenizer.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-04), lo que sugiere ausencia de validacion comunitaria.
- Sesgos conocidos: no disponibles; dependen del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluable sin inferencia funcional.
- Restricciones de licencia: los pesos conservan Apache-2.0 del upstream; las herramientas de ingenieria son GPL-3.0 y se referencian por separado, sin relicenciarse en esta model card.
- El uso comercial queda sujeto a las condiciones de Apache-2.0 para los pesos y GPL-3.0 para las herramientas, sin garantias de funcionamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mecattaf/Ternary-Bonsai-2-2B-Bonaire-Prepared
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf/tree/a6032a5089ac27e96be3a80c7b42d1ad0bd89887
- Codigo del motor Bonaire: https://github.com/mecattaf/bonaire-engine
