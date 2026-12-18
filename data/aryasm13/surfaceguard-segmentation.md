# aryasm13/surfaceguard-segmentation

## Resumen

SurfaceGuard AI es un ensemble de ocho redes de segmentación semántica basadas en FPN (Feature Pyramid Network) con encoders preentrenados, desarrollado por el usuario aryasm13 para la competición de Kaggle "SurfaceGuard AI: Industrial Surface Anomaly Detection" (proyecto IITM BS DL GenAI). El modelo detecta y segmenta cuatro tipos de defectos superficiales en imágenes de acero en escala de grises de 800 x 128 píxeles, devolviendo tanto máscaras de segmentación como probabilidades de presencia por cada tipo de defecto (defect_a a defect_d).

La relevancia práctica radica en su enfoque de ensemble heterogéneo: combina encoders MiT-B3, MiT-B4 y ConvNeXt-Tiny, además de dos pares de modelos estudiante entrenados con pseudoetiquetas sobre mitades del conjunto de test. El ensemble alcanzó un 0,75733 en el leaderboard público de la competición. Los pesos se distribuyen en formato safetensors en float16 (0,8 GB en total), lo que facilita su despliegue en infraestructura modesta.

Se trata de un modelo especializado de visión por computador, no de un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling ni procesamiento multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 8 redes FPN (Feature Pyramid Network) con encoders preentrenados: MiT-B3, MiT-B4 y ConvNeXt-Tiny |
| Parametros totales | No disponible (el repositorio ocupa 0,8 GB en float16 para los 8 checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 800 x 128 en gris, reescalada 2x a 256 x 1600 con 3 canales) |
| Tipos de cuantizacion | Pesos almacenados en float16; se cargan en redes float32. No se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (modelo de segmentación de imágenes) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

Cada una de las ocho redes es una FPN de `segmentation-models-pytorch` con encoder preentrenado y cabeza auxiliar de clasificación (`aux_params` con `pooling='max'` y `dropout=0.2`). La entrada es una imagen en escala de grises de 800 x 128 píxeles, reescalada 2x a 256 x 1600, repetida en 3 canales y normalizada con media y desviación estándar de ImageNet. La salida son 4 mapas de logits de máscara y 4 logits de presencia, uno por tipo de defecto.

La composición del ensemble es la siguiente: `fpn-mitb3-full` (peso 1), `fpn-convnext-tiny-full` (peso 2), `fpn-mitb4-full` (peso 1), `fpn-mitb4-full-s7` con semilla de entrenamiento 7 (peso 1), y dos pares de estudiantes MiT-B3 (V31 y V43), cada par con peso 0,5 por miembro. Los modelos "full" se entrenaron sobre train + val; los estudiantes se entrenaron sobre el split de train (y en el caso de V43 también val) más una mitad del test con pseudoetiquetas. En la competición, cada estudiante solo predecía la mitad de test en la que no había entrenado; en la demo para imágenes nuevas se promedian ambos estudiantes de cada par. El fichero `ensemble.json` contiene los pesos de la media, las vistas con flip y los umbrales de máscara, presencia y área mínima por tipo de defecto, ajustados sobre validación. `configs.json` recoge los hiperparámetros de entrenamiento de cada red. No se documenta el número de tokens ni el volumen del dataset de entrenamiento.

## Capacidades

- Segmentación semántica de cuatro tipos de defectos superficiales en acero (defect_a a defect_d) sobre imágenes de 800 x 128 en escala de grises.
- Predicción de presencia por tipo de defecto mediante logits de clasificación auxiliares con pooling máximo.
- Ensemble de ocho modelos con vistas con flip y posprocesado configurable (umbrales de máscara, umbrales de presencia y áreas mínimas por defecto).
- Inferencia sobre imágenes nuevas mediante promedio de los pares de estudiantes.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión general, audio ni modo de razonamiento.

## Casos de uso

- Inspección automática en línea de producción de acero: el modelo analiza imágenes de tiras o chapas capturadas por cámaras industriales y devuelve máscaras por tipo de defecto, permitiendo clasificar y localizar anomalías en tiempo de producción.
- Control de calidad en planta con umbrales ajustables: los umbrales de presencia y área mínima por defecto en `ensemble.json` permiten calibrar la sensibilidad del sistema según la tolerancia de cada línea de fabricación.
- Priorización de revisiones manuales: los logits de presencia por defecto permiten filtrar automáticamente las piezas que requieren inspección humana, reduciendo el volumen de revisión.
- Monitorización de deriva del proceso: el registro de la frecuencia y localización de defectos por tipo a lo largo del tiempo sirve para detectar degradaciones en el proceso de fabricación.
- Integración en pipelines de visión industrial existentes: al usar `segmentation-models-pytorch` y safetensors, los pesos se cargan directamente en redes PyTorch estándar y se integran en servicios de inferencia ya desplegados.
- Demostración interactiva y validación de concepto: la demo pública en Streamlit permite probar el pipeline completo (8 redes, flips y posprocesado) sin infraestructura propia.
- Generación de datos etiquetados para entrenamiento posterior: las máscaras predichas sobre imágenes no etiquetadas pueden servir como pseudoetiquetas para refinar modelos, tal como se hizo con los estudiantes V31 y V43.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Public leaderboard (Kaggle, SurfaceGuard AI) | 0,75733 |
| Notebook | V45 (Kaggle Version 46) |

No se han publicado resultados de benchmarks adicionales (mIoU, Dice, precisión por clase, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 0,8 GB en float16; cargando los ocho modelos en float32 simultáneamente se requeriría aproximadamente el doble, más el espacio de activaciones para entradas de 256 x 1600.
- GPU recomendadas: no disponible. Por el tamaño de los modelos (encoders MiT-B3, MiT-B4 y ConvNeXt-Tiny), cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar la inferencia de un modelo individual; el ensemble completo requiere más memoria.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de consumo con suficiente VRAM para el ensemble completo, aunque no se documentan requisitos concretos.
- Opciones de despliegue: PyTorch con `segmentation-models-pytorch` y `safetensors`; demo en Streamlit; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se apoya en encoders de la familia MiT (SegFormer) y ConvNeXt-Tiny, disponibles en `segmentation-models-pytorch`, pero no se han publicado comparativas cuantitativas con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard AI (ensemble) | No disponible | No aplica | 0,75733 en LB público de Kaggle | No disponible | Hugging Face y demo Streamlit |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo, por lo que el uso comercial queda sin garantías legales hasta que el autor la defina.
- Especialización estrecha: el modelo solo está entrenado para segmentar defectos en superficies de acero con imágenes de 800 x 128 en gris; no es transferible a otras tareas de visión sin reentrenamiento.
- Dependencia de la resolución y el preprocesado: la entrada debe reescalarse 2x a 256 x 1600, repetirse en 3 canales y normalizarse con media y desviación estándar de ImageNet; desviaciones de este pipeline degradarán los resultados.
- Riesgo de sobreajuste al conjunto de la competición: los estudiantes se entrenaron con pseudoetiquetas sobre mitades del test de la competición, lo que puede introducir sesgos hacia la distribución de ese conjunto.
- Umbrales ajustados sobre validación: los umbrales de `ensemble.json` están calibrados para el dominio de la competición y pueden requerir reajuste en entornos de producción distintos.
- Sin documentación de sesgos ni de evaluación por clase: no se reportan métricas desagregadas por tipo de defecto ni análisis de falsos positivos y negativos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Pesos en float16 cargados en redes float32: hay que respetar el procedimiento de carga documentado; no se garantiza compatibilidad con otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/aryasm13/surfaceguard-segmentation
- Demo Streamlit: https://surfaceguard-ai-23f3002123.streamlit.app
- Repositorio GitHub: https://github.com/aryasm13/dl-genai-project-26-t3
- Competición Kaggle: "SurfaceGuard AI: Industrial Surface Anomaly Detection" (IITM BS DL GenAI project, Roll No 23f3002123)
