# JTech-Dev/yll-scene-v2-semantic

## Resumen

YLL Scene v2 Semantic es un modelo de segmentación semántica de imágenes desarrollado por JTech-Dev dentro del proyecto YLL (YOLO-LiDAR-Lightweight AI). Su función es clasificar cada píxel de una imagen RGB en una de cinco clases de escena: `other`, `wall`, `floor`, `road` y `sidewalk`. El modelo está pensado para su despliegue final en una Raspberry Pi 4B, por lo que se distribuye como un export NCNN en FP32 a resolución 320 × 320.

Se trata de un fine-tuning de YOLO26n-sem (la variante nano de la familia YOLO26 para segmentación semántica) partiendo del checkpoint `yolo26n-sem-ade20k.pt`, entrenado durante 20 épocas sobre un subconjunto de anotaciones de píxel de ADE20K y COCO-Stuff. El resultado es un modelo ligero orientado a edge computing que prioriza la latencia y el consumo de recursos sobre la precisión máxima, y que se integra en el pipeline YLL donde la máscara semántica aporta la localización de superficies mientras el LiDAR proporciona la distancia métrica.

La relevancia actual del modelo radica en su enfoque de despliegue extremo: inferencia en CPU sobre Raspberry Pi 4B con NCNN, sin GPU, y con un conjunto de clases reducido y específico para navegación y percepción de escena. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado métricas de precisión contra verdad de campo en la Raspberry Pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-sem (familia YOLO26, variante nano, segmentación semántica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 320 × 320 en el export NCNN; 512 px en entrenamiento) |
| Tipos de cuantizacion | FP32 (export NCNN); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de visión sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN (`model.ncnn.bin`, `model.ncnn.param`); checkpoint original `best.pt` en PyTorch referenciado en el manifiesto |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de YOLO26n-sem, la variante nano de la familia YOLO26 de Ultralytics para segmentación semántica. El checkpoint de partida es `yolo26n-sem-ade20k.pt`, preentrenado en ADE20K. Sobre esa base se realizaron 20 épocas adicionales de entrenamiento utilizando un subconjunto de anotaciones de píxel de ADE20K y COCO-Stuff, con 50.000 imágenes de entrenamiento y 2.000 de validación pública.

El entorno de entrenamiento fue Google Colab con una Tesla T4, Ultralytics 8.4.218 y PyTorch 2.14.1+cu130, con entrada RGB de 512 px en formato letterbox y semilla 42. El export final distribuido en el repositorio es un NCNN en FP32 a 320 × 320, seleccionado a partir del `best.pt` de la ejecución `semantic_train50k01`. El repositorio incluye un `export_manifest.json` con los hashes SHA-256 del checkpoint original y de los ficheros convertidos, lo que permite verificar la trazabilidad entre el modelo PyTorch y el export NCNN.

No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión. Tampoco se detallan innovaciones arquitectónicas específicas más allá de las propias de la familia YOLO26.

## Capacidades

- Segmentación semántica densa por píxel de imágenes RGB en cinco clases: `other` (0), `wall` (1), `floor` (2), `road` (3) y `sidewalk` (4).
- Inferencia en CPU mediante NCNN, orientada a dispositivos de borde como Raspberry Pi 4B.
- Integración con la librería Ultralytics (`YOLO(..., task="semantic")`) y acceso a la máscara resultante mediante `result.semantic_mask.data`.
- Entrada de imagen a 320 × 320 en el export NCNN (512 px en el entrenamiento y evaluación en PyTorch).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades más allá de la imagen de entrada y la máscara de salida.

## Casos de uso

- Navegación asistida en interiores sobre Raspberry Pi 4B: el modelo clasifica píxeles de pared, suelo y otras superficies en tiempo de ejecución sobre CPU, proporcionando al sistema YLL la localización de superficies que el LiDAR complementa con distancias métricas. Es adecuado porque el export NCNN a 320 × 320 está optimizado para el hardware objetivo.
- Percepción de escena en robótica de bajo coste: un robot móvil equipado con cámara RGB y Raspberry Pi puede usar la máscara semántica para distinguir suelo transitable, paredes y obstáculos de otras categorías, integrándola con la odometría y el LiDAR del proyecto YLL.
- Segmentación de vía y acera en vehículos o sistemas de asistencia de bajo presupuesto: las clases `road` y `sidewalk` permiten separar calzada de acera en imágenes de cámara, útil en prototipos de navegación urbana o análisis de accesibilidad.
- Análisis de escenas de interior para accesibilidad: la combinación de `wall`, `floor` y `other` permite generar mapas de superficies en pasillos, habitaciones o espacios públicos a partir de vídeo grabado, con inferencia en CPU.
- Pipeline de etiquetado asistido en edge: el modelo puede preanotar máscaras semánticas de cinco clases sobre vídeo capturado en campo y servir como punto de partida para revisión humana, reduciendo el coste de anotación en proyectos de robótica.
- Monitorización de espacios con hardware limitado: al ejecutarse en NCNN sobre CPU, puede desplegarse en dispositivos sin GPU para segmentar escenas de forma continua en aplicaciones de vigilancia o control de presencia, siempre que las clases de interés estén entre las cinco soportadas.
- Investigación en percepción ligera: sirve como baseline reproducible (con semilla 42, entorno documentado y manifiesto de export) para comparar técnicas de segmentación semántica en dispositivos de borde.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la evaluación del checkpoint PyTorch `best.pt` sobre 2.000 imágenes de validación pública:

| Evaluación | mIoU | Precisión por píxel |
|---|---:|---:|
| Entrada 512 px | 0,6630 | 0,8908 |
| Entrada 320 px | 0,6300 | 0,8784 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de segmentación semántica. Tampoco se han publicado métricas de precisión del export NCNN contra verdad de campo en Raspberry Pi 4B: la prueba de campo del 14 de diciembre de 2026 solo confirma que en 15 muestras de una escena de pared en un rig fijo apareció la clase `wall`, sin medición de exactitud por píxel.

## Requisitos de hardware

- VRAM: no aplica en el despliegue objetivo, ya que el export NCNN está pensado para inferencia en CPU. El entrenamiento se realizó en una Tesla T4 (16 GB) de Google Colab.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU. Para reentrenamiento, una T4 o superior es suficiente según el entorno documentado.
- Cabe en GPU de consumo: sí, aunque el caso de uso principal es CPU; el tamaño nano de la familia YOLO26 permite inferencia en GPUs de consumo como RTX 3060 o superiores, aunque no se documentan requisitos concretos.
- Despliegue: NCNN mediante Ultralytics (`ultralytics==8.4.218` y `ncnn`), con inferencia en CPU y `imgsz=320`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. No se han publicado tiempos de inferencia medidos en Raspberry Pi 4B ni en otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de categoría, el modelo parte de YOLO26n-sem (Ultralytics) y comparte familia con los modelos de segmentación semántica de Ultralytics, pero no se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a alternativas como SegFormer, DeepLabV3 o las propias variantes YOLO26-sem de mayor tamaño. Los datos de parámetros totales del modelo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Conjunto de clases muy reducido (cinco): cualquier objeto o superficie fuera de `other`, `wall`, `floor`, `road` y `sidewalk` se agrupa en `other`, lo que limita su uso en escenas con categorías más ricas.
- Precisión moderada: mIoU de 0,6630 a 512 px y 0,6300 a 320 px en validación pública; el export NCNN a 320 px es la variante distribuida, por lo que el rendimiento esperado en producción se acerca al valor inferior.
- Sin validación métrica en el dispositivo objetivo: la prueba en Raspberry Pi 4B solo confirma la presencia de la clase `wall` en 15 muestras, sin exactitud por píxel contra verdad de campo.
- Riesgo de alucinación de máscaras: como todo modelo de segmentación, puede asignar clases incorrectas en condiciones de iluminación adversas, oclusiones o dominios visuales distintos a ADE20K y COCO-Stuff.
- La máscara semántica no proporciona distancia métrica: en el proyecto YLL la distancia se obtiene del LiDAR y de la correspondencia entre sensores, no del modelo.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado y puede restringir el uso comercial en productos propietarios; además, Ultralytics aplica su propia licencia que debe revisarse para uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.
- Documentación mayoritariamente en coreano: la model card está redactada en coreano, lo que puede dificultar la integración para equipos no familiarizados con el idioma.
- Entrada fija a 320 × 320 en el export NCNN: imágenes de mayor resolución deben redimensionarse, lo que puede degradar la precisión en escenas con detalles finos.

## Enlaces

- Hugging Face: https://huggingface.co/JTech-Dev/yll-scene-v2-semantic
- Proyecto YLL (GitHub): https://github.com/Protocol314/YLL
- Código Python y notebooks de YLL: https://github.com/Protocol314/YLL-Python-Code
- Registro de entrenamiento y evaluación (Colab handoff): https://github.com/Protocol314/YLL/blob/main/docs/11_COLAB_HANDOFF.md
- Resultados de campo en Raspberry Pi: https://github.com/Protocol314/YLL/blob/main/docs/23_PI_FIELD_RESULTS.md
- Notebook de fine-tuning: https://github.com/Protocol314/YLL/blob/main/notebooks/YLL_colab_yolo26n_scene_finetune.ipynb
- Archivo público en Cloudflare: https://yll-code.jtech-co.workers.dev/
- Licencia de Ultralytics: https://www.ultralytics.com/license
