# jeonghyeon00/Qwen4-35B-A3B-W4A16-FP8PLE-MTP-Updated

## Resumen

Qwen4-35B-A3B-W4A16-FP8PLE-MTP-Updated es una cuantizacion comunitaria del modelo multimodal Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicada por el usuario jeonghyeon00. Se trata de un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parametros totales segun los pesos en safetensors, de los cuales aproximadamente 3.000 millones estarian activos por token (denominacion A3B del nombre). El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y esta pensado para servir con vLLM en GPUs de gama profesional.

La aportacion concreta de este repositorio no es un nuevo modelo, sino la actualizacion de la capa de prediccion multi-token (MTP) que Qwen publico el 7 de diciembre de 2026. El autor toma la cuantizacion W4A16 de Tech2wild, conserva intactos todos los tensores base y sustituye unicamente los tensores `mtp.*` por los oficiales actualizados, re-cuantizando los 768 tensores de expertos enrutados de FP8 a INT4 simetrico con grupo de tamano 32. El resultado es una mejora medida del 23,8 % en velocidad de decodificacion y una tasa de aceptacion MTP del 67,0 % frente al 48,1 % de la version anterior.

Es relevante ahora porque demuestra como el ecosistema comunitario puede propagar mejoras oficiales a cuantizaciones ya existentes sin reentrenar ni re-cuantizar el modelo completo, manteniendo la compatibilidad byte a byte con el resto de pesos. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con capa MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | ~3B (denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 262.144 tokens (256K, configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | W4A16 (INT4 simetrico grupo 32 para expertos enrutados), BF16 para atencion, norms, expertos compartidos y vision, FP8 para la tabla PLE n-gram |
| Idiomas soportados | No disponible (verificado coreano e ingles en pruebas de humo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades multimodales (entrada de imagen y texto). La cuantizacion W4A16 aplica INT4 simetrico con grupo de tamano 32 a los expertos enrutados, mientras que la atencion, las capas de normalizacion, los expertos compartidos y el codificador de vision se mantienen en BF16. La tabla PLE (probablemente un mecanismo de embedding n-gram) se almacena en FP8 y puede descargarse a disco mediante la opcion `--engram-config '{"disk_offload":true}'` de vLLM.

La innovacion tecnica principal es la capa MTP (Multi-Token Prediction), que actua como cabezal de decodificacion especulativa: predice varios tokens por paso y el modelo principal los verifica. En esta version se han transplantado los pesos MTP oficiales del 7 de diciembre de 2026: 29 tensores BF16 copiados de forma identica en bytes y 768 tensores de expertos enrutados desconmutados de FP8 (F8_E4M3 con escala por bloques 128x128) y re-cuantizados a INT4 con un RMSE relativo global de 0,094633. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes: el pipeline es image-text-to-text y se ha verificado una entrada de vision (PNG rojo de 64x64 devuelve "red").
- Razonamiento aritmetico basico (verificado: 17 + 25 = 42 en coreano).
- Generacion de codigo (medida en el benchmark de velocidad con prompts de codigo en ingles).
- Tool calling y function calling: el ejemplo de vLLM habilita `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Modo de razonamiento: soportado mediante `--reasoning-parser qwen4`; las pruebas de velocidad usan `enable_thinking=false`, lo que implica que existe un modo de pensamiento configurable.
- Decodificacion especulativa MTP con 3 tokens especulativos por paso.
- Capacidades multilingues: verificado en ingles y coreano; el resto no disponible.
- Cache KV en FP8 y prefix caching para reutilizacion de contexto.

## Casos de uso

- Atencion al cliente automatizada: con 256K tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos, y el tool calling permite consultar sistemas internos de pedidos o CRM.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante la API compatible con OpenAI de vLLM, con el parser de tool calling para invocar linters, tests o herramientas de build.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para extraer informacion de facturas, capturas o diagramas junto con texto explicativo.
- Asistente de razonamiento con modo thinking: el parser de razonamiento permite separar la cadena de pensamiento de la respuesta final en aplicaciones que necesitan trazabilidad.
- Despliegue en hardware de gama media: con ~31-32 GiB de VRAM y KV cache de 4 GiB en FP8, cabe en GPUs Ampere de 32 GiB o superiores, lo que abarata el coste por instancia frente a modelos densos de tamano similar.
- Servicio de inferencia de baja latencia: la decodificacion especulativa MTP con 3 tokens y una tasa de aceptacion del 67 % proporciona 246 tok/s de media en la GPU de prueba, adecuado para chat interactivo.
- Traduccion y generacion multilingue: el rendimiento medido en coreano (276,54 tok/s) sugiere buen soporte para idiomas distintos del ingles, aunque no hay lista oficial de idiomas.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de velocidad y aceptacion MTP en la GPU de prueba (NVIDIA CMP 170HX con 80 GiB HBM2e desbloqueada, vLLM 0.1.dev26393, temperatura 0, max_tokens 512, 3 tokens especulativos, KV cache FP8, contexto 256K):

| Metrica | MTP antiguo | MTP actualizado | Delta |
|---|---:|---:|---:|
| Velocidad media de decodificacion | 198,79 tok/s | 246,15 tok/s | +23,8 % |
| Codigo (EN) | 202,54 tok/s | 245,93 tok/s | +21,4 % |
| Prosa (EN) | 186,93 tok/s | 215,99 tok/s | +15,5 % |
| Prosa (KO) | 206,90 tok/s | 276,54 tok/s | +33,7 % |
| Tasa de aceptacion MTP global | 48,1 % | 67,0 % | +18,9 pp |
| Longitud media de aceptacion | 2,444 tok/paso | 3,010 tok/paso | +23,2 % |
| Aceptacion posicion 0 / 1 / 2 | 82,2 % / 45,4 % / 16,9 % | 84,3 % / 65,9 % / 50,8 % | Pos 2 x3,0 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~31-32 GiB en total con KV cache de 4 GiB en FP8 y contexto de 256K; el ejemplo de vLLM usa `--kv-cache-memory 4294967296` (4 GiB).
- GPU recomendadas: Ampere o superior con al menos 32 GiB de VRAM; el autor ha probado en NVIDIA CMP 170HX (sm_80, 80 GiB desbloqueada); H100, A100 40/80 GB y RTX 6000 Ada son candidatas naturales.
- GPU de consumo: no cabe en RTX 4090 (24 GiB) con contexto completo; seria necesario reducir contexto o usar cuantizaciones adicionales no descritas.
- Despliegue: vLLM (imagen `vllm/vllm-openai@sha256:63a160da...`), con opciones `--trust-remote-code`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--speculative-config` con metodo mtp. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 246,15 tok/s de media en decodificacion con MTP de 3 tokens en la GPU de prueba; se desconoce el rendimiento en otras GPUs.
- La tabla PLE puede descargarse a disco (`--engram-config '{"disk_offload":true}'`) para reducir el uso de RAM del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (W4A16 + MTP actualizado) | 56,8B totales / ~3B activos | 256K | Apache 2.0 | safetensors (compressed-tensors) | MTP con 67 % de aceptacion, 246 tok/s |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 56,8B totales / ~3B activos | 256K | Apache 2.0 | safetensors | MTP anterior, 198,79 tok/s, 48,1 % aceptacion |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / ~3B activos | 256K | Apache 2.0 | safetensors (FP8) | Modelo base oficial en FP8, sin cuantizacion INT4 |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de otros fabricantes; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no oficial: los pesos INT4 introducen error de cuantizacion (RMSE relativo de 0,094633 en los expertos MTP re-cuantizados) que puede degradar ligeramente la calidad frente al modelo FP8 original.
- Solo se ha verificado el funcionamiento en una GPU concreta (CMP 170HX desbloqueada) y una version concreta de vLLM; el soporte en otras configuraciones no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No hay lista oficial de idiomas soportados; las pruebas solo cubren ingles y coreano.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la cuantizacion INT4 en los expertos.
- El contexto de 256K requiere gestion cuidadosa de la KV cache; sin la configuracion adecuada de vLLM puede agotarse la VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre los pesos derivados.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; conviene auditar antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeonghyeon00/Qwen4-35B-A3B-W4A16-FP8PLE-MTP-Updated
- Modelo base W4A16 original: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Modelo oficial Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de referencia de cuantizacion (RTX3090): https://huggingface.co/tonyd2wild/Qwen4-35B-A3B-RTX3090
- Imagen de vLLM usada en las pruebas: `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`
