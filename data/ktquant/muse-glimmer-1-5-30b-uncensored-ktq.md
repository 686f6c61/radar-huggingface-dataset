# ktquant/muse-glimmer-1.5-30b-uncensored-ktq

## Resumen

Muse-Glimmer-1.5-30B-Uncensored en formato KTQ-v1 es una cuantizacion mixta de un modelo multimodal de 30 000 millones de parametros publicada por el usuario `ktquant` el 19 de diciembre de 2026 y actualizada el 23 de diciembre de 2026. Su objetivo es ejecutar el modelo base `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (pipeline `image-text-to-text`, 50 capas con torre de vision y video) en GPUs AMD RDNA 4 (`gfx1201`) mediante el runtime Radiance y el plugin `radiance-ktq`, algo que la cuantizacion mixta KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 en modo `mad`) hace viable frente a alternativas de mayor peso.

La revision 2.1 introduce aceleracion selectiva de prefill con activaciones INT8 `a8g128` en 64 entradas `ktq.act.*`, manteniendo en `f16` las 52 proyecciones `attn_output` y las 11 capas `ffn_down` de mayor curtosis, lo que segun la model card incrementa el throughput de prefill entre un 42 % y un 51 % en TP1 (36-43 % en TP2) para prompts de 2K a 64K con un desplazamiento de Delta KLD en `wikitext-2` de +0.00010 a +0.00017. El repositorio ocupa 514,0 GB y contiene 9 contenedores `.rad` con tamanos de 20,60 GiB a 32,50 GiB, cada uno con plantilla de chat embebida y un drafter especulativo DFlash-2 en TCQ de 4 bits. Acumula 3 613 descargas y 3 likes.

Su relevancia actual es doble: permite inferencia multimodal de contexto muy largo (hasta 1 048 576 tokens configurados en los ejemplos de despliegue) sobre una sola GPU de 32 GiB, y sirve como referencia practica de cuantizacion por niveles con trazas de calidad cuantificadas (Delta KLD y Delta Top-1 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo multimodal de 50 capas con torre de vision y video BF16 y bloque LM transformador cuantizado |
| Parametros totales | 30B (segun el nombre del modelo y del modelo base) |
| Parametros activos | No aplica / no disponible (no se indican parametros activos de tipo MoE) |
| Longitud de contexto | Hasta 1 048 576 tokens en la configuracion de ejemplo TP1 (`max-model-len: 1048576`); la model card menciona headroom de KV de 256K-500K+ |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, formato EXL3-V3 `mad`), `i8` con grupo `g128`, `a8g128` INT8 para activaciones, 4-bit TCQ para el drafter DFlash-2; capas residuales en `f16`/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (runtime Radiance) |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal `image-text-to-text` de 50 capas que incorpora una torre de vision y video completa en BF16 (609 tensores logicos y 809 tensores fuente) junto con embeddings `token_embd` tambien en BF16. Sobre ese tronco, la cuantizacion KTQ-v1 aplica precision mixta: los tiers `h750-iq8r` combinan 54 proyecciones MLP `i8` rotadas con grupo `g128`, 122 proyecciones BF16 y 188 proyecciones KTQ-v1; los tiers `h665`, `m595`, `m555`, `m485`, `m415` y `m385` reducen progresivamente el presupuesto de bits. La revision 2.1 activa `a8g128` en 64 entradas `ktq.act.*` (proyecciones de tronco no criticas) y mantiene en `f16` las 52 proyecciones `attn_output` y 11 capas `ffn_down` de alta curtosis (`L0..7, 23, 32, 43`), decision medida en pruebas A/B sobre hardware `m555` con un consumo de 230 W y presupuesto de relleno de 2K a 64K.

No se documentan en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni los detalles del ajuste "uncensored" realizado por `OpenUncensored`. La innovacion tecnica destacable de esta publicacion es la optimizacion de cuantizacion: decodificacion especulativa con drafter DFlash-2 cuantizado en 4 bits TCQ (1,22 GiB menos en disco, verificado en TP1, TP2 y TP4) y politicas de precision por capa basadas en curtosis y en la sensibilidad medida de los pesos.

## Capacidades

- Generacion y comprension de texto e imagenes (pipeline `image-text-to-text`), con torre de vision y video activa en todos los contenedores.
- Capacidad de video en el prompt, segun la model card (torre de vision y video).
- Razonamiento multimodal y conversaciones multi-turno con ventanas de contexto de hasta 1 048 576 tokens.
- Soporte de chat mediante plantilla Radiance embebida en cada contenedor `.rad`.
- Decodificacion especulativa nativa con el drafter DFlash-2 incluido en el paquete.
- Despliegue tensor-parallel TP1, TP2 y TP4 (hasta 4x32 GiB).
- Tono "uncensored" heredado del modelo base, sin filtros de contenido integrados documentados.
- Tool calling, function calling y comportamiento agente: no documentados en la informacion disponible.

## Casos de uso

- Analisis de documentos tecnicos con imagenes: el modelo combina la torre de vision BF16 con un contexto de hasta 1 048 576 tokens, lo que permite procesar informes con diagramas, tablas e ilustraciones y razonar sobre varios documentos en una sola pasada.
- Revision de video en preproduccion: la torre de video permite describir planos, detectar elementos visuales y generar resumenes estructurados de material grabado con prompts de decenas de miles de tokens.
- Generacion de codigo asistida por capturas: el modelo puede recibir una pantalla de error o una interfaz y producir parches o explicaciones, con despliegue en una R9700 de 32 GiB con el tier `m555`.
- Asistencia en tareas de moderacion o redaccion sin restricciones: el ajuste "uncensored" resulta adecuado para investigacion creativa, redaccion de ficcion o generacion de escenarios adveros en entornos controlados, aunque exige supervision humana.
- Inferencia local en estaciones de trabajo AMD: con `m415` (21,48 GiB) o `m385` (20,60 GiB) cabe en una GPU de 24-32 GiB o en 2x16 GiB en TP2, permitiendo chat multimodal sin GPU NVIDIA.
- Servicio de chat multimodal con baja huella de VRAM: colocando embeddings y torre de vision en RAM (`embedding-placement: ram`, `vision-tower-placement: ram`) el tier `m485` o `m555` deja margen de KV muy amplio para sesiones concurrentes (`max-num-seqs: 8` en el ejemplo).
- Evaluacion comparativa de cuantizaciones: los 9 tiers con Delta KLD y Delta Top-1 frente a BF16 sirven para calibrar el compromiso calidad/memoria en pipelines de investigacion sobre cuantizacion trellis.
- Despliegue en cluster de 4 GPU: los tiers `h750-iq8r` y `h750-iq8r-i8head` en TP4 ofrecen la mayor fidelidad (Delta KLD +0.00086/+0.00088) para tareas sensibles a la precision.

## Benchmarks y rendimiento

Los datos de calidad disponibles son mediciones internas del autor sobre la perdida frente a BF16, no benchmarks estandar como MMLU o HumanEval:

| Tier | Tamano | wikitext-2 Top-1 | Delta KLD vs BF16 | Delta Top-1 vs BF16 | wikitext-2 PPL |
|---|---:|---:|---:|---:|---:|
| h750-iq8r | 32,50 GiB | 98,83 % | +0,00086 | -1,17 pp | 7,8555 |
| h750-iq8r-i8head | 31,27 GiB | 98,81 % | +0,00088 | -1,19 pp | 7,8560 |
| h665 | 30,03 GiB | 98,72 % | +0,00101 | -1,28 pp | 7,8592 |
| h665-i8head | 28,80 GiB | 98,71 % | +0,00102 | -1,29 pp | 7,8598 |
| m595 | 26,75 GiB | 98,19 % | +0,00180 | -1,81 pp | 7,8621 |
| m555 | 25,58 GiB | 97,93 % | +0,00278 | -2,07 pp | 7,8684 |
| m485 | 23,53 GiB | 97,02 % | +0,00593 | -2,98 pp | 7,8898 |
| m415 | 21,48 GiB | 95,37 % | +0,01405 | -4,63 pp | 7,9089 |
| m385 | 20,60 GiB | 94,27 % | +0,02090 | -5,73 pp | 7,9504 |

Ademas, la model card reporta que `h750-iq8r` obtiene un Delta KLD un 14,8 % inferior al `IQ8R` stock de 35,30 GiB, con 2,80 GiB menos, y que ejecuta el prefill entre un 3,7 % y un 4,1 % mas rapido en TP2 (8K/16K/64K) que el retirado `h709`. El cambio de activaciones `a8g128` eleva el throughput de prefill entre un 42 % y un 51 % en TP1 y entre un 36 % y un 43 % en TP2. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros.

## Requisitos de hardware

- GPU objetivo: AMD RDNA 4 (`gfx1201`), concretamente Radeon AI Pro R9700 o equivalentes de 32 GiB; el autor cita la R9700 de forma explicita.
- VRAM por configuracion: TP1 sobre una GPU de 32 GiB con `m555` (25,58 GiB) o `m485` (23,53 GiB) y embeddings/torre de vision en RAM; TP2 o TP4 sobre 2x/4x 32 GiB con `h750-iq8r` (16,99 GiB por tarjeta en TP2 con vision en VRAM); TP2 sobre 2x16 GiB con los tiers compactos.
- Tiers ultracompactos: `m415` (21,48 GiB) y `m385` (20,60 GiB) para una GPU de 24-32 GiB en TP1 o 2x16 GiB en TP2, con penalizacion de calidad superior a 0,01 de Delta KLD.
- No hay soporte documentado para GPU NVIDIA (CUDA) ni para GGUF/llama.cpp/Ollama/TGI/vLLM; el runtime requerido es Radiance `stilldeadcode/radiance:2.12.0` o superior con el plugin `keptn42/radiance-ktq >= ktq-2.12.0-r0.7.5`.
- Configuracion YAML de referencia disponible para TP1 (`museglimmer-1.5-30b-tp1.yaml`) y TP2/TP4 (`museglimmer-1.5-30b-tp2.yaml`), con `kv-cache-dtype: i8` en TP1 y `bf16` en TP2/TP4, `max-model-len: 1048576` y `max-num-seqs: 8`.
- Latencia y throughput absolutos: no disponibles; solo se publican incrementos relativos de prefill (+42 %/+51 % en TP1 y +36 %/+43 % en TP2) medidos a 230 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Runtime |
|---|---|---|---|---|---|
| ktquant/muse-glimmer-1.5-30b-uncensored-ktq (este) | 30B | Hasta 1 048 576 tokens en configuracion TP1 | Delta KLD +0,00086 en `h750-iq8r` | Apache 2.0 | Radiance + `radiance-ktq` sobre AMD RDNA 4 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (modelo base) | 30B | No disponible | Referencia BF16 | Apache 2.0 | No disponible |
| IQ8R stock mencionado en la model card | No disponible | No disponible | Delta KLD comparativamente un 14,8 % superior a `h750-iq8r` con 35,30 GiB | No disponible | No disponible |
| Tier retirado `h709` | No disponible | No disponible | Prefill TP2 entre un 3,7 % y un 4,1 % mas lento que `h750-iq8r` | Apache 2.0 | Radiance |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (multimodales cuantizados para RDNA 4).

## Limitaciones y advertencias

- El ajuste "uncensored" reduce o elimina los filtros de contenido del modelo base: no es adecuado para aplicaciones de cara al publico sin moderacion adicional y puede generar contenido sensible.
- Riesgo de alucinacion no caracterizado: no se publican evaluaciones de veracidad, solo metricas de perplejidad y KL en `wikitext-2`.
- La calidad cae de forma apreciable en los tiers compactos: `m415` y `m385` superan 0,01 de Delta KLD y pierden entre 4,63 y 5,73 puntos porcentuales de Top-1 frente a BF16.
- Compatibilidad hardware restringida: requiere GPU AMD RDNA 4 con el runtime Radiance; no hay pesos GGUF ni soporte CUDA documentado, lo que limita su portabilidad.
- Dependencia de versiones concretas del runtime (`radiance:2.12.0` y plugin `ktq-2.12.0-r0.7.5` o superior): versiones anteriores pueden fallar o no cargar los contenedores.
- Tamano de repositorio de 514,0 GB: el almacenamiento en disco para descargar todos los tiers es significativo.
- Idiomas soportados no documentados: no hay garantia de rendimiento multilingue fuera del ingles sin evaluacion propia.
- Metodologia de medicion de calidad muy acotada (solo `wikitext-2`); no se han publicado evaluaciones en tareas de razonamiento, codigo o vision.
- La licencia Apache 2.0 aplica al paquete publicado, pero conviene verificar las condiciones del modelo base y de los pesos derivados antes de uso comercial.
- La model card no documenta datos de entrenamiento ni procesos de alineacion (RLHF/DPO), por lo que no se pueden evaluar sesgos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ktquant/muse-glimmer-1.5-30b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin `radiance-ktq` (releases): https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplo YAML TP1: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- Ejemplo YAML TP2/TP4: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Sumas de verificacion (en el repositorio): `SHA256SUMS` y carpeta `recipes/`
