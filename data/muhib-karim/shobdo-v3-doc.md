# muhib-karim/shobdo-v3-doc

## Resumen

Shobdo-Doc-v3 (`muhib-karim/shobdo-v3-doc`) es un adaptador QLoRA de 4 bits NF4 sobre el modelo base `Qwen/Qwen3-VL-4B-Instruct`, orientado a inteligencia documental de Bangladesh. Lo desarrolla el usuario de Hugging Face muhib-karim y cubre tres tareas concretas: OCR de escritura manual bengalí a página completa (conjuntos `BN-HTRd` y `Bongabdo`), extracción de tablas HTML de registros de tierras Khatian/Porcha, y parseo de recetas médicas bangladesíes en JSON anclado al catálogo farmacéutico `shobdo_v3.pharma_bd` (87 marcas DGDA/MedEx) con pautas de dosificación en bengalí hablado.

El modelo se distribuye como adaptador PEFT (no como pesos completos) y requiere cargar el base Qwen3-VL-4B-Instruct en cuantización NF4. El repositorio ocupa 1,1 GB y la versión publicada es `3.0.0-alpha.1`. Su relevancia radica en que aborda un nicho poco cubierto por los VLM generalistas: documentos administrativos y clínicos bangladesíes con escritura manual, donde los modelos base obtienen CER superiores al 70 % y el adaptador reduce el error de forma sustancial en las tareas para las que fue entrenado.

La evaluación publicada muestra una mejora del score compuesto de 0,2408 (base) a 0,8769 (checkpoint 450), con caídas de CER de 45,59 puntos porcentuales en tablas Porcha y un aumento de `brand_f1` de 0,3778 a 1,0000 en recetas médicas cuando se usa un presupuesto de generación de 1200 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre VLM Qwen3-VL-4B-Instruct; transformer multimodal imagen-texto |
| Parámetros totales | No disponible (adaptador sobre un base de 4B; tamaño de repo 1,1 GB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit NF4 (QLoRA) para el adaptador y el base; el repo se publica en safetensors PEFT |
| Idiomas soportados | Bengalí (`bn`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el base `Qwen/Qwen3-VL-4B-Instruct` |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de 4 bits NF4 entrenado sobre `Qwen/Qwen3-VL-4B-Instruct`, un VLM de la familia Qwen3-VL con 4B de parámetros. Al ser un adaptador PEFT, no modifica los pesos del base: se inyecta sobre las capas del transformer multimodal y se carga junto al modelo base en tiempo de inferencia. La versión publicada es `3.0.0-alpha.1`.

Los datos de entrenamiento provienen de tres fuentes declaradas: `Reza2kn/bangla-ocr-double-benchmark` (escritura manual bengalí real), `rifathridoy/bengali-ocr-synthetic` (OCR sintético) y `ai4bharat/sangraha` (corpus multilingüe indio). Además, el autor menciona un generador determinista `shobdo_v3/doc_synth.py` con semillas fijas (`99002` para Porcha y `99001` para recetas) para producir páginas degradadas con cámara. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF o DPO. La selección del mejor checkpoint se hace con una métrica compuesta `_doc_composite_score = 0.40 * brand_f1 + 0.25 * dosage_f1 + 0.25 * cell_f1 + 0.10 * max(0, 1 - htrd_cer / 100)`, y el autor reporta el checkpoint 450 como mejor (0,8769) frente al 547 (0,8618) y al base (0,2408).

## Capacidades

- OCR de escritura manual bengalí a página completa (evaluado sobre `bn_htrd_real_test`).
- Extracción de tablas HTML `<table>` de registros de tierras Khatian/Porcha, con campos como distrito, upazila, mouza, JL no. y khatian no.
- Parseo de recetas médicas bangladesíes a JSON estructurado (`doc_type`, `medicines`, `spoken_bangla`), anclado al catálogo `shobdo_v3.pharma_bd` de 87 marcas DGDA/MedEx.
- Generación de pautas de dosificación en bengalí hablado (por ejemplo, `1+0+1`).
- Comprensión de documentos bilingües inglés-bengalí (marcas como `Napa`, `Sergel`).
- Salida conversacional en pipeline `image-text-to-text`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general fuera de documentos ni audio.

## Casos de uso

- Digitalización de archivos de tierras: el modelo convierte páginas escaneadas de Khatian/Porcha en tablas HTML estructuradas, lo que permite migrar registros catastrales a bases de datos sin transcripción manual. En la evaluación reduce el CER del 46,98 % al 1,23 % y eleva el `cell_f1` de 0,1442 a 0,8569.
- Accesibilidad en recetas médicas: a partir de una foto de receta, el modelo genera un JSON con marcas y pautas y una versión en bengalí hablado para pacientes con baja alfabetización. El autor lo plantea como ayuda de accesibilidad que debe verificar un médico o farmacéutico.
- Automatización de farmacias: integración del JSON de receta con el catálogo `pharma_bd` para conciliar marcas y dosis antes de dispensar, con `brand_f1` de 1,0000 en el mejor checkpoint.
- Preservación de manuscritos: transcripción de documentos históricos bengalíes escritos a mano (conjunto `BN-HTRd`), útil para archivos y bibliotecas que digitalizan fondos manuscritos.
- Extracción de campos administrativos: combinación de OCR y extracción estructurada para formularios y certificados bangladesíes con campos tabulares, usando la salida HTML como paso intermedio a JSON.
- Demo interactiva: el autor publica un Gradio Space (`shobdo-v3-studio`) con dos flujos, "Prescription -> Plain Bangla Voice" y "Porcha OCR", útil para validar el modelo antes de integrarlo en un pipeline propio.
- Evaluación comparativa de OCR bengalí: el adaptador sirve como referencia para medir CER/WER en escritura manual bengalí frente al base Qwen3-VL-4B-Instruct.

## Benchmarks y rendimiento

Resultados publicados por el autor (checkpoint base step 0 frente a mejor checkpoint step 450 y último step 547):

| Split | Métrica | N | Base (step 0) | Step 547 | Step 450 (mejor) | Delta mejor vs base |
|---|---|---|---|---|---|---|
| `bn_htrd_real_test` | CER (menor mejor) | 15 | 79,65 % | 72,48 % | 72,88 % | -6,77 pp |
| `bn_htrd_real_test` | WER (menor mejor) | 15 | 98,27 % | 90,30 % | 91,40 % | -6,87 pp |
| `porcha_table_test` | CER (menor mejor) | 15 | 46,98 % | 1,23 % | 1,39 % | -45,59 pp |
| `porcha_table_test` | WER (menor mejor) | 15 | 118,24 % | pendiente | pendiente | pendiente |
| `porcha_table_test` | HTML `cell_f1` (mayor mejor) | 15 | 0,1442 | 0,8371 | 0,8569 | +0,7127 |
| `bd_prescription_test` | `json_valid_pct` (mayor mejor) | 15 | 40,00 % | 100,00 % | 100,00 % | +60,00 pp |
| `bd_prescription_test` | `brand_f1` | 15 | 0,3778 | 1,0000 | 1,0000 | +0,6222 |
| `bd_prescription_test` | `dosage_f1` | 15 | 0,1333 | 0,9000 | 0,9422 | +0,8089 |

Progresión por checkpoint (score compuesto):

| Checkpoint | Score compuesto | HTRd CER / WER | Porcha CER / Cell F1 | Rx JSON válido | Rx Brand F1 / Dosage F1 |
|---|---|---|---|---|---|
| Step 0 (base) | 0,2408 | 79,65 % / 98,27 % | 46,98 % / 0,1442 | 40,00 % | 0,3778 / 0,1333 |
| Step 100 | 0,1176 | 78,89 % / 93,97 % | 51,27 % / 0,3860 | 0,00 % | 0,0000 / 0,0000 |
| Step 200 | 0,5555 | 68,28 % / 88,30 % | 3,49 % / 0,8819 | 46,67 % | 0,4667 / 0,4667 |
| Step 300 | 0,5655 | 67,76 % / 84,43 % | 3,15 % / 0,9195 | 46,67 % | 0,4667 / 0,4667 |
| Step 300 [eval_only] | 0,8159 | 71,73 % / 90,35 % | 3,31 % / 0,7682 | 100,00 % | 1,0000 / 0,7822 |
| Step 450 (mejor) | 0,8769 | 72,88 % / 91,40 % | 1,39 % / 0,8569 | 100,00 % | 1,0000 / 0,9422 |
| Step 547 | 0,8618 | 72,48 % / 90,30 % | 1,23 % / 0,8371 | 100,00 % | 1,0000 / 0,9000 |

Run challenger `challengers/doc_hires` (step 100): score compuesto 0,5050; HTRd CER/WER 72,10 % / 92,17 %; Porcha CER/Cell F1 4,86 % / 0,7615; Rx JSON válido 46,67 %; Brand F1 / Dosage F1 0,4667 / 0,4000.

Nota del autor: el presupuesto de generación de 1200 tokens (`max_new_tokens=1200`) es necesario para evitar truncamientos en el JSON de recetas con varios medicamentos; con ese ajuste `json_valid_pct` sube del 40 % al 100 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al ser un adaptador sobre Qwen3-VL-4B en 4-bit NF4, el base cuantizado ocupa del orden de 2-3 GB y el adaptador añade 1,1 GB en disco; el pico real depende de la longitud de contexto y del presupuesto de generación (el autor recomienda `max_new_tokens=1200`).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo es apto para GPU de consumo con al menos 8-12 GB de VRAM, aunque no se confirma en la model card.
- Cabe en GPU de consumo: probablemente sí (base 4B en NF4), pero no está confirmado por el autor.
- Opciones de despliegue: librería PEFT (requerida); el autor no documenta vLLM, llama.cpp, Ollama ni TGI. Se menciona un Gradio Space (`muhib-karim/shobdo-v3-studio`) como demo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-Doc-v3 (este) | Adaptador sobre 4B | No disponible | OCR bengalí + Porcha + recetas BD | Apache 2.0 | Hugging Face (PEFT, 6 descargas) |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | No disponible | VLM generalista imagen-texto | No disponible en la ficha | Hugging Face |
| OCR bengalí especializado (p. ej. modelos BN-HTRd) | No disponible | No disponible | OCR de escritura manual bengalí | No disponible | No disponible |

La comparación directa con alternativas no está documentada en la información proporcionada; los únicos datos de referencia son los del propio base Qwen3-VL-4B-Instruct, que aparece como step 0 en todas las tablas de evaluación.

## Limitaciones y advertencias

- El propio autor advierte que el parseo de recetas es una ayuda de accesibilidad y debe ser verificado por un médico o farmacéutico con licencia antes de tomar cualquier medicación.
- Las evaluaciones de `porcha_table_test` y `bd_prescription_test` se hacen sobre páginas sintéticas degradadas con cámara (`shobdo_v3/doc_synth.py`, semillas fijas 99001 y 99002), no sobre documentos reales; solo `bn_htrd_real_test` usa escritura manual real.
- Los tamaños de muestra son pequeños (N=15 por split), por lo que las métricas tienen alta varianza; el WER de Porcha figura como pendiente.
- El CER en escritura manual real sigue siendo alto (72,88 % en el mejor checkpoint), con predicciones que divergen claramente del texto original en los ejemplos publicados.
- El modelo está centrado en documentos bangladesíes; fuera de ese dominio (u otros idiomas distintos de `bn` y `en`) el comportamiento no está evaluado.
- Es un adaptador PEFT: no funciona de forma autónoma y requiere cargar el base `Qwen/Qwen3-VL-4B-Instruct` en NF4, lo que añade dependencias y consumo de memoria.
- La versión es `3.0.0-alpha.1`, con solo 6 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene su propia licencia que debe revisarse por separado.
- Riesgo de alucinación en nombres de marcas y dosis si la imagen es de baja calidad; el anclaje al catálogo `pharma_bd` mitiga pero no elimina este riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-doc
- Demo Gradio Space: https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset `Reza2kn/bangla-ocr-double-benchmark`: https://huggingface.co/datasets/Reza2kn/bangla-ocr-double-benchmark
- Dataset `rifathridoy/bengali-ocr-synthetic`: https://huggingface.co/datasets/rifathridoy/bengali-ocr-synthetic
- Dataset `ai4bharat/sangraha`: https://huggingface.co/datasets/ai4bharat/sangraha
