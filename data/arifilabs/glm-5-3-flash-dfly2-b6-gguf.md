# ArifiLabs/GLM-5.3-Flash-DFly2-B6-GGUF

## Resumen

GLM-5.3-Flash-DFly2-B6-GGUF es un paquete de conversiones GGUF del modelo borrador (draft) de decodificacion especulativa DFly2-B6, desarrollado por Tencent AngelSpec y distribuido por ArifiLabs. No es un modelo de chat autonomo: es un drafter disenado para acelerar la inferencia de GLM-5.3-Flash, un modelo MoE de 460.000 millones de parametros, reutilizando su cache KV existente en las capas [35, 39, 43], lo que elimina por completo el KV cache adicional del borrador (0 bytes) y reduce la memoria KV total un 43% a 64K de contexto frente a DFlash2 estandar.

El artefacto se publica en dos cuantizaciones (IQ3_S de 4,37 GiB y Q4_K_M de 5,88 GiB) con 10.339.281.506 parametros de pesos completos y un tamano de repositorio de 11,0 GB. Su proposito es habilitar decodificacion especulativa portable sobre Vulkan en mini-PCs y portatiles con iGPU integrada, un escenario donde el modelo objetivo de 460B se ejecuta con cuantizaciones agresivas (IQ2_XXS) y donde cada gigabyte de VRAM disponible cuenta.

La relevancia actual del repositorio radica en que combina tres piezas poco habituales: un drafter de bloque de 6 tokens (hasta 5 tokens borrador por paso), una implementacion nativa en C++/ggml-vulkan dentro de un fork de llama.cpp y una receta de conversion reproducible sin dependencia de PyTorch. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa DFly2 (bloque de 6, hasta 5 tokens borrador por paso); arquitectura interna no detallada |
| Parametros totales | 10.339.281.506 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 65.536 tokens en las pruebas publicadas (2K / 32K / 64K) |
| Tipos de cuantizacion | IQ3_S, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml-vulkan) |

## Arquitectura y entrenamiento

DFly2 es una tecnica de decodificacion especulativa que emplea un modelo borrador ligero para proponer hasta 5 tokens por paso (tamano de bloque 6) que el modelo objetivo verifica en paralelo. Su innovacion principal es que el borrador reutiliza el KV cache ya calculado por el objetivo en las capas [35, 39, 43], de modo que el borrador no necesita cache KV propio (0 bytes adicionales). El resultado, segun la model card, es una reduccion del 43% en memoria KV total a 64K de contexto respecto a DFlash2 estandar. El drafter funciona tambien con cuantizaciones del objetivo que carecen de capa MTP integrada, como GLM-5.3-Flash-GSQ-RCO-3.0bit.gguf.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los pesos provienen de AngelSlim/GLM-5.3-Flash-DFly2-B6 (Apache-2.0) y la conversion a GGUF se realiza con un script en Python puro + NumPy + gguf-py sin PyTorch, seguido de llama-quantize con guardas de precision para MLA, mHC y correction-gate. Existen dos articulos asociados: DFly2 (arXiv:2611.34776) y el informe tecnico de AngelSpec (arXiv:2607.25852).

## Capacidades

- Aceleracion de inferencia: actua como modelo borrador para GLM-5.3-Flash (460B MoE), con hasta 5 tokens borrador por paso.
- Reutilizacion de KV cache: cero bytes de KV cache adicional para el borrador; comparte capas [35, 39, 43] con el objetivo.
- Compatibilidad con cuantizaciones del objetivo: funciona con IQ2_XXS, GSQ-RCO-3.0bit y otras variantes GGUF.
- Ejecucion portable: soporte nativo en ggml-vulkan (Vulkan0), pensado para iGPU integrada y GPU discretas.
- Pool MoE en NVMe: el motor ArifiLabs gestiona automaticamente un pool de expertos del objetivo en disco.
- No es un modelo de chat: no genera respuestas finales por si mismo; su salida es consumida por el verificador del modelo objetivo.
- Capacidades multilingues: no disponibles (el drafter hereda el comportamiento del objetivo, pero no se documenta nada al respecto).

## Casos de uso

- Acelerar GLM-5.3-Flash en mini-PCs con memoria unificada: con IQ3_S de 4,37 GiB se libera 1,51 GiB adicionales de VRAM para el pool MoE en NVMe del objetivo, permitiendo ejecutar el modelo de 460B en equipos de 64 GB con iGPU Radeon 890M.
- Inferencia local en portatiles: el motor ggml-vulkan permite ejecutar decodificacion especulativa sin CUDA, usando la iGPU integrada como dispositivo Vulkan0.
- Despliegue en produccion con cuantizacion agresiva del objetivo: combinado con GLM-5.3-Flash-Maya-S-v2-IQ2_XXS, mantiene una tasa de aceptacion del borrador del 80,4% a 64K de contexto.
- Contexto largo con memoria limitada: a 64K de contexto el KV cache total es de 811,5 MiB, un 43% menos que DFlash2, lo que hace viable el contexto extendido en equipos con VRAM restringida.
- Pipelines de generacion de codigo y texto estructurado: la cuantizacion Q4_K_M ofrece un +2,3% de aceptacion en codigo y texto estructurado frente a IQ3_S, util cuando hay margen de VRAM.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye la receta completa de conversion y cuantizacion, sirviendo como base reproducible para experimentos con drafters DFly2.
- Integracion en servidores HTTP: el motor llama-server expone la API con deteccion automatica de DFly2 a partir del flag -md, facilitando su inclusion en servicios existentes.

## Benchmarks y rendimiento

Mediciones end-to-end con llama-server (v1.2.7-b13157), temperature=0, seed=42, en un Minisforum AI X1 Pro (Ryzen AI 9 HX 370, Radeon 890M iGPU, 96 GB DDR5-5600), con GLM-5.3-Flash-Maya-S-v2-IQ2_XXS + GLM-5.3-Flash-DFly2-B6-IQ3_S.gguf:

| Contexto | Decode (tok/s) | 2K pico / largo (tok/s) | Prefill (tok/s) | Aceptacion borrador | KV cache | Calidad / recall |
|---|---:|---:|---:|---:|---:|---|
| 2K | 8,01 codigo / 6,67 chat | 12,92 pico / 9,54 largo | 94,46 | 60,5% | 263,7 MiB | SHA bit-exacto (342d64126215702b) |
| 32K | 8,38 | 8,38 | 53,39 | 90,6% | 519,4 MiB | 5/5 + 7747 recall exacto |
| 64K | 6,57 | 6,57 | 46,63 | 80,4% | 811,5 MiB (-43% vs DFlash2) | 5/5 + 7747 recall exacto |

No se han publicado resultados de benchmarks de calidad del modelo objetivo ni comparativas con otros drafters en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: 4,37 GiB (IQ3_S, recomendado por defecto) o 5,88 GiB (Q4_K_M).
- VRAM del objetivo: variable segun cuantizacion; con IQ2_XXS en tres shards el modelo de 460B se reparte entre VRAM y pool MoE en NVMe.
- GPU recomendadas: iGPU Radeon 890M (Ryzen AI 9 HX 370) verificada; GPU discretas compatibles con Vulkan; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, en iGPUs y GPU discretas con al menos ~4,4 GiB libres para el borrador; el objetivo requiere el pool MoE en disco si la VRAM no alcanza.
- Opciones de despliegue: llama-server y llama.cpp del fork ArifiLabs (v1.2.7-b13157 o superior), con backend ggml-vulkan; no se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 94,46 tok/s a 2K, 53,39 tok/s a 32K y 46,63 tok/s a 64K; decode de 6,57 a 8,38 tok/s segun contexto (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DFly2-B6-GGUF (este) | Drafter DFly2 en GGUF | 10.339.281.506 | Hasta 64K | Apache-2.0 | Hugging Face, GGUF |
| AngelSlim/GLM-5.3-Flash-DFly2-B6 | Drafter DFly2 en safetensors | no disponible | no disponible | Apache-2.0 | Hugging Face, safetensors |
| DFlash2 (drafter estandar) | Drafter especulativo | no disponible | no disponible | no disponible | no disponible (referenciado en la model card) |
| GLM-5.3-Flash (objetivo) | MoE 460B | 460.000 millones | no disponible | no disponible | zai-org/GLM-5.3-Flash |

La comparativa se limita a los artefactos referenciados en la model card; no se dispone de datos de rendimiento de DFlash2 ni de otros drafters para una comparacion numerica directa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere GLM-5.3-Flash como modelo objetivo y un motor compatible con DFly2 (fork ArifiLabs de llama.cpp v1.2.7-b13157 o superior); no funciona en llama.cpp upstream sin soporte DFly2.
- Dependencia de Vulkan: el soporte documentado es ggml-vulkan; no se menciona CUDA, ROCm ni Metal.
- Rendimiento modesto en iGPU: el throughput de decode medido (6,57-8,38 tok/s) es bajo para aplicaciones interactivas en tiempo real.
- Riesgo de alucinacion: no aplica directamente al borrador, pero la tasa de aceptacion del 60,5% a 2K implica que el 39,5% de los tokens propuestos se descartan, con el coste computacional asociado.
- Idiomas y sesgos: no disponibles; no se documenta nada sobre el comportamiento multilingue del drafter.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base (zai-org/GLM-5.3-Flash y AngelSlim/GLM-5.3-Flash-DFly2-B6) antes de desplegar en produccion.
- Verificacion de integridad: se recomienda comprobar los SHA-256 con SHA256SUMS.txt tras la descarga.
- Datos de benchmarks limitados a un unico hardware (Minisforum AI X1 Pro); no hay mediciones en GPU discretas de gama alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/GLM-5.3-Flash-DFly2-B6-GGUF
- Modelo base (drafter): https://huggingface.co/AngelSlim/GLM-5.3-Flash-DFly2-B6
- Modelo objetivo: https://huggingface.co/zai-org/GLM-5.3-Flash
- Framework AngelSpec: https://github.com/Tencent/AngelSpec
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Informe tecnico AngelSpec: https://arxiv.org/abs/2607.25852
- Motor llama.cpp (ArifiLabs): https://github.com/ArifiLabs/llama.cpp/releases
- Script de conversion: https://github.com/ArifiLabs/llama.cpp/blob/main/scripts/convert_dfly2_glm53_to_gguf.py
- Guia de arquitectura: https://github.com/ArifiLabs/llama.cpp/blob/main/docs/arifi/DFLY2-GUIDE.md
- Benchmarks interactivos: https://arifilabs.com/llama-cpp/
- Motor de voz complementario: https://github.com/ArifiLabs/llama-voice.cpp
- Mas modelos GGUF de ArifiLabs: https://huggingface.co/ArifiLabs
