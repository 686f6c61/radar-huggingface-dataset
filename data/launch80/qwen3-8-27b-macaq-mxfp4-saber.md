# Launch80/Qwen3.8-27B-MACaQ-MXFP4-SABER

## Resumen

Qwen3.8-27B-MACaQ-MXFP4-SABER es un paquete de pesos precompilado para el motor de inferencia Saber, derivado del modelo base Qwen/Qwen3.8-27B mediante una receta de cuantizacion calibrada MACaQ (arXiv:2611.10649). No se distribuye en formato safetensors ni GGUF, sino en el formato propietario `SBRPACK1` del motor Saber, con pesos MXFP4 (grupo 32, escala E8M0) y activaciones fp8 e4m3 por token (esquema W4A8). El autor es el usuario Launch80 y la licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de este paquete es doble: por un lado, aplica una transformada de Hadamard de 32 puntos por bloque con escalas por canal calibradas, lo que reduce la divergencia KL frente al modelo BF16 original en un 13,2 % respecto a un paquete MXFP4 calibrado anterior; por otro, promueve 19 proyecciones lineales sensibles a W8A8 para preservar calidad. El resultado es un pack de 21,3 GB (TP=2) o 20,2 GB (TP=1) que solo puede cargarse en el motor Saber sobre GPUs AMD RDNA4 (gfx1201).

El modelo esta pensado exclusivamente para despliegue en produccion sobre hardware AMD Radeon AI PRO R9700, con decodificacion especulativa mediante un drafter DFlash2 alojado en otro repositorio. No es un modelo utilizable con transformers, vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (linear_attn) y GDN (Gated Delta Network), segun los nombres de modulos del pack; detalles completos del modelo base no disponibles |
| Parametros totales | 27B (heredados del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun la seccion de velocidad); pruebas de aguja hasta 120k |
| Tipos de cuantizacion | MXFP4 (grupo 32, E8M0) en pesos; fp8 e4m3 por token en activaciones (W4A8); 19 lineales promovidas a W8A8 (fp8 e4m3, escala f32 por bloque 128x128); KV cache fp8 e4m3; lm_head, embeddings, normas, conv y parametros GDN en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `SBRPACK1` (rank{0,1}.pack + manifest.json), exclusivo del motor Saber; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer que, a juzgar por los nombres de modulo del pack (`linear_attn.out_proj`, `self_attn.o_proj`, `mlp.down_proj`, parametros GDN), combina capas de atencion lineal con capas de atencion completa y modulos Gated Delta Network. El pack no reentrena el modelo: cuantiza el checkpoint BF16 original (no otro release cuantizado) aplicando una receta MACaQ calibrada.

La innovacion tecnica principal es la transformada de Walsh-Hadamard normalizada de 32 puntos aplicada por bloque de 32 elementos en la dimension K, combinada con un vector de escala por canal `t` calibrado. El peso se almacena en la base transformada (`W' = H32 (W / t)`), de modo que `x' W'^T = x W^T` en aritmetica exacta; el motor aplica `x' = H32 (x * t)` dentro de los productores de activacion, sin lanzamientos adicionales. Sobre esa base se aplica busqueda de exponente de bloque ponderada por Hessiano y refinamiento de flip de los codigos de 4 bits contra activaciones de calibracion. Ademas, 19 lineales (10 `linear_attn.out_proj`, 4 `self_attn.o_proj`, 5 `mlp.down_proj`) se promueven a W8A8 por ser las mas sensibles. El `lm_head` se conserva en bf16 byte a byte, y debe ser identico al del drafter DFlash2 para que Saber acepte el par target-drafter.

## Capacidades

- Generacion de texto y conversacion multiturno, con plantilla de chat propia (`qwen-fixed-v22.3.jinja`).
- Razonamiento con modo thinking (las mediciones incluyen 819 preguntas GSM8K con thinking activado; las respuestas con thinking son un 5 % mas largas que con el pack anterior).
- Razonamiento matematico: evaluado en GSM8K (1.319 preguntas en total, 500 estandar mas 819 con thinking).
- Generacion de codigo: las secuencias de calibracion incluyen ventanas de codigo, prosa y chat.
- Contexto largo: soporta hasta 262.144 tokens y supera pruebas de aguja a 32k y 120k.
- Decodificacion especulativa: se integra con el drafter DFlash2 (`qwen38-dflash2-drafter-quarkhead`) para acelerar la decodificacion.
- Cache de prefijo (prefix caching) soportada por el motor.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Despliegue de inferencia de Qwen3.8-27B en produccion sobre GPUs AMD RDNA4: el pack esta disenado para el motor Saber sobre Radeon AI PRO R9700; permite servir el modelo con 262k de contexto en dos tarjetas (TP=2) o una sola (TP=1), sin necesidad de convertir pesos.
- Servicio de chat multiturno de baja latencia: con TTFT p50 de 47 ms y actualizacion p99 de 23,7 ms, y con cache de prefijo que reduce el TTFT del segundo turno a 0,31 s en contextos de 32k, es adecuado para asistentes conversacionales interactivos.
- Procesamiento de documentos largos: la ventana de 262.144 tokens y el pool KV de ~740k tokens (incluyendo el drafter) permiten analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo asistida: las ventanas de codigo en la calibracion y el soporte de contexto largo lo hacen util para autocompletado y refactorizacion en repositorios grandes, siempre a traves del motor Saber.
- Razonamiento matematico por lotes: el rendimiento en GSM8K (1.282 de 1.319) y el modo thinking lo hacen apto para pipelines de resolucion de problemas aritmeticos verificables.
- Evaluacion de cuantizaciones y reproducibilidad: al publicar metricas de KL, top-1 y perplejidad frente al BF16, sirve como referencia para comparar recetas de cuantizacion en hardware AMD.
- Inferencia de alto rendimiento en un solo nodo: con concurrencia 8 alcanza ~618 tok/s agregados y 565 tok/s a b8, suficiente para cargas de trabajo multiusuario moderadas.

## Benchmarks y rendimiento

Calidad medida contra el modelo BF16 con el motor Saber (TP=2 salvo indicacion), divergencia KL top-5 sobre 76 secuencias retenidas (prosa, chat y codigo), contexto 32.768, con intervalos de confianza bootstrap pareados al 95 %:

| Metrica | Este pack (TP=2) | Pack MXFP4 anterior (sin Hadamard ni W8) | Pack Quark-AWQ-MXFP4 (TP=1) |
|---|---:|---:|---:|
| KL top-5 vs BF16 | 0,0226 | 0,0260 | 0,0467 |
| Mejora KL vs anterior | -13,2 % [-19,4, -7,0] | — | — |
| Acuerdo top-1 con BF16 | 94,19 % | 93,55 % | 91,18 % |
| Perplejidad (BF16: 4,879) | 4,910 | 4,941 | 5,030 |

En tareas, las puntuaciones empatan con el pack anterior dentro del ruido: GSM8K 1.282 frente a 1.284 de 1.319. Las ganancias se concentran en la distribucion (KL, top-1, perplejidad), no en los conjuntos de tareas.

Rendimiento (2x Radeon AI PRO R9700, TP=2, contexto 262.144, drafter DFlash2, cache de prefijo activada):

| Metrica | Valor |
|---|---:|
| BetterBench `--quick` un flujo (tok/s) | ~215 |
| BetterBench `--quick` concurrencia 8 (tok/s agregados) | ~618 |
| TTFT p50 / actualizacion p99 (ms) | 47 / 23,7 |
| Paso de decodificacion b1 / b4 / b8 (ms) | 22,92 / 25,86 / 30,63 |
| Tokens por paso a b1 / throughput a b8 | 3,17 / 565 tok/s |
| Prefill en frio 4k / 16k (tok/s) | ~5.040 / ~5.110 |
| Multiturno 32k: TTFT turno 1 / turno 2 | 6,8 s / 0,31 s |
| Pool KV (tokens, todas las secuencias, con drafter) | ~740k |

Frente al pack MXFP4 anterior, el paso b1 es ~0,5 ms mas largo, b8 ~0,2 ms, el prefill entre 1,5 y 1,9 % mas lento y el pool KV ~1,5 % menor; el throughput a concurrencia 8 empata. Los valores p99 de `--quick` son indicativos (5 pasadas por categoria).

## Requisitos de hardware

- Motor obligatorio: Saber con soporte MACaQ, build publica de `GGZ14/saber-engine` main desde 2026-11-12 en adelante; versiones anteriores no pueden servir estos packs.
- Hardware objetivo: 2x AMD Radeon AI PRO R9700 (gfx1201, 32 GB cada una) para TP=2, o una sola tarjeta para TP=1.
- VRAM: el pack TP=2 ocupa 21,3 GB y el TP=1 20,2 GB, mas el drafter (7,7 GB en ambos casos); con el pool KV de ~740k tokens cabe en las configuraciones indicadas.
- Disco: 21,3 GB (TP=2) o 20,2 GB (TP=1) para el target, mas 7,7 GB del drafter.
- No compatible con GPUs NVIDIA ni con CUDA en la informacion disponible; no se mencionan A100, H100 ni RTX 4090.
- Opciones de despliegue: exclusivamente el motor Saber; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (TTFT p50 de 47 ms, ~215 tok/s en un flujo, ~618 tok/s agregados con concurrencia 8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Calidad (KL top-5 vs BF16) |
|---|---|---|---:|---|---|---:|
| Este pack (MACaQ MXFP4 + W8A8) | 27B | 262.144 | SBRPACK1 | AMD RDNA4 (Saber) | Apache 2.0 | 0,0226 |
| Quark-AWQ-MXFP4-SABER (mismo autor) | 27B | 262.144 | SBRPACK1 | AMD RDNA4 (Saber) | Apache 2.0 | 0,0467 |
| Pack MXFP4 calibrado anterior (no publicado) | 27B | 262.144 | SBRPACK1 | AMD RDNA4 (Saber) | no disponible | 0,0260 |
| Qwen3.8-27B BF16 (referencia) | 27B | no disponible | safetensors (presumiblemente) | cualquier GPU | Apache 2.0 | 0 (referencia) |

No se dispone de datos de benchmarks de modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor Saber: los pesos no son safetensors ni GGUF y no pueden cargarse con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad de hardware muy restringida: solo GPUs AMD RDNA4 (gfx1201); no funciona en NVIDIA ni en generaciones AMD anteriores.
- El pack no incluye el drafter; hay que descargarlo del repositorio `Launch80/Qwen3.8-27B-Quark-AWQ-MXFP4-SABER` y emparejar `-tp1` con `-tp1`, sin mezclar con las carpetas TP=2.
- El `lm_head` debe coincidir byte a byte con el del drafter; un desajuste provoca que Saber rechace el par.
- La cuantizacion introduce degradacion medible: perplejidad 4,910 frente a 4,879 del BF16 y 94,19 % de acuerdo top-1, aunque las tareas evaluadas empatan dentro del ruido.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no declarados; no se puede confirmar cobertura multilingue.
- Las metricas de velocidad con `--quick` (5 pasadas por categoria) tienen p99 solo indicativos.
- El pack se distribuye bajo Apache 2.0, pero el uso comercial esta condicionado por la licencia y los terminos del modelo base Qwen3.8-27B, que no se detallan aqui.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Launch80/Qwen3.8-27B-MACaQ-MXFP4-SABER
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del drafter y pack Quark-AWQ: https://huggingface.co/Launch80/Qwen3.8-27B-Quark-AWQ-MXFP4-SABER
- Motor Saber: https://github.com/GGZ14/saber-engine
- Paper de la receta MACaQ: https://arxiv.org/abs/2611.10649
