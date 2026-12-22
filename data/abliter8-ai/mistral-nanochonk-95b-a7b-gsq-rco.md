# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO

## Resumen

Mistral-NanoChonk-95B-A7B-GSQ-RCO es una cuantizacion GGUF de precision mixta del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollada por abliter8-ai. Se trata de un modelo Mixture-of-Experts (MoE) de 95B parametros totales que activa aproximadamente 7B parametros por token, con capacidad de vision (pipeline image-text-to-text). La cuantizacion emplea GSQ-RCO (Gumbel-Softmax Quantization combinada con Riemannian Constrained Optimization), una tecnica que asigna anchos de bit por tensor bajo un presupuesto exacto de bytes por token.

La motivacion principal del autor no es reducir el tamano del archivo (que pasa de 53,4 GB a 51,66 GB, es decir, 48,11 GiB), sino reducir el ancho de banda de memoria leido por token generado. Los expertos enrutados se mantienen en el formato nativo MXFP4 de Mistral, mientras que las capas densas y compartidas se cuantizan de forma agresiva, pasando de unos 5,5 GB/token a unos 3,8 GB/token leidos en cada paso de decodificacion. Segun el autor, esto produce entre un 29% y un 35% mas de velocidad de generacion de peticion unica en `llama.cpp` estandar con perdida minima de calidad.

El modelo se distribuye como GGUF portable para `llama.cpp` upstream, con soporte para AMD Vulkan, NVIDIA CUDA y configuraciones de GPU parcial con desbordamiento a RAM del sistema. Incluye un drafter MTP (Multi-Token Prediction) calibrado de profundidad 5 para decodificacion especulativa. El repositorio acumula 10.779 descargas y esta etiquetado como `image-text-to-text`, con licencia `mistral-5-ecosystem-open-weight-license`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision; 28 capas MoE, 56 tensores de expertos enrutados |
| Parametros totales | 95B (denominacion del modelo; recuento sin verificar segun Hugging Face) |
| Parametros activos | ~7B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO mixta: Q3_K / Q4_0 / Q5_0 / Q8_0 en capas densas y compartidas; MXFP4 nativo en expertos enrutados; perfil `mix-d200` / `A4` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision y drafter MTP calibrado de profundidad 5 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parametros con unos 7B activos por token, estructurado en 28 capas MoE con 56 tensores de expertos enrutados. La cuantizacion GSQ-RCO actua sobre las capas densas y compartidas (proyecciones de atencion, expertos compartidos y capas lineales auxiliares), que en GGUF estandar se mantienen en Q8_0. Mediante Gumbel-Softmax Quantization (GSQ, arXiv:2604.18556) se aprenden asignaciones discretas de rejilla por coordenada y escalas por grupo, manteniendo formatos escalares simetricos compatibles con GGUF. Mediante Riemannian Constrained Optimization (RCO, arXiv:2605.00649) se formula la asignacion de bits de precision mixta bajo un presupuesto exacto por token como optimizacion sobre una subvariedad riemanniana en espacio logit, resolviendo la mezcla optima de anchos de bit (Q3_K, Q4_0, Q5_0, Q8_0) por tensor.

Los expertos enrutados permanecen en el formato nativo MXFP4 de Mistral, de modo que el archivo carga directamente en `llama.cpp` upstream sin kernels personalizados de expertos. El perfil `mix-d200` / `A4` conserva una fidelidad muy cercana al GGUF denso Q8_0 de referencia, con KLD de 0,0188 (el dato queda truncado en la model card). El repositorio incluye ademas un drafter MTP de profundidad 5 calibrado para decodificacion especulativa, y existe una coleccion asociada con variantes para Strix Halo (overlays Crucible y pesos empaquetados FastAsFuck). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala con activacion dispersa.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, con archivo mmproj para vision).
- Decodificacion especulativa mediante drafter MTP de profundidad 5 calibrado, que acelera la generacion en `llama.cpp`.
- Compatibilidad directa con `llama.cpp` upstream sin kernels personalizados para expertos.
- Ejecucion en AMD Vulkan, NVIDIA CUDA y configuraciones de GPU parcial con desbordamiento de expertos a RAM del sistema.
- Soporte de cuantizacion mixta por tensor con formatos escalares simetricos estandar (Q3_K, Q4_0, Q5_0, Q8_0) y MXFP4 nativo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con memoria unificada (AMD Strix Halo, NVIDIA DGX Spark): el modelo cabe en 64 GB de memoria unificada y la reduccion de ancho de banda por token (de ~5,5 GB a ~3,8 GB) acelera la decodificacion en buses de memoria estrechos, donde el rendimiento de peticion unica esta limitado por ancho de banda y no por computo.
- Servidores con GPU consumer y desbordamiento de expertos a RAM: en equipos con VRAM insuficiente para los 95B parametros, los expertos enrutados en MXFP4 pueden residir parcialmente en RAM del sistema mientras las capas densas cuantizadas permanecen en GPU, manteniendo una velocidad de generacion utilizable.
- Asistentes multimodales de imagen y texto: el pipeline `image-text-to-text` con mmproj permite describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en despliegues locales.
- Generacion de texto de larga duracion con decodificacion especulativa: el drafter MTP de profundidad 5 calibrado acelera la generacion autoregresiva en `llama.cpp`, adecuado para tareas de redaccion, resumen o traduccion por lotes.
- Evaluacion e investigacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio reproducible de GSQ-RCO con presupuesto exacto de bytes por token, util para investigadores que comparan metodos de compresion de MoE.
- Despliegue en entornos con requisitos de portabilidad: el formato GGUF portable funciona en `llama.cpp` estandar con backend Vulkan o CUDA, lo que facilita distribuir el modelo en equipos heterogeneos sin dependencias de kernels propietarios.
- Prototipado de pipelines de vision-lenguaje en local: para equipos que necesitan procesar imagenes sin enviar datos a servicios en la nube, el modelo ofrece una alternativa de 95B con activacion de ~7B por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son:

| Metrica | Valor |
|---|---|
| Tamano del archivo GGUF | 51,66 GB (48,11 GiB), frente a 53,4 GB del GGUF Q8_0 denso de referencia |
| Ancho de banda por token generado | ~3,8 GB/token, frente a ~5,5 GB/token del GGUF estandar |
| Aceleracion de generacion (peticion unica) | +29% a +35% en `llama.cpp` estandar |
| KLD frente al GGUF Q8_0 denso (perfil `mix-d200` / `A4`) | 0,0188 (dato truncado en la model card) |
| Aceleracion de prefill (variante `faf` 2.1.0) | +9,1% a +13,3% |
| Throughput maximo en Strix Halo (variante Crucible) | hasta 100,1 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 51,66 GB (48,11 GiB); con overhead de KV-cache y contexto, se requiere aproximadamente 64 GB de memoria total (unificada o combinada GPU + RAM).
- GPU recomendadas: NVIDIA DGX Spark (memoria unificada), AMD Strix Halo (memoria unificada), GPUs con 48 GB o mas de VRAM para carga completa; en GPUs consumer de 24 GB es necesario desbordar expertos a RAM del sistema.
- Cabe en GPU consumer: si, con desbordamiento parcial de expertos MoE a RAM del sistema; no cabe completo en una RTX 4090 de 24 GB.
- Opciones de despliegue: `llama.cpp` upstream (backend Vulkan para AMD, CUDA para NVIDIA), servidor `faf` (`faf-server`, `faf-webui`, imagen `ghcr.io/cheblan/faf:2.1.0`), Crucible (`jaedync/crucible-strix-halo` v0.51.2+ con soporte de `--draft-overlay` para el drafter MTP calibrado).
- Latencia y throughput estimados: hasta 100,1 tok/s en configuraciones Strix Halo con los drafters de profundidad 5 de la coleccion Crucible; en `llama.cpp` estandar con GPU consumer y desbordamiento a RAM, el autor reporta +29% a +35% de mejora frente al GGUF Q8_0 denso, sin cifras absolutas de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-NanoChonk-95B-A7B-GSQ-RCO | 95B totales, ~7B activos | no disponible | GGUF (GSQ-RCO) | mistral-5-ecosystem-open-weight-license | Cuantizacion optimizada para ancho de banda por token; vision incluida |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, ~7B activos | no disponible | safetensors (original) | mistral-5-ecosystem-open-weight-license | Modelo base sin cuantizar; requiere mayor memoria |
| GGUF Q8_0 denso de referencia (mismo base) | 95B totales, ~7B activos | no disponible | GGUF (Q8_0 + MXFP4) | mistral-5-ecosystem-open-weight-license | 53,4 GB; ~5,5 GB/token leidos; referencia de calidad (KLD 0) |
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc | 95B totales, ~7B activos | no disponible | GGUF + overlays Crucible | mistral-5-ecosystem-open-weight-license | Variante con overlays y drafters para Strix Halo, hasta 100,1 tok/s |
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf | 95B totales, ~7B activos | no disponible | GGUF empaquetado + drafter fusionado | mistral-5-ecosystem-open-weight-license | Variante FastAsFuck con drafter Depth-5 fusionado |

## Limitaciones y advertencias

- El recuento de parametros de 95B aparece marcado como sin verificar en Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de esa cifra.
- La cuantizacion agresiva de capas densas a 3 y 4 bits introduce perdida de calidad; el autor reporta KLD de 0,0188 frente al Q8_0 denso, pero no se publican evaluaciones de benchmarks estandar que cuantifiquen el impacto en tareas concretas.
- El dato de KLD aparece truncado en la model card ("0.0188-0.0..."), por lo que el rango completo de degradacion no esta disponible.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion; no se detallan los terminos en la informacion proporcionada.
- El modelo requiere aproximadamente 64 GB de memoria total para ejecutarse con comodidad; en GPUs consumer de 24 GB el desbordamiento de expertos a RAM penaliza la latencia.
- El rendimiento reportado (+29% a +35%) se refiere a generacion de peticion unica en escenarios limitados por ancho de banda; en escenarios con mucho paralelismo o computo dominante la ganancia puede ser menor.
- Las variantes Crucible y FastAsFuck requieren motores especificos (`crucible-strix-halo` v0.51.2+ o `faf` 2.1.0+); el repositorio principal funciona en `llama.cpp` upstream, pero el drafter MTP calibrado necesita el soporte de `--draft-overlay` para cargarse sobre pesos estandar.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- El modelo es una cuantizacion de un modelo "Preview" de Mistral; la estabilidad de la API y del comportamiento puede cambiar en versiones posteriores del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion GSQ-RCO: https://huggingface.co/collections/abliter8-ai/abliter8-ai-nanochonk-95b-a7b-gsq-rco
- Variante Crucible (overlays y drafters Strix Halo): https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc
- Variante FastAsFuck (pesos empaquetados con drafter fusionado): https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf
- Repositorio GitHub con scripts, recetas y benchmarks: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Motor `faf`: https://github.com/Cheblan/faf
- Pull request #111 en `fastasfuck`: https://github.com/Cheblan/fastasfuck/pull/111
- Motor Crucible Strix Halo: https://github.com/jaedync/crucible-strix-halo
- Pull request #177 en Crucible: https://github.com/jaedync/crucible-strix-halo/pull/177
- Fork de Crucible para overlay C4 GSQ-RCO: https://github.com/abliter8-ai/crucible-strix-halo/tree/abliter8/gsq-rco-v050
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
