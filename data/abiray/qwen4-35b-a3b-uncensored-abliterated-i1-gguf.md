# Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF es un conjunto de cuantizaciones GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B original. Lo publica Abiray en Hugging Face y su proposito es ofrecer una version "abliterated" (con las direcciones de rechazo suprimidas mediante ablacion direccional de rango 2 en las capas 8-33) del modelo Qwen4, empaquetada en cuantizaciones calibradas con importance matrix para poder ejecutarse en hardware de consumo.

El modelo base es un MoE de 35B parametros totales con 3B parametros activos, ventana de contexto de 1M tokens, codificador de vision y cabeza de decodificacion especulativa MTP. Incluye ademas una tabla de lookup n-gram Engram de 20B. El checkpoint BF16 completo tiene 912 tensores y 56.376.690.560 parametros reales segun safetensors.

La relevancia actual radica en que combina tres tendencias: modelos MoE eficientes en inferencia, capacidades multimodales (image-text-to-text) y un proceso de "abliteration" que elimina los rechazos del modelo alineado. El resultado es un modelo capaz de responder practicamente cualquier prompt, con un coste de inferencia contenido gracias a sus solo 3B parametros activos, aunque con las advertencias eticas y de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (MoE transformer con vision encoder, tabla Engram n-gram y cabeza MTP) |
| Parametros totales | 56.376.690.560 (segun safetensors); 35B nominales en la nomenclatura |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (todas con importance matrix); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mixture of experts) denominada qwen4exp, con 35B parametros totales y 3B activos por token. Incorpora una tabla de lookup n-gram Engram de 20B parametros, un codificador de vision para entrada de imagenes y una cabeza de decodificacion especulativa MTP (multi-token prediction). La ventana de contexto alcanza 1M tokens.

El proceso de abliteration aplicado por OpenUncensored consiste en una ablacion direccional de rango 2 sobre las capas 8-33, dejando intactos los expertos MoE, el router, la tabla Engram, la torre de vision y la cabeza MTP. Sobre ese checkpoint, Abiray realizo la conversion desde los 912 tensores BF16 y la cuantizacion con llama.cpp usando la importance matrix de 319 chunks de mradermacher/Qwen4-35B-A3B-i1-GGUF. Se preservan `blk.1.ple_conv1d.weight` en F32, las salidas `output_hc_*` en Q8_0 y la cabeza MTP `blk.40.*` en Q4_K. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dos modos: thinking (razonamiento explicito) y non-thinking (respuesta directa).
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector de vision BF16.
- Generacion de codigo y matematicas, con recomendacion del modo thinking para estas tareas.
- Respuesta sin rechazos: el proceso de abliteration reduce las negativas a 1-2 sobre 100 prompts en ambos modos.
- Conversacion multi-turno con contexto de hasta 1M tokens.
- Decodificacion especulativa mediante cabeza MTP (`--spec-type draft-mtp`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantillas Jinja (`--jinja`).
- Soporte de tool calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento y resolucion de problemas complejos: el modo thinking con temperatura 1.0 y top-p 0.95 permite cadenas de razonamiento largas; util para analisis tecnico o cientifico donde se requiere explorar alternativas.
- Generacion de codigo en local: la cuantizacion Q5_K_M (40.9 GB) se describe como "near-lossless" para coding y razonamiento, adecuada para asistentes de programacion en estaciones de trabajo con 48 GB de VRAM/RAM.
- Analisis de imagenes y documentos escaneados: el proyector multimodal BF16 permite pasar imagenes junto al prompt para extraer informacion, describir graficos o transcribir contenido visual.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve para estudiar el comportamiento de modelos sin rechazos, medir sesgos residuales y comparar con el modelo original.
- Procesamiento de documentos largos: con 1M de contexto se pueden ingerir libros completos, bases de codigo o expedientes extensos en una sola pasada.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_M (27.7 GB) e IQ4_XS (31.0 GB) permiten ejecutar el modelo en equipos con 24-32 GB de VRAM o RAM combinada.
- Generacion creativa sin restricciones: el modo non-thinking con temperatura 0.7 y presence-penalty 1.5 produce respuestas directas utiles para escritura creativa o generacion de contenido sin filtros.

## Benchmarks y rendimiento

Datos publicados por OpenUncensored sobre el checkpoint BF16 upstream (100 prompts retenidos, modos thinking y non-thinking):

| Metrica | Qwen4-35B-A3B original | OpenUncensored (base) |
|---|---|---|
| Rechazos (thinking off) | 97 / 100 | 2 / 100 |
| Rechazos (thinking on) | 99 / 100 | 1 / 100 |
| Respuestas completas (thinking off) | 2 / 72 | 63 / 72 |
| Respuestas completas (thinking on) | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, thinking off, greedy) | 70.0% | 71.3% |

No se han publicado resultados de benchmarks de las cuantizaciones GGUF especificas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: IQ3_M 27.7 GB, IQ4_XS 31.0 GB, Q4_K_M 36.0 GB, Q5_K_M 40.9 GB, Q6_K 51.1 GB. El proyector de vision anade 903 MB.
- La model card indica explicitamente IQ3_M para sistemas de 16-24 GB e IQ4_XS para 24-32 GB; Q4_K_M es el valor por defecto recomendado.
- Al ser un MoE con solo 3B parametros activos, el coste computacional por token es bajo, aunque el modelo completo debe residir en memoria.
- GPU recomendadas: no se especifican modelos concretos; por tamano, una RTX 4090 (24 GB) solo admite IQ3_M con offload parcial; A100 40/80 GB, H100 o configuraciones multi-GPU cubren Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio y `hf download` para ficheros de mas de 50 GB (Q6_K).
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP permite decodificacion especulativa (`--spec-draft-n-max 2`) que puede acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF | 56.4B (35B nominales) | 3B | 1M | Apache-2.0 | GGUF cuantizado, vision, abliterated |
| Qwen/Qwen4-35B-A3B (original) | 56.4B (35B nominales) | 3B | 1M | Apache-2.0 | Alineado, rechaza el 97-99% de prompts sensibles |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56.4B (35B nominales) | 3B | 1M | Apache-2.0 | Pesos BF16 abliterated, sin cuantizar |
| mradermacher/Qwen4-35B-A3B-i1-GGUF | 56.4B (35B nominales) | 3B | 1M | Apache-2.0 | Cuantizaciones GGUF del original alineado |

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente los rechazos, por lo que puede generar contenido danino, ilegal o eticamente cuestionable. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en modo non-thinking y en tareas que requieren verificacion factual.
- La ablacion direccional puede degradar capacidades de razonamiento o seguridad en dominios no evaluados; los benchmarks publicados se limitan a MMLU y tasas de rechazo.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El repositorio tiene 0 descargas y solo 2 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- Los ficheros de mas de 50 GB (Q6_K) requieren descarga via CLI o LM Studio, no desde el navegador.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad del proceso de abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos abliterated BF16: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Importance matrix de referencia: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- Perfil del autor: https://huggingface.co/Abiray
