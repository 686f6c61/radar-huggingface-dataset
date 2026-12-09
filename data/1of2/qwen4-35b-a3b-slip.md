# 1of2/Qwen4-35B-A3B-slip

## Resumen

Qwen4-35B-A3B-slip es un paquete de pesos pre-empaquetado en formato Slipstream `.slip` v2 del modelo Qwen4-35B-A3B, publicado por el usuario 1of2. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada para Apple Silicon del modelo base `unsloth/Qwen4-35B-A3B-GGUF`. El paquete incluye cuantizaciones Unsloth Dynamic, torre de vision multimodal, drafters DFlash2/MTP, tabla PLE transmitida desde SSD y sidecars de paginacion de expertos calibrados de forma nativa.

El objetivo del paquete es permitir ejecutar un modelo de tipo MoE (35B parametros totales, 3B activos segun la nomenclatura A3B) en Macs con memoria unificada limitada, mediante transmision selectiva de pesos desde el SSD y residencia parcial de expertos en la GPU. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de este paquete es acotada: depende de un runtime especifico (Slipstream >= 0.1.0-alpha.1), esta pensado exclusivamente para Apple Silicon y no incluye datos de benchmarks ni de rendimiento medidos de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) segun nomenclatura A3B del modelo base; detalles de la arquitectura no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `ud-q4-k-xl` (38.55 GiB) y `ud-q6-k-xl` (43.89 GiB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Slipstream `.slip` v2 (no safetensors ni GGUF directo; el base es GGUF) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Por la nomenclatura y los tags, se infiere una arquitectura MoE con 35B parametros totales y 3B activos, pero no se dispone de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del paquete reside en el formato `.slip` v2 y sus componentes: KV cache con NVFP4 QAT nativo, torre de vision multimodal, drafters DFlash2/MTP para decodificacion especulativa, tabla PLE (probablemente "per-layer embeddings" o similar) transmitida desde SSD y sidecars de paginacion de expertos (`expert_prior`, `forecast_gates`). La cuantizacion `ud-q4-k-xl` mantiene 19.92 GiB de expertos enrutados en GPU y 14.31 GiB de PLE en SSD, con una cobertura del 88.2% del prior top-50%. La variante `ud-q6-k-xl` mantiene 24.61 GiB de expertos y los mismos 14.31 GiB de PLE.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Qwen4-35B-A3B; no verificadas en esta ficha).
- Vision multimodal: el paquete incluye torre de vision segun la model card.
- Decodificacion especulativa mediante drafters DFlash2/MTP.
- Ejecucion en Apple Silicon con residencia parcial de expertos y paginacion adaptativa desde SSD.
- Soporte de tool calling, agentes y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Macs de 32 GB: la variante `ud-q4-k-xl` esta pensada para M1/M2/M3/M4 Max con 32 GB, con residencia de GPU del 53-75% (63-85% con `wired_limit_mb=24576`), lo que permite ejecutar un MoE de 35B en hardware de consumo.
- Inferencia local en Macs de 64-128 GB: la variante `ud-q6-k-xl` alcanza el 100% de residencia en GPU, adecuada para estaciones de trabajo Apple Silicon con mayor memoria unificada.
- Prototipado de asistentes multimodales en local: la inclusion de torre de vision permite experimentar con tareas imagen-texto sin salir del ecosistema Apple.
- Investigacion sobre paginacion de expertos: los sidecars `expert_prior` y `forecast_gates` permiten estudiar estrategias de offload selectivo de expertos MoE.
- Evaluacion de decodificacion especulativa: los drafters DFlash2/MTP permiten medir el impacto de la decodificacion especulativa en latencia sobre Metal.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local, evita el envio de datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: >= 32 GiB para `ud-q4-k-xl`; >= 64 GiB para `ud-q6-k-xl` con residencia completa.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 Max (32 GB) para la variante Q4; 64-128 GB para la variante Q6.
- Cabe en GPU de consumo Apple Silicon; no se menciona compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: runtime Slipstream >= 0.1.0-alpha.1; descarga via `hf download` o `slipstream pull qwen4-35b-a3b`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-slip (este) | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, formato `.slip` |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, GGUF |
| Otros MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime propietario/especifico: requiere Slipstream >= 0.1.0-alpha.1, en version alpha, lo que implica riesgo de inestabilidad y cambios de API.
- Exclusivo para Apple Silicon: no es desplegable en GPU NVIDIA, AMD ni en CPU x86 convencional.
- El rendimiento depende criticamente del SSD: la tabla PLE se transmite desde disco, por lo que un SSD lento degradara la latencia.
- Sin benchmarks publicados: no hay evidencia independiente de calidad o velocidad.
- Sin datos de sesgos, alucinacion ni limitaciones idiomaticas del modelo base en esta ficha.
- El paquete tiene 0 descargas y 0 likes; no hay validacion de la comunidad.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar la licencia del modelo Qwen4 original antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/1of2/Qwen4-35B-A3B-slip
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Manifest del paquete: https://huggingface.co/1of2/Qwen4-35B-A3B-slip/blob/main/manifest.json
