# keptn/muse-glimmer-1.5-30b-ktq

## Resumen

`keptn/muse-glimmer-1.5-30b-ktq` es una familia de cuantizaciones mixtas de precisión (KTQ-v1, *Knapsack Trellis Quant*, formato EXL3-V3 `mad`) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `keptn` para el motor de inferencia Radiance sobre GPU AMD RDNA 4 (`gfx1201`). No es un modelo entrenado desde cero, sino un conjunto de contenedores `.rad` optimizados que preservan la torre de visión y vídeo completa en BF16 de 50 capas, el `token_embd` en BF16 y una plantilla de chat compatible con Radiance, e incorporan el *drafter* especulativo oficial DFlash-2 cuantizado en TCQ de 4 bits.

La relevancia de esta publicación es de infraestructura: ofrece nueve niveles de compresión (de 32,50 GiB a 20,60 GiB) con métricas explícitas de degradación frente a BF16 (`Delta KLD` y `Delta Top-1` sobre `wikitext-2`), lo que permite elegir un compromiso concreto entre precisión y huella de VRAM para despliegues en una o varias Radeon R9700 de 32 GiB. La revisión 2.1 añade aceleración selectiva de *prefill* con activaciones INT8 `a8g128` en 64 entradas `ktq.act.*`, con un incremento medido de throughput de prefill del +42 % al +51 % en TP1 y del +36 % al +43 % en TP2 sobre prompts de 2K a 64K, a cambio de un desplazamiento de `Delta KLD` de +0,00010 a +0,00017.

El repositorio ocupa 817,4 GB en total (suma de todos los contenedores y artefactos) y acumula 6.770 descargas. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y vídeo de 50 capas en BF16; decodificación especulativa con drafter DFlash-2 |
| Parametros totales | 30B (según el nombre del modelo base; no se detalla el desglose por componente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (`max-model-len: 1048576` en los YAML de ejemplo) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`), mezcla de capas BF16, INT8 `a8g128` (`i8`, grupo 128), `i8` rotado para proyecciones MLP, TCQ 4 bits para el drafter; KV cache en `i8` o `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (formato propietario del motor Radiance); el drafter DFlash-2 va embebido en el contenedor |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros orientado a tareas `image-text-to-text`, con una torre de visión y vídeo de 50 capas que en estos builds se mantiene íntegramente en BF16 (609 tensores lógicos, 809 tensores de origen). La cuantización no actúa sobre esa torre ni sobre `token_embd`: el truncado se aplica al tronco del modelo de lenguaje mediante una asignación mixta de precisión por capa. En el nivel `h750-iq8r` se combinan 54 proyecciones MLP rotadas en `i8` (grupo 128), 121 proyecciones en BF16 y 189 proyecciones del tronco en KTQ-v1; las 52 proyecciones `attn_output` y las 11 capas `ffn_down` de mayor curtosis (L0..7, 23, 32, 43) se mantienen en `f16` por su sensibilidad.

La innovación técnica principal es la política selectiva de activaciones `a8g128`: 64 entradas `ktq.act.*` activan INT8 en proyecciones benignas del tronco KTQ-v1 mientras las proyecciones de salida de atención permanecen en `f16`. El paquete incluye además el drafter especulativo DFlash-2 en TCQ de 4 bits, que reduce 1,22 GiB en disco y está verificado en TP1, TP2 y TP4. No se dispone de datos sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Comprensión de vídeo, dada la torre de visión y vídeo de 50 capas conservada en BF16.
- Contexto largo de hasta 1.048.576 tokens, con presupuesto de KV configurable (`i8` en TP1, `bf16` en TP2/TP4).
- Decodificación especulativa integrada mediante el drafter DFlash-2, con `num-speculative-tokens: auto`.
- Servido concurrente por lotes (`max-num-seqs: 8`, `max-num-batched-tokens: 2048` en los ejemplos).
- Plantilla de chat compatible con Radiance embebida en cada contenedor.
- Soporte de *tool calling*, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue multimodal en un único acelerador de 32 GiB: con los niveles `m555` (25,58 GiB) o `m485` (23,53 GiB) en TP1, colocando la torre de visión y los embeddings en RAM, se obtiene un presupuesto de KV superior a 256K-500K tokens para conversaciones largas con imágenes.
- Servicio de contexto de 1M tokens en dos R9700: los niveles `h750-iq8r` (32,50 GiB) y `h750-iq8r-i8head` (31,27 GiB) en TP2 con KV en `bf16` permiten `max-model-len: 1048576` con la torre de visión en VRAM, adecuado para análisis de documentos extensos o vídeo de larga duración.
- Evaluación de calidad frente a precisión: la tabla de niveles publica `Delta KLD` y `Delta Top-1` frente a BF16, lo que permite fijar un umbral de degradación aceptable (por ejemplo, `Delta KLD < 0,001` con `h665`) antes de elegir el contenedor.
- Inferencia de bajo VRAM en 24 GiB: los niveles `m415` (21,48 GiB) y `m385` (20,60 GiB) caben en una tarjeta de 24-32 GiB en TP1 o en 2x16 GiB en TP2, a costa de un `Delta KLD` superior a 0,01, aceptable en tareas de clasificación o resumen donde no se requiere fidelidad fina.
- Aceleración de prefill en cargas de prompt largo: la política `a8g128` de la revisión 2.1 aporta +42 % a +51 % de throughput de prefill en TP1 sobre prompts de 2K a 64K, útil en pipelines de análisis de documentos por lotes.
- Ajuste de rendimiento con decodificación especulativa: el drafter DFlash-2 embebido en TCQ de 4 bits permite activar `num-speculative-tokens: auto` sin descargar artefactos adicionales ni consumir VRAM extra significativa (1,22 GiB menos en disco que la versión sin cuantizar).
- Reproducibilidad de despliegue: cada nivel incluye receta en `recipes/` y sumas SHA-256 en `SHA256SUMS`, lo que facilita fijar versiones exactas en entornos de producción.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización frente a BF16 sobre `wikitext-2`, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Nivel | Tamano | wikitext-2 Top-1 | Delta KLD vs BF16 | Delta Top-1 vs BF16 | wikitext-2 PPL |
|---|---:|---:|---:|---:|---:|
| `h750-iq8r` | 32,50 GiB | 98,89 % | +0,00080 | -1,11 pp | 7,7893 |
| `h750-iq8r-i8head` | 31,27 GiB | 98,87 % | +0,00081 | -1,13 pp | 7,7898 |
| `h665` | 30,03 GiB | 98,76 % | +0,00094 | -1,24 pp | 7,7907 |
| `h665-i8head` | 28,80 GiB | 98,75 % | +0,00096 | -1,25 pp | 7,7911 |
| `m595` | 26,75 GiB | 98,34 % | +0,00170 | -1,66 pp | 7,7976 |
| `m555` | 25,58 GiB | 97,96 % | +0,00264 | -2,04 pp | 7,8009 |
| `m485` | 23,53 GiB | 97,03 % | +0,00579 | -2,97 pp | 7,8173 |
| `m415` | 21,48 GiB | 95,49 % | +0,01370 | -4,51 pp | 7,8556 |
| `m385` | 20,60 GiB | 94,53 % | +0,02034 | -5,47 pp | 7,8933 |

Datos adicionales de rendimiento publicados: `h750-iq8r` (32,50 GiB) presenta un `Delta KLD` un 15,4 % inferior al de Stock IQ8R de 35,29 GiB, con 2,79 GiB menos, y es entre un 3,7 % y un 4,1 % más rápido en prefill TP2 sobre 8K/16K/64K que el retirado `h709`. La aceleración `a8g128` se midió en una configuración `m555` a 230 W.

## Requisitos de hardware

- VRAM para pesos: de 20,60 GiB (`m385`) a 32,50 GiB (`h750-iq8r`) según el nivel elegido.
- GPU objetivo: AMD Radeon R9700 de 32 GiB (RDNA 4, `gfx1201`). Configuraciones soportadas: 1x32 GiB en TP1, 2x32 GiB en TP2 y 4x32 GiB en TP4; también 2x16 GiB en TP2 para los niveles `m555`, `m485`, `m415` y `m385`.
- En TP2 con `h750-iq8r`, el reparto es de 16,99 GiB por tarjeta con la torre de visión en VRAM; con `h750-iq8r-i8head`, 16,38 GiB por tarjeta.
- En TP1, la torre de visión y los embeddings se colocan en RAM (`vision-tower-placement: ram`, `embedding-placement: ram`), lo que libera VRAM para la caché KV.
- Caché KV: `i8` en TP1 y `bf16` en TP2/TP4; con `m555` o `m485` en TP1 se alcanza un presupuesto de 256K-500K+ tokens.
- Motor de despliegue: exclusivamente Radiance (`stilldeadcode/radiance:2.12.0` o superior) con el plugin `keptn42/radiance-ktq >= ktq-2.12.0-r0.7.5`. No se ofrecen formatos GGUF, safetensors ni soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo las variaciones relativas de prefill citadas en la sección anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/muse-glimmer-1.5-30b-ktq` | 30B | 1.048.576 tokens | `Delta KLD` de +0,00080 a +0,02034 frente a BF16 en `wikitext-2`; Top-1 del 94,53 % al 98,89 % | Apache 2.0 | Solo formato `.rad` para Radiance en AMD RDNA 4 |
| `meta-models/Muse-Glimmer-1.5-30B` (referencia BF16) | 30B | no disponible | Línea base de la comparación anterior | Apache 2.0 | Repositorio del modelo base |
| Stock IQ8R (35,29 GiB) | 30B | no disponible | `Delta KLD` un 15,4 % superior a `h750-iq8r` | no disponible | Cuantización previa del mismo ecosistema |

No se dispone de datos sobre alternativas de otros proveedores para comparar parámetros, contexto y rendimiento en la misma categoría.

## Limitaciones y advertencias

- El formato `.rad` es propietario de Radiance y solo funciona en GPU AMD RDNA 4 (`gfx1201`); no hay pesos en safetensors ni GGUF, por lo que el modelo no es portable a CUDA ni a otros motores sin reconvertir.
- Requiere versiones mínimas concretas del motor (`stilldeadcode/radiance:2.12.0`) y del plugin (`ktq-2.12.0-r0.7.5`); versiones anteriores no cargan los contenedores.
- Los niveles `m415` y `m385` superan un `Delta KLD` de 0,01 frente a BF16 y pierden entre 4,51 y 5,47 puntos de Top-1, lo que el propio autor marca como zona de degradación apreciable.
- La cuantización no cubre la torre de visión y vídeo ni `token_embd`, que permanecen en BF16; esto implica un suelo de VRAM o de RAM que no se reduce al bajar de nivel.
- No hay información sobre sesgos, tasas de alucinación, cobertura idiomática ni evaluación en tareas de razonamiento o código; las únicas métricas son de perplejidad y KLD sobre `wikitext-2`.
- El tamaño del repositorio (817,4 GB) obliga a descargar solo el contenedor del nivel elegido, no el repositorio completo.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base más allá de la declarada en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-ktq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin Radiance KTQ (releases): https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplo TP1 (1x 32 GiB, KV `i8`): https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- Ejemplo TP2/TP4 (2x/4x 32 GiB, KV `bf16`): https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Sumas de verificación: https://huggingface.co/keptn/muse-glimmer-1.5-30b-ktq/blob/main/SHA256SUMS
- Recetas por nivel: https://huggingface.co/keptn/muse-glimmer-1.5-30b-ktq/tree/main/recipes
