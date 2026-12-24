# cyttic/exp42-crnn-p0augft-aug-f1k12p

## Resumen

`cyttic/exp42-crnn-p0augft-aug-f1k12p` es un modelo checkpoint de reconocimiento óptico de caracteres manuscritos (HCR) basado en una arquitectura CRNN (convolutional recurrent neural network) con cabecera CTC, desarrollado por el usuario `cyttic` como parte de su serie experimental `exp42`. Se trata de un ajuste fino (fine-tuning) realizado desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 42 sobre 374 líneas manuscritas reales del dataset Pinkas procedentes de 12 páginas adaptadas, aplicando aumentado de datos en tiempo de entrenamiento.

El modelo resuelve el problema de transcripción automática de manuscritos históricos en hebreo del dataset Pinkas (Rabaev et al., Zenodo 2019), un corpus de registros comunitarios manuscritos. Es relevante en el ámbito de la investigación en HTR/HCR histórico porque documenta un experimento concreto de fine-tuning con aumentado y validación en páginas retenidas, con métricas publicadas en su model card (CER 0,1147, WER 0,3894 sobre 108 líneas de dev con decodificación greedy y contraste estirado).

El checkpoint tiene 5.329.926 parámetros y se distribuye en safetensors, con licencia CC-BY-NC-SA-4.0, lo que restringe su uso a fines no comerciales. No se dispone de información sobre arquitectura más allá de la descripción "crnn CTC reader", ni de datos de contexto, idiomas soportados ni pipeline de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC ("crnn CTC reader") |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (red convolucional recurrente) con salida CTC, un esquema clásico para reconocimiento de texto en imagen, especialmente manuscritos. La model card describe el run como `crnn_f1k12p_p0augft_aug_s42`, indicando una inicialización por fine-tuning desde el checkpoint previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 42, y un entrenamiento sobre 374 líneas reales de Pinkas extraídas de 12 páginas adaptadas.

El entrenamiento incluyó aumentado de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con plegado de rotación A1 (`A1 rotation fold 1`). El conjunto de evaluación dev consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy, sobre el que se reportan CER 0,1147 y WER 0,3894. Se enumeran además las páginas held-out utilizadas (`pinkas:Page 130_2`, `115_1`, `121_2`, `130_1`, `107_1`, `122_1`). No se dispone de información sobre número total de tokens de entrenamiento, composición detallada del dataset, ni sobre uso de RLHF o DPO, que resultan poco aplicables en un modelo HCR de este tipo.

## Capacidades

- Reconocimiento óptico de texto manuscrito (HCR/HTR) sobre imágenes de manuscritos del dataset Pinkas.
- Transcripción de líneas de texto manuscrito en hebreo histórico (inferido del corpus Pinkas; no confirmado explícitamente en la model card).
- Decodificación greedy con CTC sobre salida de red recurrente.
- No se documenta soporte de generación de texto libre, diálogo, tool calling, agentes, visión general, audio ni razonamiento multi-paso.
- Las etiquetas think no se mencionan; este modelo no es de tipo reasoning.
- Capacidades multilingües: no disponibles (solo se infiere hebreo por el corpus).

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, útil para proyectos de preservación documental con presupuesto limitado gracias a sus ~5,3 M de parámetros.
- Investigación en HCR con datos limitados: sirve como punto de partida experimental para medir el efecto del aumentado y del fine-tuning desde checkpoints previos en condiciones de pocos datos (374 líneas).
- Pipeline de reconocimiento con decodificación CTC: al ser un "CRNN CTC reader", puede integrarse en cadenas de OCR líneas-por-imagen previa segmentación, lo que simplifica el despliegue en herramientas de transcripción masiva.
- Evaluación comparativa de series experimentales: encaja en estudios sobre semillas, aumentado y arquitectura en HCR histórico, al publicar el autor resultados y predicciones (`results.json`, `dev_predictions.tsv`).
- Procesamiento en entornos con recursos reducidos: con 5,3 M de parámetros, el modelo cabe en CPU o GPU de gama baja para inferencia sobre lotes moderados.
- Generación de transcripciones preliminares para revisión humana: el CER 0,1147 sobre dev sugiere que las salidas pueden servir como borrador de bajo coste para post-edición manual.
- Benchmarking de modelos HCR en hebreo histórico: el checkpoint puede servir como referencia en comparativas internas de la serie `exp42`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado por el autor es el siguiente, sobre 108 líneas de dev (3 páginas, contraste estirado, greedy):

| Conjunto | Líneas | CER | WER | Decodificación |
|---|---|---|---|---|
| Dev (3 páginas) | 108 | 0,1147 | 0,3894 | Greedy, contraste estirado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (5.329.926 parámetros en FP32 ~21 MB, en FP16 ~11 MB), el modelo es extremadamente ligero.
- GPU recomendadas: no disponible; con 5,3 M de parámetros, cualquier GPU consumer moderna (RTX 2080, 3060, 4090) es sobrada.
- Compatibilidad con GPU consumer: sí, cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no disponible; el formato safetensors requiere un runtime que cargue PyTorch o similar. No hay indicios de exportación a GGUF, ONNX ni de integración con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN/CTC para HCR de manuscritos históricos en hebreo) con datos verificables.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: uso comercial prohibido; se requiere atribución y compartir derivados bajo la misma licencia.
- Modelo experimental con 0 descargas y 0 likes en Hugging Face; no consta validación por la comunidad.
- Entrenado sobre solo 374 líneas de 12 páginas adaptadas del dataset Pinkas, lo que limita su generalización fuera de ese corpus y estilo de escritura.
- El CER de 0,1147 y el WER de 0,3894 se miden en un conjunto dev reducido (108 líneas) con preprocesado de contraste estirado; no debe asumirse el mismo rendimiento en otros dominios.
- Riesgo de alucinación de caracteres e inserción/supresión de glifos inherente a la decodificación CTC en manuscritos históricos, especialmente en zonas dañadas o con tinta degradada.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto: no puede garantizarse el comportamiento fuera del hebreo histórico Pinkas.
- No hay pipeline documentado en el Hub ni dependencias declaradas; se requerirá trabajo de integración por parte del usuario.
- El metadato "tamaño del repo: 0.0 GB" indica que el Hub puede no haber sincronizado el peso real o que la subida está incompleta; conviene verificar antes de usar.
- Ausencia de datos sobre cuantización, dispositivos de despliegue y latencia: no apto para decisiones de producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f1k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset de referencia (mencionado en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
