# hletrd/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

`hletrd/gpt-oss-20b-Tensix-BFP4-Experts` es una cuantización de pesos en formato block floating point (`bfloat4_b` y `bfloat8_b`) del modelo `openai/gpt-oss-20b`, empaquetada específicamente para el acelerador Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante la pila `tt-metal`/`ttnn` y `tt-forge`. El trabajo lo publica el usuario `hletrd` a partir de la herramienta `tensix-bfp-gptq` de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc.

El interés de esta ficha radica en que permite ejecutar un modelo MoE de 21B parámetros (3,6B activos) en hardware Tenstorrent con un presupuesto de memoria muy reducido: la variante `bfp4-packed` ocupa 13,246 GB empaquetados, frente a los 22,802 GB de `bfp8-packed` o el tamaño de 34,2 GB del repositorio completo. El modelo subyacente es de OpenAI, con licencia Apache 2.0, y está orientado a razonamiento, tareas agénticas y generación de código.

La cuantización no es neutra: la model card reporta una divergencia KL media de 0,0636 para `bfp4-packed` y 0,0488 para `bfp8-packed` sobre 8.188 posiciones de texto plano en inglés y coreano, lo que cuantifica el coste de fidelidad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), modelo base `openai/gpt-oss-20b`; pesos cuantizados en block floating point para Tensix |
| Parametros totales | 21B (modelo base `gpt-oss-20b`); el recuento de parámetros del repo cuantizado no está verificado |
| Parametros activos | 3,6B (modelo base) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados) y `bfloat8_b` (atención, expertos y LM head según variante); resto en BF16. El modelo base usa MXFP4 en los pesos MoE |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; se desempaquetan a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repositorio | 34,2 GB (incluye ambas variantes) |
| Tamano empaquetado | 13,246 GB (`bfp4-packed`), 22,802 GB (`bfp8-packed`) |
| Libreria | transformers (metadatos); ejecución vía `tensix-runner` |

## Arquitectura y entrenamiento

El modelo subyacente, `openai/gpt-oss-20b`, es un transformer con mezcla de expertos de 21B parámetros totales y 3,6B activos por token, entrenado por OpenAI y publicado con cuantización MXFP4 aplicada en post-entrenamiento sobre los pesos MoE. OpenAI indica que ambos modelos de la serie fueron entrenados con el formato de respuesta `harmony` y que deben usarse exclusivamente con ese formato, ya que de lo contrario el comportamiento se degrada. La model card menciona razonamiento configurable (bajo, medio, alto), acceso completo a la cadena de pensamiento y capacidad de ajuste fino por parámetros; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La aportación de esta ficha concreta es la cuantización *post-hoc* con block floating point para el acelerador Tensix. `bfp4-packed` aplica `bfloat4_b` a los expertos enrutados y deja atención y LM head en `bfloat8_b`, con el resto de capas en BF16; `bfp8-packed` mantiene atención, expertos enrutados y LM head en `bfloat8_b`. El empaquetado se realiza con `tensix-bfp-gptq` y el desempaquetado a BF16 con `tensix_bfp.packed unpack`. No se describe en la información disponible ninguna innovación de decodificación especulativa; de hecho, las mediciones de Blackhole se tomaron con MTP desactivado y decodificación trazada.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Cadena de pensamiento completa accesible (etiquetas think), pensada para depuración y no para mostrarse al usuario final.
- Capacidades agénticas nativas: function calling, navegación web y ejecución de código Python según la documentación de OpenAI.
- Salidas estructuradas (Structured Outputs) mediante el formato de respuesta `harmony`.
- Generación de código y matemáticas, heredadas del modelo base `gpt-oss-20b`.
- Multilingüismo: no disponible como listado oficial; la evaluación KL de esta cuantización cubre inglés y coreano.
- Ajuste fino por parámetros sobre el modelo base (no verificado para los pesos ya cuantizados en BFP).
- Ejecución en hardware Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2) con paridad greedy 32/32 respecto a la referencia en BF16.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: despliegue de un MoE de 21B en una o dos chips Blackhole `p300c` con `tensix-runner`, usando `bfp4-packed` cuando el presupuesto de memoria o energía sea restrictivo (78,7 W y 0,569 J/token medidos en 1 chip).
- Servicio de razonamiento con latencia controlada: el ajuste de esfuerzo de razonamiento (bajo/medio/alto) permite degradar deliberadamente la profundidad de la cadena de pensamiento para reducir latencia en cargas interactivas.
- Agentes con tool calling: el soporte nativo de function calling y salidas estructuradas permite integrar el modelo en bucles de planificación que invocan APIs externas y ejecutan código Python.
- Generación de código asistida: el modelo base está orientado a tareas de programación; la variante `bfp8-packed`, con KL 0,0488, es la opción preferible cuando la fidelidad del código generado importa más que el rendimiento.
- Procesamiento de documentación en inglés y coreano: es el único par de idiomas con evaluación KL publicada (8.188 posiciones), por lo que es el escenario con fidelidad medida.
- Investigación en cuantización de bajo bit: el par de variantes `bfp4-packed`/`bfp8-packed` con KL reportado sirve como banco de pruebas para estudiar el impacto de `bfloat4_b` en expertos enrutados frente a `bfloat8_b`.
- Evaluación de escalado tensorial paralelo: la model card ofrece mediciones con TP1, TP2 y TP4, útil para dimensionar despliegues multi-chip (por ejemplo, TP2 con `bfp4-packed` alcanza 186,39 tokens/s en régimen estable).

## Benchmarks y rendimiento

La model card no publica benchmarks académicos (MMLU, HumanEval, GSM8K) para esta cuantización. Sí publica fidelidad frente al modelo base y rendimiento en Blackhole `p300c` (180 W TDP por chip, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner` de 2026-12-15).

| Variante | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Expertos `bfloat4_b`; atención y LM head `bfloat8_b`; resto BF16 | 13,246 | 0,0636 |
| `bfp8-packed/` | Atención, expertos y LM head `bfloat8_b`; resto BF16 | 22,802 | 0,0488 |

| Variante | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

La paridad greedy es 32/32 y los PCC completos están en `BENCHMARKS.md` del repositorio. El KL se evaluó sobre 8.188 posiciones de texto plano en inglés y coreano.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente, ya que el destino es memoria de chip Tensix. Como referencia de huella de pesos, `bfp4-packed` ocupa 13,246 GB empaquetados y `bfp8-packed` 22,802 GB; el repositorio completo son 34,2 GB.
- GPU recomendadas: no disponible para esta cuantización; está pensada para Tenstorrent Blackhole `p300c` (TT-QuietBox 2). El modelo base `gpt-oss-20b` en MXFP4 está diseñado para caber en 16 GB de memoria.
- Cabe en GPU de consumo: no disponible para los formatos `bfloat4_b`/`bfloat8_b`; requieren `tensix-runner` y hardware Tensix.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o posterior) sobre `tt-metal`/`ttnn`; el desempaquetado a BF16 se hace con `tensix_bfp.packed unpack` de `tensix-bfp-gptq`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para estos pesos empaquetados.
- Latencia y throughput: ver tabla de benchmarks. En 1 chip, `bfp4-packed` alcanza 138,46 tokens/s en régimen estable con 78,7 W y 0,569 J/token; `bfp8-packed` baja a 86,61 tokens/s con 70,5 W y 0,814 J/token. Con TP2 se llega a 186,39 tokens/s (`bfp4-packed`) y 155,79 tokens/s (`bfp8-packed`). Con TP4 el rendimiento no mejora de forma sostenida (176,43 y 177,84 tokens/s) y el coste energético por token empeora (1,065 y 1,112 J/token).
- Escalado: el paralelismo tensorial TP2 es el punto dulce medido; TP4 reduce el coste por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / formato | Notas |
|---|---|---|---|---|---|
| `hletrd/gpt-oss-20b-Tensix-BFP4-Experts` (esta ficha) | 21B totales, 3,6B activos (base) | no disponible | Apache 2.0 | safetensors empaquetados BFP, ejecución con `tensix-runner` | KL 0,0636 (bfp4) / 0,0488 (bfp8) frente al base |
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` | 21B totales, 3,6B activos (base) | no disponible | Apache 2.0 | safetensors empaquetados BFP, `tensix-runner` | Repositorio referenciado por la model card; mismas variantes `bfp4-packed`/`bfp8-packed` |
| `openai/gpt-oss-20b` | 21B totales, 3,6B activos | no disponible | Apache 2.0 | safetensors con MXFP4 en pesos MoE; Transformers | Modelo base de referencia; cabe en 16 GB de memoria |
| `openai/gpt-oss-120b` | 117B totales, 5,1B activos | no disponible | Apache 2.0 | safetensors con MXFP4; Transformers | Mismo formato de respuesta `harmony`; pensado para una GPU de 80 GB |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,0636 en `bfp4-packed` y 0,0488 en `bfp8-packed` sobre 8.188 posiciones, frente a la referencia en BF16. No se han publicado evaluaciones de tareas (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto en precisión funcional.
- El modelo solo funciona correctamente con el formato de respuesta `harmony`; usarlo con otra plantilla de chat produce comportamiento incorrecto según OpenAI.
- La cadena de pensamiento completa está expuesta (etiquetas think) y no debe mostrarse al usuario final.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de seguridad específicas para esta cuantización en la información disponible.
- Idiomas: no hay listado oficial de idiomas soportados; la única evaluación de fidelidad publicada cubre inglés y coreano, por lo que el comportamiento en castellano no está verificado.
- Licencia Apache 2.0 declarada por el modelo base, con `LICENSE`, `USAGE_POLICY` y cambios documentados en `NOTICE`; conviene revisar `USAGE_POLICY` antes de un despliegue comercial.
- Dependencia de hardware y software muy específicos: requiere `tensix-runner` v0.2.0 o posterior y hardware Tenstorrent Tensix; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Los pesos están empaquetados en un formato propietario de block floating point; para usarlos fuera de Tensix hay que desempaquetarlos a BF16, lo que multiplica la huella de memoria.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las cifras de rendimiento se obtuvieron con batch 1, MTP desactivado, relojes de fábrica y una versión concreta de `tensix-runner` (2026-12-15); no son extrapolables a otras configuraciones.
- El recuento de parámetros del repositorio cuantizado no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Versión de 120B: https://huggingface.co/openai/gpt-oss-120b
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Artículo del modelo (arXiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Página del modelo: https://gpt-oss.com
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio de OpenAI: https://github.com/openai/gpt-oss
