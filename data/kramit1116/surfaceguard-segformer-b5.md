# kramit1116/surfaceguard-segformer-b5

## Resumen

SurfaceGuard es un ensemble de cuatro modelos SegFormer con encoder MiT-B5 desarrollado por el usuario kramit1116 (Amit Kumar Verma) para la segmentación semántica a nivel de píxel de defectos superficiales en acero. El modelo resuelve un problema de visión artificial industrial: identificar y delimitar cuatro tipos de defectos (defect_a a defect_d) sobre imágenes de 800x128 píxeles en escala de grises, un caso de uso típico de inspección automática en líneas de producción siderúrgica.

El sistema combina cuatro instancias de SegFormer-B5 entrenadas con `segmentation_models_pytorch` 0.6.0, cada una con cuatro canales de salida sigmoide más una cabeza de presencia de defecto. Dos de los miembros usan muestreo estándar y dos usan muestreo ponderado por importancia hacia las imágenes de test más difíciles. En inferencia se aplica la media equitativa de los cuatro miembros con cuatro vistas de flip (TTA), una compuerta de presencia y umbrales de histéresis por clase definidos en `config.json`.

El modelo está pensado para la competición Kaggle *Industrial Surface Anomaly Segmentation* (IIT Madras BS Data Science) y no como sistema de inspección certificado. Su relevancia es la de un artefacto de referencia para segmentación de defectos con datos escasos y clases desbalanceadas, con un pipeline de inferencia completo (TTA, gate, filtro de blobs) empaquetado junto a los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer con encoder MiT-B5 (segmentation_models_pytorch 0.6.0), 4 canales de salida sigmoide + cabeza de presencia |
| Parametros totales | no disponible (cuatro miembros independientes; tamano del repo 1,3 GB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 800x128) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32) |
| Idiomas soportados | no aplica (segmentación de imágenes; sin capacidades de texto) |
| Licencia | other (no especificada; ver limitaciones) |
| Formato de pesos | state dicts PyTorch (`.pt`, fp32) en `models/*.pt` |

## Arquitectura y entrenamiento

El modelo es un ensemble de cuatro segmentadores SegFormer con encoder MiT-B5 preentrenado en ImageNet y ajustado durante 12 épocas a resolución 2x. Cada miembro produce cuatro mapas de probabilidad (uno por clase de defecto) más una salida de presencia global. La diversidad del ensemble se introduce por muestreo: dos miembros entrenados con muestreo estándar y dos con muestreo ponderado por importancia hacia las imágenes de test más rugosas.

La inferencia combina la media equitativa de los cuatro miembros y cuatro vistas de flip (TTA). Sobre esa media se aplica una compuerta de presencia que combina 0,45 de probabilidad de clase, 0,35 de la media de las 100 probabilidades de píxel más altas y 0,20 del máximo; después, umbrales de histéresis por clase y un filtro de blobs. Todos los parámetros del pipeline están en `config.json` bajo `presets`, con el preset por defecto `best_unweighted_lam4`. El bundle incluye `weights_manifest.json` con hashes SHA-256 y un `verification_report.json`.

## Capacidades

- Segmentación semántica a nivel de píxel de cuatro clases de defecto superficial (defect_a a defect_d) sobre imágenes de 800x128 en escala de grises.
- Detección de presencia de defecto mediante cabeza dedicada y compuerta de decisión configurable.
- Salida en formato de competición: máscaras, RLE, áreas por clase, puntuaciones de compuerta y overlay RGB.
- Test-time augmentation con cuatro vistas de flip, integrada en el predictor.
- Umbrales de histéresis por clase y filtro de blobs configurables por preset.
- Script de inferencia (`inference.py`) y demo web local (`app.py`) incluidos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Inspección de superficies de acero en línea: el modelo segmenta defectos sobre imágenes de 800x128 capturadas por cámaras industriales y devuelve máscaras y áreas, útiles para clasificar la gravedad del defecto y activar el rechazo de pieza.
- Prototipado de sistemas de control de calidad: el pipeline completo (TTA, gate, umbrales) permite montar un banco de pruebas rápido antes de invertir en un sistema certificado.
- Análisis offline de lotes históricos: procesar imágenes archivadas para cuantificar la tasa de defectos por clase y correlacionarla con parámetros de producción.
- Investigación en segmentación con clases desbalanceadas: el ensemble con muestreo ponderado por importancia sirve como referencia reproducible para experimentos con defect_a, la clase más débil.
- Generación de datasets anotados asistida: las máscaras predichas pueden usarse como preanotación para revisión humana en nuevas líneas de producto.
- Demo interactiva para validación con stakeholders: `app.py` levanta una interfaz local que muestra overlay y métricas por imagen sin necesidad de infraestructura adicional.
- Evaluación comparativa de arquitecturas de segmentación: el bundle permite medir el efecto de TTA, gate y ensemble frente a un SegFormer-B5 individual sobre el mismo conjunto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Kaggle public leaderboard | 0,75203 (preset `best_unweighted_lam4`) |
| Reproducibilidad (6 imágenes de test) | Dice medio 1,0000, mínimo 0,9999 frente al fichero puntuado |
| Validación honesta tipo test (ensemble) | 0,77 |
| Validación normal, score micro | 0,7934 |
| Validación normal, Dice a-d | [0,5274, 0,5733, 0,734, 0,8055] |
| Validación tipo test (re-weighted), score micro | 0,7732 |
| Validación tipo test, Dice a-d | [0,4187, 0,5603, 0,7212, 0,8086] |

La métrica de competición es 0,7 x Dice de foreground + 0,2 x score de falsos positivos + 0,1 x accuracy en imágenes vacías. El conjunto de validación tiene 1.708 imágenes retenidas. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 1,3 GB en fp32 y se cargan cuatro modelos simultáneamente, por lo que se recomienda al menos 8-12 GB de VRAM para inferencia en GPU.
- GPU recomendadas: cualquier GPU con suficiente VRAM para cuatro SegFormer-B5 en fp32; el código usa CUDA si está disponible.
- Cabe en GPU de consumo: probablemente en RTX 3090, RTX 4090 y similares con 24 GB; en GPUs de 8 GB puede requerir cargar miembros secuencialmente o mover a CPU.
- Opciones de despliegue: script `inference.py` (CLI), `app.py` (demo web local) y uso programático vía `SurfaceGuardPredictor`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, este ensemble se sitúa en la categoría de segmentadores SegFormer-B5 ajustados para detección de defectos, pero no hay resultados publicados de alternativas sobre el mismo conjunto de datos que permitan una comparación numérica.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SurfaceGuard SegFormer-B5 (este) | no disponible (4 miembros) | 800x128 | other | Hugging Face |
| SegFormer-B5 base (nvidia) | ~82 M | variable | Apache 2.0 | Hugging Face |
| Alternativas de segmentación de defectos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y validado únicamente sobre las imágenes grises de 800x128 de la competición; otras imágenes se redimensionan sin validación.
- Rendimiento más débil en superficies rugosas, especialmente en defect_a (Dice 0,4187 en validación tipo test).
- Es una ayuda a la decisión, no un sistema de inspección certificado; no debe usarse como única barrera de calidad en producción.
- Licencia "other" sin texto especificado: es imprescindible contactar con el autor antes de cualquier uso comercial o de redistribución de pesos.
- Entrenado con datos de una competición Kaggle: revisar las reglas de la competición antes de compartir los pesos públicamente.
- Riesgo de falsos positivos y negativos en imágenes fuera de distribución; la compuerta de presencia mitiga pero no elimina este riesgo.
- Sin soporte multilingüe ni de texto; no aplica a tareas de NLP.
- El repositorio es privado según la model card (requiere token de Hugging Face para descargar).
- Solo 11 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kramit1116/surfaceguard-segformer-b5
- Repositorio de segmentation_models_pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- Paper de SegFormer: https://arxiv.org/abs/2105.15203
- Competición Kaggle *Industrial Surface Anomaly Segmentation* (IIT Madras BS Data Science): no disponible en la información proporcionada.
