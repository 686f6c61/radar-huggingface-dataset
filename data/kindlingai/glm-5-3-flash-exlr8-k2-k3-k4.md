# kindlingai/glm-5.3-flash-exlr8-k2-k3-k4

## Resumen

GLM-5.3-Flash (exlr8) es una cuantización comunitaria del modelo base zai-org/GLM-5.3-Flash-BF16, publicada por kindlingai. El modelo original es un transformer de mezcla de expertos (MoE) de 320.000 millones de parámetros totales con 18.000 millones activos por token (320B-A18B), ventana de contexto de 1 millón de tokens y una torre de visión nativa en BF16. La cuantización exlr8 reduce el peso en disco a entre 84 GB y 175 GB según el manifiesto elegido, lo que permite ejecutar un modelo de esta escala en una única GPU de 96 GB, en un DGX Spark de 128 GB o en un Mac Studio.

El repositorio es la fuente canónica de la cuantización exlr8 y consolida los antiguos repositorios de staging. Ofrece seis manifiestos recomendados (`bit201` a `bit429`) con distintos niveles de fidelidad medidos como divergencia KL frente al modelo BF16 de referencia, además de manifiestos base adicionales y tiers seleccionables para las capas densas (K4, MXFP8 y BF16). El motor de inferencia es Tessera (`tesserax`), con recetas de despliegue medidas y fijadas a commits inmutables.

Su relevancia actual radica en que permite servir un MoE multimodal de 320B con contexto de 1M en hardware de gama profesional o de escritorio, con licencia MIT y métricas de degradación explícitas por tier, algo poco habitual en cuantizaciones de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión nativa BF16 |
| Parametros totales | 320B (modelo base) |
| Parametros activos | 18B por token (320B-A18B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | exlr8 (K2, K3, K4, K4.5 en expertos enrutados; K4 y K6 en expertos compartidos; capas densas en K4, MXFP8 y BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (manifiestos `exlr8-v4-manifest` y `exlr8-manifest-*`) |
| Tamano del repo | 1219.1 GB |
| Modelo base | zai-org/GLM-5.3-Flash-BF16 |
| Pipeline | image-text-to-text |
| Motor de inferencia | Tessera (`tesserax`), con recetas en kindlingai/recipes |
| Descargas | 198.260 |
| Likes | 6 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 320.000 millones de parámetros totales y 18.000 millones activos por token, ventana de contexto de 1 millón de tokens y torre de visión nativa en BF16. La cuantización exlr8 actúa de forma selectiva sobre la arquitectura: los expertos enrutados de 24 capas MoE se cuantizan en K2, K3, K4 y K4.5; los expertos compartidos en K4 y K6; y las capas densas admiten tres tiers seleccionables (`dense/` en K4, `dense/mxfp8/` y `dense/bf16/`). La torre de visión se mantiene sin cambios en BF16 (`dense/vision-bf16.safetensors`).

El repositorio publica métricas de fidelidad medidas como divergencia KL de vocabulario completo en FP32 frente al modelo BF16 de referencia, con caché KV en FP8 y filas retenidas de 32x2048 y 64x2048. Los valores van de 0,25288 (manifiesto `bit201`, 84,02 GB) a 0,04394 (manifiesto `bit429`, 174,83 GB), lo que permite elegir el tier en función del presupuesto de memoria y de la tolerancia a la degradación. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante la torre de visión en BF16.
- Contexto de hasta 1 millón de tokens, apto para documentos extensos y conversaciones largas.
- Capacidades de código y matemáticas heredadas del modelo base (no se detallan métricas específicas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Selección de tier de cuantización por capa densa y por manifiesto, con métricas KL publicadas para ajustar el equilibrio calidad/memoria.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentación de producto en la misma ventana sin truncar.
- Análisis de documentos extensos con imágenes: al combinar la torre de visión BF16 con el contexto de 1M, se pueden procesar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Despliegue en estación de trabajo con una RTX PRO 6000 (96 GB): el manifiesto `bit201` (84,02 GB, KL 0,25288) cabe en una sola GPU profesional y permite servir el modelo sin infraestructura de centro de datos.
- Despliegue en DGX Spark (128 GB): el manifiesto `bit248` (103,40 GB, KL 0,16886 en 32x2048 y 0,16505 en 64x2048) está pensado para un único Spark y ofrece un equilibrio razonable entre fidelidad y memoria.
- Despliegue en Mac Studio de 128, 256 o 512 GB: las recetas `glm-5.3-flash-exlr8-tessera-1x-mac-studio` seleccionan automáticamente `bit248`, `bit349` o `bit429` según la memoria disponible, lo que permite ejecutar el modelo en hardware Apple Silicon.
- Servicio de alta fidelidad en 2x RTX PRO 6000 (192 GB): el manifiesto `bit414` (166,86 GB, KL 0,04622) o `bit429` (174,83 GB, KL 0,04394) reducen la divergencia frente al BF16 a menos de 0,05, adecuado para tareas sensibles a la calidad.
- Investigación en cuantización: el repositorio publica manifiestos base adicionales (`bit201-k4sh`, `bit227-opt`, `bit233-k3down`, `bit248-opt`, `k3-k4sh`, `k4-k6sh`, etc.) con métricas KL, útiles para estudiar el impacto de distintas combinaciones de bits en expertos enrutados y compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio sí publica métricas de fidelidad de la cuantización (divergencia KL frente al BF16 de referencia):

| Manifiesto | Tier denso | Huella (`tesserax size`) | KL 32x2048 | KL 64x2048 | Hardware objetivo |
|---|---|---:|---:|---:|---|
| `bit201` | K4 (`dense/`) | 84,02 GB (86,04 GB) | 0,25288 | - | 1x RTX PRO 6000 (96 GB) |
| `bit248` | MXFP8 (`dense/mxfp8/`) | 103,40 GB (105,38 GB) | 0,16886 | 0,16505 | Mac Studio 128 GB / 1x DGX Spark |
| `bit300` | K4 (`dense/`) | 121,68 GB (123,70 GB) | 0,10275 | - | 128+ GB unificada / 2x GPU |
| `bit349` | MXFP8 (`dense/mxfp8/`) | 142,10 GB (144,07 GB) | 0,06992 | - | 2x RTX PRO 6000 (192 GB) / Mac 256 GB |
| `bit414` | MXFP8 (`dense/mxfp8/`) | 166,86 GB (168,84 GB) | 0,04622 | 0,04774 | 2x RTX PRO 6000 (192 GB) |
| `bit429` | BF16 (`dense/bf16/`) | 174,83 GB (176,80 GB) | 0,04394 | 0,04313 | 2x DGX Spark (256 GB) / Mac 256+ GB |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 84,02 GB (`bit201`) y 174,83 GB (`bit429`) de pesos, más la caché KV. La caché KV puede configurarse en FP8 (`fp8` KV) o INT4 (`int4-kv`) según la receta.
- GPU recomendadas: 1x RTX PRO 6000 (96 GB) para `bit201`; 2x RTX PRO 6000 (192 GB) para `bit349`, `bit414` y `bit429`; 1x DGX Spark (128 GB) para `bit248`; 2x DGX Spark (256 GB) para `bit429`.
- Hardware Apple: Mac Studio de 128, 256 o 512 GB con selección automática de manifiesto (`bit248`, `bit349`, `bit429`).
- Cabe en GPU de consumo: no disponible. Los manifiestos más pequeños (84 GB) superan la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB).
- Opciones de despliegue: Tessera (`tesserax`) mediante las recetas de kindlingai/recipes (`glm-5.3-flash-exlr8-tessera-1x-rtx-pro-6000`, `2x-rtx-pro-6000`, `1x-spark`, `2x-spark`, `1x-mac-studio`). Existe una receta heredada para vLLM (`glm-5.3-flash-exlr8-gx10`) que requiere fijar la etiqueta `v0.1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El repositorio remite a los README de cada receta, que incluyen cifras de throughput medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash (exlr8, este repo) | 320B totales / 18B activos | 1M | MIT | Hugging Face, motor Tessera | Cuantización selectiva con KL publicado por tier |
| zai-org/GLM-5.3-Flash-BF16 | 320B totales / 18B activos | 1M | no disponible en la información | Hugging Face | Modelo base en BF16; requiere mucha más memoria |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: incluso el tier más fiel (`bit429`) presenta una KL de 0,04394 frente al BF16, y el tier más ligero (`bit201`) alcanza 0,25288. Para tareas sensibles a la calidad conviene usar los tiers altos.
- El repositorio `main` omite `index-slices/`, por lo que los usuarios del motor heredado `gr8` deben fijar `@v0.2.1` o `@v0.2-gr8`; los usuarios de vLLM heredado deben fijar `@v0.1`. No fijar la revisión puede romper el despliegue.
- Los repositorios de staging anteriores (`kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh` y `kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5`) están deprecados y consolidados en este repositorio.
- El tamaño del repositorio (1219,1 GB) incluye todos los manifiestos y tiers; las recetas descargan solo los shards necesarios para el tier elegido.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de la licencia MIT más allá de las condiciones estándar de atribución.
- La torre de visión se mantiene en BF16 y no se cuantiza, por lo que su huella de memoria no se reduce con los tiers.
- El soporte de tool calling, agentes y modo de razonamiento extendido no está documentado en la información disponible; deben validarse antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Recetas de despliegue: https://github.com/kindlingai/recipes
- Motor Tessera: https://github.com/kindlingai/tessera
