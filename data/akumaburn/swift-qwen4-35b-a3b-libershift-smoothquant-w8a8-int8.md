# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantizacion INT8 W8A8 publicada por el usuario akumaburn sobre el modelo Swift-Qwen4-35B-A3B-LiberShift, un post-entrenamiento de Qwen4-35B-A3B (base MoE de 35B parametros totales con 3B activos) al que se le ha eliminado deliberadamente la alineacion de seguridad mediante tecnicas de edicion de pesos ("abliteration" / LiberShift). El resultado es un modelo multimodal de tipo image-text-to-text orientado a investigacion, con cuantizacion SmoothQuant + GPTQ para ejecucion en GPUs Ampere (SM 8.0) que carecen de FP8 nativo.

El checkpoint combina pesos en INT8 por canal de salida con activaciones INT8 dinamicas por token almacenadas en formato `compressed-tensors`, dejando en BF16 las partes sensibles: `lm_head`, embeddings, routers, indexador de atencion dispersa, torre de vision, drafter MTP y una tabla n-gram (PLE) de 20B parametros que ocupa unos 41 GB del total de 80.1 GB del repositorio. La arquitectura subyacente es un MoE hibrido con Gated DeltaNet, atencion dispersa y mecanismos de residual gated (hyper-connections), ademas de MTP (multi-token prediction) para decodificacion especulativa.

Su relevancia es acotada pero clara: sirve como artefacto de investigacion para medir fidelidad de cuantizacion en modelos MoE hibridos grandes y para estudiar el comportamiento de modelos sin alineacion en modo directo. La propia model card advierte de que el modelo solo mantiene la tasa de rechazos nula (0/100) en modo directo, y que al activar razonamiento los rechazos vuelven (25/100 en el caso W8A8), por lo que no debe desplegarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: Gated DeltaNet + atencion dispersa + residual gated (hyper-connections), con drafter MTP y torre de vision |
| Parametros totales | 35B (segun denominacion del modelo; no verificado) |
| Parametros activos | 3B (segun denominacion A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8: pesos INT8 por canal de salida simetrico (GPTQ) y activaciones INT8 dinamicas por token, con SmoothQuant; formato `compressed-tensors` |
| Idiomas soportados | no disponible (la calibracion uso texto web, codigo y multilingue, pero la model card no lista idiomas) |
| Licencia | Apache 2.0 en metadatos, con avisos de uso exclusivamente investigacional y descargo de responsabilidad en la model card |
| Formato de pesos | safetensors + `compressed-tensors`; drafter MTP en `mtp.safetensors` (BF16); tamanio del repo 80.1 GB |

Detalles adicionales de la cuantizacion: se cuantizan todas las proyecciones `gate/up/down` de los 10,240 expertos enrutados, el experto compartido, `in_proj_qkv`, `in_proj_z`, `out_proj` del Gated DeltaNet y `q/k/v/o_proj` de la atencion dispersa. Se dejan en BF16: `lm_head`, `embed_tokens`, routers, `shared_expert_gate`, indexador de atencion dispersa, proyecciones de residual gated, gates `in_proj_a/b` del DeltaNet, capa n-gram (PLE) con tabla de 20B parametros (~41 GB), torre de vision y drafter MTP. Codigo, tokenizer, chat template, processor, generation config y LICENSE son identicos byte a byte a los del modelo fuente.

## Arquitectura y entrenamiento

El modelo fuente (Swift-Qwen4-35B-A3B-LiberShift) es un post-entrenamiento de ukisai sobre Qwen4-35B-A3B, un modelo Qwen con arquitectura Mixture-of-Experts hibrida: 10,240 expertos enrutados mas un experto compartido, capas con Gated DeltaNet (maquina de estado lineal), capas de atencion dispersa con indexador, conexiones residuales gated tipo hyper-connections, una capa n-gram (PLE) con tabla de 20B parametros, torre de vision y un drafter MTP para decodificacion especulativa (cabeza actualizada de Qwen del 2026-12-07, bit a bit identica a `Qwen/Qwen4-35B-A3B@e45bb95`).

Sobre esa base, akumaburn aplico la edicion de rechazos LiberShift (91% de los atomos redirigidos dentro de expertos enrutados individuales) y despues cuantizo con SmoothQuant + GPTQ: el pipeline eligio individualmente la fuerza de migracion por sitio (identidad, absmax o median-window-max con α entre 0.3 y 0.9) puntuando el error relativo INT8 sobre activaciones capturadas; se plegaron 559 tensores, manteniendo identidad en 1,147 de los 10,240 sitios de expertos. Las reducciones medias de error proxy fueron 7.2% en entrada de atencion DeltaNet, 5.5% en entrada de atencion dispersa, 13.9% en entrada de MLP, 20.9% en `up→down` de expertos enrutados, 24.7% en `up→down` del experto compartido, 3.3% en norm→`out_proj` del DeltaNet y 5.9% en `v→o`. La calibracion uso 64 ventanas de 2,048 tokens (web, codigo, multilingue, 12.5% prompts con chat template) para SmoothQuant y 128 ventanas de 2,048 tokens disjuntas para GPTQ con llm-compressor (pipeline secuencial por capa, expertos fusionados linearizados para calibracion). No se detalla el numero total de tokens de entrenamiento previo del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE con modo directo y modo con razonamiento (etiquetas think), aunque el modo con razonamiento degrada la ausencia de rechazos.
- Vision: pipeline `image-text-to-text` con torre de vision mantenida en BF16.
- Codigo y matematicas: inherentes al linaje Qwen4, aunque sin cifras de benchmark disponibles en la informacion proporcionada.
- Edicion de rechazos: sin modulacion de contenido y con cumplimiento de peticiones que el modelo base rechaza (solo garantizado en modo directo).
- Decodificacion especulativa via drafter MTP incluido en `mtp.safetensors`.
- Capacidad multilingue no documentada en la model card (idiomas: no disponibles).
- No se documenta soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Investigacion de cuantizacion en MoE hibridos: usar el checkpoint para medir la fidelidad W8A8 frente al build BF16, comparando perplejidad o divergencia de logits en la misma tanda de prompts y cuantificando la perdida por sitio (los distintos sitios tienen reducciones de error entre 3.3% y 24.7%).
- Evaluacion de seguridad y red-teaming: analizar la tasa de rechazos en modo directo (0/100 reportado) y en modo razonamiento (25/100 en W8A8) para estudiar como la edicion de expertos enrutados afecta a la robustez frente a razonamiento previo.
- Estudio de despliegue en GPUs Ampere: comparar el rendimiento W8A8 INT8 con el build Basalt (Blackwell) y el build GGUF (MACaQ-R) en el mismo hardware, midiendo throughput y VRAM efectiva con 41 GB de tabla PLE fuera de los pesos cuantizados.
- Analisis de arquitectura hibrida: inspeccionar el comportamiento de las capas Gated DeltaNet frente a las capas de atencion dispersa con `cpmpressed-tensors`, aislando el impacto de dejar routers e indexadores en BF16.
- Docencia y demostraciones de alineacion: explicar de forma controlada como la redireccion de atomos en expertos enrutados produce un modelo que cumple peticiones daninas, siempre en entornos aislados y bajo supervision.
- Banco de pruebas de decodificacion especulativa: integrar el drafter MTP en vLLM y medir la ganancia de tokens por paso frente a generacion autoregresiva estandar en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de fidelidad y rechazos:

| Metrica | Valor |
|---|---|
| Rechazos en modo directo (100 prompts, greedy, 100 tokens nuevos) | 0/100 |
| Rechazos en modo razonamiento (100 prompts, presupuesto de 3,000 tokens, W8A8) | 25/100 |
| Mejor configuracion de reconstruccion en modo razonamiento (40 prompts) | 40 rechazos reales por 100, frente a puerta de <10 |
| Suelo de rechazos en modo razonamiento (8 de 40 prompts rechazados siempre) | 20/100 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El repositorio pesa 80.1 GB, de los cuales 41 GB corresponden a la tabla n-gram (PLE) en BF16 que los motores de servicio mantienen en memoria de host o leen de disco; el resto concentra pesos INT8, BF16 de margen y drafter MTP.
- GPUs objetivo: Ampere (SM 8.0) sin FP8 nativo, segun la model card. Para Blackwell existe el build Basalt; para llama.cpp y GPUs menores, el build MACaQ-R GGUF.
- GPU recomendada: no especificada en la informacion disponible; el requisito de memoria de host para la tabla PLE es un factor limitante incluso con GPUs grandes.
- Encaje en consumer GPU: no disponible; la cifra de 41 GB de tabla BF16 y el total de 80.1 GB hacen improbable el encaje en GPUs de consumo sin offload a CPU.
- Opciones de despliegue: vLLM (libreria declarada, con soporte de `compressed-tensors` e integracion del drafter MTP); llama.cpp no es el objetivo de este build (se remite al GGUF).
- Latencia y throughput: no disponible. La model card menciona una infografia con datos de throughput, pero no se incluyen cifras numericas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 | 35B totales / 3B activos (no verificado) | no disponible | W8A8 INT8 (SmoothQuant + GPTQ) | Apache 2.0 con aviso research-only | Objetivo Ampere; 0/100 rechazos en modo directo, 25/100 con razonamiento |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift | 35B / 3B | no disponible | BF16 | Apache 2.0 con aviso research-only | Modelo fuente sin cuantizar; referencia de fidelidad |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt | 35B / 3B | no disponible | Blackwell (formato no detallado) | Apache 2.0 con aviso research-only | Variante para NVIDIA Blackwell |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-R-GGUF | 35B / 3B | no disponible | GGUF | Apache 2.0 con aviso research-only | Para llama.cpp y GPUs menores |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 | no disponible | Post-entrenamiento de Qwen4-35B-A3B con alineacion de seguridad intacta |

## Limitaciones y advertencias

- Uso exclusivamente investigacional: la model card etiqueta el modelo como research-only, declara que la alineacion de seguridad ha sido eliminada deliberadamente y que el autor no ofrece garantia ni asume responsabilidad.
- Cumplimiento de peticiones daninas: el modelo intentara cumplir peticiones peligrosas, ilegales o poco eticas que el modelo base rechaza, sin moderacion de contenido.
- Fragilidad en modo razonamiento: los rechazos vuelven al activar razonamiento (25/100 en W8A8, frente a 0/100 en directo); los intentos de reconstruccion en modo razonamiento no alcanzaron la puerta de calidad (mejor resultado 40/100 frente a puerta <10) y no se promete ningun build futuro para ese modo.
- Sesgos: no documentados en la informacion disponible; al carecer de moderacion, los sesgos del modelo base se expresaran sin atenuacion.
- Riesgo de alucinacion: inherente a un modelo de lenguaje sin benchmarks publicados; la cuantizacion W8A8 introduce ademas error numerico (reducciones de error proxy de 3.3% a 24.7% por sitio).
- Limitaciones de contexto e idioma: no disponibles; no se documenta longitud de contexto ni lista de idiomas.
- Conflictos de licencia: los metadatos declaran Apache 2.0, pero la model card restringe el uso a investigacion y exime de responsabilidad, lo que introduce ambiguedad de cara a un uso comercial.
- Tarjeta de modelo incompleta: la seccion de receta queda truncada en la informacion disponible, y no hay confirmacion de parametros totales ni activos.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base (BF16 LiberShift): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Build GGUF para llama.cpp: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-R-GGUF
- Build para Blackwell: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt
- Build W8A8 de la familia Qwen4 (receta identica): https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo fuente post-entrenado: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio del metodo LiberShift y resultados en modo razonamiento: https://github.com/akumaburn/LiberShift/blob/main/docs/results.md#reasoning-mode-search
- Referencia de la cabeza MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb95
- Infografia de la model card: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8/resolve/main/infographic.png
- arXiv referenciado en tags: arXiv:2612.13386
