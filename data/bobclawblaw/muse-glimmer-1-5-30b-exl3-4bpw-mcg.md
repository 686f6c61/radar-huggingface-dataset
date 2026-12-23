# BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg

## Resumen

Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg es una cuantización de 4.0 bits por peso del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario BobClawblaw bajo el formato propietario EXL3 y la librería `tensorfold`. El checkpoint reduce el peso del modelo base de 65,5 GiB en BF16 a 20,32 GiB repartidos en seis shards de safetensors, manteniendo en BF16 los embeddings, la cabeza de salida, las normalizaciones y todo el codificador visual ViT-G/14 de 50 capas.

El modelo está diseñado específicamente para inferencia nativa sobre Metal 4 NAX en Apple Silicon, con decodificación especulativa bit-exacta (0 ULP) mediante el drafter oficial `Muse-Glimmer-1.5-30B-assistant` y una ventana de contexto nativa de 1.048.576 tokens. La cuantización emplea búsqueda Viterbi exacta en SRAM de grupo de hilos de 16 bits y propagación de error QEP, con vectores de signo Hadamard compartidos entre proyecciones fusionadas.

Su relevancia radica en hacer viable un modelo de 30B multimodal y de contexto de un millón de tokens en hardware de consumo Apple Silicon (M5 Ultra), con velocidades de decodificación especulativa de hasta 177,6 tok/s y prefill frío de 1.412–1.491 tok/s, algo que no es posible con el checkpoint BF16 completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, atención deslizante 3:1 con RoPE theta=500K y atención con compuerta NoPE completa) + codificador visual ViT-G/14 de 50 capas |
| Parametros totales | 10.910.381.056 (según metadatos del Hub; el nombre del modelo indica 30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 4.0 bpw con codebook `mcg` en 416 proyecciones lineales; BF16 en embeddings, lm_head, normas y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 20,32 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atención híbrida: proporción 3:1 entre atención deslizante de ventana 2048 con RoPE theta=500K y atención completa con compuerta NoPE, lo que permite extender el contexto hasta 1.048.576 tokens. Incluye un codificador visual ViT-G/14 de 50 capas con adaptador y proyección, lo que habilita entrada image-text-to-text y vídeo.

Esta versión cuantizada no ha sido reentrenada: los 416 tensores lineales (8 proyecciones por capa × 52 capas) se cuantizaron capa por capa con el cuantizador EXL3 v3 de TensorFold sobre 131.072 tokens de datos de calibración agéntica (64 secuencias de 2.048 tokens). Se aplicó búsqueda Viterbi exacta en SRAM de grupo de hilos de 16 bits, `per_group_g=true`, `block_actorder=true`, `intra_tile_weights=true`, propagación de error QEP con alpha=0,25 y damp=0,05. Los vectores de signo Hadamard (`suh`) son idénticos entre `q_proj`/`k_proj`/`v_proj`/`gate_proj` y entre `mlp.gate_proj`/`mlp.up_proj`, lo que permite ejecutar kernels Metal 4 NAX fusionados de rotación única (`QKVG` y `Gate+Up+SwiGLU+rot_in`). La SNR media de reconstrucción es de 21,45 dB en las 416 matrices (rango 19,54–22,14 dB). No se dispone de información sobre datos de entrenamiento originales, RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional con ventana nativa de 1.048.576 tokens.
- Razonamiento y modo de pensamiento (etiquetas think), con paridad 10/10 en pruebas de lógica tanto con y sin modo thinking.
- Resolución de problemas matemáticos (GSM8K-50: 49/50) y conocimiento general (MMLU-57: 50/57).
- Comprensión de imagen y vídeo mediante la torre ViT-G/14 en BF16, con soporte de PDF e imágenes en el servidor (`--vision-pdf`, `--vision-image-tokens 4096`, `--vision-max-images 4`).
- Decodificación especulativa bit-exacta (0 ULP) con el drafter oficial DFlash-2, con 0/64 discrepancias greedy.
- Servicio de API compatible con OpenAI a través de `tensorfold-native serve`.
- Flujos agénticos de múltiples pasos: la prueba agentic Hermes de 12K a 22K tokens pasa con 1.343,0 tok/s en prefill frío del primer turno y 88,4 % de acierto de caché en caliente.
- Multilingüe: no disponible (los idiomas no están declarados en los metadatos).

## Casos de uso

- Asistente conversacional de contexto largo en Apple Silicon: el modelo puede mantener conversaciones de hasta 1.048.576 tokens con caché de prompt de 16 GiB, adecuado para análisis de documentos extensos o historiales completos de proyecto en un único equipo M5 Ultra.
- Análisis de documentos e imágenes en local: con la torre de visión en BF16 y soporte de PDF e imágenes (hasta 4 imágenes y 4.096 tokens visuales por petición), se puede procesar informes escaneados o capturas junto a texto en un flujo image-text-to-text.
- Agente autónomo con herramientas en producción: la prueba agentic Hermes (12K→22K tokens, 19,6 s totales, 88,4 % de caché en caliente) demuestra viabilidad para bucles de razonamiento multi-paso con tool calling servidos por API OpenAI-compatible.
- Generación de código asistida: la velocidad especulativa de 203,0 tok/s en dominio de código y 344,1 tok/s en salida estructurada permite integrar el modelo en editores o pipelines de CI/CD con baja latencia percibida.
- Evaluación de razonamiento matemático y lógico en investigación: los resultados 10/10 en lógica y 49/50 en GSM8K permiten usar el checkpoint como banco de pruebas reproducible de cuantización EXL3 frente al modelo base BF16.
- Servicio local multi-cliente: con `--parallel 2`, caché de prompt de 16 GiB y `--keep-warm 86400`, se puede exponer el modelo como backend de una aplicación interna en una estación de trabajo Apple Silicon sin depender de la nube.
- Benchmarking de cuantización y decodificación especulativa: la SNR por proyección (19,54–22,14 dB) y la paridad 0 ULP con el drafter oficial permiten estudiar el impacto de EXL3 4 bpw en calidad y velocidad frente al hermano de 3,0 bpw (17,39 GiB, 15,62 dB SNR).

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Lógica (`--plan quick`) | 10/10 sin thinking · 10/10 con thinking |
| MMLU-57 | 50/57 (87,7 %) |
| GSM8K-50 | 49/50 (98,0 %) |
| Visión | 6/6 |
| Velocidad autónoma (M5 Ultra) | 45,8 tok/s sin drafter · 133,6 tok/s con DFlash-2 Q4 NAX (0/64 discrepancias greedy) |
| Velocidad servida (M5 Ultra + DFlash-2) | 177,6 tok/s media especulativa en 4 dominios (203,0 código · 344,1 estructurado · 4/4 EXACT) |
| Prefill frío (4K→35K tokens) | 1.412–1.491 tok/s constante vía Metal 4 NAX FlashAttention |
| Agentic Hermes (12K→22K tokens) | PASS · 1.343,0 tok/s prefill frío turno 1 · 88,4 % caché en caliente · 19,6 s total |
| SNR media de cuantización | 21,45 dB (rango 19,54–22,14 dB) en 416 matrices |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint ocupa 20,32 GiB en disco; en inferencia sobre Apple Silicon se comparte memoria unificada, con caché de prompt configurable (16 GiB en la receta de referencia) y drafter DFlash-2 adicional.
- GPU recomendadas: Apple Silicon con Metal 4 NAX; la receta de referencia está validada en M5 Ultra. No hay datos de rendimiento en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para 20,32 GiB de pesos más caché y drafter; no hay datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `tensorfold-native serve` (API OpenAI-compatible en el puerto 8888) y la receta `cantkow/muse-glimmer-15-30b-exl3-m5-ultra` con `python3 -m mac up`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,8 tok/s sin drafter, 133,6 tok/s con DFlash-2 en modo autónomo, 177,6 tok/s de media especulativa servida, prefill frío de 1.412–1.491 tok/s hasta 35K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg (este) | 10.910.381.056 según Hub (nombre indica 30B) | 1.048.576 | EXL3 4,0 bpw `mcg`, 20,32 GiB | Apache-2.0 | Hugging Face, 66 descargas |
| Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg | no disponible | no disponible | EXL3 3,0 bpw, 17,39 GiB, SNR 15,62 dB | Apache-2.0 | Hugging Face (checkpoint hermano) |
| meta-models/Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | BF16, 65,5 GiB | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (drafter) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización EXL3 y la librería `tensorfold` son específicas de Metal 4 en Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU genérica, lo que restringe el despliegue a hardware Apple.
- El checkpoint tiene 66 descargas y 0 likes, con creación y actualización el 19 de diciembre de 2026; es un artefacto reciente sin validación comunitaria amplia.
- Los metadatos del Hub declaran 10.910.381.056 parámetros de pesos completos, mientras que el nombre del modelo indica 30B; esta discrepancia debe verificarse antes de planificar capacidad de memoria.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe sin evaluarla.
- La SNR media de 21,45 dB implica pérdida de fidelidad frente al BF16 original; los benchmarks publicados (MMLU-57, GSM8K-50) son de muestra pequeña (50–57 ítems) y no sustituyen una evaluación completa.
- La decodificación especulativa bit-exacta depende del drafter oficial `Muse-Glimmer-1.5-30B-assistant` en una revisión concreta; usar otro drafter o revisión puede romper la paridad 0 ULP.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el drafter deben cumplir también sus condiciones; no se detallan restricciones adicionales en la información disponible.
- No hay datos de sesgos, tasas de alucinación ni comportamiento fuera de los dominios evaluados (lógica, MMLU, GSM8K, visión); en producción conviene añadir evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Checkpoint hermano 3,0 bpw: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg
- Receta Apple Silicon: https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/muse-glimmer-metal-exl3
- Registro de benchmarks: https://recipes.c21r.com/target/muse-glimmer-15-30b-exl3-4bpw-mcg-m5/20261219-043337-quick/
- Página de la receta: https://recipes.c21r.com/recipe/muse-glimmer-15-30b-exl3-m5-ultra/
