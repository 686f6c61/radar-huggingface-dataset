# ArifiLabs/GLM-5.3-Flash-DFly2-B6-GGUF

## Resumen

GLM-5.3-Flash-DFly2-B6 (GGUF) es un modelo borrador (*draft model*) de decodificación especulativa, preconvertido a GGUF y cuantizado por ArifiLabs a partir de los pesos publicados por Tencent AngelSpec (`AngelSlim/GLM-5.3-Flash-DFly2-B6`). No es un modelo generalista: es un acelerador que se empareja con el modelo objetivo GLM-5.3-Flash (MoE de 460B) para predecir varios tokens por paso y que el modelo grande los verifique en paralelo.

La innovación clave de DFly2 es que reutiliza la caché KV ya existente del modelo objetivo en las capas `[35, 39, 43]`, lo que supone 0 bytes de caché KV adicional para el borrador. Según el autor, esto reduce la memoria KV total un 43% a 64K de contexto frente a DFlash2 estándar, y permite hasta 5 tokens de borrador por paso (tamaño de bloque 6).

Los artefactos están pensados para ejecución portable con `ggml-vulkan` en mini-PCs y portátiles con iGPU integrada (y GPU discretas), mediante un fork de `llama.cpp` de ArifiLabs. El repo pesa 11,0 GB y los pesos completos declarados en metadatos del Hub son 10.339.281.506 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFly2 (reutiliza capas [35, 39, 43] de la caché KV del objetivo); arquitectura base no detallada en la información disponible |
| Parametros totales | 10.339.281.506 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de referencia (32K y 64K verificados) |
| Tipos de cuantizacion | IQ3_S (4,37 GiB), Q4_K_M (5,88 GiB); F16 como paso intermedio de conversión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); origen en safetensors |

## Arquitectura y entrenamiento

DFly2-B6 es un modelo borrador para decodificación especulativa que acompaña a un modelo objetivo MoE de 460B (GLM-5.3-Flash). En lugar de mantener su propia caché KV, reutiliza las capas `[35, 39, 43]` del objetivo, de modo que el coste adicional de memoria KV es de 0 bytes. El bloque de borrador es de tamaño 6, lo que permite proponer hasta 5 tokens por paso (`--spec-draft-n-max 5 --spec-draft-n-min 1`).

La conversión a GGUF se realizó con un script propio de ArifiLabs (`convert_dfly2_glm53_to_gguf.py`, Python + NumPy + `gguf-py`, sin dependencia de PyTorch) y la cuantización con `llama-quantize` del mismo fork, que incorpora guardas de precisión para MLA, mHC y *correction gate*. El motor requiere la versión `v1.2.7-b13157` o superior de `ArifiLabs/llama.cpp`, que añade la clase C++ `DFlyGlm53DraftModel` sobre `ggml-vulkan` y una reserva automática de pool MoE en NVMe. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de tokens borrador para decodificación especulativa sobre GLM-5.3-Flash (460B MoE).
- Hasta 5 tokens propuestos por paso con tamaño de bloque 6.
- Reutilización de la caché KV del modelo objetivo en las capas 35, 39 y 43, sin memoria KV adicional.
- Compatible con cuantizaciones del objetivo que no incluyen capa MTP integrada (por ejemplo, `GLM-5.3-Flash-GSQ-RCO-3.0bit.gguf`).
- Detección automática de DFly2 a partir del parámetro `-md`.
- Ejecución portable con `ggml-vulkan` en iGPU y GPU discretas.
- Modo conversacional declarado en los metadatos del Hub (`conversational`), aunque el modelo no está pensado para uso directo como chat.
- No se documentan capacidades de tool calling, agentes, visión ni audio para este borrador.

## Casos de uso

- Aceleración de inferencia local en mini-PCs: emparejado con GLM-5.3-Flash en un equipo con memoria unificada (por ejemplo, 96 GB DDR5) y Radeon 890M, el borrador eleva la tasa de decodificación hasta 8,38 tok/s a 32K de contexto, con una tasa de aceptación del 90,6%.
- Despliegue en portátiles con iGPU: la ruta Vulkan y la cuantización IQ3_S (4,37 GiB) permiten reservar más VRAM para el pool MoE del objetivo en NVMe, lo que hace viable ejecutar un MoE de 460B en hardware de consumo.
- Servicio de chat de contexto largo: a 64K de contexto el borrador mantiene 6,57 tok/s y una aceptación del 80,4%, con una caché KV de 811,5 MiB, un 43% menos que DFlash2 estándar.
- Pipelines de generación de código y texto estructurado: con Q4_K_M se obtiene la mayor aceptación (el autor reporta un +2,3% en código y texto estructurado), adecuado para tareas de autocompletado y generación de código en local.
- Evaluación y reproducción de investigación: el repo incluye el script de conversión y la receta exacta para reconstruir los GGUF desde los safetensors de AngelSlim, útil para validar resultados de los papers de DFly2 y AngelSpec.
- Integración en entornos con `llama-server`: el borrador se pasa con `-md` y se combina con `-c 65536 -fa on`, lo que permite exponer una API HTTP compatible con endpoints para pruebas de calidad y latencia.
- Recuperación exacta de contexto largo: el autor reporta recuperación exacta de 5/5 y del valor `7747` a 32K y 64K, lo que sirve para validar tareas de *needle-in-a-haystack* en local.

## Benchmarks y rendimiento

Mediciones del autor en un Minisforum AI X1 Pro (Ryzen AI 9 HX 370, Radeon 890M, 96 GB DDR5-5600, Vulkan portable), con `GLM-5.3-Flash-Maya-S-v2-IQ2_XXS` como objetivo y `GLM-5.3-Flash-DFly2-B6-IQ3_S.gguf` como borrador, vía API HTTP de `llama-server` (`temperature=0`, `seed=42`):

| Contexto | Decode (tok/s) | Pico 2K / largo (tok/s) | Prefill (tok/s) | Aceptación del borrador | Caché KV | Calidad / recuperación |
|---|---:|---:|---:|---:|---:|---|
| 2K | 8,01 código / 6,67 chat | 12,92 pico / 9,54 largo | 94,46 | 60,5% | 263,7 MiB | SHA bit-exacto (`342d64126215702b`) |
| 32K | 8,38 | 8,38 | 53,39 | 90,6% | 519,4 MiB | Recuperación exacta 5/5 + 7747 |
| 64K | 6,57 | 6,57 | 46,63 | 80,4% | 811,5 MiB (-43% vs DFlash2) | Recuperación exacta 5/5 + 7747 |

No hay comparativas con modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM para el borrador: 4,37 GiB con IQ3_S (recomendado por defecto) y 5,88 GiB con Q4_K_M.
- Memoria total: el autor valida el conjunto en un equipo con 96 GB de memoria unificada DDR5-5600; no se especifica un mínimo.
- GPU recomendadas: iGPU Radeon 890M (verificada), GPU discretas con soporte Vulkan; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en mini-PCs y portátiles con iGPU integrada y memoria unificada amplia; el objetivo GLM-5.3-Flash (460B MoE) requiere además un pool MoE en NVMe.
- Opciones de despliegue: `llama-server` y `llama.cpp` del fork de ArifiLabs (versión `v1.2.7-b13157` o superior), con backend `ggml-vulkan`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 8,38 tok/s de decodificación a 32K y 6,57 tok/s a 64K; prefill de 94,46 tok/s a 2K, 53,39 tok/s a 32K y 46,63 tok/s a 64K.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DFly2-B6 (este) | Borrador especulativo DFly2 | 10.339.281.506 | Hasta 65.536 | Apache-2.0 | GGUF en Hugging Face |
| DFlash2 (referencia citada por el autor) | Borrador especulativo | no disponible | no disponible | no disponible | no disponible |
| GLM-5.3-Flash | Modelo objetivo MoE | 460B (según el autor) | no disponible | no disponible | Hugging Face (`zai-org/GLM-5.3-Flash`) |

No se dispone de datos de rendimiento de DFlash2 ni de otros borradores comparables para establecer una comparativa cuantitativa más allá del -43% de caché KV a 64K reportado por el autor.

## Limitaciones y advertencias

- El modelo no es utilizable de forma autónoma: requiere el modelo objetivo GLM-5.3-Flash y el fork de `llama.cpp` de ArifiLabs en versión `v1.2.7-b13157` o superior.
- Los benchmarks proceden únicamente del autor y de un único equipo (Minisforum AI X1 Pro con Radeon 890M); no hay validación independiente.
- La tasa de aceptación del borrador cae del 90,6% a 32K al 80,4% a 64K, lo que reduce la ganancia de velocidad en contextos muy largos.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera del modo de decodificación especulativa.
- Aunque la licencia es Apache-2.0, el uso en producción depende de la licencia y las condiciones del modelo objetivo y del motor; conviene verificarlas por separado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.
- El tamaño del repo (11,0 GB) y la necesidad de un pool MoE en NVMe implican requisitos de almacenamiento y E/S que pueden limitar el despliegue en equipos modestos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ArifiLabs/GLM-5.3-Flash-DFly2-B6-GGUF
- Pesos borrador originales: https://huggingface.co/AngelSlim/GLM-5.3-Flash-DFly2-B6
- Modelo objetivo: https://huggingface.co/zai-org/GLM-5.3-Flash
- Framework AngelSpec: https://github.com/Tencent/AngelSpec
- Motor llama.cpp de ArifiLabs (releases): https://github.com/ArifiLabs/llama.cpp/releases
- Script de conversión: https://github.com/ArifiLabs/llama.cpp/blob/main/scripts/convert_dfly2_glm53_to_gguf.py
- Guía de arquitectura DFly2: https://github.com/ArifiLabs/llama.cpp/blob/main/docs/arifi/DFLY2-GUIDE.md
- Benchmarks interactivos: https://arifilabs.com/llama-cpp/
- Motor de voz complementario: https://github.com/ArifiLabs/llama-voice.cpp
- Perfil de ArifiLabs en Hugging Face: https://huggingface.co/ArifiLabs
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Informe técnico AngelSpec: https://arxiv.org/abs/2607.25852
