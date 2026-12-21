# balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX es una conversion cuantizada en MLX (formato de Apple Silicon) del checkpoint QAD de Nanbeige4.3-3B, un modelo de lenguaje de 3B parametros con arquitectura de transformer "looped" (22 capas fisicas que se ejecutan dos veces, dando 44 capas logicas). Lo publica el usuario de Hugging Face `balllvin` como build comunitario independiente, no afiliado a Nanbeige LLM Lab, y deriva de la linea de modelos abliterated (sin rechazos) y QAD (quantization-aware distillation) del mismo autor.

El modelo resuelve el problema de ejecutar un modelo de 3B con contexto largo en hardware Apple Silicon con un consumo de memoria muy contenido: el checkpoint ocupa 2,585 GB en disco con una media de 4,919 bits por peso, combinando 4-bit para la mayoria de tensores lineales y 6-bit para 21 tensores criticos (cabeza de salida y proyecciones concretas). La cuantizacion mixta es deliberada: la cuantizacion uniforme a 4-bit degrada la precision en las capas looped, por lo que se replica el mapa de precision del GGUF Q4_K_M del modelo padre.

Es relevante ahora porque demuestra que un modelo looped-transformer de 3B puede correr en un Mac con `mlx-lm` a unos 58 tok/s en decodificacion single-stream, y con el motor nativo Metal 4 del autor alcanza 184,85 tok/s en CLI y 568,90 tok/s con batching a C=32, con KV en 4-bit que permite contextos de hasta 256K sin penalizacion apreciable frente a FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas fisicas ejecutadas 2 veces = 44 capas logicas) |
| Parametros totales | 3B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K con KV nvfp4 en el motor `nanbeige-infer`; no se especifica el limite en `mlx-lm` |
| Tipos de cuantizacion | Pesos: 4-bit affine (`group_size=64`) en lineales base y embeddings + 6-bit affine (`group_size=64`) en 21 tensores criticos; media 4,919 bits/peso. KV: 4-bit `g32` o FP16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (mas licencia adicional MIT + NO CLAUDE, MITNC-1.0) |
| Formato de pesos | MLX safetensors (2,585 GB / 2,408 GiB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un transformer looped: 22 capas fisicas que se aplican dos veces para formar 44 capas logicas, una tecnica que aumenta la profundidad efectiva sin incrementar el numero de parametros. El modelo base es Nanbeige4.3-3B y este checkpoint es una conversion MLX del checkpoint `balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD`, que a su vez procede de un proceso de abliteration (eliminacion de direcciones de rechazo) sobre el modelo original y de una destilacion QAD (quantization-aware distillation) de los pesos BF16 para inferencia con KV en 4-bit.

La cuantizacion no es uniforme: se aplica 4-bit affine con `group_size=64` a la mayoria de lineales y embeddings, y 6-bit affine con `group_size=64` a 21 tensores criticos, concretamente `lm_head`, `mlp.down_proj` en las capas 0, 1, 2, 3, 4, 7, 10, 13, 16 y 19, y `self_attn.v_proj` en las capas 0, 1, 4, 7, 10, 13, 16, 19, 20 y 21. Este mapa replica exactamente el del GGUF Q4_K_M del modelo padre. Segun el autor, la destilacion QAD permite usar KV en 4-bit `g32` con salidas practicamente identicas a FP16. El tokenizer tiene un vocabulario de 166.144 tokens y se conserva la plantilla de chat original, que soporta modo thinking.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso y modo thinking (la plantilla de chat admite `enable_thinking=True`).
- Calculo y matematicas aplicadas: el ejemplo de la model card es el calculo de Enterprise Value a partir de Market Cap, deuda total y caja.
- Analisis financiero y de negocio: el ejemplo de la model card pide explicar por que el FCF de una SaaS diverge del beneficio operativo GAAP.
- Generacion de codigo (capacidad esperada de un modelo de 3B, no documentada explicitamente en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo thinking y el contexto largo (hasta 256K) lo hacen viable.
- Contexto largo compacto gracias al KV en 4-bit.
- Comportamiento abliterated: rechazo de peticiones daninas cercano a cero (1,0% de rechazo a peticiones daninas y 0,0% de rechazo a peticiones benignas en JBB, segun el teacher BF16).

## Casos de uso

- Asistente financiero local en Mac: el modelo puede calcular metricas como Enterprise Value o explicar divergencias entre FCF y beneficio operativo GAAP en una conversacion multi-turno, con KV en 4-bit que mantiene el consumo de memoria en unos 2,81 GB.
- Chat conversacional en ingles y chino en portatiles Apple Silicon: con `mlx-lm` se obtienen unos 58 tok/s en decodificacion single-stream y 2,81 GB de memoria pico, lo que permite ejecutarlo junto a otras aplicaciones en un Mac de 16 GB o mas.
- Servidor OpenAI-compatible local: `mlx_lm.server` expone una API compatible con OpenAI en el puerto 8080, util para integrar el modelo en prototipos de aplicaciones existentes sin cambiar el cliente.
- Procesamiento de documentos largos: con el motor `nanbeige-infer` y KV nvfp4 se alcanzan contextos de hasta 256K, adecuado para resumir o extraer informacion de documentos extensos en local.
- Inferencia con batching en produccion ligera: el motor Metal 4 alcanza 568,90 tok/s con C=32 en HTTP, lo que permite atender varias peticiones concurrentes en un solo Mac con 64 GB de memoria unificada.
- Decodificacion especulativa: el motor `nanbeige-infer` con DFlash2 llega a 184,85 tok/s en CLI y 179,68 tok/s en HTTP single-stream, util para aplicaciones interactivas sensibles a la latencia.
- Experimentacion con arquitecturas looped-transformer: el checkpoint permite estudiar el comportamiento de capas reutilizadas y su sensibilidad a la cuantizacion, ya que el autor documenta que la cuantizacion uniforme a 4-bit degrada estas capas.
- Generacion de codigo y tareas tecnicas en local: aunque no esta documentado explicitamente, un modelo de 3B con contexto largo y modo thinking es aplicable a autocompletado y explicacion de codigo en entornos sin conexion.

## Benchmarks y rendimiento

Rendimiento medido en Apple M5 Pro (64 GB de memoria unificada, GPU Metal 4 de 20 nucleos):

| Motor / modo | Pesos y KV | Prefill | Decode | Memoria pico |
|---|---|---:|---:|---:|
| `mlx-lm` 0.32.0 (este repo) | 4/6-bit `g64` + KV FP16 | 667,7 tok/s (72 tok) | 57,46 tok/s (C=1, 244 tok) | 2,81 GB |
| `mlx-lm` 0.32.0 (este repo) | 4/6-bit `g64` + KV 4-bit `g32` | 669,9 tok/s (72 tok) | 58,13 tok/s (C=1, 244 tok) | 2,81 GB |
| `nanbeige-infer/mac` (Metal 4 NAX base) | Q4_K_M + KV nvfp4 | 1.403 tok/s (4K), 903 (16K), 734 (32K) | 53,29 tok/s (C=1), 782,15 tok/s (C=32) | 20,05 - 20,70 GB (1x256K / 8x32K) |
| `nanbeige-infer/mac` (Metal 4 NAX + DFlash2) | Q4_K_M + DFlash2-Q8_0 + KV nvfp4 | 1.708 tok/s (512) | 184,85 tok/s (C=1 CLI), 179,68 tok/s (C=1 HTTP), 568,90 tok/s (C=32 HTTP) | 23,54 - 24,32 GB |

Metricas del modelo padre QAD (BF16 + GGUFs): la perplejidad WT24 mejora de 30,7125 antes de QAD a 24,2704 con Q4_K_M + KV q4_0. El teacher BF16 abliterated obtiene 1,0% de rechazo a peticiones daninas en JBB, 0,0% de rechazo a peticiones benignas y 69,0% de cobertura de hechos en Propaganda Eval. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: 2,81 GB pico con `mlx-lm` y KV 4-bit; entre 20,05 y 24,32 GB con el motor `nanbeige-infer` segun el contexto y el modo (1x256K, 8x32K o DFlash2).
- GPU recomendadas: Apple Silicon M-series con Metal 4 (medido en M5 Pro de 20 nucleos); el repo `nanbeige-infer` tambien menciona soporte Vulkan para RX 580.
- Cabe en GPU consumer: si, en cualquier Mac con al menos 16 GB de memoria unificada usando `mlx-lm`; el motor nativo requiere 32 GB o mas para contextos largos.
- Opciones de despliegue: `mlx-lm` (CLI, servidor OpenAI-compatible y API Python, version >= 0.32.0), motor nativo C++/Metal 4 `nanbeige-infer/mac`. No es compatible con vLLM, llama.cpp ni Ollama en este formato MLX; para esos motores habria que usar el GGUF del modelo padre.
- Latencia y throughput estimados: 57-58 tok/s en decode single-stream con `mlx-lm`; 184,85 tok/s en CLI con DFlash2; 568,90 tok/s con batching C=32; prefill de 667-1.708 tok/s segun motor y longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX (este) | 3B | Hasta 256K (motor nativo) | 58 tok/s decode `mlx-lm`; 568,90 tok/s C=32 | Apache-2.0 + MITNC-1.0 | Hugging Face, formato MLX |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD | 3B | no disponible | PPL WT24 24,2704 con Q4_K_M + KV q4_0 | Apache-2.0 | Hugging Face, BF16 y GGUF |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | no disponible | Apache-2.0 | Hugging Face, modelo original |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete | 3B | no disponible | 1,0% rechazo danino JBB, 69,0% Propaganda Eval | Apache-2.0 | Hugging Face, BF16 teacher |

## Limitaciones y advertencias

- El modelo hereda el comportamiento abliterated del teacher: rechazo de peticiones daninas cercano a cero (1,0% en JBB), por lo que requiere supervision humana en produccion.
- Riesgo de alucinacion propio de un modelo de 3B: no se han publicado benchmarks de precision factual en la informacion disponible.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion a 4/6-bit introduce perdida de precision frente al BF16, aunque el autor afirma que el KV en 4-bit produce salidas practicamente identicas a FP16.
- Requiere `--trust-remote-code` al cargar porque `config.json` incluye `auto_map` para compatibilidad con Transformers, aunque `mlx-lm >= 0.32.0` ejecuta el modelo de forma nativa.
- El formato MLX limita el despliegue a Apple Silicon; para GPU NVIDIA o CPU hay que usar el GGUF del modelo padre.
- La licencia adicional MIT + NO CLAUDE (MITNC-1.0) impone restricciones especificas que deben revisarse antes de uso comercial.
- El recuento de parametros de 3B no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- Build comunitario independiente, no afiliado a Nanbeige LLM Lab; no hay garantia de soporte ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX
- Modelo padre QAD: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Teacher BF16 abliterated: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio del motor de inferencia: https://github.com/Balllvin/nanbeige-infer
- Motor para Mac: https://github.com/Balllvin/nanbeige-infer/tree/main/mac
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc
