# hletrd/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantización del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en tiles Tensix para su ejecución en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo lo publica el usuario hletrd dentro del ecosistema Xylolabs, que mantiene el runner `tensix-runner` y el conjunto de kernels necesarios para inferencia en hardware Tensix. El resultado es un checkpoint de generación de texto orientado a despliegue en NPU, no a GPU convencional.

La variante BFP4 emplea block floating point de 4 bits (`bfloat4_b`) en las capas de atención y MLP, manteniendo el resto en `bf16`. El repositorio incluye dos carpetas empaquetadas: `text-bfp4-packed/` (6,409 GB) y `text-bfp8-packed/` (9,881 GB), con métricas de divergencia KL frente al modelo base (0,03028 y 0,00078 respectivamente sobre 16.272 posiciones). El tamaño total del repositorio es de 13,8 GB.

Es relevante porque demuestra una ruta de cuantización específica para hardware Tensix con validación numérica explícita (KL, PCC y coincidencia greedy) y datos de rendimiento en Blackhole p300c, algo poco habitual en checkpoints cuantizados publicados. La licencia es OpenMDW-1.1, con términos Apache 2.0 heredados de Qwen3-VL-8B, identificado por NVIDIA como inicialización del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone de texto de nvidia/Cosmos3-Nano; el modelo base se inicializa desde Qwen3-VL-8B según la model card) |
| Parametros totales | no disponible (el recuento del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan pp512 y d4096, pero no se declara la ventana máxima) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point) en atención y MLP; resto en `bf16`; empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluación KL incluye WikiText-2 en inglés y Wikipedia en coreano) |
| Licencia | openmdw-1.1 (con términos Apache 2.0 heredados de Qwen3-VL-8B) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`); se puede desempaquetar a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del backbone de texto ni el proceso de entrenamiento del modelo base. Lo que sí se documenta es el procedimiento de cuantización: se aplica block floating point (`bfloat4_b` o `bfloat8_b`) a las capas de atención y MLP, dejando el resto de tensores en `bf16`, y los pesos resultantes se empaquetan en tiles Tensix para su carga directa en NPU. No se indica si la cuantización es post-entrenamiento (PTQ) o con ajuste, ni el número de tokens o la composición del dataset del modelo base.

La validación numérica se realizó sobre 16.272 posiciones que abarcan el conjunto de test de WikiText-2 y Wikipedia en coreano, en modo plano y con plantilla de chat. La divergencia KL media es de 0,03028 para BFP4 y 0,00078 para BFP8. Además, la decodificación greedy de 32 tokens coincide con `transformers` en 32/32 para BFP4 y BFP8 en TP4, y en 31+1/32 para BFP8 en 1 chip y TP2, con un PCC mínimo de 0,999987. La decodificación trazada es plana y con MTP desactivado.

## Capacidades

- Generación de texto autoregresiva en modo plano y con plantilla de chat.
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tt-metal`/`ttnn`.
- Ejecución con paralelismo de tensor en 1, 2 y 4 chips (TP1/TP2/TP4 con `FABRIC_1D_RING`).
- Compatibilidad con la librería `transformers` tras desempaquetar los pesos a `bf16`.
- Soporte multilingüe parcial evidenciado en la evaluación (inglés y coreano); no se declara una lista oficial de idiomas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Despliegue de generación de texto en aceleradores Tenstorrent: el checkpoint está empaquetado en tiles Tensix y se ejecuta con `tensix-runner`, por lo que es adecuado para entornos con Wormhole o Blackhole donde no se quiere depender de GPU.
- Inferencia de bajo consumo en Blackhole p300c: con 1 chip y BFP4 se obtienen 80,96 tok/s en tg128 con 83,1 W y 0,981 J/tok, lo que encaja en despliegues con presupuesto energético ajustado.
- Evaluación de cuantización en NPU: las métricas de KL y PCC publicadas permiten comparar BFP4 frente a BFP8 y frente al modelo base antes de adoptar una variante en producción.
- Servicio de chat con plantilla: la validación incluye modo chat-templated, de modo que el modelo puede usarse en conversaciones de un turno o multi-turno dentro de la ventana de contexto no declarada.
- Escalado horizontal con TP2/TP4: en Blackhole, BFP4 con 2 chips alcanza 118,33 tok/s en tg128 y 5.872,43 tok/s en pp512, útil para servir cargas concurrentes en un TT-QuietBox 2.
- Prototipado e investigación en cuantización block floating point: el repositorio expone las herramientas de empaquetado y desempaquetado (`tensix_bfp.packed`), lo que facilita reproducir el pipeline y comparar configuraciones.
- Integración en pipelines de `transformers`: tras desempaquetar a `bf16`, el modelo puede cargarse con la librería estándar para pruebas de regresión o evaluación offline.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c de 180 W TDP, batch 1, decodificación trazada plana (MTP desactivado), TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| `text-bfp4-packed/` | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| `text-bfp4-packed/` | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| `text-bfp8-packed/` | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| `text-bfp8-packed/` | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| `text-bfp8-packed/` | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Métricas de fidelidad frente al modelo base:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `text-bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 6,409 | 0,03028 |
| `text-bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,881 | 0,00078 |

La KL se calcula sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, modelos Wormhole y Blackhole; los datos de rendimiento son de Blackhole p300c (180 W TDP) en TT-QuietBox 2.
- VRAM en GPU: no aplica; el checkpoint está empaquetado en tiles Tensix y no se ofrecen requisitos de GPU.
- Tamaño en almacenamiento: 6,409 GB para BFP4 y 9,881 GB para BFP8 empaquetados; el repositorio completo ocupa 13,8 GB.
- Configuraciones de chips: 1, 2 y 4 chips con TP1/TP2/TP4 (`FABRIC_1D_RING`).
- Opciones de despliegue: `tensix-runner` con kernels Tensix; `transformers` tras desempaquetar a `bf16` con `tensix_bfp.packed unpack`.
- Throughput y latencia: tg128 de 80,96 a 118,33 tok/s en BFP4 según número de chips; pp512 de 4.247,49 a 7.570,38 tok/s; coste energético de 0,981 a 2,435 J/tok.
- No cabe en GPU de consumo: no hay soporte documentado para CUDA, llama.cpp, Ollama, vLLM ni TGI.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (este) | Tiles Tensix BFP4/BFP8 | 6,409 GB (BFP4) / 9,881 GB (BFP8) | no disponible | openmdw-1.1 + Apache 2.0 heredado | Tenstorrent Wormhole/Blackhole |
| nvidia/Cosmos3-Nano | no disponible | no disponible | no disponible | openmdw-1.1 | no disponible |
| Qwen3-VL-8B-Instruct (inicialización del base) | safetensors | 8B parámetros | no disponible | Apache 2.0 | GPU convencional |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a formato, licencia y hardware objetivo.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03028 frente al modelo base, muy superior a la de BFP8 (0,00078); para tareas sensibles a la precisión conviene validar BFP4 frente a BFP8.
- En BFP8 con 1 chip y TP2 la coincidencia greedy es de 31+1/32 tokens frente a `transformers`, no de 32/32; existe una discrepancia puntual.
- El modelo está empaquetado para Tensix y no es directamente ejecutable en GPU convencional; requiere desempaquetado a `bf16` para usar `transformers`.
- No se declara la longitud máxima de contexto ni la lista de idiomas soportados; la evaluación multilingüe se limita a inglés y coreano.
- No se documentan capacidades de tool calling, agentes, visión ni modo de pensamiento, por lo que no deben asumirse.
- La licencia OpenMDW-1.1 se combina con términos Apache 2.0 heredados de Qwen3-VL-8B; es necesario revisar `LICENSE`, `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de Cosmos 3: https://arxiv.org/html/2606.02800v2#S2.T2
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
