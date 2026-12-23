# marconilabmak/hash24-quality-vit-base

## Resumen

HASH24 · quality · vit-base es un modelo de clasificación de imágenes por visión transformer (ViT) desarrollado por marconilabmak para evaluar la calidad de ecografías obstétricas de punto de atención. Clasifica cada fotograma 2D en modo B en tres grados ordinales: `good`, `moderate` y `bad`, excluyendo la clase `not_applicable`. Se obtiene por ajuste fino de `google/vit-base-patch16-224-in21k` sobre el split de entrenamiento del dataset HASH Kisenyi 2024 (Kampala, Uganda), con 85,8 millones de parámetros y entrada fija de 224×224 píxeles.

El modelo es relevante porque forma parte del proyecto HASH de benchmarking de IA para ecografía de punto de atención en salud materna, y porque publica evaluación con intervalos de confianza al 95% tanto en el split interno como en datasets externos nunca vistos durante el entrenamiento o la selección. Sus métricas son modestas (exactitud de 0,518 en test interno y 0,425 en el conjunto externo primario), lo que lo convierte en una línea base honesta más que en una herramienta lista para producción. La licencia es restrictiva y el propio autor lo declara de uso exclusivamente investigador y no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224×224) |
| Parametros totales | 85.800.963 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precisión estándar; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrada de imagen; etiquetas en inglés: `good`, `moderate`, `bad`) |
| Licencia | `marconi-lab-restricted` (licencia `other` personalizada) |
| Formato de pesos | safetensors (librería `transformers`, tamaño de repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un ViT-Base estándar con parches de 16×16 y resolución de entrada de 224×224, inicializado desde el checkpoint preentrenado `google/vit-base-patch16-224-in21k` (preentrenamiento en ImageNet-21k) y ajustado para clasificación de tres clases. El entrenamiento usó AdamW con tasa de aprendizaje 5e-05, weight decay 0,05, planificador coseno y warmup del 10%, batch de 32, pérdida de entropía cruzada con pesos inversos a la frecuencia de clase, y un máximo de 50 épocas con parada temprana (paciencia 8) sobre macro-F1 de validación. Se ejecutaron 14 épocas en una NVIDIA L4 con semilla 42. La aumentación incluyó rotación de ±10°, recorte aleatorio con escala 0,85–1, volteo horizontal y brillo/contraste de ±15%.

Los datos provienen del Kisenyi Health Centre IV de Kampala (Uganda), julio de 2024, con tres dispositivos (Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2). Los splits son a nivel de paciente y estratificados por dispositivo: 905 imágenes de entrenamiento y 308 de validación para `good`, 211 y 78 para `moderate`, y 156 y 52 para `bad`. El preprocesado es parte integral del modelo: recorte al contenido no negro (píxel > 10), conversión a escala de grises replicada en tres canales, relleno a cuadrado y redimensionado bilineal a 224×224, con normalización por canal con media y desviación 0,5. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para garantizar que la inferencia aplique exactamente la misma transformación.

## Capacidades

- Clasificación de calidad de fotogramas 2D de ecografía obstétrica en modo B en tres grados ordinales (`good`, `moderate`, `bad`).
- Devuelve probabilidades por clase (softmax sobre los logits de `AutoModelForImageClassification`), lo que permite umbrales personalizados.
- Diseñado para fotogramas de un solo plano; no realiza detección de planos fetales ni segmentación.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente.
- No procesa texto ni audio; la única modalidad de entrada es imagen.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés.
- Incluye utilidades de preprocesado reproducibles en el propio repositorio.

## Casos de uso

- Filtrado de calidad en pipelines de anotación: antes de que un experto etiquete planos fetales, el modelo puede descartar o marcar fotogramas `bad` para reducir el volumen de revisión manual; su macro-AUROC de 0,677 en test interno indica que el ordenamiento de probabilidades es aprovechable aunque la clase predicha no sea fiable.
- Control de calidad en tiempo real en estudios de punto de atención: integrado en la captura, puede avisar al operador cuando el fotograma capturado cae en `moderate` o `bad`, siempre con un humano en el bucle y sin uso clínico.
- Benchmarking de IA en salud materna: el modelo sirve como línea base reproducible del proyecto HASH para comparar futuros clasificadores de calidad con la misma partición de pacientes y el mismo preprocesado.
- Selección de datos para entrenamiento: usar las probabilidades como puntuación continua para priorizar qué imágenes de un nuevo centro conviene revisar o incluir en un conjunto de entrenamiento.
- Investigación sobre transferencia entre dispositivos: al estar evaluado en escáneres GE Voluson, Aloka, Siemens y EDAN, permite estudiar la brecha de dominio entre fabricantes en tareas de calidad de imagen.
- Auditoría de datasets externos: aplicar el modelo a conjuntos públicos como FETAL_PLANES_DB para cuantificar el desacuerdo de etiquetado entre criterios de calidad de distintos orígenes.

## Benchmarks y rendimiento

Resultados publicados en la model card, con intervalos de confianza al 95% obtenidos por bootstrap a nivel de paciente (1.000 remuestreos). Vista `native`: mismo espacio de etiquetas que el modelo.

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | interno | native | 425 | 0,518 (0,468–0,564) | 0,439 (0,381–0,501) | 0,398 (0,342–0,446) | 0,439 (0,381–0,501) | 0,741 (0,709–0,775) | 0,677 (0,622–0,735) | 0,174 (0,099–0,247) |
| hash_2025 | primario | native | 134 | 0,425 (0,353–0,504) | 0,371 (0,297–0,454) | 0,372 (0,285–0,458) | 0,371 (0,297–0,454) | 0,683 (0,644–0,726) | 0,674 (0,618–0,732) | 0,150 (0,030–0,276) |
| hash_2025 | secundario | native | 657 | 0,486 (0,449–0,523) | 0,416 (0,380–0,452) | 0,418 (0,376–0,459) | 0,416 (0,380–0,452) | 0,710 (0,690–0,730) | 0,638 (0,603–0,672) | 0,189 (0,126–0,249) |

Mejor validación durante el entrenamiento (HASH 2024 validation): accuracy 0,525, balanced accuracy 0,481, macro-F1 0,445. El repositorio incluye matrices de confusión, curvas ROC, diagramas de fiabilidad y `summary.csv` con el desglose por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 350 MB en fp32 (85,8 M de parámetros × 4 bytes) más el overhead de activaciones para un batch pequeño; menos de 1 GB en la práctica.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4, pero la inferencia es viable en GPU de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModelForImageClassification` (vía documentada), exportación a ONNX o TorchScript para servicios de imagen, y despliegue en endpoints compatibles (`endpoints_compatible` en los metadatos del Hub).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 quality vit-base | 85,8 M | imagen 224×224 | Calidad de ecografía obstétrica (3 clases) | `marconi-lab-restricted` | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 85,8 M | imagen 224×224 | Preentrenamiento genérico ImageNet-21k | Apache 2.0 | Hugging Face |
| Clasificadores de planos fetales (p. ej. sobre FETAL_PLANES_DB) | no disponible | imagen | Detección de planos fetales | no disponible | literatura y repositorios públicos |

La comparación directa con otros clasificadores de calidad de ecografía no está disponible en la información proporcionada. Frente a su modelo base, HASH24 sustituye la cabeza de 21.841 clases de ImageNet por una de tres clases ordinales específicas de dominio y fija un preprocesado propio que debe replicarse.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor declara explícitamente que no es un dispositivo médico, que no ha sido validado prospectivamente y que no debe usarse para decisiones clínicas.
- Rendimiento bajo: exactitud de 0,518 en test interno y 0,425 en el conjunto externo primario, con kappa lineal de 0,174 y 0,150 respectivamente; el acuerdo con el etiquetado experto es débil.
- Sesgo de sitio y tiempo: todos los datos de entrenamiento proceden de un único centro (Kisenyi HC IV) y de una única semana de julio de 2024.
- Confusión por dispositivo: la apariencia de la imagen está confundida con el escáner; los conjuntos externos usan equipos GE Voluson, Aloka, Siemens y EDAN, distintos de los de entrenamiento.
- Desacuerdo de etiquetas entre datasets: `other` en FETAL_PLANES_DB incluye vistas que este modelo etiqueta como spine, placenta o heart_rate, y los criterios de calidad de HASH 2025 provienen de revisión experta con posible desalineación respecto a los de HASH 2024.
- Desbalance de clases: `good` domina el entrenamiento (905 frente a 156 imágenes de `bad`), lo que explica la sensibilidad macro reducida pese a una especificidad macro de 0,741.
- Restricciones de licencia: `marconi-lab-restricted` no es una licencia abierta estándar; el uso comercial requiere revisión y permiso del titular.
- Dependencia estricta del preprocesado: omitir el recorte al contenido no negro o la normalización con media y desviación 0,5 degrada las predicciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de asignar una clase con alta confianza a imágenes fuera de dominio (otros planos, otros órganos, otros equipos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-quality-vit-base
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Artefactos de evaluación: carpeta `eval/` del repositorio, con `summary.csv` y `run_info.json`
