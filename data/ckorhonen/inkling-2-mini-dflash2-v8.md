# ckorhonen/inkling-2-mini-dflash2-v8

## Resumen

Inkling-2-Mini DFlash2 v8 es un modelo borrador (drafter) especializado en decodificacion especulativa para el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario ckorhonen y se distribuye bajo licencia Apache 2.0. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que luego son verificados por el modelo objetivo oficial sin modificaciones, manteniendo paridad exacta en modo greedy (`diff=None`).

El artefacto combina una arquitectura `DFlash2DraftModel` de 5 capas con una cabeza de vocabulario reducido de 49.152 tokens ordenados por frecuencia ("hot-vocab"), lo que reduce el coste computacional de cada paso de borrador. Segun los metadatos del Hub, el checkpoint contiene 494.983.424 parametros en `safetensors` y un repositorio de 1 GB. Se etiqueta con cuantizacion NVFP4 (W4A4) y esta orientado a despliegue en DGX Spark (GB10).

Su relevancia radica en acelerar la inferencia del modelo objetivo con ventanas de contexto de hasta 1.048.576 tokens y hasta 8 secuencias concurrentes, mediante el servidor `inkling-gb10` (v0.259.2). Es una pieza de infraestructura de decodificacion, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` de 5 capas (decodificacion especulativa) con cabeza hot-vocab de 49.152 tokens |
| Parametros totales | 494.983.424 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-seq-len 1048576` en el comando de lanzamiento) |
| Tipos de cuantizacion | NVFP4 (W4A4) segun tags; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y `hot_r4_49k.json` |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo custom de 5 capas denominado `DFlash2DraftModel`, disenado para acompanar al modelo objetivo `thinkingmachines/Inkling-2-Mini` en el commit `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Incorpora una cabeza de vocabulario "hot" de 49.152 tokens ordenada por frecuencia, que restringe el espacio de busqueda del borrador y acelera cada iteracion. La cuantizacion NVFP4 (W4A4) reduce el consumo de memoria y el coste de las operaciones de matriz en el borrador.

No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni procedimiento de destilacion o ajuste del drafter. La verificacion es estricta: cada token propuesto por el borrador pasa por el modelo objetivo oficial sin modificar, con paridad codiciosa exacta (`diff=None`), lo que garantiza que la aceleracion no altera la salida del modelo de referencia. El despliegue previsto es el servidor `ckorhonen/inkling-gb10` v0.259.2 (commit `b972688b052460bd617facd783dd9755a75fb136`).

## Capacidades

- Decodificacion especulativa: genera borradores de tokens que el modelo objetivo `thinkingmachines/Inkling-2-Mini` verifica de forma exacta.
- Paridad codiciosa garantizada con el modelo objetivo (`diff=None`), sin degradacion de la salida.
- Reduccion del vocabulario efectivo a 49.152 tokens mediante la cabeza hot-vocab ordenada por frecuencia.
- Ejecucion con hasta 1.048.576 tokens de longitud de secuencia.
- Atencion a hasta 8 secuencias concurrentes (`--max-concurrent-seqs 8`).
- Tipo de KV cache `kv12s` (`--kv-dtype kv12s`).
- No es un modelo de chat, razonamiento, codigo o vision por si mismo: no se documentan capacidades generativas propias.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Aceleracion de servidores de inferencia del modelo base: integrar este drafter en `inkling-gb10 serve` reduce el numero de pasos de decodificacion completos al proponer varios tokens por iteracion, manteniendo la salida identica al modelo objetivo.
- Despliegue en DGX Spark (GB10): el checkpoint esta etiquetado para esta plataforma y cuantizado en NVFP4, lo que permite ejecutar el drafter junto al modelo objetivo en memoria unificada.
- Atencion a documentos largos: con `--max-seq-len 1048576` se pueden procesar contextos de un millon de tokens; el borrador acelera la generacion, que es la fase mas costosa en contextos de esa longitud.
- Servicio concurrente de baja latencia: con 8 secuencias concurrentes y KV cache `kv12s`, es adecuado para endpoints que atienden varias peticiones simultaneas con paridad exacta respecto al modelo oficial.
- Validacion reproducible de inferencia: los SHA-256 publicados de `config.json`, `model.safetensors` y `hot_r4_49k.json` permiten auditar el artefacto antes de desplegarlo en produccion.
- Pipeline de evaluacion comparativa: usar el drafter como referencia para medir la ganancia de velocidad frente a la decodificacion autoregresiva estandar del modelo base, dado que la salida es identica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; el repositorio ocupa 1,0 GB en safetensors y el checkpoint tiene 494.983.424 parametros en NVFP4 (W4A4).
- GPU recomendadas: DGX Spark (GB10), segun los tags y el comando de lanzamiento.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor `ckorhonen/inkling-gb10` v0.259.2 mediante `./inkling-gb10 serve` con `--model-dir`, `--drafter-dir` y `--hot-vocab`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros drafters especulativos comparables ni datos de rendimiento del modelo base.

## Limitaciones y advertencias

- El modelo no es autonomo: requiere el modelo objetivo `thinkingmachines/Inkling-2-Mini` en el commit `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` y el servidor `inkling-gb10` v0.259.2; no funciona de forma aislada.
- La cabeza hot-vocab cubre 49.152 tokens, por lo que cualquier uso depende de que el modelo objetivo opere con ese vocabulario reducido.
- La paridad exacta (`diff=None`) se documenta en modo greedy; el comportamiento con muestreo estocastico no se especifica.
- No hay informacion sobre sesgos, idiomas soportados, riesgos de alucinacion ni datos de entrenamiento.
- No se publican benchmarks ni metricas de velocidad (tokens por segundo, tasa de aceptacion del drafter).
- Existe un unico commit y una unica version (v8); no se documenta historial de cambios ni mantenimiento.
- Licencia Apache 2.0: permite uso comercial, pero el uso combinado con el modelo objetivo depende de la licencia de `thinkingmachines/Inkling-2-Mini`.
- No hay pipeline declarado en el Hub (pipeline: no disponible).

## Enlaces

- Hugging Face: https://huggingface.co/ckorhonen/inkling-2-mini-dflash2-v8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Servidor de despliegue: https://github.com/ckorhonen/inkling-gb10
