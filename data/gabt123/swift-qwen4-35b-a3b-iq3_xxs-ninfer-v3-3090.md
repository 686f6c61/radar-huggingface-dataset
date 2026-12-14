# Gabt123/Swift-Qwen4-35B-A3B-IQ3_XXS-Ninfer-V3-3090

## Resumen

Swift-Qwen4-35B-A3B-IQ3_XXS-Ninfer-V3-3090 es un artefacto de cuantización en formato `.ninfer` v3 del modelo Swift-Qwen4-35B-A3B, un transformer multimodal de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token. Lo publica el usuario Gabt123 como conversión comunitaria a partir del GGUF de ukisai, y está empaquetado específicamente para el motor de inferencia NInfer-3090 (build sm_86), orientado a GPUs consumer como la RTX 3090.

El modelo combina tres componentes: un núcleo de texto con expertos enrutados, un cabezal de predicción multi-token (MTP, drafter NextN) para decodificación especulativa, y una torre de visión BF16 para entrada image-text-to-text. La cuantización es IQ3_XXS uniforme, importada directamente del GGUF sin recuantizar, lo que preserva los bancos de expertos tal y como los escribió llama.cpp.

Su relevancia es doble: por un lado demuestra que un MoE de 35B con visión puede ejecutarse en hardware de 24 GB (RTX 3090) mediante residencia parcial de expertos en RAM; por otro, es un artefacto de nicho con verificación limitada, ya que el autor no pudo probarlo en silicio sm_86 real y solo validó carga, generación y visión en una GPU sm_120 (RTX PRO 4500 Blackwell).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión + MTP drafter) |
| Parámetros totales | 35B (aproximado por el nombre; no confirmado en la información) |
| Parámetros activos | 3B (aproximado por el nombre; no confirmado en la información) |
| Longitud de contexto | 4.096 tokens configurados en el ejemplo de ejecución (`--max-context 4096`); máximo nativo no disponible |
| Tipos de cuantización | IQ3_XXS (expertos enrutados), Q8_0/Q6_K (atención, GDN, expertos compartidos, MTP), BF16 (visión, norms, routers), FP32 (hyper-connections, conv taps) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (contenedor propietario del motor NInfer) + `.ngram` (tabla PLE separada) |

## Arquitectura y entrenamiento

La arquitectura es un MoE multimodal con expertos enrutados, atención estándar más capas GDN (probablemente gated delta network o similar), expertos compartidos y un drafter MTP NextN para decodificación especulativa. La torre de visión y el merger se almacenan en BF16, mientras que los expertos enrutados conservan los formatos del GGUF original: `ggml_rec_iq3_xxs_iq3_s` (24 objetos), `ggml_rec_iq3_s_iq4_xs` (8), `ggml_rec_iq4_xs_q4_k` (8) y `ggml_rec_q4_k_q4_k` (1). La atención, GDN, expertos compartidos y el drafter MTP usan Q8_0 (191 objetos) y Q6_K (61).

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo RLHF/DPO. El artefacto es una importación, no una recuantización: solo cambia el contenedor, manteniendo los tensores del GGUF de origen verificados por SHA-256. La innovación técnica destacable es el empaquetado para NInfer-3090 con residencia parcial de expertos en RAM host fijada (pinned memory), lo que permite ejecutar el modelo en GPUs de 8 GB o 24 GB sacrificando velocidad.

## Capacidades

- Generación de texto y razonamiento (el tag `reasoning` está presente; se mencionan etiquetas think en la familia Qwen4).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`): la torre de visión procesa PNG; el ejemplo documenta una imagen de 1280 × 480 convertida en 90 tokens en 127 ms.
- Decodificación especulativa mediante drafter MTP NextN (`--spec mtp --draft-tokens 3`).
- Soporte multilingüe limitado a inglés y chino.
- Capacidades de matemáticas básicas verificadas en el ejemplo (`17*23` → "391"; `"4271"` como respuesta a un prompt no especificado).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Inferencia local en RTX 3090 con residencia parcial: el artefacto está diseñado para GPUs de 24 GB, donde el conjunto de expertos no cabe completo en VRAM y se usa `--partial-ram-residency --expert-cache-mib N`, permitiendo ejecutar un MoE de 35B en hardware consumer.
- Procesamiento de documentos con imagen: la torre de visión permite extraer información de capturas, diagramas o formularios; el ejemplo de 1280 × 480 en 90 tokens y 127 ms indica latencia aceptable para OCR asistido o VQA por lotes pequeños.
- Generación de texto con decodificación especulativa: activando `--spec mtp --draft-tokens 3` se reduce la latencia de generación en entornos con un solo usuario, adecuado para asistentes interactivos de baja concurrencia.
- Prototipado de pipelines multimodales en chino e inglés: el soporte bilingüe permite construir demos de image-text-to-text para mercados asiáticos sin depender de APIs externas.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas para comparar NInfer frente a llama.cpp o vLLM en cargas MoE con visión.
- Investigación sobre cuantización IQ3_XXS en MoE: el artefacto documenta la representación exacta por tipo de tensor, útil para estudiar el impacto de la cuantización mixta en calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se midieron perplejidad, divergencia KL, contexto largo más allá de 4 K, serving por lotes ni drafting DFlash2.

Los únicos datos medidos son de memoria y latencia en una GPU sm_120 (RTX PRO 4500 Blackwell, 32 GB) con el build sm_86:

| Métrica | Valor medido |
|---|---|
| Calentamiento de torre de visión | 3,5 s |
| Motor listo | 24,0 s |
| Pesos en VRAM | 2,86 GiB |
| RAM del contenedor | ≈ 17,5 GiB |
| Imagen 1280 × 480 | 90 tokens en 127 ms (ventana de 130 MiB prestada de 81 frames de expertos) |
| TTFT de petición | 1,7 s |
| Generación de 200 tokens | 2,1 s (TTFT 62 ms) |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 2,86 GiB en el ejemplo medido, pero el conjunto de expertos reside en RAM host fijada (≈ 17,5 GiB de contenedor). En una GPU de 24 GB se recomienda residencia parcial con `--expert-cache-mib`.
- GPU objetivo: RTX 3090 (sm_86), aunque el build también cubre sm_70, sm_80 y sm_89. Verificado únicamente en sm_120 mediante JIT de PTX.
- En GPU consumer: cabe en RTX 3090 (24 GB) con residencia parcial; en tarjetas de 8 GB los expertos no caben y se requiere `--partial-ram-residency` sin `--vision`.
- Despliegue: exclusivamente mediante el motor NInfer-3090 (`ninfer-serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este contenedor.
- Latencia y throughput: TTFT de 62 ms y 200 tokens en 2,1 s en el hardware de prueba; no se midió throughput en 3090 real.
- Requisito de sistema: `ulimit -l unlimited` o `--ulimit memlock=-1` en Docker, porque el conjunto de expertos es memoria fijada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQ3_XXS (este) | 35B totales / 3B activos | 4.096 configurado | Apache-2.0 | `.ninfer` v3 | Hugging Face, motor NInfer |
| ukisai/Swift-Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Hugging Face |
| GSQ-RCO-IQ3_XXS (variante de ukisai) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Hugging Face; rechazada por el conversor NInfer |
| IQ4_XS ThinkingCap (hermano) | 35B totales / 3B activos | no disponible | Apache-2.0 | `.ninfer` | Hugging Face; 3 GB más grande, no arranca con visión en host de 29,6 GiB |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Verificación incompleta: carga, generación y visión se probaron solo en una GPU sm_120 con JIT de PTX; no se midió corrección a nivel SASS ni comportamiento de velocidad, memoria o planificación en RTX 3090 real.
- Sin métricas de calidad: no se midieron perplejidad, divergencia KL, contexto largo más allá de 4 K, serving por lotes ni drafting DFlash2.
- Artefacto comunitario: no está producido, respaldado ni verificado por ukisai; el autor lo ofrece "tal cual", sin garantía.
- Restricción de formato: solo funciona con el motor NInfer-3090; no es portable a llama.cpp, vLLM u otros runtimes.
- La variante GSQ-RCO no es compatible con el conversor (par gate/up IQ2_XXS con down IQ3_S no registrado).
- El volumen `.ngram` debe mantenerse junto al artefacto; `--ngram-volume` se rechaza para este modelo.
- En GPUs de 8 GB la residencia parcial rechaza `--vision`, por lo que se pierde la capacidad multimodal.
- Idiomas limitados a inglés y chino; no se documenta rendimiento en castellano.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero la falta de validación en producción y la ausencia de benchmarks desaconsejan desplegarlo sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Gabt123/Swift-Qwen4-35B-A3B-IQ3_XXS-Ninfer-V3-3090
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
- Paper referenciado (arXiv:2608.07935): https://arxiv.org/abs/2608.07935
- Paper referenciado (arXiv:2611.11901): https://arxiv.org/abs/2611.11901
