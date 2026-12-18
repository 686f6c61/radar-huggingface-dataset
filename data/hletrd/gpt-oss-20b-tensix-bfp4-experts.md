# hletrd/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

`hletrd/gpt-oss-20b-Tensix-BFP4-Experts` es una cuantizacion empaquetada del modelo `openai/gpt-oss-20b` en formatos de bloque flotante propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`), publicada por el usuario hletrd para ejecutarse sobre aceleradores Tensix (Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn` y el runtime `tensix-runner`. El modelo base es un transformer disperso (MoE) de 21B parametros totales con 3,6B activos, disenado por OpenAI para razonamiento, tareas agenticas y uso local.

La relevancia de esta variante es que traslada el modelo a hardware de inferencia no NVIDIA: incluye dos carpetas, `bfp4-packed/` (expertos enrutados en `bfloat4_b`, atencion y LM head en `bfloat8_b`, resto en BF16; 13,246 GB empaquetados) y `bfp8-packed/` (atencion, expertos y LM head en `bfloat8_b`; 22,802 GB). La model card reporta fidelidad frente al original (KL medio de 0,0636 y 0,0488 respectivamente sobre 8.188 posiciones de texto en ingles y coreano) y metricas de rendimiento y consumo en Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`); pesos empaquetados en block floating point Tensix (`bfloat4_b`/`bfloat8_b`) |
| Parametros totales | 21B (segun la model card del base); el recuento de parametros de este repo es no verificado |
| Parametros activos | 3,6B (segun la model card del base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, expertos, LM head), BF16 para el resto |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos empaquetados Tensix; requieren desempaquetado a BF16 con `tensix_bfp.packed unpack`) |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer con mezcla de expertos (MoE) de 21B parametros totales y 3,6B activos, entrenado por OpenAI sobre el formato de respuesta `harmony`, que debe aplicarse obligatoriamente en la inferencia. Segun la model card del base, los pesos MoE fueron cuantizados a MXFP4 en la fase de post-entrenamiento, lo que permite ejecutar el modelo en 16 GB de memoria, y todas las evaluaciones se realizaron con esa cuantizacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Esta variante concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento en formatos de bloque flotante nativos de Tensix (`bfloat4_b`, `bfloat8_b`) para su despliegue en chips Tenstorrent. La model card reporta la divergencia respecto al modelo original medida como KL medio sobre 8.188 posiciones de texto plano en ingles y coreano. El flujo de ejecucion exige el runtime `tensix-runner` (>= ce67aea) y el stack `tt-metal`/`ttnn` (0.83.0 en las mediciones publicadas), con soporte de decodificacion trazada y MTP desactivado en las pruebas.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto) heredado del modelo base.
- Cadena de pensamiento completa accesible (etiquetas think), orientada a depuracion e inspeccion, no a mostrarse al usuario final.
- Soporte nativo de function calling / tool calling, navegacion web y ejecucion de codigo Python, segun la model card del base.
- Capacidades agenticas y razonamiento multi-paso.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino de parametros permitido por licencia Apache 2.0.
- Capacidades multilingues: no detalladas en la informacion disponible; la evaluacion de fidelidad cubre ingles y coreano.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Despliegue en hardware Tenstorrent (Blackhole p300c, TT-QuietBox 2): ejecutar el modelo en 1, 2 o 4 chips con paralelismo tensorial (TP2/TP4) usando `tensix-runner`, con throughput medido de 123,60 tok/s (tg128, 1 chip, `bfp4-packed`) y 186,39 tok/s en regimen estable con TP2.
- Evaluacion energetica de inferencia: la model card publica consumo en vatios y joules por token (0,569 J/tok en `bfp4-packed` a 1 chip, 78,7 W), util para estudios de eficiencia en centros de datos.
- Agentes con tool calling en entornos locales: el modelo base soporta function calling y ejecucion de Python, adecuado para asistentes que orquestan herramientas en un nodo con acelerador Tensix.
- Generacion de codigo asistida en pipelines internos: con 3,6B parametros activos y decodificacion de baja latencia en `bfp4-packed`, sirve para autocompletado y revision en entornos sin GPU NVIDIA.
- Razonamiento con presupuesto de computo ajustable: el esfuerzo de razonamiento configurable permite elegir entre respuestas rapidas (bajo) y cadenas de pensamiento extensas (alto) segun la latencia objetivo.
- Investigacion sobre cuantizacion en bloque flotante: las dos carpetas (`bfp4-packed` y `bfp8-packed`) con KL medio documentado permiten comparar el compromiso entre tamano (13,246 GB frente a 22,802 GB) y fidelidad (0,0636 frente a 0,0488).
- Prototipado de inferencia en Wormhole/Blackhole: usuario desarrollador que necesita validar modelos open-weight sobre el stack `tt-forge`/`ttnn` antes de pasar a produccion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP por chip, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`; `tensix-runner ce67aea`; paridad greedy 32/32):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Fidelidad respecto al modelo base (KL medio sobre 8.188 posiciones de texto plano en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| `bfp4-packed/` | 13,246 | 0,0636 |
| `bfp8-packed/` | 22,802 | 0,0488 |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2; tambien referenciado Wormhole en las etiquetas). No esta pensado para GPU NVIDIA/AMD.
- Memoria: pesos empaquetados de 13,246 GB (`bfp4-packed`) o 22,802 GB (`bfp8-packed`); el repo completo ocupa 34,2 GB. El modelo base requiere 16 GB en MXFP4 segun OpenAI.
- Escalado: 1 chip, 2 chips (TP2) o 4 chips (TP4); TP2 ofrece el mejor throughput en `bfp4-packed` (186,39 tok/s estables) y TP4 degrada pp512 en `bfp4-packed` (670,45 frente a 1.146,40 en TP2).
- Despliegue: `tensix-runner` (>= ce67aea) con `tt-metal`/`ttnn` 0.83.0; descarga con `hf download` y desempaquetado a BF16 con `tensix_bfp.packed unpack` (herramienta `tensix-bfp-gptq`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Consumo: 78,7 W con 1 chip en `bfp4-packed`; hasta 197,8 W con 4 chips en `bfp8-packed`.
- Latencia y throughput: ver tabla de benchmarks (tg128 entre 91,05 y 186,39 tok/s segun configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gpt-oss-20b-Tensix-BFP4-Experts` (esta ficha) | 21B totales / 3,6B activos | `bfloat4_b`/`bfloat8_b` Tensix | Tenstorrent Blackhole/Wormhole | Apache 2.0 | Hugging Face (125 descargas) |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | MXFP4 | GPU (16 GB) | Apache 2.0 | Hugging Face, oficial |
| `openai/gpt-oss-120b` | 117B totales / 5,1B activos | MXFP4 | GPU 80 GB (H100, MI300X) | Apache 2.0 | Hugging Face, oficial |

Nota: el modelo base y el 120b comparten arquitectura MoE y licencia; la diferencia de esta variante es el formato de cuantizacion y el backend de ejecucion (Tensix en lugar de GPU). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con el formato de respuesta `harmony`; usarlo de otra forma produce resultados incorrectos segun la model card del base.
- Requiere hardware Tenstorrent y el runtime `tensix-runner` >= ce67aea; no es ejecutable directamente en GPU convencional sin desempaquetar a BF16.
- La cuantizacion `bfloat4_b` introduce divergencia medible (KL medio 0,0636) frente al modelo original; `bfp8-packed` reduce la divergencia (0,0488) a costa de casi duplicar el tamano.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La cadena de pensamiento (etiquetas think) no esta pensada para mostrarse a usuarios finales.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son heredados del modelo base.
- Idiomas soportados no documentados; la evaluacion de fidelidad solo cubre ingles y coreano.
- Licencia Apache 2.0 con `USAGE_POLICY` heredado del base; revisar `NOTICE` y la politica de uso de OpenAI antes de despliegue comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- En TP4 con `bfp4-packed` el prefill (pp512) cae por debajo de TP2 (670,45 frente a 1.146,40), por lo que no conviene escalar a 4 chips sin medir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (120b): https://huggingface.co/openai/gpt-oss-120b
- Model card del base (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Carpeta de pesos referenciada en la model card: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Sitio del modelo: https://gpt-oss.com
