# hletrd/Qwen2.5-7B-Instruct-BFP4-MLP

## Resumen

`hletrd/Qwen2.5-7B-Instruct-BFP4-MLP` es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por el usuario hletrd, orientada especificamente a aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: hereda arquitectura, pesos y capacidades del Qwen2.5-7B-Instruct original, pero reempaqueta los tensores en formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) dispuestos como tiles de Tensix, con una precision distinta por carpeta.

El interes practico esta en que permite ejecutar el modelo en NPUs de Tenstorrent con un consumo energetico bajo (la model card reporta 75,6 W para la variante BFP4 en una Blackhole p300c con limite de placa de 180 W) y con una perdida de calidad medida y acotada frente a BF16 (KL medio de 0,0470 para BFP4 y 0,00158 para BFP8 sobre 16.104 posiciones). El repositorio ocupa 13,2 GB, aunque las carpetas empaquetadas pesan 6,269 GB (BFP4) y 9,121 GB (BFP8).

La ficha se refiere al artefacto publicado en Hugging Face bajo el identificador `hletrd/Qwen2.5-7B-Instruct-BFP4-MLP`; la model card menciona tambien el identificador `Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix` en los comandos de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct); pesos reempaquetados como tiles de Tensix |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros de Hugging Face figura sin verificar y no debe usarse para inferir tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP en BFP4), `bfloat8_b` (atencion en BFP4; atencion y MLP en BFP8), `bf16` para el resto |
| Idiomas soportados | `en` declarado en la model card; el calculo de KL incluye texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix, una precision por carpeta (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only de la familia Qwen2.5, con atencion de tipo GQA y ventana de contexto larga segun la documentacion del modelo base. Este repositorio no reentrena el modelo: aplica un proceso de cuantizacion (el repo asociado se llama `tensix-bfp-gptq`, lo que sugiere GPTQ con formatos de bloque en coma flotante) y reempaqueta los pesos en tiles nativos de Tensix para ejecucion en TT-NN, `tt-metal` y `tt-forge`.

La innovacion tecnica destacable es el esquema de precision mixta por capas: en la carpeta BFP4 el MLP usa `bfloat4_b` mientras la atencion se mantiene en `bfloat8_b` y el resto en `bf16`; en la carpeta BFP8 tanto atencion como MLP usan `bfloat8_b`. La model card reporta que la decodificacion greedy de 32 tokens coincide con transformers en 31 de 32 pasos para BFP4 y 32 de 32 para BFP8, con un PCC por capa igual o superior a 0,999817. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo segun las capacidades del modelo base (no se detallan en la model card).
- Instrucciones en formato chat, al ser una variante Instruct.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels`.
- Desempaquetado a BF16 para su uso con herramientas estandar, via `tensix-bfp-gptq`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en una Blackhole p300c o en un TT-QuietBox 2 para servir generacion de texto con una huella energetica reducida (1,305 J/token en BFP4 segun la model card).
- Evaluacion de cuantizacion de bajo bit: usar las dos carpetas (BFP4 y BFP8) para medir el compromiso entre calidad (KL 0,0470 frente a 0,00158) y velocidad (57,32 frente a 44,58 tok/s en decode tg128).
- Prototipado de pipelines de IA en entornos con restricciones de potencia: el limite de placa de 180 W y el consumo medido de 75,6 W permiten integrar el modelo en nodos con presupuesto termico ajustado.
- Validacion de kernels y compiladores: el repositorio sirve como caso de prueba reproducible para `tt-metal`, `tt-nn` y `tt-forge`, comparando la salida greedy contra transformers.
- Desempaquetado a BF16 para reutilizar los pesos en GPU o CPU: mediante `tensix_bfp.packed unpack` se obtiene una version BF16 apta para vLLM, TGI o llama.cpp, aunque con mayor requisito de memoria.
- Investigacion sobre formatos de bloque en coma flotante: el par de carpetas permite estudiar el impacto de `bfloat4_b` y `bfloat8_b` en capas MLP y de atencion sobre texto multilingue (ingles y coreano).
- Servicio de chat en ingles de baja latencia en NPU: con prefill de 4.277,98 tok/s (pp512) y decode de 57,32 tok/s (tg128) en BFP4 sobre una sola Blackhole.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decode trazado simple (MTP desactivado), `tensix-runner` `ce67aea`, `tensix-kernels` `02d7470`, TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) | KL medio vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 | 0,0470 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 | 0,00158 |

El KL se calcula sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano. La coincidencia greedy de 32 tokens con transformers es de 31+1/32 en BFP4 y 32/32 en BFP8, con PCC por capa >= 0,999817. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole; las mediciones se tomaron en una Blackhole p300c con limite de placa de 180 W.
- Tamano empaquetado: 6,269 GB para `bfp4-packed/` y 9,121 GB para `bfp8-packed/`; el repositorio completo ocupa 13,2 GB.
- VRAM en GPU: no disponible en la informacion proporcionada; la model card no documenta ejecucion en CUDA. Tras desempaquetar a BF16, el requisito seria el del Qwen2.5-7B-Instruct en BF16, no cuantificado en esta ficha.
- Cabe en GPU de consumo: no hay datos que lo confirmen para este artefacto; el formato esta pensado para Tensix, no para CUDA.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; para el modelo base o la version desempaquetada a BF16, herramientas estandar como transformers, vLLM o TGI.
- Latencia y throughput: prefill 4.277,98 tok/s y decode 57,32 tok/s (BFP4, una Blackhole); 3.901,02 y 44,58 tok/s respectivamente en BFP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/Qwen2.5-7B-Instruct-BFP4-MLP` | No disponible (base 7B) | No disponible | BFP4/BFP8 por capas, tiles Tensix | Apache 2.0 | Hugging Face, 101 descargas |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | No disponible en esta ficha | BF16 original | Apache 2.0 | Hugging Face |
| `Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix` | No disponible (base 7B) | No disponible | BFP4/BFP8 empaquetado | Apache 2.0 | Referenciado en la model card |

No se dispone de comparativas con otros modelos cuantizados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida medible de calidad: KL medio de 0,0470 frente a BF16, muy superior al 0,00158 de BFP8; para tareas sensibles a la precision conviene usar la carpeta BFP8.
- El modelo esta empaquetado para Tenstorrent Tensix; no es ejecutable directamente en GPU NVIDIA o AMD sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- La model card declara unicamente `en` como idioma; el calculo de KL incluye coreano, pero no hay garantia de calidad multilingue.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada; es el propio de un modelo de 7B de la familia Qwen2.5.
- Licencia Apache 2.0, compatible con uso comercial; las modificaciones deben reflejarse en `NOTICE` segun la model card.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El recuento de parametros de Hugging Face figura sin verificar y no debe usarse para estimar el tamano de los pesos.
- El identificador del repositorio (`hletrd/Qwen2.5-7B-Instruct-BFP4-MLP`) difiere del usado en los comandos de descarga de la model card (`Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix`); conviene verificar cual esta disponible antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `./BENCHMARKS.md` dentro del repositorio del modelo
