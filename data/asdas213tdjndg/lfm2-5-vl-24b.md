# asdas213tdjndg/LFM2.5-VL-24B

## Resumen

LFM2.5-VL-24B es un modelo vision-language derivado del backbone de texto LiquidAI LFM2.5-24B-A2B-Base (arquitectura `lfm2_moe` con 64 expertos y top-4) al que se le acopla la torre de vision SigLIP2 NaFlex SO-400M y el proyector MLP procedentes de LiquidAI LFM2.5-VL-3B, usando la arquitectura nativa `Lfm2VlForConditionalGeneration`. Lo publica el usuario `asdas213tdjndg` como combinacion de estilo oficial, no afiliada a Liquid AI, con 23.971.595.038 parametros totales y un contexto declarado de 131k tokens.

El modelo resuelve tareas de image-text-to-text: descripcion de imagenes, QA visual y conversacion multimodal sobre un backbone MoE de gran contexto. Su relevancia radica en combinar un MoE disperso (top-4 sobre 64 expertos) con vision de alta resolucion (NaFlex) y una ventana de 131k tokens, ademas de distribuir pesos en safetensors bf16 y un GGUF cuantizado mixto (NVFP4/MXFP4/FP8, 4,55 BPW) para despliegue en llama.cpp.

Es importante senalar que el unico entrenamiento aplicado sobre la combinacion es el alineamiento del proyector sobre datos Cauldron de image-QA (etapa 1, solo proyector, con LLM y vision congelados); el resto de pesos no se modifico respecto a los dos modelos fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2_vl` / `Lfm2VlForConditionalGeneration` (backbone MoE `lfm2_moe` + torre de vision SigLIP2 NaFlex SO-400M + proyector MLP) |
| Parametros totales | 23.971.595.038 |
| Parametros activos | no disponible (MoE con 64 expertos y top-4, sin cifra oficial de parametros activos) |
| Longitud de contexto | 131k tokens (segun model card) |
| Tipos de cuantizacion | bf16 (safetensors); GGUF mixto NVFP4/MXFP4/FP8-E4M3/Q8_0 a 4,55 BPW; proyector de vision F16 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it, vi, th, id, hi, ru, pl |
| Licencia | other (LFM Open License v1.0, derivado modificado) |
| Formato de pesos | safetensors (bf16, 13 shards) y GGUF |

## Arquitectura y entrenamiento

El backbone de texto es un transformer MoE (`lfm2_moe`) con 64 expertos y enrutamiento top-4, procedente de LiquidAI/LFM2.5-24B-A2B-Base. La parte visual emplea SigLIP2 NaFlex SO-400M, una torre de vision que admite resolucion flexible, conectada al LLM mediante un proyector MLP. La arquitectura de ensamblaje es la nativa de Liquid (`Lfm2VlForConditionalGeneration`), lo que permite cargar el modelo con `AutoModelForImageTextToText` de `transformers`.

El entrenamiento reportado se limita a la etapa 1 de alineamiento del proyector sobre datos Cauldron de image-QA, con el LLM y la torre de vision congelados. No se indica en la informacion disponible el numero de tokens de entrenamiento del backbone, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text.
- Comprension de imagenes con resolucion flexible (NaFlex) mediante SigLIP2.
- Razonamiento y QA visual sobre imagenes, incluido el caso multi-tile.
- Soporte multilingue en 16 idiomas (en, ar, zh, fr, de, ja, ko, es, pt, it, vi, th, id, hi, ru, pl).
- Ventana de contexto larga de 131k tokens para conversaciones o documentos extensos.
- Compatibilidad con endpoints (`endpoints_compatible`) y con `transformers`.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Descripcion automatica de imagenes: el modelo recibe una imagen y un prompt de texto y genera una descripcion detallada; es adecuado por su torre SigLIP2 NaFlex y su contexto de 131k tokens para prompts largos.
- QA visual sobre documentos escaneados: se pueden enviar capturas o paginas y formular preguntas concretas, aprovechando la ventana de 131k tokens para incluir contexto textual adicional.
- Asistentes conversacionales multimodales: gestion de dialogos multi-turno con imagenes intermedias, gracias a la pipeline image-text-to-text y al soporte de 16 idiomas.
- Analisis de imagenes multi-tile: la resolucion flexible de SigLIP2 permite procesar imagenes de alta resolucion divididas en tiles, util en inspeccion visual o lectura de graficos.
- Clasificacion y extraccion de informacion visual: extraer campos de facturas, formularios o capturas mediante prompts estructurados.
- Despliegue local en GPU de consumo: la version GGUF mixta de 4,55 BPW permite ejecutar el modelo con llama.cpp en GPUs Blackwell, con offload parcial (`-ngl 20-40`) en tarjetas de 16 GB.
- Evaluacion e investigacion de MoE multimodal: util como base para experimentos de alineamiento de proyector o comparativas de cuantizacion NVFP4/MXFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: el repo completo ocupa 105,2 GB, por lo que la inferencia en bf16 requiere aproximadamente 48-60 GB de VRAM (pesos de 24B mas overhead de activaciones y KV cache).
- VRAM estimada en GGUF: el archivo cuantizado mixto a 4,55 BPW mas el proyector F16 reduce el requisito a aproximadamente 14-18 GB, apto para GPUs de 16 GB con offload parcial.
- GPUs recomendadas: A100/H100 para bf16; RTX 4090 u otras GPUs de 24 GB para GGUF con offload completo; GPUs Blackwell para aprovechar los kernels NVFP4.
- Caveat de memoria: en GPUs de 16 GB, el offload completo de capas puede provocar OOM al codificar imagenes multi-tile en builds actuales de Blackwell; se recomienda offload parcial (`-ngl 20-40`).
- Opciones de despliegue: `transformers` (`AutoModelForImageTextToText`), llama.cpp reciente (con kernels NVFP4) o Astra para el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-24B (este) | 23,97B (MoE 64 expertos, top-4) | 131k | SigLIP2 NaFlex SO-400M | LFM Open License v1.0 (derivado) | Hugging Face, safetensors + GGUF |
| LiquidAI LFM2.5-VL-3B | no disponible | no disponible | SigLIP2 NaFlex SO-400M | LFM Open License v1.0 | Hugging Face (fuente de la torre y proyector) |
| LiquidAI LFM2.5-24B-A2B-Base | ~24B (MoE) | 131k | no (solo texto) | LFM Open License v1.0 | Hugging Face (backbone de texto) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no esta afiliado a Liquid AI y combina pesos de dos modelos fuente con solo el proyector reentrenado; el rendimiento multimodal puede ser inferior al de un modelo VL entrenado de extremo a extremo.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar detalles visuales o textuales; no se documentan evaluaciones de fidelidad.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Limitaciones de idioma y contexto: aunque declara 16 idiomas, no se especifica la calidad por idioma; el contexto de 131k tokens es el del backbone de texto y no se detalla su comportamiento efectivo en multimodal.
- Licencia: LFM Open License v1.0 con restricciones para uso comercial; es un derivado modificado y debe revisarse el archivo LICENSE del repo y las model cards originales antes de produccion.
- Caveat de despliegue: en GPUs de 16 GB con builds Blackwell actuales, el offload completo puede causar OOM al codificar imagenes multi-tile.
- Repositorio con pocas descargas (260) y 0 likes: no hay validacion comunitaria ni benchmarks publicados que respalden el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/asdas213tdjndg/LFM2.5-VL-24B
- Modelo base de texto: LiquidAI/LFM2.5-24B-A2B-Base (referenciado en los metadatos del Hub)
- Modelo fuente de vision y proyector: LiquidAI LFM2.5-VL-3B (referenciado en la model card)
- Dataset de alineamiento citado: Cauldron (image-QA)
