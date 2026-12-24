# hletrd/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantizacion en punto flotante por bloques (block floating point) del modelo multimodal Qwen/Qwen3.5-9B, empaquetada especificamente para la arquitectura Tensix de los aceleradores Tenstorrent (Blackhole y Wormhole). La publica el usuario hletrd como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y utiliza el formato nativo de tiles de Tensix con tipos `bfloat4_b` (4 bits) y `bfloat8_b` (8 bits) en lugar de los formatos habituales de GPU (GGUF, AWQ, GPTQ).

El modelo resuelve un problema muy concreto: ejecutar un LLM de 9.000 millones de parametros con capacidad de vision sobre hardware Tenstorrent, donde no existe soporte para cuantizaciones de GPU y el almacenamiento debe respetar el layout de tiles del motor `ttnn`. El repositorio ofrece dos variantes empaquetadas: `bfp4-packed` (9,374 GB) y `bfp8-packed` (12,833 GB), con perdidas de calidad medidas frente al modelo base (KL media de 0,03473 y 0,00074 respectivamente sobre 16.312 posiciones en ingles y coreano).

Su relevancia actual es acotada pero clara: es una de las pocas conversiones publicas de un modelo Qwen3.5 a formato Tensix, con benchmarks reales de throughput y consumo energetico en Blackhole p300c, y sirve como referencia para quien quiera desplegar LLMs en silicio no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion y DeltaNet; cuantizacion block floating point en tiles Tensix |
| Parametros totales | 9B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point, formato Tensix); resto de capas en BF16/FP32 |
| Idiomas soportados | no disponible en la model card (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (no safetensors estandar ni GGUF); descompresion a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen/Qwen3.5-9B original. No se ha entrenado desde cero: se parte de los pesos del modelo base y se aplica cuantizacion block floating point (BFP) con GPTQ sobre las capas de atencion, DeltaNet y MLP, dejando el resto en BF16/FP32. El resultado se almacena en el layout de tiles propio de Tensix, que es el que consumen `tt-metal`, `ttnn` y `tt-forge`.

La innovacion tecnica principal es el uso de `bfloat4_b` y `bfloat8_b`, formatos de bloque con exponente compartido que permiten reducir el peso a 4 u 8 bits por elemento manteniendo un rango dinamico razonable. La model card reporta la fidelidad de la cuantizacion mediante divergencia KL frente al modelo base: 0,03473 para `bfp4-packed` y 0,00074 para `bfp8-packed`, medidas sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), por lo que admite entradas multimodales.
- Capacidad multilingue del modelo base, aunque la model card no enumera los idiomas soportados; la evaluacion de cuantizacion cubre ingles y coreano.
- Ejecucion en hardware Tenstorrent mediante `tensix-runner` (v0.2.0 o superior) y el stack `tt-metal`/`ttnn`.
- Decodificacion de texto trazada (traced text decode) en Blackhole, con batch 1 y MTP desactivado en los benchmarks publicados.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia de LLM en aceleradores Tenstorrent: el caso principal. Permite ejecutar un modelo de 9B en Blackhole p300c (180 W TDP por chip) con un throughput de 60,48 tokens/s en un chip y 124,11 tokens/s en cuatro chips (TP4) usando `bfp4-packed`.
- Despliegue en entornos con restriccion energetica: los benchmarks reportan 1,214 J/token en un chip con `bfp4-packed`, lo que hace viable la inferencia local en equipos con presupuesto de potencia ajustado.
- Evaluacion comparativa de cuantizaciones: las dos variantes (`bfp4-packed` y `bfp8-packed`) permiten medir el compromiso entre calidad (KL 0,03473 frente a 0,00074) y rendimiento (60,48 frente a 41,37 tokens/s en un chip).
- Investigacion en formatos block floating point: el repositorio y las herramientas asociadas (`tensix-bfp-gptq`) sirven para estudiar el impacto de BFP4/BFP8 en modelos multimodales de 9B.
- Prototipado de aplicaciones multimodal imagen-texto sobre hardware no-GPU: el pipeline `image-text-to-text` permite generar descripciones o respuestas a partir de imagenes en un stack Tenstorrent.
- Integracion en pipelines de generacion de texto de baja latencia: con cuatro chips en TP4 y `bfp4-packed` se alcanzan 5.667,33 tokens/s en prefill (pp512) y 124,11 tokens/s en decodificacion (tg128).

## Benchmarks y rendimiento

Resultados publicados en Blackhole p300c (180 W TDP por chip, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner` del 2026-12-15, paridad greedy 32/32):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp4-packed` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| `bfp8-packed` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp8-packed` | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| `bfp8-packed` | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Calidad de cuantizacion (KL media frente al modelo base):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed` | 9,374 | 0,03473 |
| `bfp8-packed` | 12,833 | 0,00074 |

La KL se calcula sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para memoria y SRAM de chips Tensix, no para GPU. El tamano empaquetado es de 9,374 GB (`bfp4-packed`) y 12,833 GB (`bfp8-packed`).
- Hardware soportado: Tenstorrent Blackhole p300c (TT-QuietBox 2) con 1, 2 o 4 chips en tensor parallel (TP2/TP4). La model card menciona tambien Wormhole como marca registrada de Tenstorrent, aunque los benchmarks publicados son solo en Blackhole.
- GPU consumer: no es compatible con GPU NVIDIA/AMD; requiere el stack `tt-metal`/`ttnn`.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior; descarga con `hf download`; descompresion a BF16 con `tensix_bfp.packed unpack` (herramienta `tensix-bfp-gptq`).
- Latencia y throughput: ver tabla de benchmarks (60,48 a 124,11 tok/s en decodificacion segun variante y numero de chips).
- Consumo: 74,3 W (1 chip, `bfp4-packed`) hasta 248,1 W (4 chips, `bfp8-packed`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.5-9B-Tensix-BFP4 (`bfp4-packed`) | 9B | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen3.5-9B-Tensix-BFP4 (`bfp8-packed`) | 9B | no disponible | Tiles Tensix BFP8 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Safetensors BF16 | Apache 2.0 | GPU/CPU |
| Cuantizaciones GGUF/AWQ/GPTQ de Qwen3.5-9B | 9B | no disponible | GGUF, AWQ, GPTQ | Apache 2.0 | GPU/CPU |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y hardware objetivo.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida medible de calidad (KL media 0,03473 frente a 0,00074 en BFP8); para tareas sensibles conviene usar `bfp8-packed`.
- El modelo solo se ejecuta en hardware Tenstorrent con `tensix-runner` v0.2.0 o superior; no es directamente utilizable con vLLM, llama.cpp, Ollama ni TGI.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma especificas de esta cuantizacion; hereda las del modelo base Qwen3.5-9B.
- La model card no enumera los idiomas soportados; la evaluacion de cuantizacion solo cubre ingles y coreano.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se debe citar el modelo base Qwen/Qwen3.5-9B y respetar los cambios declarados en `NOTICE`.
- Los benchmarks publicados usan batch 1, MTP desactivado y relojes de stock; el rendimiento en otros regimenes puede diferir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
