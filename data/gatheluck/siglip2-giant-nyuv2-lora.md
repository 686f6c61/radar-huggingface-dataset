# gatheluck/siglip2-giant-nyuv2-lora

## Resumen

SigLIP 2 Giant LoRA for NYUv2 Metric Depth es un adaptador LoRA de bajo rango (rank 16, alpha 16) sobre la torre de visión del modelo google/siglip2-giant-opt-patch16-384, orientado a la estimación de profundidad métrica sobre el conjunto de datos NYUv2. Lo desarrolla el equipo Vision Model Baselines (cuenta gatheluck) como material reproducible del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente para la condición SigLIP 2 Giant LoRA de la Figura 3 y el Suplemento C.3.

El paquete no contiene un modelo completo, sino los tres checkpoints finales (semillas 0, 1 y 2) con las matrices A/B de atención LoRA sin fusionar y la cabeza de tarea entrenada. Cada fichero pesa 15.773.762 bytes y contiene 322 tensores en bfloat16. El adaptador envuelve cuatro proyecciones lineales de atención por bloque de visión a lo largo de 40 bloques.

Su relevancia es metodológica: ofrece una receta reproducible con semillas múltiples, verificación de checksums SHA-256 y comparación de predicciones contra la implementación nativa original (50.176 píxeles por imagen coincidentes). No es un modelo de propósito general ni un generador de profundidad listo para producción, sino una pieza de reproducibilidad científica para evaluar baselines de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre torre de visión SigLIP 2 (transformer ViT); cabeza de tarea de profundidad con softplus |
| Parámetros totales | No disponible (el adaptador contiene 322 tensores; el modelo base no se incluye) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 384 px nativa, evaluación a 224 × 224) |
| Tipos de cuantización | No disponible (pesos en bfloat16) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la torre de visión de SigLIP 2 Giant con parche de 16 y resolución nativa 384 (variante opt). El LoRA tiene rango 16 y alpha 16, y se inserta en cuatro proyecciones lineales de atención por bloque de visión, cubriendo 40 bloques. Los ficheros conservan los nombres de parámetros originales del entrenamiento y el formato de almacenamiento bfloat16. La cabeza de tarea aplica softplus y suma 0,001 antes del redimensionado de la salida de profundidad.

El entrenamiento se realizó durante 30 épocas por semilla (tres semillas: 0, 1 y 2) sobre NYUv2, con entradas de validación redimensionadas a 224 × 224. La métrica del artículo es RMSE no alineado con máscara de validez y recorte. No se especifican en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF/DPO (no aplica a una tarea de regresión densa). La verificación de reproducibilidad incluyó la comparación de predicciones crudas contra la implementación nativa en tres imágenes del split de test oficial por semilla, con coincidencia exacta de 50.176 píxeles por imagen.

## Capacidades

- Estimación de profundidad métrica (en metros) a partir de imágenes RGB en interiores, específicamente sobre el dominio de NYUv2.
- Adaptación de bajo rango sobre un backbone de visión congelado: solo se entrenan los parámetros LoRA y la cabeza de tarea.
- Reproducibilidad con semillas múltiples: tres checkpoints independientes con checksums SHA-256 verificables.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye modo thinking, visión generativa, audio ni otras capacidades especiales.
- Requiere emparejar con la torre de visión oficial de Google en la revisión fijada `1c8015dd461630ba471a9e1a382c80dbb8d3a0a0`.

## Casos de uso

- Reproducción de benchmarks académicos: cargar los tres checkpoints con la torre oficial fijada y reproducir el RMSE de 0,479 ± 0,005 m sobre el split de test de 654 imágenes de NYUv2, validando la metodología del artículo.
- Auditoría de baselines de visión: comparar el rendimiento del adaptador LoRA frente a otras condiciones del paper (por ejemplo, readout unificado) sobre el mismo protocolo BASIC5_LORA_v2.
- Estudio de sensibilidad a semillas: usar las tres semillas para analizar la varianza del entrenamiento en tareas de profundidad densa con adaptadores de bajo rango.
- Investigación en adaptación eficiente: analizar cómo un LoRA de rango 16 sobre 40 bloques de visión afecta a la calidad de la profundidad métrica en interiores.
- Validación de pipelines de evaluación: usar la coincidencia exacta de píxeles contra la implementación nativa como test de integración para verificar la correcta carga de pesos y el mapeo de nombres de parámetros.
- Docencia y formación: ejemplo práctico de adaptación LoRA sobre un backbone grande de visión para tareas de regresión densa, con protocolo documentado y código fijado.

## Benchmarks y rendimiento

| Split de referencia | Métrica | Media ± desviación típica (3 semillas) |
|---|---|---|
| NYUv2 test oficial (654 imágenes) | RMSE no alineado (m) | 0,479 ± 0,005 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) por tratarse de una tarea de profundidad densa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la torre SigLIP 2 Giant (no incluida) más el adaptador (15,8 MB por checkpoint).
- GPU recomendadas: no disponible; el tamaño del backbone Giant sugiere GPUs de gama alta (A100, H100), pero no se confirma en la información.
- ¿Cabe en GPU consumer? No disponible; el adaptador es mínimo, pero el backbone completo condiciona el requisito.
- Opciones de despliegue: carga manual con PyTorch y safetensors según el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a esta tarea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores de profundidad ni con modelos alternativos de estimación de profundidad métrica.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere la torre de visión oficial de Google en la revisión fijada; los ficheros solo contienen los parámetros entrenados.
- Puede requerir mapeo de nombres de parámetros entre la implementación pública fijada y la implementación original de entrenamiento.
- Entrenado y evaluado exclusivamente en NYUv2 (interiores); no se garantiza generalización a otros dominios o datasets.
- La métrica reportada (RMSE no alineado) se obtuvo en la evaluación completa original; la verificación del fichero solo comparó tres imágenes por semilla.
- Riesgo de sesgo ligado al dataset NYUv2 (escenas de interior, cámaras y entornos concretos).
- Licencia MIT para los tensores aportados por el equipo; los pesos base, el dataset y el software upstream se obtienen por separado y están sujetos a sus propias licencias (ver NOTICE).
- Sin datos sobre cuantización, latencia o despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-nyuv2-lora
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Snapshot fijado del modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Guía de reproducción del paper: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/PAPER_REPRODUCTION_GUIDE.md#figure-3--unified-readout-and-adaptation
- Protocolo BASIC5_LORA_v2: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_LORA_v2.md
- Código fijado: https://github.com/gatheluck/VisionModelBaselines/tree/7329a77fa924ad5ad48f38d20e016256da8f87d1
- Construcción del modelo: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/downstream/revised_tasks.py
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
