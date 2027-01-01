# LLukas22/ferrisfeast-plate-lens

## Resumen

FerrisFeast Plate Lens es un modelo de visión por computador para clasificación multi-etiqueta de alimentos y estimación de raciones y macronutrientes a partir de una única fotografía RGB de un plato. Lo desarrolla LLukas22 como componente del proyecto FerrisFeast (una aplicación de seguimiento calórico), y está orientado a inferencia en el navegador mediante ONNX y WebGPU.

El modelo parte del backbone `facebook/dinov2-with-registers-small` (unos 24,53 M de parámetros) y añade dos cabeceras: un decodificador de consultas que predice la presencia de 514 clases de alimentos alemanes y los gramos estimados por alimento, y una cabeza de totales que estima directamente kcal, masa, grasa, carbohidratos y proteína del plato completo. Las clases están mapeadas a las tablas de composición nutricional alemana BLS 4.0 y suiza Swiss 7.1.

Su relevancia radica en que demuestra que un modelo de estimación nutricional por imagen puede ejecutarse íntegramente en el cliente (47,48 MiB en FP16 ONNX, con operadores nativos de WebGPU), sin depender de modelos de profundidad ni de operadores de cuantización entera no soportados en GPU. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (DINOv2 with registers, small) con cabecera de decodificación por consultas (ML-Decoder, 2 capas de cross-attention) y MLP de totales |
| Parametros totales | 24.531.849 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada 280 × 364 px, 520 parches de 14 px |
| Tipos de cuantizacion | FP16 (ONNX); pesos PyTorch en FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | Alemán (etiquetas y catálogo de alimentos en alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16, 47,48 MiB), safetensors (FP32, ~93,6 MiB), config.json, JSON de catálogo de clases |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-with-registers-small` con entrada de 280 × 364 píxeles en letterbox 4:3 con relleno de la media de ImageNet, lo que produce 20 × 26 = 520 parches de 14 px. Para la exportación a ONNX, los `position_embeddings` interpolados de DINOv2 se fijan para esa resolución, de modo que el grafo no contiene operadores de redimensionado `bicubic_aa`.

La cabeza principal, `QueryDecoder`, emplea 514 consultas aprendidas (una por clase de alimento alemán) y dos capas de cross-attention pre-norm con arquitectura ML-Decoder (`d=256`, 8 cabezas), que producen logits de presencia por clase y `log(grams)` por alimento. La cabeza `TotalsHead` es un MLP sobre la concatenación `[CLS, mean_patch]` (`768 → 512 → 5`) que predice `log1p([kcal, mass_g, fat_g, carbs_g, protein_g])`. Una capa `NutritionLayer` congelada de dimensión (514, 8) contiene la matriz nutricional por gramo, construida a partir de BLS 4.0 / Swiss 7.1 (491 clases), valores verificados de Nutrition5k por 100 g (16 clases) y un fallback genérico (7 clases).

Los datos de entrenamiento provienen de los conjuntos `LLukas22/ferrisfeast-plate-lens-data`, `LLukas22/ferrisfeast-mirage-data` y `shalev396/calorie-lens-data`. La arquitectura adapta `shalev396/calorie-lens` (licencia MIT). No se documenta en la información disponible el número de tokens ni de imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo discriminativo de este tipo). Los pesos publicados en `model.safetensors` corresponden a la época 9 con EMA. La paridad ONNX frente a PyTorch FP32 sobre entrada aleatoria es de diferencia máxima absoluta 0,00081 en `logits`, 0,00071 en `log_grams` y 0,00029 en `log_totals`.

## Capacidades

- Clasificación multi-etiqueta de alimentos con 514 clases del catálogo alemán, con umbral de visualización de 0,625.
- Estimación de gramos por alimento mediante pesos de porción aprendidos, con fallback a `median_grams` para clases sin pesajes y reescalado exacto opcional si el usuario introduce el peso total del plato.
- Cálculo de macronutrientes por alimento (kcal, proteína, carbohidratos, grasa, fibra, azúcares, grasa saturada, sodio) a partir de la matriz nutricional BLS 4.0 / Swiss 7.1.
- Estimación directa de totales del plato (kcal, masa, grasa, carbohidratos, proteína) mediante la cabeza `TotalsHead`.
- Ejecución en dispositivo con ONNX FP16 y operadores nativos de WebGPU, sin necesidad de servidor.
- Integración con tablas de composición nutricional alemana (BLS 4.0) y suiza (Swiss 7.1) mediante códigos por clase.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Idiomas: únicamente alemán en el catálogo de etiquetas.

## Casos de uso

- Registro dietético en el navegador: el usuario fotografía su plato en una aplicación web y el modelo devuelve alimentos detectados, gramos estimados y macronutrientes, todo ejecutado localmente con ONNX WebGPU sin enviar imágenes a un servidor, lo que reduce riesgos de privacidad.
- Aplicación móvil de seguimiento calórico offline: al ser un ONNX de 47,48 MiB, cabe en el paquete de una app y permite estimaciones sin conexión, útiles en comedores o entornos con conectividad limitada.
- Precarga editable en formularios de nutrición: las predicciones del modelo se presentan como borrador editable respaldado por entradas verificadas del catálogo, de modo que el usuario corrige alimentos y pesos antes de guardar.
- Análisis de menús en comedores y restauración colectiva alemana: el catálogo de 514 clases con códigos BLS permite agregar estimaciones de macronutrientes por plato en lotes de fotografías tomadas en condiciones controladas, donde el F1 sobre Nutrition5k alcanza 66,34.
- Investigación en estimación de porciones: el modelo sirve como referencia reproducible y ligera para comparar métodos de estimación de peso por alimento, con un error mediano relativo de gramos del 31,6 % frente al 33 % de la línea base de adivinar el peso habitual.
- Filtrado y etiquetado asistido de imágenes de alimentos: en pipelines de curación de datasets, el modelo puede preetiquetar 514 clases en fotografías de platos, acelerando la revisión manual posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test retenido de FerrisFeast Mirage (881 fotos), con coincidencia exacta de cadena alemana para contar aciertos:

| Metrica | Valor |
|---|---|
| F1 en todas las fotos (alimentos alemanes) | 51,5 |
| F1 en fotos de teléfono (alimentos alemanes) | 36,82 |
| F1 en Nutrition5k (alimentos alemanes) | 66,34 |
| F1 en Flavoria (alimentos alemanes) | 47,52 |
| F1 en FoodSeg103 (alimentos alemanes) | 60,89 |
| Error mediano relativo de gramos en alimentos pesados (%) | 31,6 |
| PMAE directo de kcal por plato en Nutrition5k (%) | 18,22 |
| PMAE directo de masa por plato en Nutrition5k (%) | 13,61 |
| PMAE directo de masa por plato en Flavoria (%) | 19,33 |

La model card compara estos resultados con `ferrisfeast-mirage` (22 MB WASM): F1 global de 24,4 % frente al 51,5 % de Plate Lens, error mediano de gramos del 50 % frente al 31,6 %, y la línea base de adivinar siempre el peso habitual se sitúa en el 33 %. Para Nutrition5k, la precisión declarada es del 70,0 % y la exhaustividad del 63,1 %; en fotos de teléfono, 47,2 % de precisión y 30,2 % de exhaustividad; en Flavoria, 44,6 % de precisión y 50,8 % de exhaustividad. La model card también menciona un 60,3 % de alimentos dentro de un factor 1,5 y un umbral de visualización de 0,625.

## Requisitos de hardware

- VRAM estimada para inferencia: el ONNX FP16 ocupa 47,48 MiB, de modo que la memoria de trabajo se mantiene muy por debajo de 1 GB en ejecución sobre WebGPU o CPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta de navegador; para la ruta PyTorch/ONNX Runtime en servidor, GPU modestas como NVIDIA T4, L4 o RTX con soporte FP16 son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con WebGPU (integrada o dedicada) y también en CPU con ONNX Runtime, ya que el autor evita operadores CPU-only.
- Opciones de despliegue: ONNX Runtime con WebGPU en navegador, ONNX Runtime en servidor, PyTorch con `model.py` y `predict.py` incluidos en el repositorio, y conversión a otros formatos desde los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la GPU y del runtime WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Clases / salida | Licencia | Formato | Rendimiento declarado |
|---|---|---|---|---|---|---|
| FerrisFeast Plate Lens | 24,53 M | DINOv2 with registers small | 514 clases alemanas + gramos + totales | Apache 2.0 | ONNX FP16, safetensors | F1 global 51,5 % en test Mirage |
| ferrisfeast-mirage | no disponible (WASM de 22 MB) | no disponible | alimentos + porciones | no disponible en esta ficha | WASM | F1 global 24,4 % en el mismo test |
| shalev396/calorie-lens | no disponible | no disponible | clases de alimentos y raciones | MIT | no disponible en esta ficha | no disponible en esta ficha |
| facebook/dinov2-with-registers-small | 24,53 M (aproximado, backbone base) | DINOv2 | embeddings de propósito general | Apache 2.0 | safetensors | no aplica (no clasifica alimentos) |

## Limitaciones y advertencias

- Estimaciones aproximadas: el propio autor advierte de que las estimaciones de alimentos y porciones a partir de una sola foto son todavía bastas, especialmente con ángulos arbitrarios de cámara y con grasas o salsas ocultas.
- Riesgo de error en el reconocimiento: el F1 en fotos de teléfono es de 36,82 y el error mediano de gramos del 31,6 %, por lo que las predicciones deben presentarse como vista previa editable respaldada por entradas verificadas del catálogo.
- Cobertura lingüística restringida a alemán: las etiquetas, el catálogo BLS y los códigos nutricionales corresponden a alimentos alemanes y suizos; no hay soporte documentado para etiquetas en otros idiomas.
- Dependencia de la tabla nutricional: las clases sin pesajes en el conjunto de entrenamiento usan `median_grams` como estimación por defecto, lo que aumenta el error en porciones atípicas.
- Sin datos de sesgo publicados: no se documentan análisis de sesgo por tipo de cocina, iluminación, etiqueta o demografía.
- Licencia Apache 2.0 sin restricciones documentadas para uso comercial, aunque se deben respetar las atribuciones de los datasets y modelos base incluidos en `NOTICE` (entre ellos el backbone Apache 2.0 y la arquitectura MIT de `shalev396/calorie-lens`).
- Restricciones técnicas del export ONNX: la resolución de entrada está fijada en 280 × 364 con los `position_embeddings` ya interpolados, por lo que no se debe cambiar la resolución sin reexportar el modelo.
- Cita de benchmarks no verificados: todos los resultados de la model card figuran como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LLukas22/ferrisfeast-plate-lens
- Repositorio del proyecto (CalorieTracker): https://github.com/LLukas22/CalorieTracker
- Modelo base DINOv2 with registers small: https://huggingface.co/facebook/dinov2-with-registers-small
- Arquitectura de referencia calorie-lens: https://huggingface.co/shalev396/calorie-lens
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/LLukas22/ferrisfeast-plate-lens-data
- Dataset Mirage: https://huggingface.co/datasets/LLukas22/ferrisfeast-mirage-data
- Dataset calorie-lens: https://huggingface.co/datasets/shalev396/calorie-lens-data
- Modelo comparado ferrisfeast-mirage: https://huggingface.co/LLukas22/ferrisfeast-mirage
