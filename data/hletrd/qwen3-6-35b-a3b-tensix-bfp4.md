# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

`hletrd/Qwen3.6-35B-A3B-Tensix-BFP4` es una exportación cuantizada en formato `bfloat4_b` (block floating point) del modelo multimodal `Qwen/Qwen3.6-35B-A3B`, empaquetada en tiles específicos para las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El proyecto lo mantiene el autor de Hugging Face `hletrd` sobre la base del repositorio comunitario `XylolabsInc/tensix-bfp-gptq`, y no está afiliado ni respaldado por Tenstorrent Inc.

El problema que resuelve es la ejecución eficiente de un modelo de mezcla de expertos (MoE) de gran tamaño sobre hardware Tensix, donde el formato nativo de cuantización es el block floating point de 4 bits (`bfloat4_b`) y los pesos deben alojarse en tiles. La exportación mantiene en `bfloat4_b` la atención, la capa DeltaNet y los expertos enrutados y compartidos, y deja el resto en `bf16`, reduciendo el repositorio a 23,586 GB.

Es relevante ahora porque permite desplegar un modelo de 35B totales con 3B activos sobre NPU de bajo consumo: en una Blackhole p300c (180 W TDP) alcanza 90,53 tok/s en régimen estable con un solo chip y 116,97 tok/s con cuatro chips en TP4, con una degradación medida de KL media de 0,05013 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet (según la model card del export; detalles completos en el modelo base) |
| Parametros totales | 35B (según el identificador del modelo base `Qwen3.6-35B-A3B`) |
| Parametros activos | 3B (según el identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en atención, DeltaNet, expertos enrutados y compartidos; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), descomprimibles a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.6-35B-A3B` es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, e incluye capas DeltaNet (atención lineal con estado recurrente) junto con atención estándar. El export conserva esa arquitectura y aplica cuantización post-entrenamiento en formato `bfloat4_b` (block floating point con bloque compartido de exponente) a la atención, la DeltaNet y los expertos enrutados y compartidos; el resto de tensores permanece en `bf16`. Los pesos se reorganizan en tiles compatibles con el formato de datos de Tensix.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni sobre si el modelo base utilizó RLHF o DPO. La única métrica de fidelidad publicada es la divergencia KL media de 0,05013, calculada sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), que cuantifica la pérdida de calidad introducida por la cuantización respecto al modelo original.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas de imagen y texto.
- Mezcla de expertos con 3B parámetros activos, lo que reduce el coste por token frente a un modelo denso de 35B.
- Capas DeltaNet para atención lineal, que permiten procesar secuencias largas con menor coste de memoria que la atención cuadrática.
- Ejecución en NPU Tensix mediante `tensix-runner`, con soporte de trazas (`--trace`) y kernels optimizados (`--kernels`).
- Despliegue multi-chip con paralelismo tensorial (TP2 y TP4) sobre Blackhole p300c.
- Conversión a `bf16` para ejecución en Transformers mediante la herramienta `tensix_bfp.packed unpack`.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en NPU Tenstorrent: el export está pensado para ejecutarse en Blackhole p300c a 54,8 W con un solo chip y 90,53 tok/s en régimen estable, lo que lo hace adecuado para servidores de borde con restricciones térmicas y de potencia.
- Despliegue multi-chip en TT-QuietBox 2: con TP4 se alcanzan 116,97 tok/s y 2.906 tok/s en prefill (pp512), útil para cargas de trabajo con prompts largos y varios usuarios concurrentes.
- Evaluación de cuantización block floating point: el repositorio publica la KL media (0,05013) sobre WikiText-2 y Wikipedia en coreano, lo que permite comparar la fidelidad de `bfloat4_b` frente a otras técnicas de cuantización en el mismo modelo base.
- Investigación en atención lineal: al conservar las capas DeltaNet en `bfloat4_b`, sirve para estudiar el impacto de la cuantización en mecanismos de estado recurrente frente a atención estándar.
- Prototipado multimodal en hardware Tensix: el pipeline `image-text-to-text` y el soporte de `--image` en `tensix-runner` permiten validar flujos de visión-lenguaje sobre NPU.
- Integración en pipelines de Transformers: al poder desempaquetar a `bf16` con `tensix_bfp.packed unpack`, se puede usar como referencia para validar la salida del modelo cuantizado frente al original en tareas de generación de texto.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `ttnn 0.83.0`, kernels trazados):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Estable (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Fidelidad de la cuantización:

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atención, DeltaNet, expertos enrutados y compartidos; resto `bf16` | 23,586 | 0,05013 |

La KL media se calcula sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y Wormhole). No está pensado para GPU convencionales en su formato empaquetado.
- Tamaño en disco: 23,586 GB para la carpeta `bfp4-packed/`; el repositorio completo ocupa 23,6 GB.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) sobre Blackhole p300c; coincidencia eager/trazado 32/32 en 1c, 2c y 4c.
- Consumo: 54,8 W con 1 chip, 103,1 W con 2 chips y 183,9 W con 4 chips en las pruebas publicadas.
- Software necesario: `tensix-runner` versión `2b70968` o posterior; `tensix-kernels` `2dae43e` con `FABRIC_1D_RING` para TP4; `ttnn 0.83.0`; soporte de imagen con `tensix-runner` `75a66da` o posterior.
- Despliegue en GPU: no disponible en el formato empaquetado; es necesario desempaquetar a `bf16` con `tensix_bfp.packed unpack` para usar Transformers, lo que implica requisitos de VRAM propios de un modelo de 35B en `bf16` (no cuantificados en la información disponible).
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hletrd/Qwen3.6-35B-A3B-Tensix-BFP4` | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (166 descargas, 1 like) | Export `bfloat4_b` para NPU Tensix |
| `Qwen/Qwen3.6-35B-A3B` | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; referencia de calidad |
| `Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix` | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Repositorio comunitario del que deriva este export |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible de calidad: KL media de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano. No se han publicado métricas de tareas downstream.
- El formato empaquetado solo es ejecutable en NPU Tensix mediante `tensix-runner`; para otros backends hay que desempaquetar a `bf16`, con el coste de memoria correspondiente.
- La evaluación de fidelidad solo cubre inglés y coreano; no hay datos sobre el resto de idiomas.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede comparar su rendimiento en tareas concretas frente al modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y el archivo `NOTICE` con los cambios realizados.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio comunitario de referencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
