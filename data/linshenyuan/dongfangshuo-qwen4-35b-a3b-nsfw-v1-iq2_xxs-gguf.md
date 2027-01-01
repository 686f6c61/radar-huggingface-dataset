# linshenyuan/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_XXS-GGUF

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 IQ2_XXS-GGUF es una cuantizacion de bajo bit depth del modelo Dongfangshuo-Qwen4-35B-A3B-NSFW-v1, un modelo conversacional derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token (segun la nomenclatura A3B). El modelo original es una variante orientada a contenido para adultos (NSFW) y este repositorio, mantenido por el usuario linshenyuan, ofrece versiones GGUF cuantizadas con importance matrix para inferencia local en equipos con poca VRAM o memoria RAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo: el archivo IQ2_XXS ocupa 21,67 GB y el IQ2_S 22,81 GB, frente a los 59,98 GB del Q8_0 oficial del upstream. La cuantizacion combina IQ2_XXS/IQ2_S en el nucleo no-PLE, IQ4_NL en las tablas PLE/engram y Q4_K en la cabeza MTP y las capas finales, una receta que prioriza las capas mas sensibles a la perdida de precision.

El repositorio tiene 691 descargas y fue actualizado el 31 de diciembre de 2026. No se dispone de informacion sobre licencia, idiomas soportados ni benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con tablas PLE/engram por capa y cabeza MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub; la nomenclatura del modelo indica ~35B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S (con importance matrix); IQ4_NL en tablas PLE; Q4_K en output_hc_down/up y blk.40 (cabeza MTP) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano de archivos | IQ2_XXS: 21,67 GB; IQ2_S: 22,81 GB |
| Modelo base | dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF (Q8_0, 59,98 GB) |
| SHA-256 IQ2_XXS | 031d57b3cbce74fa86632e3166f033515dc0b2039ed8267fc52a771972447d43 |
| SHA-256 IQ2_S | 37dcc4d93f9a57c55fce3fdf68f62da788834dd289a8409ede62b9614ba6d791 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano comparable. Incluye tablas `per_layer_token_embd` (PLE/engram) que, segun la model card, pueden ser leidas en streaming desde SSD por los motores compatibles, y una cabeza MTP (multi-token prediction) en `blk.40.*`.

La cuantizacion se realizo con `llama-quantize --allow-requantize --imatrix` partiendo del Q8_0 oficial de 59,98 GB. Se aplico IQ2_XXS o IQ2_S con importance matrix al nucleo no-PLE (unos 14 GB en la variante IQ2_S), IQ4_NL a las tablas PLE/engram y Q4_K a `output_hc_down/up.weight` y a las capas de la cabeza MTP. No se dispone de informacion sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el proceso de ajuste NSFW del modelo upstream.

## Capacidades

- Generacion de texto conversacional multi-turno, con la etiqueta `conversational` en los metadatos del Hub.
- Razonamiento y generacion de codigo: capacidad inferida de la familia base Qwen4, sin datos de benchmarks disponibles.
- Compatible con endpoints (tag `endpoints_compatible`).
- Uso de tablas PLE/engram con streaming desde SSD en motores que lo soporten, lo que reduce la huella en memoria.
- Contenido para adultos (NSFW): el modelo esta marcado con `not-for-all-audiences` y disenado para conversacion sobre tematicas adultas.
- No se dispone de informacion sobre tool calling, function calling, soporte de agentes, capacidades multilingues ni modo thinking en la documentacion proporcionada.

## Casos de uso

- Generacion de rol conversacional en local: el modelo puede mantener conversaciones multi-turno en un PC con GPU de 24 GB gracias a la cuantizacion IQ2_XXS de 21,67 GB y al streaming de tablas PLE desde SSD.
- Prototipado de aplicaciones de contenido para adultos: permite iterar localmente sobre prompts y personajes sin depender de APIs externas ni de proveedores con filtros de contenido.
- Experimentacion con modelos MoE en hardware de consumo: sirve para estudiar el comportamiento de un MoE de ~35B con solo ~3B activos en una RTX 4090 o en un equipo con 32 GB de RAM.
- Evaluacion de calidad de cuantizaciones de bajo bit depth: comparar IQ2_XXS frente a IQ2_S con distintos prompts y tareas para medir la perdida de calidad en produccion.
- Research de impactos de contenido sensible: permite analizar sesgos, seguridad y comportamiento de modelos NSFW en entornos controlados y sin conexion.
- Integracion en herramientas tipo Ollama/llama-server para un asistente personal offline con memoria reducida, beneficiandose de la cabeza MTP y del formato GGUF estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 21,67 GB (IQ2_XXS) o 22,81 GB (IQ2_S) para los pesos; con KV cache y overhead de ejecucion, se recomienda al menos 24 GB de VRAM o el equivalente en RAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para carga completa en VRAM; A100 40GB/H100 80GB para batch y contexto largo; GPUs de 12-16 GB pueden ejecutar el modelo con descarga parcial a RAM y streaming de tablas PLE desde SSD.
- Hardware de consumo: cabe en una RTX 4090 con IQ2_XXS si se limita el contexto; en equipos con 32 GB de RAM unificada/CPU puede funcionar con motores GGUF y offload.
- Motores de despliegue: llama.cpp (requerido para el streaming de PLE/engram), llama-server, y herramientas compatibles con GGUF como Ollama o LM Studio; los tags del repo incluyen `imatrix` y `endpoints_compatible`.
- Latencia y throughput: no disponibles. El streaming de tablas PLE desde SSD implica que un almacenamiento rapido (NVMe) reduce la latencia cuando el modelo no cabe completamente en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 (Q8_0) | ~35B (A3B) | no disponible | GGUF | no disponible | HF (upstream) |
| Este repo (IQ2_XXS/IQ2_S) | ~35B (A3B) | no disponible | GGUF | no disponible | HF |
| Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | safetensors/GGUF | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento o calidad entre cuantizaciones ni frente a modelos similares.

## Limitaciones y advertencias

- Contenido NSFW: marcado `not-for-all-audiences`; no es apto para uso generalista ni para entornos de produccion con requisitos de moderacion.
- Licencia no disponible: no se puede confirmar si permite uso comercial; verificar con el modelo upstream antes de desplegar.
- Cuantizacion agresiva (IQ2) sobre el nucleo: esperable degradacion de calidad frente al Q8_0 oficial de 59,98 GB; la model card indica que IQ2_S ofrece calidad algo mejor que IQ2_XXS con solo ~1,1 GB adicional.
- Riesgo de alucinacion: inherente a modelos de lenguaje; sin datos de evaluacion en este momento para cuantificar.
- Dependencia de motores compatibles con PLE/engram y streaming desde SSD; otros motores pueden no aprovechar estas tablas o fallar en su carga.
- Sesgos: no hay informacion sobre analisis de sesgos del modelo upstream.
- Idiomas soportados no disponibles; no se puede confirmar el multilingüismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/linshenyuan/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_XXS-GGUF
- Modelo upstream (Q8_0): https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF
