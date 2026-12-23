# Duckets/NemoChonk-Nano-95B-A7B-MLX-MTP

## Resumen

NemoChonk-Nano-95B-A7B-MLX-MTP es un checkpoint complementario de decodificacion especulativa (drafter MTP) para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario Duckets. No es un modelo autonomo: contiene la cabeza nativa de prediccion multi-token (MTP) de una capa, con profundidad 3 y tamano de bloque 4, extraida de los pesos oficiales de Mistral AI y convertida al formato de drafter `mistral5_mtp` de mlx-vlm.

Su relevancia es acotada y de nicho. El propio autor lo marca como legacy y superado: el checkpoint actual `Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4` en layout oMLX ya incrusta esta cabeza MTP como `language_model.mtp.*`, por lo que este repositorio solo sirve para el layout antiguo de mlx-vlm `mistral5` en la revision concreta `bc1f529d8e047dc39abee1f75d07be7ffc430173`. El repo ocupa 1,9 GB y declara 582.391.296 parametros en los metadatos del Hub, aunque la model card indica 1,74 GiB de tensores extraidos (2.081 tensores MTP, 29 tensores del drafter).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) de 1 capa, tipo MoE con shortcut, formato drafter `mistral5_mtp` para mlx-vlm |
| Parametros totales | 582.391.296 (metadatos del Hub); 1,74 GiB de tensores segun model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (formato empaquetado bit-exacto igual al target); pesos densos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es una conversion de formato de los pesos oficiales de Mistral AI. El drafter se extrae de los pesos consolidados del modelo base (`mtp_layers.*`, `mtp_norm*`, `mtp_linear`) mediante el componente `Mistral5MTPSplitter` de mlx-vlm, que produce 2.081 tensores MTP y 29 tensores de drafter. La configuracion del drafter es `model_type: mistral5_mtp`, `block_size: 4`, profundidad 3 y MoE con shortcut, manteniendo los expertos enrutados en MXFP4 nativo y los pesos densos en BF16.

La razon de que exista un repositorio separado es tecnica: mlx-vlm carga el drafter MTP como su propio checkpoint, y el loader del target legacy valida los pesos de forma estricta, de modo que los tensores MTP no pueden convivir dentro de los shards del target. En el layout oMLX actual esta separacion ya no es necesaria porque la cabeza MTP va incrustada en el propio target.

## Capacidades

- Decodificacion especulativa multi-token (MTP) como drafter acoplado al modelo target NemoChonk-Nano-95B-A7B en layout mlx-vlm legacy.
- Borrador de hasta 4 tokens por bloque con profundidad 3, validados por el modelo target.
- Decodificacion sin perdida en modo greedy (`temperature 0`): la salida es byte-identica a la decodificacion normal, segun la verificacion del autor.
- Soporte de vision heredado del target legacy (el drafter acompana a un target de texto + vision), aunque el drafter en si no aporta capacidades multimodales propias.
- No es un modelo de generacion autonomo: no genera texto por si solo ni soporta tool calling, agentes o razonamiento independiente.

## Casos de uso

- Acelerar la inferencia del target legacy en Apple Silicon: cargando este drafter con `--draft-kind mtp` en mlx-vlm se reduce el numero de pasos de decodificacion del modelo target de 95B (A7B) en Macs con memoria unificada amplia, manteniendo la salida identica en modo greedy.
- Reproduccion de experimentos con el layout `mistral5` antiguo: investigadores que necesiten replicar resultados con la revision `bc1f529d8e047dc39abee1f75d07be7ffc430173` del target pueden usar este repo para recuperar el comportamiento MTP original sin migrar a oMLX.
- Evaluacion de decodificacion especulativa en mlx-vlm: sirve como caso de estudio de aceptacion de borradores MTP (el autor reporta ~2,2 tokens aceptados por ronda, 41,4 % de tokens borrador aceptados y longitud media de borrador de 2,95 sobre 63 rondas).
- Benchmarking de tasas de aceptacion en distintas cargas: permite medir como varia la aceptacion del drafter MTP segun el prompt y la temperatura en el target legacy.
- Integracion en pipelines de generacion local en Mac: para despliegues en Mac Studio con 128 GB de memoria unificada donde el target MXFP4 cabe y se busca reducir latencia de decodificacion.
- Referencia para conversiones de cabezas MTP: desarrolladores que quieran portar cabezas MTP de modelos Mistral a formatos MLX pueden usar la estructura de este repo (29 tensores de drafter, config `mistral5_mtp`) como plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las metricas de aceptacion del drafter medidas por el autor en un Mac Studio (M5 Max, 128 GB) contra el target legacy:

| Metrica | Valor |
|---|---|
| Tokens aceptados por ronda | ~2,2 |
| Borradores aceptados por ronda | 1,22 |
| Porcentaje de tokens borrador aceptados | 41,4 % |
| Longitud media de borrador | 2,95 |
| Rondas medidas | 63 |
| Perdida en modo greedy | Ninguna (salida byte-identica) |

## Requisitos de hardware

- VRAM/memoria: el repo pesa 1,9 GB en disco; el drafter ocupa 1,74 GiB de tensores. Debe sumarse a la memoria del target NemoChonk-Nano-95B-A7B en MXFP4, que es el componente dominante.
- Hardware verificado: Mac Studio con M5 Max y 128 GB de memoria unificada. No hay datos de otros equipos.
- GPU consumer: al estar en formato MLX, la ejecucion esta pensada para Apple Silicon con memoria unificada; no se documenta soporte en GPU NVIDIA consumer.
- Despliegue: exclusivamente mlx-vlm con soporte de drafter MTP (PR #3013 de Blaizzy/mlx-vlm) y layout `mistral5`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan las metricas de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Duckets/NemoChonk-Nano-95B-A7B-MLX-MTP (este) | Drafter MTP para layout mlx-vlm legacy | 582 M (metadatos Hub) | No disponible | mistral-5-ecosystem-open-weight-license | Legacy, superado |
| Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4 | Target completo con MTP incrustado (layout oMLX) | No disponible en la informacion | No disponible | mistral-5-ecosystem-open-weight-license | Actual, recomendado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base oficial de Mistral AI | 95B totales, A7B activos (segun nombre) | No disponible | mistral-5-ecosystem-open-weight-license | Base de referencia |

No se dispone de datos de contexto, benchmarks ni otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el target legacy en la revision exacta `bc1f529d8e047dc39abee1f75d07be7ffc430173` no puede usarse.
- Marcado como legacy y superado por el propio autor; no debe emparejarse con el target oMLX actual, que ya incrusta la cabeza MTP.
- Depende de un build especifico de mlx-vlm con soporte de `mistral5` y drafter MTP (PR #3013), lo que limita su portabilidad.
- Solo funciona en el ecosistema MLX (Apple Silicon); no hay pesos GGUF, safetensors estandar para transformers ni soporte documentado en vLLM o llama.cpp.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones propias; debe revisarse `LICENSE.md` antes de cualquier uso comercial.
- No se documentan idiomas soportados, sesgos ni riesgos de alucinacion propios; estos dependen del modelo target.
- Los metadatos del Hub (582.391.296 parametros) no coinciden con la cifra de 1,74 GiB de tensores de la model card; la discrepancia no se explica en la informacion disponible.
- El rendimiento de la decodificacion especulativa depende del prompt y de la temperatura; la ganancia medida (~2,2 tokens aceptados por ronda) es de una unica muestra de 63 rondas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-MLX-MTP
- Target actual (oMLX, con MTP incrustado): https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de mlx-vlm con soporte de drafter MTP: https://github.com/Blaizzy/mlx-vlm/pull/3013
