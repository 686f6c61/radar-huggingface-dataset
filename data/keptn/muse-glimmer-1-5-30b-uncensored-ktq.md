# keptn/muse-glimmer-1.5-30b-uncensored-ktq

## Resumen

Muse-Glimmer-1.5-30B-Uncensored (KTQ-v1 for Radiance) es una compilación cuantizada del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario keptn y orientada al motor de inferencia Radiance sobre GPU AMD RDNA 4 (gfx1201). El modelo base es un transformer multimodal de 30.000 millones de parámetros y 50 capas con torre de visión y vídeo en BF16, pensado para tareas image-text-to-text y despliegue local en hardware AMD.

La contribución de esta ficha no es un modelo nuevo, sino un conjunto de builds cuantizados en formato KTQ-v1 (Knapsack Trellis Quant, variante EXL3-V3 `mad`) con precisión mixta, que van desde 32,50 GiB hasta 20,60 GiB. Cada contenedor `.rad` conserva la torre de visión y vídeo completa en BF16, el `token_embd` en BF16, una plantilla de chat compatible con Radiance y un drafter especulativo DFlash-2 en TCQ de 4 bits.

La relevancia actual radica en que permite ejecutar un modelo multimodal de 30B en una o dos GPU de consumo profesional de 32 GiB (R9700) con ventanas de contexto muy grandes (hasta 1.048.576 tokens según la configuración de ejemplo) y con degradación de calidad medible y acotada (Delta KLD de +0,00086 en el tier superior frente a +0,02090 en el más agresivo).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y vídeo de 50 capas; cuantización KTQ-v1 (EXL3-V3 `mad`) de precisión mixta |
| Parámetros totales | 30B (según el nombre del modelo base; no se detalla el desglose) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración TP1 de ejemplo (depende de la VRAM disponible para KV cache) |
| Tipos de cuantización | KTQ-v1 (EXL3-V3), INT8 `a8g128` en activaciones selectivas, `i8` g128 en proyecciones MLP, BF16 en torre de visión/vídeo, `token_embd` y LM head (o `i8head`), TCQ 4-bit para el drafter DFlash-2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance), con checksums en SHA256SUMS y recetas por tier en `recipes/` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros y 50 capas, con torre de visión y vídeo independiente que se mantiene íntegramente en BF16 en todos los builds. La cuantización KTQ-v1 emplea precisión mixta: proyecciones del tronco en KTQ-v1, proyecciones MLP rotadas en `i8` (g128), activaciones INT8 `a8g128` en proyecciones seleccionadas del tronco, y BF16 en las 52 proyecciones `attn_output` y en las 11 capas `ffn_down` de mayor curtosis (L0..7, 23, 32, 43). El tier `h750-iq8r` combina 54 proyecciones MLP rotadas en `i8`, 122 en BF16 y 188 en KTQ-v1.

La revisión 2.1 introduce aceleración selectiva de prefill con `a8g128` (64 entradas `ktq.act.*`), que según el autor incrementa el throughput de prefill entre un +42% y un +51% en TP1 (+36% a +43% en TP2) para prompts de 2K a 64K, con un desplazamiento de Delta KLD en wikitext-2 de +0,00010 a +0,00017. También incorpora un drafter especulativo DFlash-2 en TCQ de 4 bits (1,22 GiB menos en disco) y tiers híbridos `h750-iq8r` / `h750-iq8r-i8head` que sustituyen a `h709` / `h709-i8head`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagen y vídeo mediante torre de visión/vídeo de 50 capas en BF16.
- Decodificación especulativa mediante drafter DFlash-2 incluido en cada contenedor.
- Plantilla de chat embebida compatible con Radiance.
- Modo "uncensored": el modelo base está orientado a reducir rechazos, según el nombre y los tags.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente multimodal local en estación de trabajo AMD: con un tier `m555` (25,58 GiB) o `m485` (23,53 GiB) en una R9700 de 32 GiB, se puede servir un chatbot que acepta imágenes y texto con KV cache de 256K-500K+ tokens, útil para análisis de documentos largos con figuras.
- Análisis de vídeo y documentos extensos: la torre de visión/vídeo en BF16 y el contexto de hasta 1.048.576 tokens permiten procesar grabaciones o dossiers completos en una sola pasada, algo inviable con modelos de contexto corto.
- Despliegue en clústeres de 2x o 4x R9700 con TP2/TP4: el tier `h750-iq8r` (32,50 GiB, BF16 LM head) ofrece la máxima fidelidad (Delta KLD +0,00086, Top-1 98,83% en wikitext-2) para tareas donde la precisión es crítica, como generación asistida en producción.
- Inferencia con latencia reducida mediante decodificación especulativa: el drafter DFlash-2 en TCQ 4-bit acelera la generación autoregresiva en todos los tiers, adecuado para aplicaciones interactivas.
- Investigación en cuantización y evaluación de degradación: los 9 tiers con métricas públicas de wikitext-2 (Top-1, Delta KLD, PPL) permiten estudiar el compromiso precisión/VRAM de forma reproducible.
- Aplicaciones de contenido sin filtros: el carácter "uncensored" del modelo base lo hace adecuado para investigación creativa o generación de contenido que otros modelos rechazan, con las advertencias legales correspondientes.
- Servicio de inferencia en entornos con VRAM limitada: los tiers `m415` (21,48 GiB) y `m385` (20,60 GiB) caben en GPU de 24 GiB en TP1 o en 2x16 GiB en TP2, a costa de mayor Delta KLD (>0,01).

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización sobre wikitext-2 (no benchmarks de tareas como MMLU o HumanEval):

| Tier | Tamaño | wikitext-2 Top-1 | Delta KLD vs BF16 | Delta Top-1 vs BF16 | wikitext-2 PPL |
|---|---:|---:|---:|---:|---:|
| h750-iq8r | 32,50 GiB | 98,83% | +0,00086 | -1,17 pp | 7,8555 |
| h750-iq8r-i8head | 31,27 GiB | 98,81% | +0,00088 | -1,19 pp | 7,8560 |
| h665 | 30,03 GiB | 98,72% | +0,00101 | -1,28 pp | 7,8592 |
| h665-i8head | 28,80 GiB | 98,71% | +0,00102 | -1,29 pp | 7,8598 |
| m595 | 26,75 GiB | 98,19% | +0,00180 | -1,81 pp | 7,8621 |
| m555 | 25,58 GiB | 97,93% | +0,00278 | -2,07 pp | 7,8684 |
| m485 | 23,53 GiB | 97,02% | +0,00593 | -2,98 pp | 7,8898 |
| m415 | 21,48 GiB | 95,37% | +0,01405 | -4,63 pp | 7,9089 |
| m385 | 20,60 GiB | 94,27% | +0,02090 | -5,73 pp | 7,9504 |

Datos de throughput publicados por el autor: la política `a8g128` selectiva incrementa el prefill entre +42% y +51% en TP1 y entre +36% y +43% en TP2 en prompts de 2K a 64K sobre `m555` a 230 W; `h750-iq8r` es entre +3,7% y +4,1% más rápido en prefill TP2 (8K/16K/64K) que el retirado `h709`. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 20,60 GiB (`m385`) y 32,50 GiB (`h750-iq8r`) para los pesos; la KV cache añade consumo adicional (los tiers TP1 con KV `i8` permiten 256K-500K+ tokens de contexto).
- GPU recomendadas: AMD RDNA 4 `gfx1201`, en concreto Radeon R9700 de 32 GiB; configuraciones TP1 (1x32 GiB), TP2 (2x32 GiB o 2x16 GiB) y TP4 (4x32 GiB).
- Cabe en consumer GPU: sí, en una R9700 de 32 GiB con `m555` o `m485` (visión y embeddings en RAM) o en 2x16 GiB en TP2; los tiers `m415`/`m385` caben en 24 GiB.
- Opciones de despliegue: exclusivamente el motor Radiance (`stilldeadcode/radiance:2.12.0` o superior) con el plugin `keptn42/radiance-ktq >= ktq-2.12.0-r0.7.5`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` y KTQ-v1 son específicos de Radiance.
- Latencia y throughput: no se publican cifras absolutas de tokens/s, solo incrementos relativos de prefill (+42% a +51% en TP1 con `a8g128`, medidos en `m555` a 230 W).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (KTQ-v1, esta ficha) | 30B | Hasta 1.048.576 tokens (config. TP1) | KTQ-v1 `.rad`, 20,60-32,50 GiB | Apache 2.0 | Hugging Face, 390 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | No disponible | Pesos originales (no especificado) | Apache 2.0 | Hugging Face |
| Stock IQ8R (referencia citada por el autor) | 30B | No disponible | IQ8R, 35,30 GiB | No disponible | No disponible |
| Tier retirado `h709` (referencia citada por el autor) | 30B | No disponible | KTQ-v1, 35,30 GiB (aprox.) | Apache 2.0 | Retirado |

El autor indica que `h750-iq8r` (32,50 GiB) logra un Delta KLD en wikitext-2 un 14,8% menor que el Stock IQ8R (35,30 GiB) siendo 2,80 GiB más pequeño. No se dispone de comparativas con modelos de otros fabricantes (Llama, Qwen, Mistral, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: los tiers `m415` y `m385` superan un Delta KLD de 0,01 en wikitext-2 y pierden entre 4,63 y 5,73 puntos de Top-1 frente a BF16.
- El modelo base es "uncensored", lo que implica menor rechazo de solicitudes potencialmente dañinas; requiere controles de contenido propios en producción.
- Dependencia total del ecosistema Radiance y del plugin `keptn42/radiance-ktq`: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, y el hardware debe ser AMD RDNA 4 (`gfx1201`).
- El repositorio ocupa 514 GB, aunque cada tier individual pesa entre 20,60 y 32,50 GiB; es necesario descargar solo el contenedor `.rad` deseado.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 del modelo base se mantiene en la cuantización, pero el modelo base "uncensored" puede tener condiciones de uso adicionales no reflejadas en la model card.
- El contexto máximo de 1.048.576 tokens depende de la VRAM disponible para KV cache; en TP1 con visión en RAM y KV `i8` se recomienda 256K-500K+ tokens como margen seguro.
- La información de benchmarks se limita a métricas de perplejidad en wikitext-2; no hay evaluación de tareas downstream ni de capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin Radiance KTQ (releases): https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración TP1 de ejemplo: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- Configuración TP2/TP4 de ejemplo: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Checksums: https://huggingface.co/keptn/muse-glimmer-1.5-30b-uncensored-ktq/blob/main/SHA256SUMS
- Recetas por tier: https://huggingface.co/keptn/muse-glimmer-1.5-30b-uncensored-ktq/tree/main/recipes
