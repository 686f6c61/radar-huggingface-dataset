# Jlfn/NemoChonk-Nano-95B-A7B-GGUF

## Resumen

NemoChonk-Nano-95B-A7B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos por token (segun la nomenclatura A7B). Esta ficha documenta la conversion a GGUF realizada por el usuario Jlfn para su uso con llama.cpp, disponible en dos variantes: un Q8_0 completo con borrador MTP separado y un formato hibrido de precision mixta que integra el bloque MTP en el mismo archivo.

La relevancia de esta publicacion reside en que habilita la ejecucion local del modelo con decodificacion especulativa nativa (Multi-Token Prediction, MTP) en hardware de memoria unificada, como la DGX Spark GB10 con 120 GB de memoria compartida. El formato hibrido reduce el peso en disco a 53,3 GB (frente a los 101,3 GB del Q8_0) con un aumento de perplejidad del 2,2 %, y permite cargar hasta 1M de tokens de contexto con KV cache en nvfp4 usando aproximadamente 91 GB de memoria.

La conversion depende de un fork especifico de llama.cpp (rama Mistral_Nano) que incorpora el soporte MTP integrado de NemoChonk, un cache de planes del scheduler para el grafo de contexto y el modo de conversion hibrido. El modelo base es la preview de Mistral AI bajo licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion GDP y bloque MTP integrado; inferencia via llama.cpp |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (denominacion A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en configuracion hibrida con KV cache nvfp4; 8.192 en configuracion Q8_0 medida |
| Tipos de cuantizacion | Q8_0 (trunk y borrador MTP separado); hibrido Q4_0 + MXFP4 + Q8_0 + F32 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con atencion GDP (Gated Delta Product, segun la nomenclatura del archivo hibrido) y un bloque de prediccion multi-token (MTP) que actua como cabecera de decodificacion especulativa. En la conversion hibrida, el archivo contiene 961 tensores e incluye el bloque 40 (blk.40) como cabecera MTP integrada, de modo que se carga como un modelo de 41 bloques con `nextn_predict_layers=1`.

La estrategia de cuantizacion hibrida (activada con `NEMOCHONK_HYBRID_Q4=1`) asigna precision segun la sensibilidad de cada componente: MXFP4 para los expertos enrutados, Q4_0 para las proyecciones densas del trunk, la salida y la cabecera compartida MTP y las proyecciones qkv/output/gate de atencion GDP; Q8_0 para qkv/output de atencion, latent down/up, embeddings de tokens, indexer y pesos SSM pequenos; y F32 para los pesos del router y de normalizacion. El resultado es un unico archivo de 53,3 GB que integra el borrador MTP, frente a los 101,3 GB del Q8_0 mas 5,2 GB del borrador separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline tag: text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo, evaluados en los benchmarks de velocidad con prompts de codigo e historia.
- Decodificacion especulativa nativa mediante MTP (Multi-Token Prediction) con aceptacion de borradores del 94-95 % en prompts repetitivos, 59-62 de 86-88 en historia y 67 de 97-99 en codigo.
- Soporte de contexto largo: hasta 1M de tokens con KV cache en nvfp4 en la variante hibrida.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia local en hardware de memoria unificada: el formato hibrido de 53,3 GB cabe en una DGX Spark GB10 (120 GB de memoria unificada) y permite ejecutar el modelo con decodificacion especulativa integrada a 87-90 tok/s en prompts repetitivos y 53-58 tok/s en prompts de historia y codigo, lo que lo hace adecuado para despliegues on-premise sin GPU de datacenter.
- Procesamiento de documentos largos: con 1M de tokens de contexto y KV cache en nvfp4, el modelo puede ingerir libros completos, bases de codigo o expedientes extensos en una sola pasada, cargando en 31,9 segundos y usando unos 91 GB de memoria.
- Generacion de codigo asistida: los benchmarks de decodificacion con prompts de codigo muestran 55,8-58,3 tok/s con MTP en la variante hibrida, con una tasa de aceptacion de borradores de 67 de 97-99, lo que lo hace viable para autocompletado y generacion de funciones en entornos de desarrollo locales.
- Servidor de chat multi-turno: el launcher hibrido expone llama-server en el puerto 8000 con metricas habilitadas y contexto configurable por variables de entorno, adecuado para prototipos de atencion conversacional con contexto muy largo.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye tablas de velocidad, aceptacion de borradores, prefill y perplejidad, lo que permite reproducir y comparar configuraciones de MTP (`n_max`, `p_min`) en investigacion sobre inferencia eficiente.
- Despliegue con prefill acelerado: el ajuste de batch `-b 8192 -ub 4096` eleva el prefill un 16-18 % (hasta 1.464 tok/s en prompts de 9.002 tokens), util para cargas de trabajo con prompts largos y generacion corta.
- Cuantizacion y conversion de modelos MoE: el modo hibrido y el script de conversion sirven como referencia para convertir checkpoints Mistral a GGUF con precision mixta y bloque MTP integrado.

## Benchmarks y rendimiento

Los datos medidos en DGX Spark GB10 (120 GB de memoria unificada, 20 hilos de CPU, CUDA arch 1210, CUDA graphs activado) son los siguientes:

Q8_0 con borrador MTP Q8_0 separado, contexto 8.192, KV q8_0 (tok/s, dos ejecuciones consecutivas):

| Modo | rep512 | story2 | code |
|---|---:|---:|---:|
| Sin MTP | 31,4-31,7 | 31,4-31,7 | 31,4-31,7 |
| MTP n_max 3, p_min 0,5 | 56,5-58,2 | 28,1-29,1 | 31,9-32,2 |

Prefill en Q8_0 con contexto 32.768, KV q8_0:

| Ajuste de batch | Prompt de 2.502 tokens | Prompt de 9.002 tokens |
|---|---:|---:|
| Por defecto | 1.102 tok/s | 1.266 tok/s |
| -b 8192 -ub 4096 | 1.306 tok/s | 1.464 tok/s |

Hibrido con MTP integrado, contexto 8.192, KV q8_0, GGUF unico (tok/s):

| Modo | rep512 | story2 | code |
|---|---:|---:|---:|
| Sin MTP | 51,5-52,1 | 51,8-52,1 | 51,5-51,8 |
| MTP n_max 3, p_min 0,5 | 87,3-90,3 | 53,7-54,5 | 55,8-58,3 |
| MTP n_max 3, p_min 0 | 87,0-87,5 | 44,2-45,6 | 46,1-51,0 |

Perplejidad con contexto 2.048 sobre 26 fragmentos:

| Modelo | Perplejidad |
|---|---:|
| Q8_0 | 3,9477 +/- 0,05511 |
| Hibrido | 4,0362 +/- 0,05690 |

El aumento de perplejidad del hibrido respecto al Q8_0 es del 2,2 %. El prefill a 512 tokens en el hibrido es de aproximadamente 1.205-1.213 tok/s. No se han ejecutado benchmarks de tareas (MMLU, HumanEval, GSM8K) sobre ninguna de las dos conversiones, segun los caveats de la model card.

## Requisitos de hardware

- VRAM/memoria: el Q8_0 ocupa 101,3 GB mas 5,2 GB del borrador MTP; el hibrido ocupa 53,3 GB en un unico archivo. Con contexto de 1M y KV nvfp4, el hibrido usa aproximadamente 91 GB de memoria.
- GPU recomendadas: DGX Spark GB10 (120 GB de memoria unificada) es el hardware donde se midieron los benchmarks. No se documentan mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: el Q8_0 no cabe en GPUs de consumo tipicas; el hibrido de 53,3 GB podria caber en GPUs con 64 GB o mas, aunque no hay mediciones publicadas al respecto.
- Opciones de despliegue: llama.cpp con el fork https://github.com/JLFN/llama.cpp (rama Mistral_Nano), mediante `llama-server` y los scripts `launch/start-nemochonk-q8.sh` y `launch/start-nemochonk-hybrid.sh`. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; la configuracion hibrida con MTP integrado alcanza 87-90 tok/s en prompts repetitivos y 53-58 tok/s en historia y codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (hibrido GGUF) | 95B totales / ~7B activos | Hasta 1M | 87-90 tok/s (rep512), perplejidad 4,0362 | mistral-5-ecosystem-open-weight-license | Hugging Face (Jlfn) |
| NemoChonk-Nano-95B-A7B (Q8_0 GGUF) | 95B totales / ~7B activos | 8.192 medido | 56,5-58,2 tok/s (rep512), perplejidad 3,9477 | mistral-5-ecosystem-open-weight-license | Hugging Face (Jlfn) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion de calidad se limita a la medicion de perplejidad; no se han ejecutado benchmarks de tareas sobre ninguna de las dos conversiones.
- El formato hibrido incrementa la perplejidad un 2,2 % respecto al Q8_0 a cambio de reducir a la mitad el espacio en disco y memoria y aumentar el throughput de decodificacion.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El despliegue requiere un fork especifico de llama.cpp (rama Mistral_Nano); no se garantiza compatibilidad con el llama.cpp upstream ni con otros motores de inferencia.
- La decodificacion especulativa con MTP muestra degradacion en prompts no repetitivos: en story2 el Q8_0 con MTP rinde 28,1-29,1 tok/s frente a 31,4-31,7 sin MTP, por lo que el ajuste de `p_min` y `n_max` es critico segun la carga.
- El contexto de 1M requiere KV cache en nvfp4 y aproximadamente 91 GB de memoria, lo que restringe su uso a hardware de alta capacidad.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jlfn/NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de llama.cpp con soporte MTP: https://github.com/JLFN/llama.cpp (rama Mistral_Nano)
- Commit upstream del port MTP: 3ea58b1 (referenciado en la model card)
