# hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Repositorio de pesos cuantizados de Ministral-3-14B-Instruct-2512, un modelo de lenguaje de 14.000 millones de parametros desarrollado por Mistral AI, empaquetados especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). Lo publica el usuario hletrd bajo el proyecto Xylolabs, que mantiene la herramienta tensix-runner y el pipeline tensix-bfp-gptq para ejecutar modelos en hardware Tenstorrent fuera del ecosistema GPU habitual.

La particularidad tecnica es el uso de formatos de punto flotante en bloque (block floating point) propios de Tensix: `bfloat4_b` para las capas MLP en la variante mas agresiva y `bfloat8_b` para las capas de atencion y MLP en la variante conservadora, manteniendo el resto de capas en BF16. El objetivo es reducir la huella de memoria y adaptar los tensores al formato nativo de las NPU, de modo que el decodificador de texto de Ministral-3-14B-Instruct pueda ejecutarse con latencias competitivas y bajo consumo energetico en chips Tenstorrent.

Es relevante ahora porque representa un ejemplo practico de cuantizacion orientada a aceleradores no-GPU y de despliegue de un modelo de 14B en hardware de borde o de bajo consumo (180 W TDP por chip), con metricas publicadas de throughput, potencia y energia por token, ademas de una verificacion de fidelidad frente a la referencia FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Ministral-3-14B-Instruct-2512; no se detalla en la informacion disponible) |
| Parametros totales | 14B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (MLP) + `bfloat8_b` (atencion) + BF16 en el resto; y `bfloat8_b` (atencion y MLP) + BF16 en el resto |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 (con la restriccion adicional del modelo base sobre derechos de terceros) |
| Formato de pesos | Safetensors empaquetados para Tensix (carpetas `text-bfp4-packed/` y `text-bfp8-packed/`); se pueden desempaquetar a BF16 |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza el decodificador de texto de `mistralai/Ministral-3-14B-Instruct-2512-BF16`. La arquitectura subyacente es la del modelo base de Mistral AI, un transformer decoder-only de 14B parametros; la model card no detalla el numero de capas, dimensiones o datos de entrenamiento del base, por lo que esos datos figuran como no disponibles.

La innovacion tecnica del paquete es la cuantizacion en punto flotante en bloque para Tensix, realizada con el pipeline `tensix-bfp-gptq`. Se ofrecen dos variantes: `text-bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en BF16; 10,593 GB empaquetados, KL media de 0,01849) y `text-bfp8-packed/` (atencion y MLP en `bfloat8_b`, resto en BF16; 15,627 GB empaquetados, KL media de 0,00046). La KL se mide sobre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. Ademas, se verifica que las 32/32 etapas greedy coinciden con la referencia FP32 (PCC minimo por capa >= 0,999968). Los pesos se pueden desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`.

## Capacidades

- Generacion de texto en 11 idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Modelo Instruct, pensado para seguir instrucciones y mantener conversaciones con plantilla de chat.
- Decodificador de texto exclusivamente: la model card indica "Text decoder", sin vision ni audio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o capacidades especiales: no disponible en la informacion proporcionada.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` (v0.2.0 o superior), con soporte de tensor paralelismo (TP1, TP2, TP4 via `FABRIC_1D_RING`).

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: el paquete esta pensado para ejecutar Ministral-3-14B-Instruct en NPU Wormhole o Blackhole con `tensix-runner`, aprovechando los formatos nativos `bfloat4_b`/`bfloat8_b` y evitando la dependencia de GPU.
- Despliegue de bajo consumo energetico: con 180 W TDP por chip y metricas de 3,222 J/tok en BFP4 a 1 chip, es adecuado para entornos donde la eficiencia energetica prima sobre el throughput maximo.
- Servicio multilingue de generacion de texto: cubre 11 idiomas, incluidos espanol, frances, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe, lo que permite atender consultas en varios idiomas con un unico modelo.
- Escalado con tensor paralelismo: las configuraciones TP2 y TP4 permiten aumentar el throughput de decodificacion (de 20,77 a 28,72 tok/s en BFP8 con 1 a 4 chips) para servir cargas concurrentes o reducir latencia por token.
- Evaluacion y prototipado en investigacion de cuantizacion: las dos variantes y las metricas de KL permiten estudiar el compromiso entre compresion (10,593 GB vs 15,627 GB) y fidelidad frente al modelo BF16.
- Integracion en pipelines de generacion de texto con `transformers`: el repo declara la libreria `transformers`, por lo que puede cargarse en entornos estandar tras desempaquetar a BF16, aunque el rendimiento optimizado se obtiene en Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificacion trazada sin MTP, `ttnn 0.83.0`, `tensix-runner` de 2026-12-19):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Metricas de fidelidad de cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `text-bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto BF16 | 10,593 | 0,01849 |
| `text-bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 15,627 | 0,00046 |

No se han publicado en la informacion disponible resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) para este paquete.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (chips `p300c` en las mediciones), no GPU.
- VRAM/espacio de pesos: 10,593 GB empaquetados en la variante BFP4 y 15,627 GB en la BFP8; el repo completo ocupa 23,5 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole con tensor paralelismo (TP4 usa `FABRIC_1D_RING`).
- Consumo: 70,6 W (BFP8, 1 chip) hasta 203,3 W (BFP8, 4 chips); 74,8 W a 200,6 W en BFP4.
- Throughput de decodificacion: 20,66-28,55 tok/s sostenidos en BFP8 y 23,23-28,67 tok/s en BFP4 segun numero de chips.
- Throughput de prefill (pp512): 3.173-4.238 tok/s segun variante y chips.
- Energia por token: 3,222-7,123 J/tok.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) sobre `tt-metal`/`ttnn`; desempaquetado a BF16 con `tensix-bfp-gptq` para uso con `transformers`.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el paquete esta orientado a Tensix.
- Latencia y throughput en vLLM, llama.cpp, Ollama o TGI: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP | 14B (base) | no disponible | Tensix BFP4/BFP8, NPU Tenstorrent | Apache 2.0 | Hugging Face (43 descargas) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | BF16, GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix | 14B (base) | no disponible | Tensix BFP4/BFP8, NPU Tenstorrent | Apache 2.0 | Hugging Face (repo referenciado en la model card) |

No se dispone de datos de benchmarks clasicos ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es especifico de hardware Tenstorrent Tensix; no esta pensado para ejecutarse directamente en GPU o CPU sin desempaquetar a BF16.
- La variante BFP4 introduce una degradacion medible (KL media 0,01849 frente a 0,00046 en BFP8); para aplicaciones sensibles a fidelidad conviene la variante BFP8.
- La cuantizacion se evaluo sobre 12.104 posiciones de ingles y coreano; el comportamiento en el resto de idiomas declarados no esta verificado en la informacion disponible.
- El modelo base es un decodificador de texto; no hay soporte de vision, audio ni otras modalidades.
- La licencia Apache 2.0 incluye la restriccion del modelo base de no infringir derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son inherentes al modelo base y deben evaluarse antes de produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Requiere `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0` en las mediciones publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repo Tensix referenciado en la model card: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
