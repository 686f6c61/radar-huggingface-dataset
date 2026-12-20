# GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM

## Resumen

Muse-Glimmer-1.5-30B-INT4-vLLM es un checkpoint cuantizado a INT4 de un modelo multimodal de 30.000 millones de parámetros derivado de Meta's Muse Glimmer 1.5 30B (licencia Apache-2.0), publicado por el usuario GuilhermeCBR. No es un lanzamiento oficial de Meta: se trata de una reconstrucción comunitaria que reordena los códigos y offsets de 4 bits del checkpoint INT4 original (entrenado con quantization-aware training) para que vLLM pueda servirlo con sus propios kernels Marlin en GPU Ampere (RTX 3090), en lugar de requerir un lector personalizado.

El modelo es de tipo image-text-to-text, con torre de visión y un drafter asociado para decodificación especulativa. Ocupa 15,51 GiB en disco, frente a los 55,46 GiB del BF16 original, y mantiene una calidad muy cercana a la del modelo sin cuantizar: un 93,79 % de acuerdo top-1 con BF16 en el conjunto "assistant", con un cambio de perplejidad de -2,6 % en ese mismo conjunto. Su relevancia radica en que permite ejecutar un modelo multimodal de 30B con contexto de hasta 1 millón de tokens en dos RTX 3090 con PCIe 3.0 y sin NVLink, algo que el BF16 no puede hacer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y drafter para decodificación especulativa; detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.000.000 de tokens (medido con 1M de contexto en las pruebas de velocidad) |
| Tipos de cuantizacion | INT4 en pesos (códigos y offsets de 4 bits de Meta sin modificar), activaciones de 16 bits; KV cache FP8 en las capas globales |
| Idiomas soportados | no disponible (las evaluaciones cubren inglés, texto general y portugués de Brasil, PT-BR) |
| Licencia | Apache-2.0 (con la política de uso de Meta, USAGE_POLICY.md) |
| Formato de pesos | safetensors (compressed-tensors), empaquetado para vLLM |

## Arquitectura y entrenamiento

El checkpoint deriva del Muse Glimmer 1.5 30B de Meta, un modelo multimodal image-text-to-text entrenado con quantization-aware training en INT4. La reconstrucción comunitaria no reentrena ni recalibra los pesos: conserva los códigos y offsets de 4 bits del checkpoint INT4 oficial y los reorganiza para que vLLM los sirva con sus kernels Marlin (texto, torre de visión y drafter). Una diferencia relevante es que este build ejecuta activaciones de 16 bits, mientras que Meta entrenó el modelo con activaciones INT8; según el autor, el impacto medido frente a la fórmula del proveedor es marginal.

El modelo incluye una torre de visión (verificada con 24 imágenes, con 21/24 aciertos tanto en 2 como en 4 tarjetas) y un drafter de 1,67 GiB (Muse-Glimmer-1.5-30B-INT4-assistant-vLLM) que permite decodificación especulativa con siete tokens de borrador, alcanzando 1,78 tokens por paso. Las mediciones de calidad se hicieron offline contra BF16 sobre 48 secuencias retenidas de 4.096 tokens, midiendo acuerdo top-1, cambio de perplejidad y divergencia KL. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Razonamiento matemático: el modelo base obtiene 0,9750 en GSM8K (1.319 preguntas); este checkpoint no tiene esa métrica medida.
- Generación de código: evaluado en el conjunto "code" con un cambio de perplejidad de -0,4 % frente a BF16 (no significativo).
- Conversación multi-turno: etiqueta "conversational" en el repositorio.
- Contexto muy largo: hasta 1 millón de tokens, con KV cache FP8 en las capas globales.
- Decodificación especulativa: soportada mediante el drafter INT4-assistant-vLLM (1,78 tokens por paso).
- Capacidades multilingües: evaluado en inglés y portugués de Brasil (PT-BR); no hay lista oficial de idiomas.
- Tool calling y uso de agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite mantener el historial completo de un cliente y documentación de producto en la misma ventana sin truncar.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información en flujos internos.
- Generación de código en producción: con 333 tok/s en código sobre dos RTX 3090, es viable para autocompletado y revisión de código en pipelines de CI/CD, aunque no hay datos publicados de tool calling.
- Razonamiento matemático asistido: el modelo base alcanza 0,9750 en GSM8K; este checkpoint, con calidad casi idéntica a BF16, sirve para resolver problemas aritméticos de varios pasos en entornos con GPU consumer.
- Despliegue en infraestructura Ampere existente: al usar kernels Marlin de vLLM, permite servir un modelo de 30B en RTX 3090 (dos tarjetas para texto, cuatro con visión), evitando migrar a Blackwell.
- Investigación sobre cuantización: el repositorio incluye recetas, parches y mediciones detalladas (top-1, perplejidad, KL, throughput) que lo convierten en una referencia para estudiar el impacto de INT4 frente a BF16.
- Procesamiento de contexto largo: con 3,23M tokens de KV pool en dos tarjetas, es adecuado para resumen de corpus extensos o análisis de repositorios completos.

## Benchmarks y rendimiento

Calidad medida offline contra BF16 sobre 48 secuencias retenidas de 4.096 tokens:

| Metrica | BF16 (original) | Meta NVFP4 (weight-only) | Meta INT4 (formula del proveedor) | Este checkpoint |
|---|---:|---:|---:|---:|
| Tamano | 55,46 GiB | 16,21 GiB | 14,92 GiB | 15,51 GiB |
| Top-1 vs BF16: assistant / text / PT-BR | 100 % | 94,19 % / 92,17 % / 91,59 % | 93,76 % / 90,13 % / 89,74 % | 93,79 % / 90,21 % / 89,85 % |
| Perplejidad vs BF16: assistant / text / PT-BR / code | 0 | +5,4 % / +2,2 % / +3,8 % / +1,7 % | -2,6 % / +2,6 % / +2,0 % / -0,3 % (ns) | -2,6 % / +2,7 % / +2,1 % / -0,4 % (ns) |
| KL vs BF16: assistant / text / PT-BR | 0 | 0,0769 / 0,0492 / 0,0738 | 0,0720 / 0,0677 / 0,0867 | 0,0720 / 0,0683 / 0,0877 |
| GSM8K (1.319 preguntas) | 0,9750 | n/m | 0,9727 (plugin comunitario) | no medido |

Rendimiento en dos RTX 3090 (PCIe 3.0, sin NVLink, contexto 1M, siete tokens de borrador, KV cache FP8 en capas globales, temperatura 1,0, top_p 0,95, top_k 64):

| Metrica | Meta INT4 | Este checkpoint |
|---|---:|---:|
| KV pool | 3,38M | 3,23M |
| Prosa / código (tok/s) | 79 / 324 | 95 / 333 |
| Total tok/s a 1 / 4 / 8 / 16 peticiones | 77 / 171 / 257 / 258 | 81 / 206 / 252 / 269 |
| Vision check (24 imágenes) | n/m | 21/24 (2 y 4 tarjetas) |
| Cuatro tarjetas con visión: KV pool | n/m | 7,75M |

Las diferencias inferiores al 10 % no se consideran resueltas según el autor.

## Requisitos de hardware

- VRAM estimada: 15,51 GiB de pesos en disco; en dos RTX 3090 (24 GB cada una) cabe con margen para el KV pool de 3,23M tokens. En cuatro tarjetas con visión, el KV pool llega a 7,75M tokens.
- GPU recomendadas: RTX 3090 (objetivo principal del build, kernels Marlin en Ampere). No se sirve nativamente en Blackwell con NVFP4; el BF16 original no cabe en dos RTX 3090.
- Cabe en GPU consumer: sí, en dos RTX 3090; no hay datos de una sola tarjeta.
- Opciones de despliegue: vLLM con kernels Marlin (diseño específico de este checkpoint); llama.cpp, Ollama y TGI no están documentados.
- Latencia y throughput: 95 tok/s en prosa y 333 tok/s en código con dos RTX 3090; 82-83 tok/s en prosa y 203 tok/s en código con cuatro RTX 3090; 1,78 tokens por paso con el drafter.

## Comparativa con modelos similares

| Modelo | GiB | Top-1 vs BF16 (assistant / text / PT-BR) | Perplejidad vs BF16 (assistant) | GSM8K | 2× RTX 3090 (prosa / código, tok/s) | Licencia |
|---|---:|---|---|---:|---|---|
| Meta BF16 | 55,46 | 100 % | 0 | 0,9750 | no cabe | Apache-2.0 |
| Meta INT4 | 14,92 | 93,76 % / 90,13 % / 89,74 % | -2,6 % | 0,9727 (plugin) | 79 / 324 | Apache-2.0 |
| Este checkpoint | 15,51 | 93,79 % / 90,21 % / 89,85 % | -2,6 % | no medido | 95 / 333 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W4 | 16,99 | 95,14 % / 92,67 % / 92,45 % | +0,6 % | 0,9727 (2 tarjetas) | 99 / 277 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W8 | 29,39 | 98,93 % / 98,68 % / 98,50 % | +0,1 % (ns) | 0,9750 | no medido | Apache-2.0 |

Frente a Meta INT4, este checkpoint mejora el throughput en prosa (95 frente a 79 tok/s) y código (333 frente a 324 tok/s) con calidad prácticamente idéntica. Frente a W4, sacrifica algo de calidad (93,79 % frente a 95,14 % top-1) a cambio de mayor velocidad en código y menor tamaño. W8 se acerca más a BF16 pero ocupa 29,39 GiB y no cabe en dos RTX 3090.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Meta; es un build comunitario sin afiliación ni respaldo de Meta. Aplica la política de uso de Meta (USAGE_POLICY.md) además de Apache-2.0.
- Ejecuta activaciones de 16 bits mientras el modelo se entrenó con activaciones INT8; el autor mide impacto marginal, pero es una desviación respecto al entrenamiento.
- GSM8K no está medido en este checkpoint; la cifra de 0,9727 corresponde al plugin comunitario sobre Meta INT4.
- El acuerdo top-1 con BF16 es del 93,79 % en el conjunto assistant, lo que implica un 6,21 % de discrepancias en el siguiente token más probable.
- La torre de visión acierta 21 de 24 imágenes en las pruebas del autor; no hay evaluación de visión más amplia.
- No hay lista oficial de idiomas soportados; las evaluaciones cubren inglés y portugués de Brasil.
- No hay datos sobre sesgos, riesgo de alucinación, tool calling ni comportamiento en agentes.
- Las mediciones de velocidad se hicieron en un único host con PCIe 3.0 y sin NVLink; diferencias inferiores al 10 % no se consideran resueltas.
- El recuento de parámetros no está verificado; el tamaño de 30B proviene del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Repositorio con código, parches, recetas y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- BF16 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Build híbrido: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Build W4: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Build W4W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Build W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Build W8: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Drafter: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
