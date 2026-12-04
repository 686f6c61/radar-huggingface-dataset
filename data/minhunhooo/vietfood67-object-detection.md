# minhunhooo/vietfood67-object-detection

## Resumen

El modelo `minhunhooo/vietfood67-object-detection` es un conjunto de pesos de detección de objetos orientado a comida vietnamita, publicado por el usuario minhunhooo y entrenado sobre el dataset VietFood67. El repositorio agrupa dos detectores: un YOLOv10b en formato PyTorch (158 MB) designado como detector principal de producción, y un YOLO26m exportado a ONNX (78,1 MB) pensado como socio opcional para un ensamblado WBF (Weighted Box Fusion). El problema que resuelve es la localización y clasificación de 68 clases (67 platos e ingredientes vietnamitas más una clase `Con nguoi (Human)`), un dominio específico que los detectores genéricos como COCO cubren mal.

El modelo está pensado como pieza de visión de un pipeline mayor de cálculo nutricional: según la model card, se integra en la aplicación FoodDetector VN y en un asesor nutricional basado en un LLM. La relevancia actual es acotada: es un modelo de nicho, sin descargas ni likes en el momento de la consulta, y con benchmarks congelados de una tesis académica más que de una evaluación independiente. Su interés real está en quien necesite detección de platos vietnamitas y quiera una base YOLO con licencia MIT.

Arquitectura de detección YOLO (familia YOLOv10b y YOLO26m), formatos PyTorch y ONNX, licencia MIT y soporte declarado de vietnamita e inglés. No es un modelo de lenguaje: no genera texto ni razona, solo devuelve cajas y clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10b (detector principal) y YOLO26m (ONNX, ensamblado opcional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX sin cuantizar) |
| Idiomas soportados | vi, en (etiquetas de clase y documentación) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (158,0 MB) y ONNX `.onnx` (78,1 MB) |
| Numero de clases | 68 (67 platos/ingredientes vietnamitas + `Con nguoi (Human)`) |
| Libreria | ultralytics |
| Tamano del repositorio | 0,2 GB |
| Pipeline | object-detection |
| Tarea | Detección de objetos (bounding boxes + clasificación) |

## Arquitectura y entrenamiento

El detector principal es un YOLOv10b, variante de la familia YOLOv10 que se caracteriza por eliminar la necesidad de supresión de no máximos (NMS) en la etapa de post-proceso mediante un diseño de asignación consistente y doble cabeza. El segundo componente es un YOLO26m exportado a ONNX, una variante más ligera que la model card describe como socio de ensamblado mediante Weighted Box Fusion (WBF), técnica que combina las cajas de varios detectores para mejorar la cobertura multiclase. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo aumentación específica; solo se indica que el entrenamiento se hizo sobre VietFood67 y que el checkpoint principal usa el optimizador SGD (según el nombre del fichero).

La información de evaluación que aporta el autor es de tipo académico: el split de validación tiene 6.602 imágenes y un holdout de fotos reales de 54 imágenes. No se documentan detalles de la función de pérdida, del número de épocas ni de las técnicas de regularización. Tampoco se indica si el modelo se inicializó desde pesos preentrenados en COCO o desde cero, un dato relevante para juzgar su capacidad de generalización.

## Capacidades

- Detección de objetos con cajas delimitadoras y clasificación en 68 clases de comida vietnamita (platos e ingredientes) más una clase `Con nguoi (Human)`.
- Salida compatible con el ecosistema Ultralytics: `model.predict()` devuelve cajas, puntuaciones de confianza y clases.
- Exportación a ONNX ya incluida en el repositorio para el componente YOLO26m.
- Posibilidad de ensamblado WBF entre los dos detectores para mejorar la cobertura multiclase.
- Inferencia sobre imágenes individuales o lotes, con umbral de confianza configurable (la model card usa `conf=0.30`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- Capacidades multilingües limitadas a las etiquetas de clase en vietnamita e inglés.

## Casos de uso

- **Cálculo nutricional automático de platos vietnamitas**: el detector identifica los platos e ingredientes presentes en una foto de comida y el pipeline posterior estima calorías y macronutrientes. Es el caso de uso original del proyecto FoodDetector VN.
- **Aplicaciones móviles de dietética**: integrar el ONNX de 78 MB en una app móvil o web para que el usuario fotografíe su comida y obtenga un desglose de ingredientes sin enviar la imagen a la nube.
- **Digitalización de menús y cartas de restaurantes**: procesar fotos de cartas o platos servidos para generar descripciones estructuradas y etiquetas de alérgenos a partir de las 67 clases reconocidas.
- **Control de calidad en cocinas industriales**: verificar que un plato servido contiene los componentes esperados comparando la detección con una receta de referencia.
- **Análisis de imágenes en estudios de nutrición**: procesar lotes de fotografías de encuestas dietéticas para cuantificar la frecuencia de platos vietnamitas consumidos.
- **Filtrado y moderación de contenido gastronómico**: clasificar imágenes de un catálogo o red social por tipo de plato vietnamita usando las etiquetas del modelo.
- **Ensamblado con otros detectores**: usar el YOLO26m ONNX como socio WBF de un detector genérico para mejorar la cobertura de clases vietnamitas en un sistema mixto.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor, que los presenta como evaluación congelada de tesis. No hay verificación independiente.

| Modelo | Split de validación (mAP@0.50 / mAP@0.50:0.95) | Holdout de fotos reales (54 imágenes, conf=0,30) | Notas |
|---|---|---|---|
| YOLOv10b (producción) | no disponible | Recall 0,811 (60/74 objetivos); 0 cajas en 0/54 imágenes | Seleccionado por robustez ante cambio de dominio |
| YOLO26m ONNX (comparación/ensamblado) | 0,951 / 0,829 (6.602 imágenes) | Recall@0,50 = 0,514 (frente a 0,730 de YOLOv10b) | Mejora la cobertura multiclase al fusionarse con YOLOv10b |

No se han publicado resultados de benchmarks estándar (COCO, MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con detectores genéricos en el mismo conjunto de prueba.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Como referencia orientativa, un YOLOv10b en FP32 ronda los 0,6-0,8 GB de VRAM en inferencia con lotes pequeños; el ONNX de 78 MB es aún más ligero. Estas cifras son estimaciones de la familia YOLO, no datos publicados por el autor.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM debería bastar para inferencia en tiempo real; para entrenamiento o ajuste fino se recomiendan GPUs de gama media-alta (RTX 3060 en adelante, A100/H100 para lotes grandes).
- **GPU de consumo**: sí cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en iGPU modestas con el ONNX.
- **Opciones de despliegue**: Ultralytics (Python), ONNX Runtime, TensorRT (previa conversión), y exportación a otros formatos soportados por Ultralytics (OpenVINO, CoreML, TFLite). No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto/licencia | Disponibilidad |
|---|---|---|---|---|
| VietFood67 (este modelo) | YOLOv10b + YOLO26m | 68 (comida vietnamita) | MIT | Pesos en HF, ONNX incluido |
| YOLOv10 (Ultralytics) | Detector genérico | 80 (COCO) | AGPL-3.0 / licencia comercial | Ampliamente disponible |
| YOLOv8 (Ultralytics) | Detector genérico | 80 (COCO) | AGPL-3.0 / licencia comercial | Ampliamente disponible |
| YOLO-World / Grounding DINO | Detector abierto de vocabulario | Texto libre | MIT / Apache-2.0 | Disponible en HF |

La comparación es limitada: no hay benchmarks públicos que enfrenten este modelo con detectores genéricos sobre VietFood67, y las alternativas genéricas no cubren las 67 clases de comida vietnamita. La ventaja principal de este modelo es la licencia MIT y la especialización; la desventaja, la falta de evaluación independiente y el reducido ecosistema.

## Limitaciones y advertencias

- **Sesgo de dominio**: entrenado exclusivamente con platos vietnamitas; el rendimiento fuera de ese dominio no está documentado y probablemente sea bajo.
- **Riesgo de alucinación**: como todo detector, puede producir falsos positivos, especialmente con la clase `Con nguoi (Human)` o con platos visualmente similares. El holdout de 54 imágenes es demasiado pequeño para extraer conclusiones robustas.
- **Evaluación limitada**: los benchmarks son de una tesis y no han sido replicados por terceros; el mAP@0.50:0.95 de 0,829 corresponde solo al YOLO26m en validación, no al detector de producción.
- **Idioma**: las etiquetas están en vietnamita e inglés; no hay soporte documentado para otras lenguas.
- **Licencia**: MIT permite uso comercial, pero el modelo depende de la librería Ultralytics, cuyo código puede tener licencia AGPL-3.0; conviene revisar la compatibilidad antes de un despliegue comercial.
- **Mantenimiento**: repositorio con 0 descargas y 0 likes en la fecha de consulta; sin garantías de soporte ni actualizaciones.
- **Producción**: no se documentan tasas de error por clase, matrices de confusión ni umbrales recomendados más allá de `conf=0.30`; es necesario validar en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhunhooo/vietfood67-object-detection
- Demo en Gradio + ZeroGPU: https://huggingface.co/spaces/minhunhooo/fooddetector-vn
- Código fuente y pipeline: https://github.com/Jralik/VietNamese-Food-Nutrition-Cal
- LLM asesor nutricional asociado: https://huggingface.co/Qwen/Qwen3.5-4B
