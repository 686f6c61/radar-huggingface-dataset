# BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-2p5bpw-mcg

## Resumen

Muse-Glimmer-1.5-30B-EXL3-2p5bpw-mcg es una cuantización de precisión mixta en formato EXL3 (2,504 bits por peso de media ponderada) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario BobClawblaw. El checkpoint ocupa 15,94 GiB repartidos en 5 shards de safetensors, frente a los 65,5 GiB del modelo base en BF16, lo que supone una reducción de 4,1x y permite ejecutar un modelo de 30.000 millones de parámetros en Apple Silicon con kernels nativos de Metal 4 NAX.

La cuantización protege las proyecciones sensibles a 3,0 bpw (todas las proyecciones de atención Q/K/V/Gate/O de las 52 capas, mlp.down_proj y las capas de borde L00–L02 y L50–L51) y comprime a 2,0 bpw las proyecciones mlp.gate_proj y mlp.up_proj de las capas interiores L03–L49. Las embeddings, lm_head, todas las RMSNorm y el encoder de visión ViT-G/14 de 50 capas se conservan en BF16. El modelo mantiene la ventana de contexto nativa de 1.048.576 tokens del base y soporta decodificación especulativa DFlash-2 con el drafter oficial Muse-Glimmer-1.5-30B-assistant.

Este lanzamiento es relevante porque demuestra que un modelo multimodal de 30B con contexto de un millón de tokens puede servirse en un único equipo Apple Silicon a velocidades de 138,9 tok/s (con decodificación especulativa) y 1.435–1.527 tok/s de prefill, con una precisión medida de 49/50 en GSM8K y 47/57 en MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (52 capas de atención + encoder de visión ViT-G/14 de 50 capas) |
| Parametros totales | 30B (modelo base); 8.556.819.456 parámetros de pesos en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens nativos (3:1 sliding-2048 RoPE theta=500K / full NoPE gated attention) |
| Tipos de cuantizacion | EXL3 2,5 bpw (mcg codebook), mixta: 3,0 bpw en QKVG/O/down/edge, 2,0 bpw en gate/up interiores; BF16 en embeddings, lm_head, norms y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, librería tensorfold) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 52 capas con atención híbrida: combinación 3:1 de atención deslizante de 2048 tokens con RoPE theta=500K y atención completa NoPE con gating, lo que permite alcanzar 1.048.576 tokens de contexto nativo. Incluye una torre de visión ViT-G/14 de 50 capas con adaptador y proyección, preservada íntegramente en BF16 en esta cuantización. El modelo base fue entrenado por meta-models con licencia Apache-2.0; no se dispone de detalles sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO.

La cuantización se realizó capa por capa con el cuantizador TensorFold EXL3 v3 Metal 4 (Viterbi exacto de 16 bits en TG-SRAM, per_group_g=true, block_actorder=true, intra_tile_weights=true, QEP alpha=0,25, damp=0,05) sobre 131.072 tokens de datos de calibración agentic (128 secuencias de 1.024 tokens) en 75 minutos en una Apple M5 Ultra. El SNR medio de reconstrucción es de 14,29 dB global (14,95–15,76 dB en capas de 3 bpw, 10,17–10,20 dB en gate/up interiores de 2 bpw). La asignación mixta con vectores suh compartidos bit a bit permite a TensorFold ejecutar kernels Metal 4 NAX fusionados QKVG (k3) y Gate+Up (k2/k3). Soporta decodificación especulativa DFlash-2 con 0-ULP bit-exact usando el drafter oficial meta-models/Muse-Glimmer-1.5-30B-assistant.

## Capacidades

- Generación de texto y razonamiento en modo normal y modo thinking (etiquetas think).
- Razonamiento matemático: 49/50 en GSM8K-50 (98,0%).
- Conocimiento general: 47/57 en MMLU-57 (82,5%).
- Razonamiento lógico: 10/10 tanto con thinking desactivado como activado.
- Capacidad multimodal imagen-texto: pipeline image-text-to-text con torre ViT-G/14 en BF16; soporte de visión y vídeo.
- Soporte de PDF e imágenes en el servidor (vision-pdf, vision-image-tokens 4096, hasta 4 imágenes).
- Contexto largo de 1.048.576 tokens, adecuado para tareas agentic multi-turno.
- Decodificación especulativa DFlash-2 con el drafter oficial, con 0/64 discrepancias en verificación.
- Soporte de tool calling y function calling: no disponible explícitamente en la información, aunque el modelo se describe como agentic en la calibración.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, manteniendo el historial completo de la conversación sin truncamiento y sirviendo a 138,9 tok/s en Apple Silicon con decodificación especulativa.
- Generación de código en producción: con 155,0 tok/s en dominio code y 225,3 tok/s en salida estructurada, es adecuado para autocompletado y generación de código en pipelines de desarrollo; el soporte de salida estructurada facilita la integración con herramientas.
- Análisis de documentos largos y PDF: la capacidad vision-pdf con hasta 4 imágenes y 4096 tokens de visión por imagen permite procesar informes, contratos o artículos científicos con tablas y figuras, aprovechando el contexto de un millón de tokens.
- Agentes autónomos multi-paso: el modelo se validó en un escenario agentic Hermes de 12K a 22K tokens con 1.393,0 tok/s de prefill en frío y 89,6% de acierto en caché caliente, con un total de 20,0 s, lo que lo hace viable para flujos de agente con múltiples llamadas a herramientas.
- Asistente de razonamiento matemático: con 49/50 en GSM8K-50 y modo thinking, puede resolver problemas aritméticos y explicar el razonamiento paso a paso en entornos educativos o de análisis financiero.
- Procesamiento de imagen y vídeo en local: la torre ViT-G/14 en BF16 y la velocidad de 88,3 tok/s en visión permiten clasificación, descripción y respuesta a preguntas sobre imágenes en un equipo Apple Silicon sin depender de la nube.
- Despliegue en Apple Silicon para privacidad de datos: al ejecutarse íntegramente en Metal 4 NAX con TensorFold, es adecuado para entornos donde los datos no pueden salir del dispositivo, como sanidad o banca.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| GSM8K-50 | 49/50 (98,0%) |
| MMLU-57 | 47/57 (82,5%) |
| Logic (off / thinking) | 10/10 / 10/10 |
| Vision | 6/6 |
| Story | 2/2 |
| Velocidad standalone (M5 Ultra) | 50,5 tok/s sin drafter; 155,5 tok/s con Q4 NAX DFlash-2 (3,08x, 20,4 ms verify, 0/64 mismatches) |
| Velocidad servida (M5 Ultra + DFlash-2) | 138,9 tok/s media 4 dominios (225,3 estructurado, 155,0 código, 90,7 prosa, 4/4 EXACT); 97,3 tok/s GSM8K; 88,3 tok/s Vision; 94,3 tok/s Logic |
| Prefill en frío (4K→35K tok) | 1.435–1.527 tok/s estable vía Metal 4 NAX FlashAttention |
| Agentic Hermes (12K→22K tok) | PASS; 1.393,0 tok/s prefill turno 1; 89,6% caché caliente; 20,0 s total |
| SNR de reconstrucción | 14,29 dB global (14,95–15,76 dB en 3 bpw; 10,17–10,20 dB en 2 bpw interiores) |

No se han publicado resultados de benchmarks de modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco estimado: 15,94 GiB para el checkpoint cuantizado (5 shards de safetensors), frente a 65,5 GiB en BF16. En Apple Silicon unificada, el modelo necesita al menos ~16 GiB de memoria unificada para pesos, más overhead de contexto y caché (la receta usa 16 GiB de prompt-cache).
- GPU recomendadas: Apple M5 Ultra (validado con 50,5 tok/s sin drafter y 155,5 tok/s con DFlash-2). El modelo está diseñado específicamente para Metal 4 NAX en Apple Silicon; no hay datos de rendimiento en GPUs NVIDIA.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con memoria unificada suficiente (M5 Ultra). No hay datos para RTX 4090 u otras GPU consumer NVIDIA.
- Opciones de despliegue: TensorFold (tensorfold-native serve) con soporte de Metal 4 NAX, decodificación especulativa DFlash-2, visión, PDF y caché de prompt; receta llave en mano en cantkow/muse-glimmer-15-30b-exl3-m5-ultra. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.435–1.527 tok/s en 4K–35K tokens; decodificación de 50,5 tok/s sin drafter y 155,5 tok/s con DFlash-2; 138,9 tok/s servido en media de 4 dominios; 20,4 ms de verificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-2p5bpw-mcg (este) | 30B | 1.048.576 | 15,94 GiB | Apache-2.0 | 14,29 dB SNR; 49/50 GSM8K; 47/57 MMLU; Apple Silicon Metal 4 |
| Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg | 30B | 1.048.576 | 17,39 GiB | Apache-2.0 | 15,62 dB SNR; 49/50 GSM8K; sibling del mismo autor |
| Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg | 30B | 1.048.576 | 20,32 GiB | Apache-2.0 | 21,45 dB SNR; 50/57 MMLU; sibling del mismo autor |
| Muse-Glimmer-1.5-30B (BF16) | 30B | 1.048.576 | 65,5 GiB | Apache-2.0 | Modelo base sin cuantizar |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para Apple Silicon con Metal 4 NAX y la librería TensorFold; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- La cuantización a 2,0 bpw en las proyecciones gate/up interiores reduce el SNR a 10,17–10,20 dB, lo que puede degradar la calidad en tareas sensibles frente al modelo base o a la versión de 4 bpw.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de tasas de alucinación en la información disponible.
- Los idiomas soportados no están disponibles en la información del Hub; no se puede confirmar el rendimiento multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base meta-models/Muse-Glimmer-1.5-30B y del drafter oficial.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente (creado el 2026-12-19) sin validación comunitaria amplia.
- El número de parámetros de pesos en metadatos del Hub (8.556.819.456) no coincide con los 30B nominales del nombre del modelo; conviene verificar la configuración real antes de producción.
- El rendimiento medido corresponde a una M5 Ultra con configuración específica (contexto 1.048.576, paralelo 2, prompt-cache 16 GiB); en hardware inferior los números pueden degradarse significativamente.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-2p5bpw-mcg
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Sibling 4.0 bpw: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg
- Sibling 3.0 bpw: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg
- Receta Apple Silicon: https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/muse-glimmer-metal-exl3
- Ledger de benchmarks: https://recipes.c21r.com/target/muse-glimmer-15-30b-exl3-2p5bpw-mcg-m5/20261219-070027-quick/
- Página de la receta: https://recipes.c21r.com/recipe/muse-glimmer-15-30b-exl3-m5-ultra/
