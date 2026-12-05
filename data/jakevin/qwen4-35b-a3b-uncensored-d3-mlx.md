# Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX

## Resumen

Qwen4-35B-A3B-uncensored-D3-MLX es una distribucion cuantizada del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen4, publicada por el usuario Jakevin en Hugging Face. El modelo base es de tipo text-only, sin pesos de vision ni de prediccion multi-token (MTP), y esta empaquetado en formato MLX con cuantizacion afin mixta de 4 y 8 bits para su ejecucion en hardware Apple Silicon. El repositorio ocupa 33,1 GB y declara 55.518.002.048 parametros en los tensores safetensors, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token.

La particularidad de esta version es su caracter "uncensored": se ha aplicado una intervencion sobre los pesos BF16 originales (overlay con direccion residual 20 y alpha 1.5) orientada a reducir los rechazos del modelo, incluidos los rechazos ante peticiones inseguras. El autor advierte explicitamente de este comportamiento y recomienda incorporar una capa de seguridad propia. La licencia declarada es Apache 2.0.

El modelo se publico el 5 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta. La model card incluye metricas de evaluacion internas (perplejidad, KL, velocidad de prefill y decode) y un historial de validacion entre backends, pero no ofrece resultados de benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), text-only, sin MTP ni vision |
| Parametros totales | 55.518.002.048 (segun safetensors); nomenclatura comercial "35B-A3B" |
| Parametros activos | aproximadamente 3B (inferido del nombre "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible (la evaluacion menciona decodificacion incremental hasta 2060 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision, group size 64; expertos enrutados a 4 bits (40 capas); 16 modulos a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una variante MoE con expertos enrutados distribuidos en 40 capas, cuantizados uniformemente a 4 bits con group size 64. El payload de expertos ocupa 18.119.393.280 bytes, ajustado a un presupuesto compartido identico. La asignacion por capa y las excepciones de forma se documentan en el fichero d3_allocation.json del repositorio. Los modulos de fondo fijo se reparten en 16 a 4 bits, 192 a 8 bits y 559 sin cuantizar.

El modelo deriva de la revision BF16 `849378c8db0d4537b7c6731738147378729d8920`. Sobre esa base se aplico un overlay BF16 con direccion residual 20 y alpha 1.5, cuyo efecto es reducir la tasa de rechazos. La model card documenta un historial de validacion entre backends: la compresion J6 obtuvo KL 0.011671, same-top 95,12% y un intervalo de confianza del 90% para NLL emparejado de [-0,00760, +0,00018]; los tres criterios originales v3 se cumplieron, pero fallo la regla estricta de mismos pesos (CONTINUE_LAYERWISE) y el replay de bloques J8 quedo INCOMPLETE. El autor indica que la puerta de validacion fue eximida manualmente ("gate waived by Kevin") con fecha 2026-12-05, y que las autorizaciones y digests de evidencia estan en release_manifest.json. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline text-generation).
- Razonamiento y respuesta multi-turno, con soporte de contexto de al menos 2060 tokens verificado en la prueba de carga estricta.
- Capacidad multilingue: no documentada en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Vision y audio: no soportados (release text-only, sin pesos de vision).
- Prediccion multi-token (MTP): no incluida en esta release.
- Modo "uncensored": reduce rechazos, incluidos los de peticiones inseguras (tasa de rechazo ante peticiones daninas del 8,5%).

## Casos de uso

- Generacion de texto creativo y narrativa: el modelo puede producir texto largo y coherente en local sobre Apple Silicon, aprovechando la cuantizacion MLX de 4 bits para mantener el consumo de memoria en torno a 34 GB de pico.
- Asistentes conversacionales autoalojados: su naturaleza text-only y su formato MLX lo hacen adecuado para desplegar un chatbot privado en un Mac con memoria unificada amplia, sin dependencia de la nube.
- Prototipado de investigacion sobre alineacion y rechazos: la variante uncensored permite estudiar el comportamiento de rechazo (8,5% en peticiones daninas, 2,0% en armonicas) y comparar con el modelo base.
- Experimentacion con cuantizacion mixta: el repositorio documenta la asignacion por capa y las excepciones de forma, lo que sirve como referencia para estudiar tecnicas de cuantizacion afin con group size 64.
- Evaluacion de pipelines MLX: las metricas de velocidad (prefill 664 tok/s, decode 38,56 tok/s, primera carga 5,21 s) permiten dimensionar aplicaciones de inferencia local en hardware Apple.
- Generacion de codigo y texto tecnico: aunque no hay benchmarks publicados, un MoE de 35B con 3B activos es adecuado para tareas de generacion de codigo en local, siempre que se valide su calidad en el dominio concreto.
- Filtrado y clasificacion de contenido: con una capa de seguridad externa, puede emplearse para tareas de anotacion o generacion de datos sinteticos en entornos controlados.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Si presenta metricas internas de evaluacion:

| Metrica | Valor |
|---|---|
| Perplejidad (held-out, referencia GGUF) | 7,4414 |
| KL (referencia GGUF comprimida) | 0,078156 |
| Same-top (referencia GGUF comprimida) | 88,35% |
| KL (expertos BF16 misma rama, pesos fijos) | 0,072199 |
| Same-top (expertos BF16 misma rama) | 89,20% |
| Rechazos ante peticiones daninas | 8,5% (17/200) |
| Rechazos ante peticiones armonicas | 2,0% (2/100) |
| Prefill | 664,00 tok/s |
| Decode | 38,56 tok/s |
| Primera carga | 5,21 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 4.797.300.736 bytes |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pico de memoria MLX reportado es de 34.079.993.668 bytes (aproximadamente 34 GB) durante la inferencia, con un RSS de 4,8 GB. El repositorio pesa 33,1 GB.
- Hardware objetivo: Apple Silicon con memoria unificada de al menos 48 GB para acomodar el pico de 34 GB con margen; no esta pensado para GPU NVIDIA en su formato actual.
- GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090) en este formato MLX. Requiere un Mac con memoria unificada amplia (M2/M3/M4 Max o Ultra).
- Opciones de despliegue: libreria MLX (mlx-lm) en macOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta release.
- Latencia y throughput: prefill de 664 tok/s y decode de 38,56 tok/s segun la evaluacion del autor; primera carga de 5,21 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-D3-MLX (este) | 55,5B totales, ~3B activos | no disponible | Apache 2.0 | MLX safetensors | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base BF16) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors BF16 | Referenciado como revision fuente |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la intervencion reduce rechazos, incluidos los de peticiones inseguras. El autor recomienda explicitamente incorporar una capa de seguridad y evaluar el comportamiento para cada aplicacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo generativo text-only, persiste el riesgo habitual.
- Proceso de validacion incompleto: la regla estricta de mismos pesos fallo (CONTINUE_LAYERWISE), el replay J8 quedo INCOMPLETE y la puerta de validacion fue eximida manualmente. La comparacion de cambio de rechazo frente al MLX original esta marcada como INCOMPLETE.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles u otros idiomas no especificados.
- Contexto maximo no documentado: solo se verifico decodificacion incremental hasta 2060 tokens.
- Formato exclusivo MLX: no es portable a ecosistemas CUDA sin conversion adicional; no hay pesos GGUF en esta release.
- Sin soporte de vision ni MTP: la release es text-only.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de evaluacion de sesgos hace recomendable una validacion propia antes de produccion.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX
- Fichero de asignacion de cuantizacion: d3_allocation.json (en el repositorio)
- Manifiesto de release: release_manifest.json (en el repositorio)
- Resumen de evaluacion: evaluation_summary.json (en el repositorio)
- Revision BF16 fuente: 849378c8db0d4537b7c6731738147378729d8920 (referenciada en la model card)
