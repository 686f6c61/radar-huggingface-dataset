# grishberg/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-patch

## Resumen

Este repositorio no contiene un modelo completo, sino un parche de un solo shard (`model-000042-of-000042.safetensors`, 0,4 GB) para la cuantizacion EXL3 a 2,9 bits por peso (bpw) de `DeepSeek-V4.1-Flash-1214`, un modelo MoE multimodal (image-text-to-text) de DeepSeek AI. Lo publica el usuario `grishberg` bajo licencia MIT y su funcion es corregir 13 matrices que el conversor de exllamav3 dejo en F16 plano (`.weight`) cuando el motor Maya/TensorFold espera lineales EXL3, ademas de anadir tensores del drafter MTP que el cuantizador no exponia con los nombres esperados.

El parche se genera con las herramientas del repositorio `Grigory-Rylov/project-maya-exl3` (rama `exl3-dsf41-1012-29bpw`) y esta pensado para combinarse con los shards 1-41 del repo base `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` y los shards 47-48 (tablas Engram) del checkpoint original `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Es relevante unicamente para usuarios que desplieguen esa cuantizacion concreta en el motor Maya; no es un modelo autonomo ni una cuantizacion nueva del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,9 bpw (trellis/suh/svh/mul1, K=5 y K=8); el parche incluye 13 matrices EXL3 y tensores F16/BF16/F32 auxiliares |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con pipeline `image-text-to-text`, lo que implica capacidades de vision e ingesta de imagenes junto con texto. Los nombres de tensores presentes en el parche revelan componentes especificos: modulos `engram.wkv`, `attn.compressor.wkv` y `attn.compressor.wgate`, `attn.indexer.wk`, cabezas MTP (`mtp.{0,1,2}.ffn.gate.bias_vl`) y un `mtp.2.markov_head` con `embed.weight` y `head.weight` (renombrados desde `markov_w1/w2.weight`), lo que indica un mecanismo de decodificacion especulativa con drafter integrado y un atencion/compresion de contexto con indexador. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion de las 13 matrices corregidas se realizo con el fallback sin calibracion de exllamav3 (sin Hessiano), tomando K de las formas trellis del pack 1017. El autor reporta `proxy_err` de 0,0005-0,0009 para `engram.wkv` y `compressor.*`, y de 0,000012-0,000014 para `indexer.wk`. El resto del modelo es identico al repo base.

## Capacidades

- Generacion de texto y procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no evaluadas en este repo.
- Decodificacion especulativa mediante cabezas MTP (`mtp.0`, `mtp.1`, `mtp.2`) y `markov_head`.
- Atencion con compresion e indexador (`attn.compressor`, `attn.indexer`), orientada a contextos largos.
- Tablas Engram externas (shards 47-48 del checkpoint original) para memoria/recuperacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de `DeepSeek-V4.1-Flash-1214` cuantizado a 2,9 bpw en el motor Maya/TensorFold: el parche es necesario para que las 13 matrices `engram.wkv`, `compressor.*` e `indexer.wk` se carguen como lineales EXL3 en lugar de F16, evitando el fallback denso que penaliza memoria y rendimiento.
- Inferencia multimodal en VRAM limitada: al ejecutar las matrices corregidas en EXL3 a 2,9 bpw se reduce la huella de memoria frente a mantener copias F16, lo que permite servir el modelo en GPUs con menos VRAM.
- Decodificacion especulativa en produccion: los tensores `mtp.*` anadidos habilitan el drafter que el motor espera, acelerando la generacion autoregresiva en tareas de chat y resumen.
- Reproduccion de la cuantizacion: el script `tools/ds4/fix_engram_wkv.py` permite regenerar el shard 42 a partir del checkpoint original, util para auditoria y para reconstruir el pack en otra maquina.
- Experimentacion con contextos largos: los modulos `compressor` e `indexer` corregidos son los que gobiernan la compresion de atencion, por lo que el parche es requisito para evaluar el comportamiento en ventanas extensas.
- Integracion en pipelines de investigacion sobre cuantizacion EXL3: sirve como caso de estudio de correccion de tensores mal convertidos y de gestion de indices `safetensors.index.json` multi-repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es el `proxy_err` de las 13 matrices cuantizadas (0,0005-0,0009 para `engram.wkv`/`compressor.*` y 0,000012-0,000014 para `indexer.wk`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base completo, no incluido en este repo de 0,4 GB).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; la cuantizacion a 2,9 bpw sugiere que el objetivo es reducir requisitos, pero no se especifica.
- Opciones de despliegue: motor Maya/TensorFold (`Grigory-Rylov/project-maya-exl3`, rama `exl3-dsf41-1012-29bpw`, Maya v1.2.22 o superior por el split `mv_any` mixto EXL3/denso, issue #1740). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio es un parche de shard, no un modelo autonomo, y la informacion proporcionada no incluye alternativas comparables.

## Limitaciones y advertencias

- No es un modelo ejecutable por si solo: requiere los shards 1-41 de `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw`, los shards 47-48 de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y los ficheros de configuracion/tokenizer del repo base.
- El indice `model.safetensors.index.json` de este repo sustituye al del repo base; mezclar ambos sin reemplazarlo produce cargas incompletas.
- Las 13 matrices se cuantizaron sin calibracion (sin Hessiano), por lo que la calidad puede ser inferior a una cuantizacion calibrada; el autor solo reporta `proxy_err`, no evaluaciones de perplexity ni benchmarks.
- La decodificacion especulativa depende de que el motor reconozca los nombres renombrados (`markov_head.embed.weight` y `markov_head.head.weight` en lugar de `markov_w1/w2.weight`); versiones antiguas del motor pueden fallar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-18: es un artefacto muy reciente y sin validacion comunitaria.
- Licencia MIT en el parche; conviene verificar la licencia del modelo base y del repo de cuantizacion antes de uso comercial.
- Sesgos, riesgo de alucinacion y limitaciones de idioma del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio del parche: https://huggingface.co/grishberg/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-patch
- Cuantizacion base: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Maya/TensorFold: https://github.com/Grigory-Rylov/project-maya-exl3
- Libreria ExLlamaV3: https://github.com/turboderp-org/exllamav3
