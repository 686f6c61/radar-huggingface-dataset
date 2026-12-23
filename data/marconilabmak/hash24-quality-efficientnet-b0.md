# marconilabmak/hash24-quality-efficientnet-b0

## Resumen

HASH24 · quality · efficientnet-b0 es un clasificador de imágenes de ultrasonido obstétrico desarrollado por el laboratorio Marconi (organización `marconilabmak`). Toma una imagen 2-D en modo B de ecografía fetal y devuelve probabilidades sobre tres clases de calidad de imagen: `good`, `moderate` y `bad` (excluyendo la clase `not_applicable`). El modelo es un fine-tuning de `google/efficientnet-b0` con 4.053.407 parámetros, entrenado sobre el split de entrenamiento del dataset HASH Kisenyi 2024.

El problema que aborda es la evaluación automatizada de la calidad de imágenes de ecografía en el contexto de la salud materna en entornos de punto de atención (point-of-care ultrasound), donde la calidad de la captura condiciona la utilidad diagnóstica posterior. Su relevancia radica en que forma parte del benchmark HASH, un proyecto de investigación que compara modelos de IA en ecografía de punto de atención, y en que publica resultados de evaluación con intervalos de confianza del 95% tanto en el split interno como en conjuntos externos no usados en entrenamiento ni selección.

El modelo está marcado explícitamente como de uso exclusivamente investigador y no validado como dispositivo médico. La licencia es `marconi-lab-restricted` (licencia personalizada, no estándar), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (red convolucional con compound scaling) |
| Parametros totales | 4.053.407 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | marconi-lab-restricted (licencia personalizada "other") |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un EfficientNet-B0 estándar, una red convolucional con compound scaling que equilibra profundidad, anchura y resolución. Se parte del checkpoint `google/efficientnet-b0` y se sustituye la cabeza de clasificación por una de tres clases (`good`, `moderate`, `bad`). La entrada se preprocesa recortando el contenido no negro (píxel > 10), convirtiendo a escala de grises y replicando a tres canales, rellenando a cuadrado con negro, redimensionando a 224×224 con interpolación bilineal y normalizando por canal con media [0.485, 0.456, 0.406] y desviación [0.4785, 0.4733, 0.4743]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para reproducir exactamente ese pipeline.

El entrenamiento se realizó sobre el dataset `marconilabmak/hash-kisenyi-2024-ultrasound-planes` (Kisenyi Health Centre IV, Kampala, Uganda, julio de 2024), con splits a nivel de paciente y estratificados por dispositivo (Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2). El split de entrenamiento contiene 905 imágenes `good`, 211 `moderate` y 156 `bad`; el de validación, 308, 78 y 52 respectivamente. Se usó AdamW con learning rate 0.0003, weight decay 0.05, schedule coseno con warmup 0.1, batch size 32, cross-entropy con pesos inversos a la frecuencia de clase, aumentación (rotación ±10°, random resized crop 0.85–1, flip horizontal, brillo/contraste ±15%), semilla 42, early stopping con paciencia 8 sobre macro-F1 de validación, 22 épocas ejecutadas y hardware NVIDIA L4. No se documenta RLHF, DPO ni etapas de ajuste por preferencias; es un fine-tuning supervisado clásico.

## Capacidades

- Clasificación de calidad de imagen de ecografía obstétrica en modo B en tres clases (`good`, `moderate`, `bad`).
- Salida de probabilidades por clase mediante softmax sobre los logits del modelo.
- Pipeline de preprocesado reproducible incluido en el repositorio (`hash_preprocessing.py`, `preprocessing.json`).
- Evaluación publicada con intervalos de confianza del 95% por bootstrap a nivel de paciente (1.000 remuestreos), incluyendo matrices de confusión, curvas ROC, diagramas de fiabilidad e informes de clasificación en `eval/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Control de calidad previo a diagnóstico asistido: el modelo se usaría como filtro automático que descarta o marca imágenes `bad` antes de pasarlas a un sistema de detección de planos fetales o de medición biométrica, reduciendo el ruido en la entrada de etapas posteriores.
- Triaje de capturas en estudios de campo: en entornos de punto de atención con dispositivos portátiles (por ejemplo, Philips Lumify), permite señalar al operador qué capturas tienen calidad insuficiente para repetirlas en el momento, siempre con revisión humana.
- Investigación en benchmark de IA ecográfica: sirve como modelo de referencia dentro del proyecto HASH para comparar el rendimiento de clasificadores de calidad entre conjuntos de datos y dispositivos.
- Auditoría retrospectiva de datasets: aplicando el modelo a un conjunto de imágenes históricas se pueden estimar distribuciones de calidad por dispositivo o por operador, útil para caracterizar sesgos de adquisición.
- Selección de subconjuntos de entrenamiento: en pipelines de entrenamiento de modelos de detección de planos o de patología, el clasificador puede usarse para curar qué imágenes entran en el conjunto de entrenamiento según su calidad.
- Monitorización de deriva de calidad en producción de imagen médica: si se despliega en un entorno controlado de investigación, permite detectar degradaciones sistemáticas en la calidad de las capturas a lo largo del tiempo.
- Validación de pipelines de preprocesado: al incluir el script de preprocesado y las métricas de referencia, se puede usar como caso de prueba para verificar que una implementación de inferencia reproduce los resultados publicados.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los valores son estimaciones puntuales con intervalos de confianza del 95% obtenidos por bootstrap a nivel de paciente (1.000 remuestreos). La vista `native` corresponde al espacio de etiquetas propio del dataset.

Resultados primarios (split de test interno y split de test externo primario):

| Eval set | Scope | View | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 425 | 0.678 (0.620–0.743) | 0.438 (0.390–0.492) | 0.442 (0.387–0.496) | 0.438 (0.390–0.492) | 0.742 (0.715–0.777) | 0.666 (0.611–0.721) | 0.214 (0.122–0.314) |
| hash_2025 | primary | native | 134 | 0.493 (0.411–0.568) | 0.391 (0.328–0.458) | 0.359 (0.279–0.431) | 0.391 (0.328–0.458) | 0.706 (0.673–0.741) | 0.609 (0.535–0.684) | 0.172 (0.057–0.292) |

Resultados secundarios (conjunto externo completo, todos los splits):

| Eval set | Scope | View | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| hash_2025 | secondary | native | 657 | 0.470 (0.431–0.509) | 0.382 (0.351–0.411) | 0.347 (0.308–0.384) | 0.382 (0.351–0.411) | 0.696 (0.681–0.711) | 0.585 (0.550–0.618) | 0.120 (0.068–0.172) |

Mejor resultado en validación (HASH 2024 validation): accuracy 0.678, balanced accuracy 0.514, macro-F1 0.520. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 4,05 millones de parámetros, por lo que en precisión de entrenamiento (float32) ocupa aproximadamente 16 MB de pesos; en float16, unos 8 MB. Con el grafo de inferencia y lotes pequeños, el uso de VRAM es inferior a 1 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. El modelo se entrenó en una NVIDIA L4 (24 GB), pero la inferencia no requiere esa capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 Ti, RTX 2060, RTX 3050, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: `transformers` (`AutoModelForImageClassification`) es la vía documentada. Al ser un modelo de visión pequeño, también es viable exportarlo a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documentan recetas específicas para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador de imágenes de este tamaño.
- Latencia y throughput estimados: no disponible en la información proporcionada. Por el tamaño del modelo (EfficientNet-B0, 224×224), en una GPU moderna la inferencia por imagen debería estar en el orden de milisegundos, pero no se publican mediciones.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencias de la misma categoría (clasificadores de calidad de imagen ecográfica), cabría considerar otros backbones fine-tuneados sobre el mismo dataset (por ejemplo, ResNet o ViT), pero no hay datos de rendimiento de esos modelos en la información proporcionada para construir una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 · quality · efficientnet-b0 | 4.053.407 | 224×224 píxeles | Accuracy 0.678 (test interno), 0.493 (HASH 2025 primario) | marconi-lab-restricted | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente "Research use only, not a medical device". No ha sido validado prospectivamente y no debe usarse para decisiones clínicas.
- Sesgo de sitio único: todos los datos de entrenamiento provienen de un solo centro (Kisenyi Health Centre IV) y de una sola semana (julio de 2024). El rendimiento cae notablemente en conjuntos externos (accuracy 0.493 en HASH 2025 primario frente a 0.678 en test interno).
- Confusión entre dispositivo y apariencia de imagen: el dispositivo está confundido con la apariencia visual; los conjuntos externos usan escáneres distintos (GE Voluson, Aloka, Siemens y EDAN), lo que degrada la generalización.
- Diferencias en el etiquetado entre datasets: la clase `other` de FETAL_PLANES_DB contiene vistas que este modelo etiqueta como spine, placenta o heart_rate; la gradación de calidad en HASH 2025 es revisada por expertos y estratificada, lo que introduce inconsistencias de etiqueta entre conjuntos.
- Desequilibrio de clases en entrenamiento: 905 imágenes `good` frente a 211 `moderate` y 156 `bad`. Aunque se usaron pesos inversos a la frecuencia, la balanced accuracy es baja (0.438 en test interno), lo que indica dificultad para las clases minoritarias.
- Kappa bajo (0.214 en test interno, 0.172 en HASH 2025 primario): el acuerdo con la gradación ordinal de calidad es débil, por lo que las predicciones no deben interpretarse como una gradación fina fiable.
- Licencia restrictiva: `marconi-lab-restricted` es una licencia personalizada; no se detallan en la información disponible los términos exactos de uso comercial, por lo que debe consultarse el texto completo de la licencia antes de cualquier uso fuera de investigación.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución (otros dispositivos, otras ventanas acústicas, otras anatomías).
- Restricciones de alcance: no debe usarse para diagnóstico, ni sin un experto humano en el bucle, ni con tipos de imagen o sitios distintos a los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-quality-efficientnet-b0
- Modelo base: https://huggingface.co/google/efficientnet-b0
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Repositorio de evaluación (carpeta `eval/` dentro del repo del modelo): https://huggingface.co/marconilabmak/hash24-quality-efficientnet-b0/tree/main/eval
- Script de preprocesado (`hash_preprocessing.py`): https://huggingface.co/marconilabmak/hash24-quality-efficientnet-b0/blob/main/hash_preprocessing.py
- Configuración de preprocesado (`preprocessing.json`): https://huggingface.co/marconilabmak/hash24-quality-efficientnet-b0/blob/main/preprocessing.json
- Resumen de resultados (`summary.csv`): https://huggingface.co/marconilabmak/hash24-quality-efficientnet-b0/blob/main/summary.csv
- Detalles de ejecución (`run_info.json`): https://huggingface.co/marconilabmak/hash24-quality-efficientnet-b0/blob/main/run_info.json
