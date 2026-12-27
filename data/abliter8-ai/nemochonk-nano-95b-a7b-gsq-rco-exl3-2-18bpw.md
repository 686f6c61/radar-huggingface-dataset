# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo mixto de expertos NemoChonk Nano 95B, desarrollado originalmente por Mistral y publicado como `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF`. Se trata de un modelo multimodal texto-imagen con 95.200 millones de parámetros totales, de los cuales aproximadamente 6.700 millones se activan por token, y una ventana de contexto de 1.048.576 tokens.

La cuantización, realizada por abliter8-ai, emplea una tasa mixta media de 2,18 bits por peso guiada por un mapa de sensibilidad GSQ-RCO y por el perfil de enrutamiento de expertos entre dominios. El objetivo es doble: residencia completa en GPU de 32 GiB y residencia parcial con bajo desbordamiento a RAM en GPUs de 24 GiB y 16 GiB, manteniendo los expertos con un mínimo de 2,0 bpw, las proyecciones densas del tronco entre 4,0 y 6,0 bpw y la cabeza de salida (`lm_head`) a 6,0 bpw.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 95B con capacidades multimodales y contexto de un millón de tokens en GPUs de consumo, algo inviable con el checkpoint original en bf16. El repositorio incluye además una cabeza de predicción multi-token (MTP) propia, denominada `s125`, que permite decodificación especulativa sin un segundo modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; 512 expertos enrutados por capa, 10 seleccionados por token más 1 experto compartido; entrada texto e imagen |
| Parámetros totales | 95.200 millones (95,2B) |
| Parámetros activos | Aproximadamente 6.700 millones (6,7B) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | EXL3 mixta GSQ-RCO, 2,18 bpw de media; expertos con mínimo de 2,0 bpw, top 14% (2.007 pares) a 2,5–3,0 bpw, proyecciones densas del tronco a 4,0–6,0 bpw, `lm_head` a 6,0 bpw; codificación EXL3 Hadamard `mul1` trellis + LDLQ |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh (según metadatos de Hugging Face); la model card solo enumera en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | safetensors con EXL3 (ExLlamaV3); 11 archivos grandes, 28,49 GiB en total (30.595.065.836 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 512 expertos enrutados en cada capa experta, de los cuales se seleccionan 10 por token más un experto compartido, lo que da 95,2B de parámetros totales y unos 6,7B activos por token. Acepta texto e imágenes como entrada y soporta una ventana de contexto de 1.048.576 tokens. El checkpoint original de Mistral incluye su propia cabeza de predicción multi-token (MTP) que redacta 3 tokens por adelantado; abliter8-ai ha entrenado además una cabeza MTP propia, `s125`, que redacta hasta 5 tokens y se incluye en el repositorio como `mtp-s125-bf16-overlay.safetensors` (147,04 MiB).

No se dispone en la información proporcionada de detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Respecto a la cuantización, se describe un proceso guiado por un mapa de sensibilidad denso GSQ-RCO y un perfil de enrutamiento entre dominios de 94,85M de selecciones, con codificación EXL3 Hadamard `mul1` trellis y LDLQ. La innovación principal de la cuantización es la asignación no uniforme de bits: se evita colapsar la cabeza de salida del vocabulario de 262.144 tokens (fijada a 6,0 bpw) y se mantienen los expertos por encima de 2,0 bpw, asignando más precisión a los especialistas calientes o sensibles (el 14% superior, que cubre el 36,44% de las lecturas activas de expertos).

## Capacidades

- Generación de texto y razonamiento en conversaciones multifase (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprensión de entradas multimodales: texto e imágenes.
- Ventana de contexto de 1.048.576 tokens, apta para tareas de contexto largo.
- Decodificación especulativa mediante cabeza MTP propia (`s125`, hasta 5 tokens) y, opcionalmente, con el drafter externo DFlash2.
- Capacidades multilingües según los metadatos: en, fr, de, es, pt, it, ja, ko, ru y zh (la model card solo declara en, fr, de, zh).
- Soporte de tool calling / function calling y de agentes: no disponible en la información proporcionada (la card menciona un archivo AGENTS.md para configuración de agentes, pero no detalla la naturaleza del soporte).
- Capacidades especiales adicionales (modo pensamiento, audio, etc.): no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multifase con historial extenso gracias a su ventana de contexto de 1.048.576 tokens, sin truncar el contexto en sesiones largas.
- Procesamiento de documentos con imágenes: al aceptar texto e imagen, resulta adecuado para extraer información de capturas, formularios o figuras dentro de flujos documentales.
- Razonamiento sobre contexto largo en una GPU de consumo: con residencia completa en 32 GiB o residencia parcial en 24/16 GiB, permite ejecutar análisis sobre documentos muy extensos localmente en lugar de en la nube.
- Generación de código asistida en estación de trabajo local: los 6,7B de parámetros activos y la decodificación especulativa con la cabeza MTP `s125` (hasta 5 tokens de borrador) reducen la latencia percibida en entornos interactivos.
- Investigación sobre cuantización extrema: el checkpoint sirve como referencia reproducible para evaluar asignaciones mixtas de bits en MoE a ~2,18 bpw, con comparaciones directas frente a cuantizaciones uniformes como la `sc_2.12bpw` de turboderp.
- Despliegue en entornos con GPUs NVIDIA de 16, 24 o 32 GiB: la asignación de memoria indicada (13,78 GiB de VRAM + 16,95 GiB de RAM en 16 GiB; 21,81 GiB + 8,95 GiB en 24 GiB; 31,00 GiB residentes en 32 GiB) facilita planificar el hardware necesario.
- Lectura de imágenes y texto en entornos AMD: se han registrado pruebas en AMD Radeon 890M (Strix Point, gfx1150) con `gufo 0.44.0 + nemochonk_exl3 v0.1.2`, lo que abre el uso en hardware AMD integrado con desbordamiento a RAM.

## Benchmarks y rendimiento

No se han publicado tablas de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica únicamente que este checkpoint supera a la cuantización uniforme `turboderp sc_2.12bpw` en todas las métricas de calidad mencionadas, sin incluir los valores numéricos en la información proporcionada.

En cuanto a despliegue, se registran 4 ejecuciones en 4 combinaciones de dispositivo y motor:

| Dispositivo | Entorno | Motor |
|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell Workstation Edition | Linux x86_64 | no disponible |
| NVIDIA GeForce RTX 3090 | Ubuntu 26.04 LTS, kernel 7.0.0-28-generic | Strata EXL3 v2 |
| AMD Radeon 890M (Strix Point, gfx1150) | Linux 7.0.0-31-generic | gufo 0.44.0 + nemochonk_exl3 v0.1.2 |
| Cuarto dispositivo | no disponible | no disponible |

No se proporcionan cifras concretas de latencia o throughput.

## Requisitos de hardware

- VRAM objetivo según la model card: 31,00 GiB residentes en GPU de 32 GiB; 21,81 GiB de VRAM + 8,95 GiB de RAM en GPU de 24 GiB; 13,78 GiB de VRAM + 16,95 GiB de RAM en GPU de 16 GiB.
- GPUs NVIDIA recomendadas para esta cuantización: RTX 3090, RTX 4090, RTX 5090, RTX 5080, RTX 5070 Ti, RTX 5060 Ti 16 GB (familias de 16, 24 y 32 GiB). Para GPUs de 40 GiB o más, la card recomienda la variante EXL3-3.02bpw.
- Cabe en GPU de consumo: sí, según los datos de residencia anteriores, con desbordamiento a RAM en los tamaños de 24 y 16 GiB.
- Despliegue: ExLlamaV3 (formato EXL3, librería `exllamav3`); también se reporta funcionamiento en AMD Radeon 890M con gufo 0.44.0 y el módulo nemochonk_exl3 v0.1.2; la card menciona Strata EXL3 v2 como motor en RTX 3090.
- Decodificación especulativa: cabeza MTP propia `s125` (hasta 5 tokens), cabeza MTP original de Mistral (3 tokens) o drafter externo DFlash2, este último opcional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95,2B | ~6,7B | 1.048.576 | EXL3 mixta GSQ-RCO, 2,18 bpw | mistral-5-ecosystem-open-weight-license | Objetivo 16/24/32 GiB; incluye MTP s125 |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw | 95,2B | ~6,7B | 1.048.576 (derivado del base) | EXL3 mixta, 3,02 bpw | mistral-5-ecosystem-open-weight-license | Recomendada para GPUs de 40 GiB o más; precisión activa cercana a 3,5 bits |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (`sc_2.12bpw`) | 95,2B | ~6,7B | no disponible en la información | EXL3 uniforme, 2,12 bpw | no disponible en la información | Referencia de cuantización uniforme; la card afirma que el presente checkpoint la supera en todas las métricas de calidad |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF | 95,2B | ~6,7B | 1.048.576 | bf16 (checkpoint base) | no disponible en la información | Checkpoint base sobre el que se realizó la cuantización |

## Limitaciones y advertencias

- La cuantización a ~2,18 bpw introduce pérdida de precisión inevitable; la propia card advierte de que a 2,1–2,2 bpw la cuantización uniforme ingenua degrada la calidad en la cabeza de salida y en los expertos sub-2-bit, lo que motivó la asignación mixta. No se publican métricas numéricas que cuantifiquen la degradación residual.
- Riesgo de alucinación: no disponible en la información proporcionada; aplica el riesgo habitual de los modelos de lenguaje generativos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: los metadatos de Hugging Face listan 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh), pero la model card de abliter8-ai solo declara en, fr, de y zh. El rendimiento en el resto de idiomas no está verificado en la información disponible.
- Licencia: `mistral-5-ecosystem-open-weight-license` (`license: other`); es necesario revisar el archivo LICENSE.md del repositorio antes de cualquier uso comercial. Las condiciones concretas no se detallan en la información proporcionada.
- Despliegue: requiere ExLlamaV3 o motores compatibles con EXL3 (se reporta gufo en AMD); no es un formato GGUF, por lo que no es directamente compatible con llama.cpp u Ollama en su forma actual.
- En GPUs de 16 y 24 GiB hay desbordamiento a RAM (16,95 GiB y 8,95 GiB respectivamente), con el impacto en latencia que ello implica; la card no cuantifica dicho impacto.
- El recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face.
- Ejecución en AMD Radeon 890M verificada únicamente con `gufo 0.44.0 + nemochonk_exl3 v0.1.2` y kernel Linux 7.0.0-31-generic; otras combinaciones AMD no están documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Checkpoint base (Hugging Face): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (revisión `001e8a39c5a0`)
- Archivo de parámetros del modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- Variante EXL3-3.02bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Drafter DFlash2 (TensorFold): https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- DFlash2 en EXL3 8bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Cuantización de referencia de turboderp: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Repositorio de cuantización y scripts MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Script de entrenamiento de la cabeza MTP s125: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Referencias arXiv citadas en los tags: arXiv:2406.11235, arXiv:2604.18556, arXiv:2605.00649 (títulos no disponibles en la información proporcionada)
