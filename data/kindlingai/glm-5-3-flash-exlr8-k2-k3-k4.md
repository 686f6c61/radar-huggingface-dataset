# kindlingai/glm-5.3-flash-exlr8-k2-k3-k4

## Resumen
`kindlingai/glm-5.3-flash-exlr8-k2-k3-k4` es un repositorio canonico de cuantizacion **exlr8** del modelo `zai-org/GLM-5.3-Flash-BF16`, un modelo MoE multimodal (texto e imagen) de 320B parametros totales y 18B activos con ventana de contexto de 1M tokens y torre de vision nativa en BF16. El trabajo lo publica el usuario **kindlingai** sobre el checkpoint BF16 oficial de **zai-org/GLM**, y se distribuye bajo licencia MIT.

La rama `main` sirve el pack unificado **exlr8-v4** (`pmul1x-f16` para expertos enrutados y `k5 mul1-f16` para expertos compartidos), con variantes K2, K2.5, K3, K4 y K4.5 distribuidas en las 42 capas MoE (`L03..L44`), tiers seleccionables de capas densas (`dense/` en MXFP8 por defecto y `dense/bf16/` en BF16 completo), torre de vision BF16 sin modificar y 18 manifiestos JSON `exlr8-v4-manifest` que cubren desde 2,00 hasta 5,00 bits por peso (bpw). Se evalua mediante divergencia KL de vocabulario completo contra los logits del profesor BF16.

Su relevancia practica es permitir ejecutar un MoE de 320B/18B activos y contexto de 1M en estaciones de trabajo con 96 GB (RTX PRO 6000), 128 GB (DGX Spark o Mac Studio) o configuraciones multi-GPU de 192 GB en adelante, con tiers calibrados que van desde 87,27 GB (`bit201`) hasta mas de 200 GB segun el manifiesto. En el momento de redactar la ficha acumula 221.116 descargas y 6 likes, con el repo actualizado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (texto-imagen), 42 capas MoE (`L03..L44`), torre de vision nativa BF16 |
| Parametros totales | 320B |
| Parametros activos | 18B (320B-A18B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Exlr8 (pack `exlr8-v4`): expertos enrutados K2/K2.5/K3/K4/K4.5 en `pmul1x-f16` y K5 en `mul1-f16`; expertos compartidos K6 (`mul1-f16`); capas densas en MXFP8 (`dense/`) o BF16 (`dense/bf16/`); 18 manifiestos de 2,00 a 5,00 bpw; versiones heredadas `mcg`/`pmcgx`/`gr8` en ramas `v0.1`-`v0.3` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (`dense/vision-bf16.safetensors`, tiers densos) y formato propio exlr8 del ecosistema Tessera, servido con `tesserax >= v0.8.21` (`v0.8.23` recomendado) |

## Arquitectura y entrenamiento
El modelo original `GLM-5.3-Flash-BF16` es un MoE de 320B parametros totales con 18B activos y ventana de contexto de 1M tokens, con torre de vision nativa en BF16 y 42 capas MoE (L03-L44) mas capas densas y expertos compartidos. Esta ficha describe la cuantizacion: el repo no reentrena el modelo, sino que aplica una cuantizacion exlr8 de precision mixta por experto. En la rama `main` (v0.4), los expertos enrutados usan `pmul1x-f16` para K2, K2.5, K3, K4 y K4.5, mientras que K5 usa `mul1-f16`; los expertos compartidos usan K6 (`mul1-f16`). Las capas densas tienen dos tiers: MXFP8 por defecto y BF16 completo opcional, y la torre de vision permanece en BF16 sin cuantizar.

Los manifiestos `exlr8-v4` se evaluan frente a los logits exactos del profesor BF16 con `kl-eval` compilado en Tessera (KV en fp8, computo en bf16) sobre 32x2048 tokens (16 in-mix y 16 OOD de WikiText-103, sin solapamiento de 16-gramas con el conjunto de calibracion). No se indica que el pack haya pasado por RLHF o DPO propio; el entrenamiento del modelo base no se detalla en la model card. La decodificacion especulativa en v0.4 utiliza un drafter KFly companion, sin capa MTP 45. Versiones legacy quedan preservadas: `v0.3` (`058fb056`, pack `mul1` E4M3, bit201-bit429) para `tesserax < v0.8.21`, `v0.2.1` (`ed2df048`, `mcg`/`pmcgx` con `index-slices/`), `v0.2-gr8` (`901ad084`) y `v0.1` (`1a22815d`, pack `mcg` para la receta archivada de vLLM `glm-5.3-flash-exlr8-gx10`). Los repositorios staging `kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh` y `kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5` estan deprecados y consolidados aqui.

## Capacidades
- Generacion de texto y conversacion multi-turno con pipeline `image-text-to-text` (entrada de imagen y texto).
- Comprension visual mediante torre de vision nativa BF16 sin cuantizar, por lo que la calidad de vision no se degrada con la cuantizacion de los expertos.
- Contexto largo de hasta 1M tokens, habilitando tareas de documento extenso, agentes y recuperacion de informacion a gran escala.
- Razonamiento y codigo propios de un modelo GLM de la familia 5.3 (el repo es una cuantizacion del checkpoint oficial; no se listan capacidades adicionales especificas).
- Decodificacion especulativa mediante drafter KFly companion en el pack v0.4.
- Soporte de tool calling / function calling y agentes: no disponible en la model card del repo de cuantizacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- **Atencion al cliente multimodal con contexto largo**: el modelo acepta imagenes (capturas de pantalla, fotos de producto, documentos escaneados) y mantiene conversaciones multi-turno de hasta 1M tokens, lo que permite arrastrar el historial completo de un cliente sin truncado. Adecuado porque el pipeline es oficialmente `image-text-to-text` y la ventana de 1M elimina la necesidad de RAG agresivo en sesiones largas.
- **Analisis de documentos extensos con imagenes**: procesar contratos, informes o papers de cientos de paginas con figuras y tablas en una sola pasada. La torre de vision en BF16 preserva la lectura precisa de graficos y diagramas, y el contexto de 1M cubre volumenes de documento que exceden a modelos de 128K-256K.
- **Agentes de automatizacion sobre estaciones de trabajo locales**: despliegue con el tier `k3` (125,32 GB) o `bit349` (143,74 GB) en un Mac Studio o dos DGX Spark, manteniendo el pipeline de datos en local con licencia MIT y sin dependencia de API. Util para flujos con razonamiento multi-paso sobre repositorios y ficheros.
- **Asistente de codigo con vision**: revisar capturas de errores, diagramas de arquitectura y diffs en un mismo turno, integrarlo en un IDE local o en un pipeline de revision con `tesserax serve`, ajustando el tier (por ejemplo `bit201` en RTX PRO 6000 para baja latencia).
- **Prototipado de investigacion con cuantizaciones graduadas**: comparar manifiestos de 2,00 a 5,00 bpw sobre el mismo checkpoint y medir KL, top-1 y dPPL frente al profesor BF16, permitiendo elegir el punto de la curva precision/memoria con criterio cuantitativo y no empirico.
- **Evaluacion en hardware de consumo o small-form-factor**: ejecutar el tier `bit201` (87,27 GB) en una DGX Spark de 128 GB o `bit248` (105,39 GB) en un Mac Studio de 128 GB, acercando un MoE de 320B activando 18B a entornos que no disponen de cluster de GPU.
- **Decodificacion especulativa en produccion**: activar el drafter KFly companion en el pack v0.4 para reducir latencia en generacion interactiva sobre los tiers de mayor precision (`bit349`, `k4-bf16d`, `bit414`).

## Benchmarks y rendimiento
La model card proporciona metricas de fidelidad de la cuantizacion (KL de vocabulario completo, top-1 y delta de perplejidad) frente a los logits del profesor BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K). Datos publicados:

| Manifiesto | Anchos enrutados | Tier denso | Huella (`tesserax size`) | all-KL | mw-KL | med-KL | top-1 | dPPL | Hardware objetivo |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| `bit201` | K2 (`pmul1x-f16`) | `dense/` | 87,27 GB | 0,24499 | 0,23761 | 0,04073 | 84,51% | +14,87% | 1x RTX PRO 6000 (96 GB) fast / 1x Spark fast |
| `bit212` | DP K2 / K2.5 | `dense/` | 91,80 GB | 0,21391 | 0,20590 | 0,03598 | 85,65% | +10,71% | 1x RTX PRO 6000 (96 GB) standard |
| `bit248` | DP K2 / K2.5 / K3 | `dense/` | 105,39 GB | 0,14794 | 0,14027 | 0,02228 | 88,07% | +4,96% | 1x DGX Spark (128 GB) / Mac Studio 128 GB |
| `k2p5` | K2.5 | `dense/` | 106,29 GB | 0,14577 | 0,13870 | 0,02157 | 88,31% | +5,08% | 1x DGX Spark (128 GB) / Mac Studio 128 GB |
| `bit275` | DP K2.5 / K3 | `dense/` | 115,81 GB | 0,11653 | 0,10948 | 0,01718 | 89,44% | +3,22% | 1x DGX Spark (128 GB) / Mac Studio 128 GB |
| `k3` | K3 | `dense/` | 125,32 GB | 0,09668 | 0,09027 | 0,01404 | 90,34% | +1,90% | 128+ GB unificada / 2x GPU |
| `k3-bf16d` | K3 | `dense/bf16/` | 131,96 GB | 0,09766 | 0,09076 | 0,01243 | 90,54% | +3,33% | 192+ GB unificada / 2x GPU |
| `bit349` | DP K3 / K4 | `dense/` | 143,74 GB | 0,06863 | 0,06242 | 0,01024 | 92,02% | (no disponible) | 2x RTX PRO 6000 (192 GB) / 2x Spark |

Notas de medicion: KL con `kl-eval` de Tessera (KV en fp8, computo en bf16) contra logits exactos de `zai-org/GLM-5.3-Flash-BF16`, sobre 32x2048 tokens (16 in-mix + 16 OOD de WikiText-103, 0 solapamiento de 16-gramas con calibracion). La model card se corta en la tabla original tras la fila `bit349`; el resto de manifiestos (`k4`, `k4p5`, `k5`, `bit414`, `bit429`, `bit450`, `bit475`, `k4-bf16d`) y sus metricas no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- **VRAM/RAM minima para inferencia**: desde 87,27 GB (`bit201`) hasta 143,74 GB (`bit349`) segun manifiesto; el repo completo ocupa 2053,4 GB de tamano en disco, aunque el despliegue descarga solo los shards del tier elegido.
- **GPU recomendadas (recetas medidas oficiales, `kindlingai/recipes`)**:
  - 1x RTX PRO 6000 (96 GB): `bit201` (fast), `bit212`.
  - 2x RTX PRO 6000 (192 GB): `bit349`, `k4-bf16d`, `bit414`.
  - 1x DGX Spark (128 GB): `bit201`, `bit248`, `bit275`.
  - 2x DGX Spark (256 GB): `bit349`, `bit429`, `bit450`, `bit475`, `k5`.
  - 1x Mac Studio (128 / 256 / 512 GB): `bit248` / `bit349` / `bit429` / `k5`.
- **Cabe en GPU de consumo**: no hay recetas para RTX 4090 (24 GB) ni GPU consumer de 32 GB; la cuantizacion mas ligera (`bit201`) exige 87,27 GB. Si cabe en estaciones de trabajo grafica profesional (RTX PRO 6000), DGX Spark y Mac Studio de 128 GB o mas.
- **Opciones de despliegue**: Tessera (`tesserax >= v0.8.21`, `v0.8.23` recomendado) con `tesserax --recipe . serve` a traves de `npx @kindlingai/recipe <recipe-id>`; versiones legacy con `tesserax < v0.8.21` sobre la rama `v0.3-mul1` y la receta archivada de vLLM `glm-5.3-flash-exlr8-gx10` en `v0.1`. No se documenta soporte en esta rama para llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponible en la informacion proporcionada; cada receta de `kindlingai/recipes` incluye sus propias cifras medidas de throughput, tamano de KV cache y flags multi-rank (`--rank` / `--peers`).

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Huella minima | Cuantizacion/distribucion |
|---|---|---:|---|---:|---|
| `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4` (este repo) | 320B / 18B MoE | 1M | MIT | 87,27 GB (`bit201`) | exlr8-v4, 18 manifiestos de 2,00-5,00 bpw, servido con Tessera |
| `zai-org/GLM-5.3-Flash-BF16` (modelo base) | 320B / 18B MoE | 1M | no disponible en la informacion proporcionada | no disponible (BF16 completo) | Pesos BF16 nativos |
| `kindlingai/glm-5.3-flash-exlr8` `v0.3` | 320B / 18B MoE | 1M | MIT | no disponible | Pack anterior `mul1` E4M3, bit201-bit429, para `tesserax < v0.8.21` |
| Alternativas de la misma categoria (MoE multimodal de ~300B) | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

La comparativa con modelos externos no puede elaborarse con rigor porque la model card no cita resultados de terceros ni otros modelos comparables. Frente al propio checkpoint BF16, este pack reduce la huella de mas de 600 GB (320B en BF16) a 87,27-143,74 GB en los tiers medidos, con top-1 entre 84,51% y 92,02% respecto al profesor.

## Limitaciones y advertencias
- **Dependencia de motor**: la rama `main` exige `tesserax >= v0.8.21` (`v0.8.23` recomendado) y descarga el formato exlr8 a traves de Tessera; los usuarios de vLLM solo disponen de `@v0.1`, un pack heredado con metricas de fidelidad no detalladas aqui.
- **Degradacion controlada pero real**: en `bit201` la perdida es apreciable (dPPL +14,87%, top-1 84,51%); para tareas sensibles conviene `k3` (dPPL +1,90%) o superior, a cambio de 125-144 GB.
- **Manifiestos no verificables en la ficha**: la tabla publicada se corta tras `bit349`; los tiers `k4`, `k4p5`, `k5`, `bit414`, `bit429`, `bit450`, `bit475` y `k4-bf16d` carecen de metricas de KL en la informacion disponible.
- **Compatibilidad de decodificacion especulativa**: en v0.4 el drafter KFly companion sustituye a la capa MTP 45; no se documenta MTP en el pack nuevo.
- **Consistencia de ramas**: `main` omite `index-slices/`; los usuarios legacy de `gr8` deben fijar `@v0.2.1` o `@v0.2-gr8`. Fijar siempre commit inmutable de receta.
- **Idiomas**: la model card no declara cobertura linguistica; el comportamiento multilingue debe validarse empíricamente antes de produccion.
- **Sesgos y alucinacion**: no se aportan datos sobre sesgos ni tasas de alucinacion del modelo base; un MoE de 18B activos con cuantizacion agresiva puede incrementar errores en tareas de razonamiento largo.
- **Licencia MIT**: permisiva para uso comercial, pero debe comprobarse la licencia del modelo base `zai-org/GLM-5.3-Flash-BF16`, que no se reproduce en la informacion proporcionada.
- **Repositorios deprecados**: `kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh` y `kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5` estan consolidados en este repo; no usarlos en pipelines nuevos.

## Enlaces
- Hugging Face: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16 (commit `f9fed3bbc82291073373d67452e9f25317ef7577`)
- Recetas medidas: https://github.com/kindlingai/recipes
- Motor Tessera (`tesserax`): https://github.com/kindlingai/tessera
- Repositorio staging deprecado: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh
- Repositorio staging deprecado: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5
- Paper, blog, demo: no disponibles en la informacion proporcionada.
