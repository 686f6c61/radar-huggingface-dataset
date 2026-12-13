# kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF es una cuantizacion GGUF de 4 bits (NVFP4) del modelo Qwen4-35B-A3B en su variante "uncensored" o "abliterated", publicada por el usuario kennuardo. El modelo base de partida es OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B aplicando una edicion de rango 2 (`W' = W − 1.5·B·Bᵀ·W`) sobre 78 tensores para eliminar las direcciones de rechazo. Esta build combina esa edicion con los codigos NVFP4 de RadixArk para producir un GGUF que conserva aproximadamente la mitad de la fuerza de la edicion original tras el redondeo a 4 bits.

La relevancia tecnica del artefacto esta en el proceso de conversion: el autor detecta que el redondeo directo a NVFP4 degrada la edicion de abliteracion (de 0.50x a ~0.75x del coeficiente original) y compensa recalibrando por capa la fuerza de la edicion (1.75-1.80 en lugar de 1.5) sobre los 26 tensores de expertos enrutados, manteniendo los 52 tensores densos en BF16/Q8_0. El resultado es un GGUF de 21,5 GB que requiere el motor Strata (no llama.cpp estandar) y una capa MTP de decodificacion especulativa separada.

El modelo tiene 20.480.395.008 parametros reales segun los safetensors del repo base, aunque el nombre comercial indica "35B-A3B" (arquitectura MoE con ~3B activos). La ficha se limita a los datos verificables de la model card y los metadatos de Hugging Face; cualquier dato no presente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`, 40 bloques) |
| Parametros totales | 20.480.395.008 (~20,5B; el nombre comercial indica 35B-A3B) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (tensores densos y MTP), BF16 (proyector de vision), IQ4_NL (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con capa MTP separada en GGUF Q8_0) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 40 bloques y 256 expertos enrutados por capa, segun se deduce de los tensores editados (`experts.down_proj`, all 256 experts, layers 8 to 33). La edicion de abliteracion afecta a 78 tensores: 52 densos y 26 de expertos enrutados, correspondientes a los escritores residuales de las capas 8 a 33. Los tensores densos editados se mantienen en BF16 y se cuantizan a Q8_0; los expertos enrutados se re-redondean a NVFP4 usando las block scales originales de RadixArk, con una fuerza de edicion calibrada por capa entre 1,75 y 1,80 (en lugar del 1,5 original) para compensar la perdida de senal tras el redondeo a 4 bits. El archivo `edit-calibration.json` documenta los valores por capa y la fraccion de codigos FP4 modificados.

El proceso de entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion disponible. La model card solo describe el post-procesado: la edicion de abliteracion de OpenUncensored y la conversion/cuantizacion de kennuardo sobre los pesos NVFP4 de RadixArk. Se incluye una capa MTP (multi-token prediction) de decodificacion especulativa en Q8_0, actualizada el 2026-12-07 con nuevos pesos de Qwen; en pruebas del autor sobre una RTX 5070 Ti, el decode paso de 212-216 a ~221 tok/s (+2,5 a +4,5 %), con una tasa de aceptacion de borradores que bajo del ~76 % al ~71 %. La edicion de abliteracion no toca la cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas (capacidad esperable del base; no verificada en la informacion disponible).
- Vision: se incluye `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB), proyector de vision para imagenes.
- Decodificacion especulativa mediante capa MTP separada (Q8_0), con runtime propio (`mtp_rt.py`).
- Respuestas sin rechazo: el modelo responde a peticiones que el original declina, incluidas potencialmente daninas (advertencia explicita del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: el artefacto permite estudiar como el redondeo a 4 bits degrada una edicion de rechazo y como compensarla con calibracion por capa; `edit-calibration.json` ofrece datos reproducibles para experimentos de mechanistic interpretability.
- Evaluacion de cuantizacion NVFP4 en MoE: comparar la calidad de un modelo MoE de ~20B con expertos en NVFP4 frente a BF16/Q8_0 en tareas controladas, usando el mismo motor Strata.
- Despliegue local en GPU consumer: con 21,5 GB de pesos y una capa MTP de 0,96 GB, el modelo cabe en GPUs de 24 GB (RTX 4090, RTX 5070 Ti) segun las pruebas del autor, lo que permite experimentar con un MoE de este tamano en hardware de escritorio.
- Generacion de texto sin restricciones de rechazo para investigacion creativa o de contenido: el autor lo posiciona explicitamente para investigacion y educacion, no para asistencia a usuarios finales.
- Procesamiento de imagenes con el proyector de vision incluido: tareas de captioning o VQA en local, siempre que el motor Strata soporte el pipeline multimodal.
- Benchmarking de decodificacion especulativa: la capa MTP permite medir tasas de aceptacion y throughput en distintas GPUs; el autor reporta ~221 tok/s en RTX 5070 Ti con la version 1207 de los pesos MTP.
- Reproduccion de pipelines de conversion GGUF: el `conversion-manifest.json` y el commit del conversor de llama.cpp documentan el proceso, util para quien quiera replicar la build con otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de decode: 212-216 tok/s antes de la actualizacion MTP y ~221 tok/s despues, sobre una RTX 5070 Ti, con 1.844 respuestas evaluadas en su maquina. No se especifica que metrica de calidad se uso en esa evaluacion.

## Requisitos de hardware

- VRAM estimada: los pesos del modelo ocupan 21,5 GB; la capa MTP anade 0,96 GB; el proyector de vision 0,9 GB; la tabla PLE 11,5 GB adicionales. El autor indica que el pack del motor anade ~19 GB en disco tras el paso 2.
- GPU probada por el autor: RTX 5070 Ti (16 GB de VRAM nominal; el autor no detalla como gestiona la memoria, posiblemente con offload o el motor Strata optimizado).
- GPUs recomendadas: no disponible de forma explicita; por tamano, encajan RTX 4090 (24 GB), RTX 5090, A100 y H100.
- Cabe en GPU consumer: si, segun las pruebas del autor en RTX 5070 Ti.
- Opciones de despliegue: exclusivamente el motor Strata (versiones 0.2.27 / 0.2.28) con geometria `q4_lite`, compilado con `-DSTRATA_GEOMETRY=q4_lite`; se requiere construir el runtime MTP con `mtp_rt.py`. No es compatible con llama.cpp, vLLM, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: ~221 tok/s de decode en RTX 5070 Ti con MTP 1207; sin datos de prefill ni de otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF (este) | ~20,5B (MoE, ~3B activos) | no disponible | NVFP4 + Q8_0 | Apache 2.0 | Strata |
| kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF | ~20,5B (MoE) | no disponible | NVFP4 + Q8_0 | Apache 2.0 | Strata |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~20,5B (MoE) | no disponible | BF16 | Apache 2.0 | llama.cpp / otros |
| Qwen/Qwen4-35B-A3B | ~20,5B (MoE, ~3B activos) | no disponible | BF16 y otras | Apache 2.0 | multiple |

Los cuatro modelos comparten la misma base Qwen4-35B-A3B. La diferencia entre este artefacto y el no-uncensored de kennuardo es unicamente la edicion de abliteracion calibrada; frente al modelo de OpenUncensored, este ofrece una version 4-bit que conserva ~0,50x del coeficiente de rechazo original en lugar de ~0,75x. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazos: responde a peticiones que el original declina, incluidas daninas. El autor advierte explicitamente que no debe ponerse delante de usuarios que esperan un asistente con alineacion de seguridad.
- Perdida de fidelidad de la edicion: el redondeo a NVFP4 conserva solo ~0,49-0,51x del coeficiente de rechazo original; sin la calibracion del autor seria ~0,75x. La calibracion es una aproximacion por capa, no una garantia.
- Build no oficial: no esta afiliada a Strata, Qwen, OpenUncensored, RadixArk ni NVIDIA. El autor recomienda preferir una build 4-bit oficial si aparece con mediciones adecuadas.
- Motor propietario: solo funciona con Strata 0.2.27/0.2.28 compilado con `q4_lite`; no es portable a llama.cpp, vLLM ni Ollama.
- Requiere pasos manuales: construir el motor, empaquetar con `iq_pack.py`, construir el runtime MTP; el repositorio solo contiene pesos, JSON y texto, sin codigo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo generico de los LLM.
- Idiomas soportados: no especificados; el modelo base Qwen suele ser multilingue, pero no se confirma aqui.
- Licencia Apache 2.0 permite uso comercial, pero el autor limita el proposito a investigacion y educacion y declina responsabilidad por el uso.
- Fecha de publicacion futura (2026-12): la ficha se basa en la informacion disponible en el momento de la consulta; los datos pueden cambiar.
- Solo 1 like y 8.745 descargas en el momento de la consulta; comunidad pequena, poca validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF
- Build no-uncensored del mismo autor: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pesos NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Strata de referencia: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
