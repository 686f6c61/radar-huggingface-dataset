# keptn/muse-glimmer-1.5-30b-uncensored-ktq

## Resumen
Muse-Glimmer-1.5-30B-Uncensored en formato KTQ-v1 es una cuantización mixta de precisión del modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, elaborada por KTQuant (Hero y keptn42) para el runtime Radiance sobre GPU AMD RDNA 4 (gfx1201). El modelo base, de 30 000 millones de parámetros y capacidad image-text-to-text, se redistribuye en siete niveles de compromiso entre tamaño y fidelidad, con pasos fraccionarios de 1/8 bpp mediante trellis y EXL3-V3, pensados para caber en tarjetas de 16 a 32 GiB de VRAM.

Cada contenedor conserva intactos los 609 tensores BF16 de las torres de visión y vídeo, el token_embd y las 104 proyecciones GQA attn_k/attn_v, e incluye el drafter especulativo oficial DFlash-2 en TCQ de 4 bits (1,94 GiB). La revisión 2.2 introduce un knapsack real-KL de pasos 1/8 sobre las 260 proyecciones del tronco y cabeceras LM trellis con padding, lo que reduce la VRAM por tarjeta en configuraciones TP2/TP4.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de 30 B con contexto de hasta 1 M tokens en hardware AMD consumer y profesional (24-32 GiB), manteniendo una Delta KLD frente a BF16 inferior a 0,003 en los niveles principales y con decodificación especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención GQA; el modelo base conserva torres de visión y vídeo en BF16 |
| Parametros totales | 30 B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1 M tokens en BF16 KV (tier h750-iq8r, 2x 32 GiB TP2); ~245K BF16 / ~475K i8 en m595; ~205K BF16 en m545 con 24 GiB |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`, pasos fraccionarios de 1/8 bpp), TCQ 4-bit para el drafter DFlash-2, BF16 selectivo en torres de visión/vídeo, embeddings y proyecciones K/V |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` para Radiance (formato propietario del runtime; no safetensors ni GGUF) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer multimodal de 30 B con atención GQA, capaz de procesar texto e imágenes (pipeline image-text-to-text) y con torres específicas de visión y vídeo. La cuantización KTQ-v1 aplica precisión mixta mediante un algoritmo de knapsack guiado por KL real sobre las 260 proyecciones del tronco, con pasos fraccionarios de 1/8 bpp y cuantización trellis EXL3-V3 en variante `mad`. Se mantienen en BF16 los 609 tensores de las torres de visión y vídeo, el token_embd y las 104 proyecciones GQA attn_k/attn_v; además, `attn_output`, las 11 capas superiores de ffn_down y `output.weight` usan activaciones f16 con cuantización selectiva a8g128 (variante `arm5`).

La revisión 2.2 incorpora cabeceras LM trellis con padding (`rows=natural`), fragmentadas sin all_gather y con un peso de 0,86-1,10 GiB, lo que reduce a la mitad la VRAM de cabecera por tarjeta en TP2/TP4. El paquete incluye el drafter especulativo DFlash-2 en TCQ de 4 bits (1,94 GiB) para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades
- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Procesamiento de vídeo mediante las torres de visión y vídeo conservadas en BF16.
- Razonamiento con modo thinking conmutable (verificado en los gates `thinking_on_off`).
- Tool calling / function calling (verificado en el gate `tool_call`).
- Recuperación en contexto largo: supera la prueba needle a 32K tokens (gate `needle_32k`).
- Decodificación especulativa integrada mediante el drafter DFlash-2 en 4-bit TCQ.
- Capacidad multilingüe: no disponible.
- Variante "uncensored" del modelo base, sin filtros de contenido estándar según la denominación del autor.

## Casos de uso
- Asistencia multimodal en local sobre GPU AMD: el modelo acepta imágenes y texto y puede desplegarse en una RDNA 4 de 32 GiB con el tier m595 en i8 KV, cubriendo consultas sobre capturas, documentos escaneados o diagramas sin depender de servicios en la nube.
- Análisis de vídeo con contexto largo: las torres de vídeo en BF16 permiten describir o resumir secuencias, y la ventana de hasta 1 M tokens en el tier h750 permite mantener transcripciones y fotogramas referenciados en una misma conversación.
- Agentes con tool calling: el soporte verificado de función calling y modo thinking conmutable permite construir agentes que consulten APIs o ejecuten acciones multi-paso con trazas de razonamiento activables.
- RAG sobre corpus extensos: con ~245K-475K tokens de contexto en el tier m595 sobre 32 GiB, se pueden introducir manuales o expedientes completos y hacer preguntas con recuperación needle verificada a 32K.
- Generación asistida por decodificación especulativa en servidores TP2: el drafter DFlash-2 integrado permite alcanzar del orden de 168-171 tok/s en configuraciones 2x 24-32 GiB, adecuado para chat interactivo con varios usuarios.
- Evaluación de cuantizaciones y despliegue en producción con control de VRAM: los siete tiers con Delta KLD y PPL medidos permiten elegir el punto de la curva tamaño/calidad según la tarjeta disponible (16, 24 o 32 GiB).
- Investigación sobre modelos sin censura: la variante uncensored resulta útil para estudiar comportamientos del modelo en dominios sensibles sin rechazos, siempre con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento
Los datos publicados corresponden a una evaluación de fidelidad de cuantización sobre `wikitext-2-raw-v1` (488 fragmentos, 287 883 posiciones, top-512 + cola, KV en BF16, 0 tokens especulativos, referencia BF16 con PPL 7,8566). Todos los tiers superaron 6/6 gates en TP2 en vivo (`system_role`, `thinking_on_off`, `vision_dual_png`, `tool_call`, `needle_32k`, 0 errores RAD_E_).

| Tier | Tamano | Delta KLD vs BF16 | Top-1 | Delta Top-1 | PPL wikitext-2 | Value Score |
|---|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 55,46 GiB | +0,00000 | 100,00% | +0,00 pp | 7,8566 | - |
| h750-iq8r | 31,31 GiB | +0,00083 | 98,84% | -1,16 pp | 7,8558 | 9,84 |
| m650 | 28,38 GiB | +0,00104 | 98,69% | -1,31 pp | 7,8570 | 10,50 |
| m595 | 26,68 GiB | +0,00148 | 98,45% | -1,55 pp | 7,8594 | 10,60 |
| m545 | 25,25 GiB | +0,00230 | 98,07% | -1,93 pp | 7,8677 | 10,45 |
| m470 | 22,99 GiB | +0,00523 | 97,17% | -2,83 pp | 7,8804 | 9,92 |
| m405 | 21,02 GiB | +0,01160 | 95,68% | -4,32 pp | 7,9056 | 9,21 |
| m335 | 18,99 GiB | +0,02783 | 93,22% | -6,78 pp | 7,9907 | 8,19 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 18,99 GiB (tier m335, con DFlash-2 y visión en RAM) y 31,31 GiB (tier h750-iq8r); la referencia BF16 ocupa 55,46 GiB.
- GPU recomendadas: hardware AMD RDNA 4 (`gfx1201`) con ROCm, en configuraciones de 1x 16 GiB, 1x 24 GiB, 1x 32 GiB o múltiples tarjetas en TP2/TP4.
- Cabe en GPU consumer de gama alta con 16, 24 o 32 GiB: m335 y m405 en 16 GiB (con matices: m405 sin DFlash-2, m335 con embeddings/visión en RAM); m545 y m470 en 24 GiB; m595, m650 y h750 en 32 GiB o en TP2.
- Opciones de despliegue: runtime Radiance `stilldeadcode/radiance:2.13.0` o superior con el plugin `ktquant/radiance-ktq` (mínimo `ktq-2.13.0-r0.7.8` para la cabecera LM trellis con padding). No hay soporte GGUF, llama.cpp, vLLM, Ollama ni TGI documentado para estos pesos `.rad`.
- Latencia y throughput estimados: ~168-171 tok/s en TP2 (tier m595, 2x 24-32 GiB) con decodificación especulativa DFlash-2; la variante `rows=natural` reduce a la mitad la VRAM de cabecera por tarjeta en TP2/TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (base, BF16) | 30 B | hasta 1 M (según datos del paquete KTQ) | BF16, 55,46 GiB | Apache 2.0 | Hugging Face (OpenUncensored) |
| KTQ-v1 m595 (esta ficha) | 30 B | ~245K BF16 / ~475K i8 KV en 32 GiB | KTQ-v1, 26,68 GiB | Apache 2.0 | Hugging Face (keptn), solo Radiance |
| KTQ-v1 m335 | 30 B | limitado, con embed/visión en RAM | KTQ-v1, 18,99 GiB | Apache 2.0 | Hugging Face (keptn), solo Radiance |
| Otras cuantizaciones GGUF/EXL2 del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas de terceros comparables (mismo tamaño o tarea) en la documentación consultada.

## Limitaciones y advertencias
- Dependencia exclusiva del runtime Radiance y del plugin ktquant en hardware AMD RDNA 4; no es ejecutable con llama.cpp, vLLM, Ollama ni sistemas NVIDIA/CUDA según la documentación.
- Repositorio de 701,5 GB: contiene siete contenedores `.rad` más recetas y sumas de control; descargar solo el tier deseado.
- La naturaleza "uncensored" implica ausencia de filtros de seguridad estándar: riesgo de generar contenido dañino o ilegal; se recomienda moderación externa en producción.
- Riesgo de alucinación inherente a un modelo de 30 B multimodal, no medido en benchmarks estándar publicados.
- Degradación medible en tiers bajos: m335 pierde 6,78 pp de top-1 y aumenta la KLD en más de 33 veces respecto a h750-iq8r.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Necesidad de versiones mínimas del runtime y plugin (`ktq-2.13.0-r0.7.8`) para la cabecera LM trellis; versiones anteriores pueden fallar.
- Los modos con visión o embeddings en RAM (m335, m545 en 24 GiB, m650 en 1x 32 GiB) pueden introducir latencia adicional en prefill multimodal.
- Restricciones de licencia Apache 2.0: permite uso comercial con atribución y avisos, pero el base procede de una variante sin censura cuyos datos de entrenamiento no están documentados.

## Enlaces
- Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Radiance (runtime): https://codeberg.org/StillDeadcode/radiance
- Releases del plugin ktquant/radiance-ktq: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML TP1: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- YAML TP2/TP4: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
