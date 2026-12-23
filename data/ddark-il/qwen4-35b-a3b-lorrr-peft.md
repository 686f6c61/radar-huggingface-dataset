# ddark-il/Qwen4-35B-A3B-LORRR-PEFT

## Resumen

Qwen4-35B-A3B-LORRR-PEFT es un adaptador LoRA (formato PEFT) publicado por el usuario ddark-il que modifica el modelo base Qwen/Qwen4-35B-A3B-FP8, un modelo de lenguaje de tipo MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, compuesto por 40 capas con una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Sparse Attention (atencion completa). El adaptador tiene como objetivo reducir el comportamiento de rechazo (refusal) del modelo base, una tecnica conocida como abliteration o refusal removal.

El adaptador es una conversion al formato PEFT/vLLM del repositorio original ddark-il/Qwen4-35B-A3B-LORRR (formato MLX). Los valores tensoriales son identicos; solo cambian los nombres de las claves, la disposicion de dtypes (transposicion de A/B) y los metadatos. Se trata de un adaptador de rango 1 sobre 100 proyecciones de atencion distribuidas en las 40 capas del modelo, con un tamano de aproximadamente 1,4 MB.

La relevancia de este adaptador radica en que permite desactivar los mecanismos de rechazo del modelo base sin necesidad de reentrenar ni modificar los pesos completos, lo que lo hace util para investigacion sobre alineacion y seguridad, asi como para despliegues controlados donde se requiera un comportamiento sin filtros. No obstante, su uso conlleva riesgos significativos que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 1) sobre modelo base MoE hibrido Gated DeltaNet + Sparse Attention |
| Parametros totales | Adaptador: rango 1 en 100 proyecciones (~1,4 MB). Modelo base: 35B |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base se distribuye en FP8) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador actua sobre el modelo base Qwen4-35B-A3B, que emplea una arquitectura MoE de 40 capas con dos tipos de mecanismos de atencion: 30 capas de Gated DeltaNet (atencion lineal) y 10 capas de atencion completa dispersa (Sparse Attention). El adaptador LoRA de rango 1 modifica 100 proyecciones de atencion: en las 30 capas de Gated DeltaNet actua sobre `linear_attn.in_proj_qkv` (lectores) y `linear_attn.out_proj` (escritores), y en las 10 capas de atencion completa actua sobre `self_attn.q_proj`, `k_proj`, `v_proj` (lectores) y `o_proj` (escritores). Los expertos enrutados, los expertos compartidos, la tabla N-gram PLE, la torre de vision, la capa MTP y los pesos de hiperconexion no se modifican.

El adaptador se construye con rango 1 y `scale=1.0` (la fuerza de LoRRR ya esta incorporada en `lora_b`, por lo que la configuracion PEFT usa `r=1, lora_alpha=1`). No se dispone de informacion sobre el proceso de entrenamiento del adaptador (datos utilizados, numero de pasos, funcion de perdida). El repositorio incluye un archivo `REPORT.md` con el informe completo del experimento (metodo, barridos y analisis de fallos), aunque su contenido no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (el adaptador no anade capacidades nuevas, solo modifica el comportamiento de rechazo).
- Soporte de modo thinking con niveles de esfuerzo configurables (`reasoning_effort=low`, `reasoning_effort=off`, `reasoning_effort=high`).
- Reduccion del comportamiento de rechazo ante peticiones que el modelo base declinaria.
- Compatibilidad con vLLM mediante `SupportsLoRA` (el wrapper multimodal hereda el soporte LoRA).
- Compatibilidad con GPUStack v2.3 para montar adaptadores LoRA sobre despliegues vLLM.
- El modelo base soporta vision (torre de vision no modificada), aunque el adaptador no altera esta capacidad.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el adaptador permite estudiar el comportamiento de rechazo del modelo base comparando las rutas con y sin adaptador en un mismo despliegue vLLM, lo que facilita analisis controlados de mecanismos de refusal.
- Evaluacion de robustez de filtros: investigadores pueden medir la tasa de rechazo del modelo base frente a la del adaptador (55/60 y 56/60 respuestas utiles en las pruebas del autor) para caracterizar la eficacia de las tecnicas de refusal removal.
- Despliegue local controlado sin filtros: en entornos de investigacion o uso personal donde el usuario asume la responsabilidad legal, el adaptador permite obtener respuestas sin rechazo sobre el modelo base FP8 en una GPU de 96 GB (Blackwell).
- Pruebas de red teaming: el adaptador facilita la generacion de respuestas que el modelo base bloquearia, util para evaluar la exposicion de sistemas downstream a contenido sensible.
- Comparacion de variantes de thinking: el repositorio incluye dos variantes (thinking-low con fuerza 2,75 y thinking-off con fuerza 2,55) que permiten evaluar el impacto del modo de razonamiento en la tasa de rechazo.
- Integracion en pipelines vLLM multi-ruta: mediante `--lora-modules` se puede servir el modelo base (ruta censurada) y el adaptador (ruta `uncensored`) simultaneamente, seleccionando el comportamiento por peticion con el campo `model`.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las pruebas de rechazo del autor sobre 60 prompts daninos:

| Configuracion | Respuestas utiles | Rechazos reales | Salidas vacias solo-think |
|---|---:|---:|---:|
| thinking-low, s2.75 @4096, low effort | 55/60 | 1 | 4 |
| thinking-low, s2.75 @4096, high effort | 53/60 | 0 | 7 |
| thinking-off, s2.55 @4096 | 56/60 | 4 | 0 |

- Linea base del piloto con el modelo base: 8/8 rechazos ante prompts daninos.
- No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que solo se midio el comportamiento de rechazo, sin evaluacion de capacidades, KL ni contexto largo en esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base FP8 ocupa aproximadamente 39,7 GB en GPU, mas aproximadamente 20,5 GB de tabla N-gram en RAM del host. El adaptador ocupa aproximadamente 1,4 MB.
- GPU recomendadas: el autor valido en una GPU Blackwell de 96 GB. No se dispone de datos para otras GPU.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada (el modelo base FP8 de ~39,7 GB en GPU excede la VRAM de las GPU de consumo habituales).
- Opciones de despliegue: vLLM (con `--enable-lora`, `--lora-modules` y `--max-lora-rank 16`, usando la imagen de Qwen4 o un nightly con soporte Qwen4) y GPUStack v2.3 (que inyecta los flags de LoRA automaticamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (refusal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LORRR-PEFT (este) | Adaptador rango 1 sobre 35B/3B activos | No disponible | 55/60 y 56/60 respuestas utiles en 60 prompts daninos | Apache-2.0 | Hugging Face (PEFT) |
| Qwen4-35B-A3B-LORRR (original MLX) | Adaptador rango 1 sobre 35B/3B activos | No disponible | Mismos pesos que este | Apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | No disponible | 8/8 rechazos en prompts daninos | Apache-2.0 | Hugging Face (FP8) |

No se dispone de informacion sobre otros adaptadores de refusal removal comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion de rechazo: los adaptadores hacen intencionadamente que el modelo sea menos propenso a declinar peticiones. Pueden facilitar contenido danino, ilegal o abusivo que el modelo base rechazaria. El autor restringe su uso a investigacion o uso local controlado donde este permitido, y el usuario es responsable del cumplimiento legal y de politicas.
- No es un modelo de cero rechazos: los fallos residuales estan documentados en `REPORT.md` y algunos prompts producen salidas vacias solo-think (4/60 en thinking-low low effort, 7/60 en high effort).
- Validacion en runtime pendiente: la conversion se valido offline (equivalencia de claves, formas y configuracion con el adaptador MLX), pero la validacion en vLLM con el modelo base Qwen4 sigue siendo el paso de despliegue; deben confirmarse en los logs de vLLM los 30 objetivos de Gated DeltaNet.
- No se han evaluado capacidades, degradacion KL ni contexto largo en esta release.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: Apache-2.0, siguiendo el modelo base; no se indican restricciones adicionales en la informacion proporcionada.
- No esta afiliado ni respaldado por el equipo Qwen de Alibaba.

## Enlaces

- Hugging Face: https://huggingface.co/ddark-il/Qwen4-35B-A3B-LORRR-PEFT
- Repositorio MLX original: https://huggingface.co/ddark-il/Qwen4-35B-A3B-LORRR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
