# alperen-albayrak/Qwen4-35B-A3B-Quark-MXFP4

## Resumen

Qwen4-35B-A3B-Quark-MXFP4 es una version cuantizada del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario alperen-albayrak. La cuantizacion se ha realizado con AMD Quark, siguiendo la receta oficial de AMD para Qwen4 en formato MXFP4, y transforma los pesos de los expertos MoE de BF16 a OCP MXFP4 manteniendo el resto de componentes en BF16. El resultado es un checkpoint de aproximadamente 62 GiB que reduce de forma notable el peso de la parte MoE (unos 20-22 GB) frente a los aproximadamente 40 GB de la tabla de embeddings n-gram en BF16 y los 4 GB de la cabeza MTP.

El modelo base es un transformer MoE multimodal con 40.654.219.923 parametros totales y pipeline image-text-to-text, lo que indica capacidades de vision ademas de generacion de texto. La cuantizacion afecta exclusivamente a los 256 expertos enrutados y al experto compartido de las 40 capas del modelo de lenguaje; la atencion (incluida Sparse Attention y Gated DeltaNet), los routers, las conexiones hiper, los embeddings n-gram por capa, la cabeza MTP y el tower de vision se conservan en BF16.

Es relevante ahora porque demuestra un flujo de cuantizacion FP4 reproducible sobre una arquitectura MoE multimodal moderna, orientado a despliegue en hardware con soporte de MXFP4 (tipicamente aceleradores AMD con esa ruta de bajo nivel). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion muy reciente o poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con Sparse Attention, Gated DeltaNet, hiper-conexiones, embeddings n-gram por capa y cabeza MTP |
| Parametros totales | 40.654.219.923 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (fp4, per_group, group_size=32, escala e8m0, half_even) en expertos MoE; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas en el modelo de lenguaje, 256 expertos enrutados por capa y un experto compartido. Incorpora componentes poco habituales: atencion dispersa (Qwen Sparse Attention con un indexador `index_qk_proj`), atencion lineal basada en Gated DeltaNet (`linear_attn`), mezcladores de hiper-conexion, embeddings n-gram por capa (PLE, 128 fragmentos en la capa 1 con unos 20B parametros) pensados para offload a RAM del host mediante mmap, y una cabeza de prediccion multi-token (MTP). Ademas incluye un tower de vision, coherente con el pipeline image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta ficha es la cuantizacion: AMD Quark convierte los pesos de los expertos MoE a MXFP4 con grupo de 32 y escala e8m0, y las activaciones a MXFP4 dinamico. Se excluyen de la cuantizacion la atencion, el router, las puertas del experto compartido, las hiper-conexiones, los embeddings PLE, la cabeza MTP, el tower de vision y `lm_head`. El script de reproduccion usa `LLMTemplate` con `qwen4_moe`, separa los expertos fusionados (`SplitFusedExperts`) y ejecuta `direct_quantize_checkpoint` sobre `Qwen/Qwen4-35B-A3B`. El checkpoint final ocupa unos 62 GiB: 20-22 GB de espina MoE cuantizada, unos 40 GB de tabla PLE en BF16 y unos 4 GB de MTP en BF16.

## Capacidades

- Generacion de texto y razonamiento en un modelo de lenguaje de gran escala con 40 capas y 256 expertos enrutados.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con tower de vision conservado en BF16.
- Prediccion multi-token mediante la cabeza MTP, que puede habilitar decodificacion especulativa.
- Soporte de contexto largo potencial gracias a la atencion dispersa y a la atencion lineal Gated DeltaNet, aunque la longitud exacta no esta disponible.
- Embeddings n-gram por capa (PLE) que pueden descargarse a RAM del host para reducir presion de VRAM.
- Capacidades multilingues: no disponibles en la informacion.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion.

## Casos de uso

- Despliegue de un MoE multimodal en aceleradores AMD con soporte MXFP4: la cuantizacion de expertos a FP4 reduce el peso de la espina MoE a 20-22 GB, lo que permite servir el modelo en una sola GPU con suficiente memoria y aprovechar las rutas FP4 del hardware.
- Servicio de vision-lenguaje en produccion: al conservar el tower de vision en BF16, el modelo puede responder preguntas sobre imagenes, extraer informacion de documentos escaneados o describir capturas, manteniendo la precision del encoder visual.
- Inferencia con contexto largo y offload a RAM: los embeddings PLE (unos 40 GB en BF16) estan disenados para mmap en memoria del host, de modo que se puede ejecutar el modelo con una VRAM moderada y una maquina con suficiente RAM.
- Generacion asistida por MTP: la cabeza de prediccion multi-token en BF16 permite implementar decodificacion especulativa para aumentar el throughput en entornos de baja latencia.
- Investigacion en cuantizacion FP4: el repositorio incluye el script de reproduccion con AMD Quark, lo que lo convierte en una referencia para estudiar el impacto de MXFP4 en MoE multimodales y comparar con el modelo base en BF16.
- Evaluacion comparativa de calidad tras cuantizacion: util para medir la degradacion en tareas de razonamiento, codigo o vision frente a Qwen4-35B-A3B original antes de adoptar FP4 en produccion.
- Fine-tuning o adaptacion sobre una base cuantizada: aunque la cuantizacion FP4 complica el ajuste, el checkpoint sirve para experimentar con tecnicas de adaptacion sobre pesos de baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la espina MoE cuantizada ocupa 20-22 GB; el tower de vision, la atencion y `lm_head` en BF16 anaden varios GB. Los embeddings PLE (unos 40 GB) y la cabeza MTP (unos 4 GB) pueden residir en RAM del host mediante mmap, por lo que se recomienda un sistema con al menos 64 GB de RAM.
- GPU recomendadas: aceleradores con soporte nativo de MXFP4 (familia AMD Instinct con esa ruta); en NVIDIA, H100/H200 o B200 con kernels FP4 compatibles, sujeto a que el runtime soporte el formato OCP MX.
- GPU de consumo: poco probable en RTX 4090 (24 GB) por la suma de espina MoE, componentes BF16 y overhead; podria intentarse con offload agresivo, pero el rendimiento seria limitado.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de vLLM o TGI si incorporan soporte para MXFP4 y la arquitectura qwen4_moe; llama.cpp y Ollama no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Quark-MXFP4 | 40.654.219.923 | no disponible | MXFP4 en expertos MoE, resto BF16 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 40.654.219.923 | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de Qwen4-35B-A3B | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

## Limitaciones y advertencias

- La cuantizacion MXFP4 solo afecta a los expertos MoE; el resto del modelo permanece en BF16, por lo que el ahorro de memoria es parcial y el checkpoint sigue ocupando unos 62 GiB.
- Requiere runtime y hardware con soporte para OCP MXFP4; sin esa ruta, el modelo puede no cargar o degradar su rendimiento.
- No hay datos publicados de benchmarks que cuantifiquen la perdida de calidad frente al modelo base en BF16.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de validacion por parte de la comunidad.
- Los embeddings PLE y la cabeza MTP en BF16 anaden una huella de memoria considerable y dependen de offload a RAM del host, lo que afecta a la latencia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas soportados no especificados; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0 heredada, que permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la calidad del resultado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alperen-albayrak/Qwen4-35B-A3B-Quark-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- AMD Quark (repositorio): https://github.com/amd/Quark
- Receta de referencia citada: `amd/Qwen3.8-Flash-Next-Quark-MXFP4` (no se proporciona URL directa en la informacion)
