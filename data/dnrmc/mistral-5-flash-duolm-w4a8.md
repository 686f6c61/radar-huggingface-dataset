# dnrmc/Mistral-5-Flash-DuoLM-W4A8

## Resumen

Mistral-5-Flash-DuoLM-W4A8 es una conversion del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` (revision `5941d164b2d55751022d52304750b9878eafac29`) al formato de ejecucion DuoLM, orientada a tarjetas Huawei Ascend 310P (Atlas 300I Duo). La conversion la firma el usuario `dnrmc` y emplea la herramienta `mistral-convert` de DuoLM 0.1.0, generando un checkpoint propio de DuoLM (`weights.bin` + `weights.index`) en lugar de pesos safetensors o GGUF.

El modelo base es un 422B totales con 24B activos, lo que indica una arquitectura de mezcla de expertos (MoE) de gran escala. La conversion aplica cuantizacion W4A8 solo a los expertos (pesos de 4 bits, activaciones de 8 bits) y mantiene el resto de capas en FP16, con el objetivo de reducir la huella en memoria y habilitar un contexto de 65.536 tokens repartido en 4 tarjetas (8 chips).

Su relevancia es acotada pero especifica: es un artefacto de despliegue para hardware Ascend en lugar de GPU CUDA, un nicho donde la oferta de modelos MoE de gran tamano en formatos optimizados es escasa. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0.0 GB declarado en el Hub, aunque la model card indica que `weights.bin` ocupa 248 GiB repartidos en 13 partes de 20 GiB, lo que sugiere que las partes no estan subidas o no son contabilizadas por el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de `mistralai/NemoChonk-Flash-422B-A24B-Preview`; detalles internos de capas no disponibles |
| Parametros totales | 422B (segun nomenclatura del modelo base) |
| Parametros activos | 24B (segun nomenclatura del modelo base) |
| Longitud de contexto | 65.536 tokens (requiere 4 tarjetas / 8 chips en la configuracion documentada) |
| Tipos de cuantizacion | W4A8 en expertos (4-bit pesos, 8-bit activaciones); resto de capas en FP16 |
| Idiomas soportados | no disponible |
| Licencia | other — Mistral 5 Ecosystem Open-Weight License (LICENSE.md del modelo base, copiada sin cambios) |
| Formato de pesos | DuoLM `weights.bin` + `weights.index`; `weights.bin` de 248 GiB en 13 partes de 20 GiB con verificacion `weights.bin.sha256` |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, estrategia de enrutamiento de expertos) ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico deducible de la nomenclatura `422B-A24B` es que se trata de un MoE con 422.000 millones de parametros totales y 24.000 millones activos por token.

La intervencion realizada en esta ficha de modelo es exclusivamente de conversion y cuantizacion: DuoLM 0.1.0 con el comando `mistral-convert --checkpoint <source> --output <out>` transforma el checkpoint original en un grafo de ejecucion propietario. Los expertos se cuantizan a W4A8 y el resto de tensores permanecen en FP16. No se documenta ninguna innovacion de decodificacion especulativa, atencion lineal ni reentrenamiento adicional. La model card tampoco indica si la cuantizacion se valido con metricas de perplexidad o de evaluacion downstream.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base, sin detalle en la model card.
- Codigo y matematicas: no hay confirmacion explicita en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en el Hub).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Ejecucion en hardware Ascend: unica capacidad documentada con detalle; el artefacto esta pensado para Huawei Atlas 300I Duo con chips Ascend 310P y 4 tarjetas para el contexto completo de 65.536 tokens.
- Despliegue reproducible: incluye instrucciones de descarga y arranque con Docker Compose y la herramienta `duolm`.

## Casos de uso

- Inferencia en infraestructura Ascend existente: el modelo esta empaquetado para Atlas 300I Duo (310P) con 4 tarjetas. Es el caso de uso principal y practicamente unico documentado: desplegar un MoE de 422B totales en entornos donde no hay GPU CUDA disponibles y ya se dispone de aceleradores Ascend.
- Evaluacion de cuantizacion W4A8 en MoE de gran escala: el artefacto permite medir el impacto de cuantizar solo expertos (W4A8) manteniendo el resto en FP16, util para decidir si un esquema de cuantizacion mixta es aceptable en produccion.
- Procesamiento de documentos largos: la configuracion documentada sostiene 65.536 tokens de contexto con 4 tarjetas, adecuado para tareas de resumen o extraccion sobre documentos extensos siempre que se acepte el coste de 248 GiB de pesos.
- Servicio de generacion de texto multi-turno: el modelo base es un MoE de gran tamano; el artefacto puede servir conversaciones con contexto largo, aunque no hay datos publicados de latencia ni de calidad tras la cuantizacion.
- Investigacion sobre despliegue de MoE en hardware no CUDA: sirve como referencia reproducible de conversion con `mistral-convert` y ejecucion con Docker Compose en el stack DuoLM.
- Integracion en pipelines internos con `duolm`: la descarga por partes, la concatenacion de `weights.bin.part-*` y la verificacion SHA-256 encajan en flujos de aprovisionamiento automatizado de modelos.
- Fine-tuning posterior: no recomendado como caso de uso sin documentacion; la cuantizacion W4A8 de los expertos dificulta y no se describe ningun flujo de entrenamiento en este formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye MMLU, HumanEval, GSM8K, MT-Bench ni ninguna otra metrica, ni del modelo base ni del checkpoint cuantizado. Tampoco se publican datos de throughput, latencia o perplexidad tras la conversion a W4A8.

## Requisitos de hardware

- VRAM / memoria: `weights.bin` ocupa 248 GiB en 13 partes de 20 GiB, en formato W4A8 para expertos y FP16 para el resto. En tarjetas Ascend, la configuracion documentada requiere 4 tarjetas (8 chips) para el contexto de 65.536 tokens.
- GPU recomendadas: no disponible. El artefacto esta pensado para Huawei Atlas 300I Duo con chips Ascend 310P; no se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe con los 248 GiB declarados. No hay opciones cuantizadas adicionales (GGUF, AWQ por capas, etc.) publicadas en este repositorio.
- Opciones de despliegue: DuoLM 0.1.0 con Docker Compose (`docker/compose.yml`), descarga mediante `duolm download dnrmc/Mistral-5-Flash-DuoLM-W4A8 /models/mistral-flash` y copia de `config/mistral-flash.json` a `config/duolm.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de aprovisionamiento: el Hub declara 0.0 GB de tamano de repo, por lo que la integridad y disponibilidad de las 13 partes de `weights.bin` debe verificarse con `weights.bin.sha256` antes de cualquier despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral-5-Flash-DuoLM-W4A8 | 422B totales / 24B activos | 65.536 | DuoLM `weights.bin` + `weights.index`, expertos W4A8 | Ascend 310P (Atlas 300I Duo), 4 tarjetas | Mistral 5 Ecosystem Open-Weight License | Repo en el Hub con 0 descargas; pesos de 248 GiB en 13 partes no contabilizados por el Hub |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | no disponible | no disponible | Ascend sustrato del que se deriva; revision `5941d164b2d55751022d52304750b9878eafac29` |
| Alternativa GPU CUDA equivalente | no disponible | no disponible | no disponible | no disponible | no disponible | No se ha identificado en la informacion proporcionada un modelo comparable en tamano y software de despliegue |

No hay datos de rendimiento comparado para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo base ni sobre el efecto de la cuantizacion W4A8 en la calidad generativa.
- Riesgo de alucinacion: no cuantificado; no se aportan evaluaciones de fidelidad ni de hallucination rate.
- Idiomas: no declarados en el Hub; no se puede confirmar soporte de castellano ni de otras lenguas.
- Contexto: los 65.536 tokens dependen de una configuracion de 4 tarjetas / 8 chips; con menos hardware el contexto efectivo sera menor, aunque no se documenta su dimension.
- Licencia: Mistral 5 Ecosystem Open-Weight License, una licencia "other" con condiciones propias; debe revisarse el LICENSE.md antes de cualquier uso comercial o redistribucion.
- Hardware: exclusivo de Ascend en la documentacion; no hay ruta de despliegue en CUDA, ray tracing ni consumer GPU.
- Integridad del artefacto: el Hub muestra 0.0 GB de repo frente a los 248 GiB declarados en la model card; si las partes de 20 GiB no estan efectivamente publicadas, el checkpoint no se puede reconstruir. Verificar con `weights.bin.sha256` tras `duolm download`.
- Compatibilidad: requiere DuoLM 0.1.0 o superior; el formato `weights.bin` + `weights.index` no es interoperable con vLLM, llama.cpp, Ollama ni TGI.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo dia; no ha sido validado por la comunidad.
- Pipeline no declarado en el Hub; no hay demos ni notebooks de uso publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnrmc/Mistral-5-Flash-DuoLM-W4A8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio DuoLM: https://github.com/dnrmc/DuoLM
