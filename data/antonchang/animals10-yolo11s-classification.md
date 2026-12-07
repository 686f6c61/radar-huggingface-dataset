# AntonChang/animals10-yolo11s-classification

## Resumen

Animals10-yolo11s-classification es un modelo de clasificación de imágenes desarrollado por AntonChang, construido sobre la arquitectura YOLO11s en su variante de clasificación (YOLO11s-cls) de Ultralytics. El modelo se ha afinado mediante transfer learning desde los pesos preentrenados de YOLO11s para resolver una tarea cerrada de 10 clases de animales: mariposa, gato, gallina, vaca, perro, elefante, caballo, oveja, araña y ardilla.

El problema que resuelve es acotado y bien definido: clasificación de imagen única en 224x224 píxeles dentro de un vocabulario fijo de animales. No es un modelo generativo ni multimodal; es un clasificador CNN con salida softmax sobre 10 categorías. Su relevancia práctica radica en que ofrece un punto de partida afinado y evaluado sobre un dataset público concreto (Rapidata/Animals-10), con métricas de validación y test reportadas, lo que permite reproducir o comparar resultados sin entrenar desde cero.

El repositorio es de tamaño mínimo (0,0 GB según Hugging Face), sin descargas ni likes en el momento de la consulta, y se distribuye bajo licencia AGPL-3.0 sujeta además a los términos de licencia de Ultralytics. Está pensado para integrarse en pipelines de visión por computador mediante la librería `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s Classification (YOLO11s-cls, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; cuantización no documentada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0, sujeta a los términos de licencia de Ultralytics |
| Formato de pesos | PyTorch (`final_model.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la variante de clasificación de YOLO11s, una red convolucional de la familia YOLO11 de Ultralytics adaptada a clasificación de imagen completa en lugar de detección. La entrada se redimensiona a 224x224 píxeles y la salida es una distribución de probabilidad sobre las 10 clases de animales. Se partió de pesos preentrenados de YOLO11s y se aplicó transfer learning sobre el dataset Rapidata/Animals-10.

El dataset consta de 23.554 imágenes divididas en 18.829 de entrenamiento, 2.368 de validación y 2.357 de test. El preprocesado incluyó validación de imágenes, detección de duplicados exactos mediante SHA-256, detección de etiquetas conflictivas, detección de casi-duplicados con hashing perceptual, agrupación de casi-duplicados mediante Union-Find y partición estratificada por grupos, con verificación de fuga de datos entre splits. Los candidatos a casi-duplicado se conservaron asignándolos al mismo split para reducir la fuga. El entrenamiento usó AdamW con learning rate inicial 0,0003, weight decay 0,001, batch size 32, 50 épocas, paciencia 10 y semilla 42, con aumento de datos en línea. No se documenta uso de RLHF, DPO ni innovaciones de decodificación, por tratarse de un clasificador.

## Capacidades

- Clasificación de imagen en 10 clases cerradas de animales (mariposa, gato, gallina, vaca, perro, elefante, caballo, oveja, araña, ardilla).
- Salida de probabilidades por clase con identificador de clase top-1 y confianza asociada (`result.probs.top1`, `result.probs.top1conf`).
- Inferencia sobre imágenes individuales a 224x224 píxeles mediante la API `predict` de Ultralytics.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de fotos de fauna en aplicaciones de divulgación: el modelo etiqueta imágenes de animales domésticos y salvajes entre las 10 clases con una precisión de test del 98,09%, adecuado para catálogos educativos o galerías.
- Filtrado y organización automática de fototecas: integrado en un script por lotes con `ultralytics`, permite etiquetar y agrupar imágenes por especie dentro del vocabulario soportado.
- Preetiquetado en pipelines de anotación: el clasificador puede proponer etiquetas iniciales a revisores humanos en proyectos de curaduría de datasets de animales, reduciendo el esfuerzo manual.
- Demostraciones y prototipos de visión por computador: al ser un checkpoint pequeño y de carga rápida, sirve para validar flujos de clasificación antes de escalar a modelos mayores.
- Control de calidad en datasets: combinado con la confianza top-1, puede señalar imágenes ambiguas o fuera de distribución para revisión manual.
- Base para fine-tuning adicional: al partir de YOLO11s preentrenado y estar afinado, puede reutilizarse como inicialización para subconjuntos relacionados de especies, aunque requerirá reentrenamiento para nuevas clases.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Validation Top-1 Accuracy | 98,10% |
| Validation Top-5 Accuracy | 99,83% |
| Test Top-1 Accuracy | 98,09% |
| Test Top-5 Accuracy | 100,00% |
| Macro Precision | 97,85% |
| Macro Recall | 97,74% |
| Macro F1-Score | 97,79% |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras exactas; por el tamaño típico de YOLO11s-cls y entrada 224x224, es esperable que quepa en GPUs de consumo, pero no se documenta el dato.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño reducido del modelo, aunque no se confirma en la model card.
- Opciones de despliegue: librería `ultralytics` (PyTorch); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animals10-yolo11s-classification | no disponible | 224x224 px | Test Top-1 98,09% | AGPL-3.0 | Hugging Face |
| YOLO11s-cls preentrenado (Ultralytics) | no disponible | 224x224 px | no disponible | AGPL-3.0 | Ultralytics |
| Otros clasificadores de Animals-10 | no disponible | variable | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo reconoce las 10 clases definidas; imágenes de otras especies o categorías pueden clasificarse erróneamente.
- Las puntuaciones de confianza no garantizan la corrección de la predicción.
- El rendimiento puede degradarse en imágenes no familiares o con distribución distinta a la del dataset de entrenamiento.
- Los resultados de evaluación son específicos del dataset preparado y no necesariamente extrapolables a otros dominios.
- Licencia AGPL-3.0 con términos adicionales de Ultralytics: el uso comercial puede requerir una licencia comercial de Ultralytics; conviene revisarlo antes de producción.
- Riesgo de sesgo no documentado: la model card no detalla la composición demográfica ni la procedencia de las imágenes, por lo que no se puede evaluar el sesgo de clase o de dominio.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de sobreconfianza en clases fuera del vocabulario.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/AntonChang/animals10-yolo11s-classification
- Dataset: https://huggingface.co/datasets/Rapidata/Animals-10
- Ultralytics (documentación y licencia): https://www.ultralytics.com/
