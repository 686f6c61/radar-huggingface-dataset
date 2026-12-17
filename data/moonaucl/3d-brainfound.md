# Moonaucl/3D-BrainFound

## Resumen

3D-BrainFound es un encoder de visión 3D preentrenado mediante aprendizaje autosupervisado con DINOv2 sobre resonancias magnéticas cerebrales (MRI) volumétricas. Lo desarrolla el autor Moonaucl y está pensado como modelo fundacional para investigación en neuroimagen: extrae representaciones globales, tokens de parche y mapas de características espaciales que sirven para clasificación, regresión y segmentación de tejido cerebral.

La arquitectura es un ViT3D Medium con 105.924.720 parámetros en el encoder, dimensión de embedding de 720, profundidad de 16 capas y 10 cabezas de atención. Procesa volúmenes de un solo canal (MRI) con parches de 8×8×8 y resolución de referencia 160×160×160. Se publican dos checkpoints (epoch 73, mejor validación SSL, y epoch 100, final) en formato PyTorch.

Su relevancia radica en que ofrece un backbone 3D genérico y reutilizable para transferencia y linear probing en tareas de neuroimagen, evitando entrenar desde cero modelos volumétricos. No obstante, la licencia no está confirmada y el propio autor indica que la redistribución de pesos está pendiente de confirmación, lo que limita su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT3D Medium (Vision Transformer 3D) |
| Parámetros totales | 105.924.720 (encoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada volumétrica de referencia 160×160×160) |
| Tipos de cuantización | no disponible (inferencia verificada en FP32 y BF16) |
| Idiomas soportados | no disponible (modelo de imagen, no de lenguaje) |
| Licencia | no disponible (sujeta a requisitos institucionales y de datasets; redistribución pendiente de confirmación) |
| Formato de pesos | PyTorch (.pth) |
| Dimensión de embedding | 720 |
| Tamaño de parche | 8×8×8 |
| Profundidad | 16 capas |
| Cabezas de atención | 10 |
| Canales de entrada | 1 |
| Resolución de referencia | 160×160×160 |
| Red exportada | encoder EMA teacher |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer 3D (ViT3D Medium) preentrenado con el método autosupervisado DINOv2. El encoder tiene 16 bloques transformer con 10 cabezas de atención y dimensión de embedding 720. A partir de una entrada volumétrica de 1 canal y 160×160×160, con parches de 8×8×8, se generan 8.000 tokens de parche (rejilla 20×20×20) más el token global. El checkpoint exportado corresponde al encoder EMA teacher, con 373 tensores de estado.

El preentrenamiento se realizó sobre múltiples datasets de MRI cerebral 3D que cubren distintas modalidades, protocolos de adquisición y variabilidad anatómica. Se liberan dos checkpoints: el mejor por validación SSL (epoch 73, 109.500 pasos de optimización) y el final (epoch 100, 150.000 pasos). El autor verifica equivalencia exacta con los encoders EMA teacher originales, carga estricta de tensores e inferencia en FP32 y BF16 en GPU, así como entrenamiento DINOv2 en una y dos GPU (GH200). No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un encoder autosupervisado).

## Capacidades

- Extracción de características globales de volumen: embedding de dimensión 720 por muestra, útil para clasificación, regresión y clustering.
- Extracción de tokens de parche: 8.000 tokens de 720 dimensiones para análisis de representación local.
- Mapas de características espaciales: tensor de forma [B, 720, 20, 20, 20] para segmentación y predicción densa.
- Soporte de resoluciones volumétricas alternativas compatibles con la arquitectura.
- Fine-tuning completo y encoder congelado (linear probing) verificados.
- Preprocesamiento de MRI cruda incluido en los flujos verificados.
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de enfermedades neurológicas: usar el embedding global de 720 dimensiones como entrada a un clasificador lineal o MLP para distinguir cohorts (por ejemplo, sano frente a patológico), aprovechando el preentrenamiento autosupervisado para reducir la necesidad de datos etiquetados.
- Segmentación anatómica: emplear los mapas espaciales [B, 720, 20, 20, 20] como backbone de una cabeza de segmentación densa, con resolución de rejilla 20×20×20.
- Regresión de biomarcadores: predecir variables continuas (volúmenes regionales, puntuaciones clínicas) mediante una cabeza de regresión sobre el embedding global.
- Búsqueda y clustering de estudios: agrupar resonancias por similitud en el espacio de embeddings para organizar bases de datos de investigación o detectar casos atípicos.
- Transfer learning en dominios con pocos datos: congelar el encoder y entrenar solo una cabeza ligera (linear probing) en cohortes pequeñas, un escenario habitual en neuroimagen clínica.
- Análisis de representación local: usar los tokens de parche para estudiar qué regiones cerebrales activan determinadas representaciones, en línea con investigación interpretativa.
- Preentrenamiento base para modelos multimodales: servir como encoder de imagen 3D en arquitecturas que combinen MRI con datos clínicos tabulares o genómicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta verificaciones funcionales (equivalencia con el encoder fuente, inferencia FP32/BF16, resoluciones dinámicas, fine-tuning, segmentación y clasificación con NACC), que no constituyen métricas comparativas de rendimiento científico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 105,9 M de parámetros en FP32 el peso ocupa aproximadamente 0,42 GB, y en BF16 unos 0,21 GB, a lo que se suma la activación de un volumen 160×160×160 (1 canal) y los tensores intermedios de 8.000 tokens de 720 dimensiones.
- GPU recomendadas: el autor verificó en NVIDIA GH200; por tamaño, cabría en GPUs consumer con suficiente VRAM, aunque no se publican requisitos mínimos.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 8-16 GB para inferencia en BF16, pero no está confirmado por el autor.
- Opciones de despliegue: PyTorch nativo mediante el paquete `brainfound` y `load_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa de la categoría (encoders 3D de neuroimagen autosupervisados), se pueden citar modelos como MedicalNet o los backbones 3D de MONAI, pero no hay métricas que permitan una comparación rigurosa con 3D-BrainFound.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| 3D-BrainFound | 105,9 M | Volumen 160×160×160 | no disponible | Pesos en Hugging Face, redistribución pendiente |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no confirmada: el autor indica que la redistribución de pesos y el hosting público están pendientes de confirmación, por lo que el uso comercial no está garantizado.
- No apto para diagnóstico clínico autónomo, decisiones de tratamiento, triaje de pacientes ni como dispositivo médico validado (fuera de alcance declarado).
- Sesgos y generalización: el rendimiento puede variar según fabricante del escáner, protocolo de adquisición, demografía, edad, prevalencia de enfermedad y preprocesamiento; se requiere evaluación independiente por población.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de representaciones poco fiables fuera de la distribución de entrenamiento.
- Reproducibilidad parcial: la reconstrucción exacta del entrenamiento histórico, el entrenamiento distribuido a mayor escala y la evaluación científica completa en todos los datasets no están verificadas.
- Entrada restringida a MRI de un canal; no soporta otras modalidades de imagen sin adaptación.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/Moonaucl/3D-BrainFound
- Repositorio GitHub: https://github.com/Moona-Mazher/BrainFound
- Checkpoint mejor (epoch 73): https://huggingface.co/Moonaucl/3D-BrainFound/resolve/main/brainfound_vit3d_medium_best.pth
- Checkpoint final (epoch 100): https://huggingface.co/Moonaucl/3D-BrainFound/resolve/main/brainfound_vit3d_medium_final.pth
- Metadatos del mejor checkpoint: brainfound_vit3d_medium_best.json
- Metadatos del checkpoint final: brainfound_vit3d_medium_final.json
