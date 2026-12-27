# kingjones777/K2-Horizon-MoVA-36B-A4B-ROCmFP4-GGUF

## Resumen

K2-Horizon-MoVA-36B-A4B-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF en formato ROCmFP4/ROCmFPX del modelo IFM/K2-Horizon-MoVA-36B-A4B, publicada por el usuario kingjones777. Esta pensada especificamente para GPUs AMD de arquitectura gfx1151 (Strix Halo), como la Radeon 8060S integrada en el Ryzen AI Max+ 395. Se ofrecen cuatro variantes: tres en 4 bits (ROCmFP4) y una en 8 bits (ROCmFPX), diferenciadas por velocidad y fidelidad de cuantizacion.

El modelo base es un transformer MoE con arquitectura dual-expert (MoVA): un banco de 64 expertos de valor con top-4, junto a una capa feed-forward MoE de 100 expertos con top-8. Tiene 48 capas, dimension oculta de 2560, aproximadamente 36.000 millones de parametros totales y unos 4.000 millones activos (A4B), lo que le permite decodificar mucho mas rapido que un denso de tamano comparable. Es un modelo de razonamiento que emite cadena de pensamiento antes de responder.

La relevancia de esta publicacion radica en que lleva un modelo MoE de razonamiento de 36B a hardware AMD consumer/integrado mediante formatos de cuantizacion propietarios de ROCmFPX y un parche que combina la arquitectura `k2-horizon` con los tipos ROCmFP4. No obstante, requiere compilar llama.cpp con un fork especifico, ya que ninguna build publica reune ambas caracteristicas a dia de hoy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dual-expert (k2_horizon / MoVA): MoVA 64 expertos top-4 + MoE FFN 100 expertos top-8, 48 capas, hidden 2560 |
| Parametros totales | 37.444.792.020 (~36B-37B) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | No especificada en la model card (ejemplo de servido con -c 8192) |
| Tipos de cuantizacion | ROCmFP4 4.25 bits (FAST, STRIX_LEAN), ROCmFP4 4.5 bits (COHERENT), ROCmFPX 8.25 bits + Q8_0 (AGENT) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tipos propietarios ROCmFP4/ROCmFPX, ggml 100-119) |

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-MoVA-36B-A4B emplea una arquitectura MoE dual-expert denominada MoVA: por un lado un banco de 64 expertos de valor con enrutado top-4, y por otro una capa feed-forward MoE de 100 expertos con top-8. La red tiene 48 capas y una dimension oculta de 2560. El total ronda los 37.400 millones de parametros, con unos 4.000 millones activos por token, lo que reduce drasticamente el coste de decodificacion frente a un modelo denso equivalente.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni el proceso de alineacion (RLHF/DPO) en la model card proporcionada. Lo que si se indica es que es un modelo de razonamiento que emite cadena de pensamiento en el campo `reasoning_content` antes de producir la respuesta final.

La cuantizacion se realizo a partir del GGUF oficial en BF16 (K2-Horizon-36B-BF16.gguf, 74,9 GB) usando `llama-quantize` sin forzar override de tipo para la cabeza de salida. Los routers, normalizaciones y escalas permanecen en FP32. Los tipos ROCmFP4/ROCmFPX son formatos de 4 y 8 bits disenados para GPUs AMD, con una escala por cada 32 o 16 pesos segun tier. El repositorio incluye el parche `k2-horizon-on-rocmfpx.patch` que aplica la arquitectura k2_horizon sobre el fork ROCmFPX, cuya compilacion es requisito para ejecutar estos ficheros.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento explicito: emite cadena de pensamiento en `reasoning_content` antes de la respuesta final.
- Razonamiento multi-paso, segun la naturaleza de modelo "reasoning" declarada en la model card.
- Soporte de agentes y tool-calling: la variante AGENT esta etiquetada especificamente para enrutado de llamadas a herramientas.
- Compatibilidad con backends endpoints-compatible mediante llama-server con `--jinja`.
- Arquitectura MoE A4B que permite velocidades de decodificacion altas en hardware AMD integrado (hasta 41 t/s en FAST sobre Ryzen AI Max+ 395).
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible (pipeline text-generation).

## Casos de uso

- Asistente de razonamiento local en un Ryzen AI Max+ 395: con un modelo de 36B totales y solo 4B activos en 4 bits (18,57 GiB), el modelo cabe en la memoria unificada de 128 GB y decodifica a ~41 t/s con prefill de ~1238 t/s, adecuado para uso interactivo en un equipo de sobremesa sin GPU dedicada.
- Pipelines RAG y prompts largos en AMD: el modo HIP/ROCm alcanza prefill de ~1238 t/s con batches de 2048, lo que hace viable procesar contextos largos y documentos recuperados en la propia APU gfx1151.
- Agente con llamadas a herramientas en produccion local: la variante Q8_0 ROCmFPX AGENT esta orientada expresamente al enrutado de tool-calls, por lo que encaja en flujos agenticos donde la fidelidad de pesos reduce errores de formato en las llamadas.
- Evaluacion de modelos de razonamiento en entornos AMD: investiga el comportamiento de MoVA dual-expert con cadena de pensamiento en GPU integrada, comparando los cuatro tiers de cuantizacion con los ficheros ya medidos.
- Servidor de chat conversacional local con `llama-server --jinja`: expone el modelo por una API compatible con endpoints, con `-c 8192` recomendado en el ejemplo de servido.
- Estudio comparativo de cuantizacion 4-bit vs 8-bit en MoE: la publicacion incluye cuatro ficheros con bits por peso medios de 4,26 a 8,36, lo que permite medir la perdida de calidad y su impacto en velocidad.
- Prototipado offline en configuraciones con Vulkan: el mismo fichero FUNCIONA cambiando `-dev Vulkan0` por `-dev ROCm0`, lo que facilita ejecutar en otra GPU AMD o con un driver distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de inferencia medidas en un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 128 GB unificados, ROCm 7.2.4):

| Fichero | Tamaño | Bits/weight | Decode (HIP, t/s) | Prefill (HIP, t/s) |
|---|---:|---:|---:|---:|
| Q4_0_ROCMFP4_FAST | 18,57 GiB | 4,26 | 41,0 | 1238 |
| Q4_0_ROCMFP4_STRIX_LEAN | 18,67 GiB | 4,28 | 41,0 | 1227 |
| Q4_0_ROCMFP4_COHERENT | 19,81 GiB | 4,54 | 39,5 | 1114 |
| Q8_0_ROCMFPX_AGENT | 36,45 GiB | 8,36 | 28,9 | 1183 |

## Requisitos de hardware

- VRAM/memoria unificada: 18,57 GiB para FAST, 18,67 GiB para STRIX_LEAN, 19,81 GiB para COHERENT y 36,45 GiB para AGENT (mas overhead de contexto y KV cache).
- Hardware verificado: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada, ROCm 7.2.4.
- Al ser una APU con memoria unificada, el modelo entra en el Ryzen AI Max+ 395 y encaja en GPUs dedicadas MXFP4/ROCmFP4 con al menos 20 GB efectivos.
- En consumer GPU: no esta confirmado en otras tarjetas AMD; los tipos ROCmFP4/ROCmFPX se han construido con `-DAMDGPU_TARGETS=gfx1151`, por lo que fuera de Strix Halo habria que recompilar.
- Opciones de despliegue: `llama-server` sobre un fork de llama.cpp que combine la arquitectura `k2_horizon` (fork MBZUAI-IFM/llama.cpp rama model/K2Horizon) con los tipos ROCmFP4/ROCmFPX (repositorio ROCmFPX). Valen tanto HIP/ROCm como Vulkan cambiando `-dev`.
- Build necesario: no existe build publica con ambas caracteristicas; el repositorio suministra `k2-horizon-on-rocmfpx.patch`. Flags verificados: `-fa on -ngl 999 --no-mmap -fit off -np 1 -b 2048 -ub 1024 -t 16 --poll 100 -c 8192 --jinja`.
- Latencia/throughput medidos: decodificacion entre 28,9 y 41,0 t/s, prefill entre 1114 y 1238 t/s segun tier (valores arriba).
- `vLLM`, `Ollama` y `TGI` no estan confirmados para estos formatos propietarios.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---:|---:|---|---|---|
| K2-Horizon-MoVA-36B-A4B (este, cuantizado) | ~37,4B | ~4B | no disponible | Apache-2.0 | MoVA dual-expert, pensado para AMD gfx1151 |
| IFM/K2-Horizon-MoVA-36B-A4B (BF16 GGUF) | ~37,4B | ~4B | no disponible | Apache-2.0 | 74,9 GB, referencia original sin cuantizar |
| Alternativas del mismo tamano A4B | no disponible | no disponible | no disponible | no disponible | Sin datos confirmados en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: propio de los modelos de razonamiento; la model card no aporta metricas de factibilidad.
- Idioma: no se documentan idiomas soportados; el autor publica en ingles y no confirma cobertura de castellano.
- Licencia: Apache-2.0 en el modelo base y en la cuantizacion; sin restricciones conocidas para uso comercial, pero conviene revisar los terminos del fork ROCmFPX y del fork MBZUAI-IFM/llama.cpp utilizados para ejecutarlo.
- Requisito critico de build: hace falta compilar llama.cpp con el parche `k2-horizon-on-rocmfpx.patch`; no hay binarios oficiales publicados con ambas caracteristicas.
- Caveat de servido: al ser un modelo de razonamiento, con presupuestos de tokens cortos llama-server devuelve HTTP 200 con `content` vacio y los tokens en `reasoning`. Se recomienda dejar al menos ~500 tokens para respuestas cortas y tool-calls.
- Etiquetas think: la model card menciona que el modelo emite cadena de pensamiento en `reasoning_content`, no en etiquetas think; remitirse a ese comportamiento al configurar el servidor.
- Repositorio de 100,4 GB, con ficheros individuales de 18-36 GiB: requiere espacio en disco y ancho de banda de carga considerables.
- Solo verificado en gfx1151; no hay garantia de funcionamiento correcto en otras GPUs AMD ni en NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/K2-Horizon-MoVA-36B-A4B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Fork llama.cpp (arquitectura k2_horizon): https://github.com/MBZUAI-IFM/llama.cpp/tree/model/K2Horizon
- ROCmFPX (tipos ROCmFP4/ROCmFPX): https://github.com/ROCmFPX/ROCmFPX
