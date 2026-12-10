# GlucoseDao/food-photo-nutrition-dinov2

## Resumen

food-photo-nutrition-dinov2 es un modelo de regresión multimodal ligero desarrollado por GlucoseDao que estima, a partir de una fotografía cenital de un plato, cinco magnitudes nutricionales: peso del alimento en gramos, energía en kilocalorías, carbohidratos, proteínas y grasas. No es un modelo generativo ni un VLM: combina un extractor de características visuales DINOv2-base congelado con cinco cabezas lineales (regresión ridge) entrenadas sobre el dataset Nutrition5k. Se distribuye como un único fichero ONNX de unos 350 MB que se ejecuta en CPU con onnxruntime, sin conexión a internet ni claves de API.

El modelo resuelve un problema acotado: el etiquetado nutricional automático de comidas a partir de imagen, orientado a aplicaciones de seguimiento de diabetes y control de carbohidratos. Su relevancia es fundamentalmente práctica y educativa: demuestra que un pipeline de encoder congelado más cabezas lineales puede ofrecer estimaciones razonables dentro de la distribución de entrenamiento con un coste computacional mínimo, y sirve como base para fine-tuning sobre fotografías propias.

La limitación principal está documentada por el propio autor: el modelo aprendió de aproximadamente 2.750 platos de una única cafetería de Google en California, fotografiados desde arriba. Fuera de ese dominio, su error de estimación de peso (unos 260 g en el Food Portion Benchmark) es peor que predecir la media del dataset (190 g), por lo que debe tratarse como un punto de partida para reentrenar, no como un contador de calorías listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-base congelado (ViT) como extractor de características + 5 cabezas lineales de regresión ridge |
| Parametros totales | no disponible (el encoder DINOv2-base ronda los 86 M; las cabezas son lineales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de una sola imagen) |
| Tipos de cuantizacion | no disponible (se distribuye un único fichero ONNX float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fichero `food_nutrition_dinov2.onnx`, ~350 MB) |

## Arquitectura y entrenamiento

El modelo no entrena el backbone: utiliza DINOv2-base de Meta (licencia Apache-2.0) tal cual, sin reentrenar. DINOv2 convierte la imagen en un vector de 1.536 dimensiones que combina el token de resumen (CLS) con la media de los tokens de parche. Sobre ese vector se ajustan cinco regresores ridge independientes, uno por cada salida (masa, kcal, carbohidratos, proteínas y grasas), entrenados con las 2.755 fotografías de entrenamiento de Nutrition5k. Los hiperparámetros se seleccionaron mediante validación cruzada agrupada por plato, evitando que un mismo plato apareciera en entrenamiento y validación a la vez.

El preprocesado es fijo: redimensionado del lado corto a 256 píxeles con interpolación bicúbica, recorte central de 224×224, normalización de píxeles a [0, 1] y transposición a formato CHW con lote. La entrada ONNX se denomina `pixels` con forma `[N, 3, 224, 224]` en float32 y la salida `nutrition` con forma `[N, 5]` en float32, con valores truncados a cero (nada negativo). No hay RLHF, DPO ni ajuste por preferencias: es un pipeline puramente supervisado de regresión. El código de generación está publicado en el repositorio glucosuite-ml (`scripts/food_encoder_embed.py`, `scripts/food_encoder_heads.py`, `scripts/export_food_onnx.py`).

## Capacidades

- Estimación de peso del alimento en gramos a partir de una fotografía cenital del plato.
- Estimación de energía en kilocalorías.
- Estimación de macronutrientes: carbohidratos, proteínas y grasas en gramos.
- Inferencia local en CPU mediante onnxruntime, sin conexión ni servicios externos.
- Ejecución por lotes: la forma de entrada `[N, 3, 224, 224]` admite varias imágenes simultáneas.
- Portabilidad a dispositivos móviles vía onnxruntime-android.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio; no procesa lenguaje natural.
- No dispone de modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Prototipado de aplicaciones de conteo de carbohidratos: integración del fichero ONNX en una app Android con onnxruntime-android para mostrar los cinco valores bajo la foto, útil como demo de concepto antes de invertir en un modelo mayor.
- Fine-tuning sobre un dominio propio: mantener DINOv2 congelado y reajustar las cinco cabezas ridge con scikit-learn usando fotografías y pesadas reales del comedor de una organización, aprovechando que el coste de reentrenamiento es de segundos o minutos en CPU.
- Talleres y docencia sobre visión por computador: el pipeline encoder congelado más regresión lineal es un ejemplo didáctico completo, con código reproducible y métricas de referencia publicadas.
- Etiquetado asistido de datasets nutricionales: preanotar peso y macros de imágenes cenitales para que un revisor humano corrija los valores, acelerando la construcción de un corpus propio.
- Investigación sobre sesgo de dominio: comparar el error en distribución (Nutrition5k) con el error fuera de distribución (Food Portion Benchmark) para estudiar cómo un encoder congelado generaliza a cocinas y vajillas distintas.
- Filtro previo en pipelines híbridos: usar la estimación barata en CPU como primera pasada y derivar solo los casos de alta incertidumbre a un VLM mayor, reduciendo el coste de inferencia en un sistema de análisis dietético.
- Aplicaciones offline de bienestar: registro aproximado de comidas en entornos sin conectividad, aceptando el margen de error documentado y sin uso clínico.

## Benchmarks y rendimiento

Evaluación del autor sobre 60 platos de test de Nutrition5k no vistos en entrenamiento (fotografías cenitales), comparada con la línea base de predecir siempre el plato medio:

| Salida | Error medio del modelo | Error medio de predecir la media |
|---|---|---|
| Peso | 29 g | 118 g |
| Energía | 56 kcal | 174 kcal |
| Carbohidratos | 5,7 g | 13,3 g |
| Proteínas | 4,5 g | 15,1 g |
| Grasas | 5,1 g | 11,7 g |

Evaluación fuera de distribución en el Food Portion Benchmark (otros alimentos y vajilla):

| Modelo | Error de peso del plato |
|---|---|
| Este modelo | ~260 g |
| Predecir la media | 190 g |
| VLMs grandes (Codex, Kimi, Qwen) | 113–144 g |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero ONNX de ~350 MB en float32 cabe en memoria RAM de cualquier portátil o teléfono.
- GPU recomendadas: no aplica; la inferencia está pensada para CPU con onnxruntime. Cualquier GPU compatible con onnxruntime (CUDA o DirectML) puede acelerar el proceso, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de memoria libre, aunque el diseño apunta a CPU.
- Opciones de despliegue: onnxruntime (Python, C++, Android, iOS), onnxruntime-android para apps móviles; no se distribuyen pesos GGUF ni safetensors, por lo que llama.cpp, Ollama, vLLM y TGI no son aplicables.
- Latencia y throughput: no disponibles de forma explícita; al tratarse de un ViT-base con cabezas lineales, la inferencia por imagen en CPU moderna es del orden de decenas de milisegundos, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / entrada | Rendimiento en peso (fuera de dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| food-photo-nutrition-dinov2 | DINOv2 congelado + cabezas ridge | ~86 M (encoder) + lineales | Imagen 224×224 | ~260 g de error | CC BY 4.0 | ONNX en Hugging Face |
| VLMs grandes (Codex, Kimi, Qwen) citados por el autor | Modelos generativos multimodales | no disponible | Contexto de texto largo + imagen | 113–144 g de error | varía según modelo | APIs o pesos abiertos |
| Línea base de la media del dataset | Predicción constante | 0 | no aplica | 190 g de error | no aplica | trivial |

No se dispone de datos comparativos adicionales sobre otros modelos especializados en estimación nutricional a partir de imagen en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio severo: entrenado con ~2.750 platos de una sola cafetería de Google en California, fotografiados desde arriba; generaliza mal a otras cocinas, vajillas, iluminaciones y ángulos.
- Fuera de distribución supera a la línea base de la media en error de peso (~260 g frente a 190 g), lo que invalida su uso directo como contador de calorías en poblaciones o entornos distintos al de entrenamiento.
- Riesgo de estimaciones erróneas sin señal de incertidumbre: el modelo devuelve cinco números sin intervalos de confianza ni indicador de fiabilidad.
- No es un dispositivo médico: el autor advierte explícitamente que nunca debe usarse para calcular dosis de insulina.
- Dependencia del preprocesado exacto (redimensionado a 256, recorte central 224×224, normalización a [0, 1]); desviarse de ese pipeline degrada la salida sin aviso.
- Solo admite fotografías cenitales de platos individuales; no maneja imágenes con múltiples platos, ingredientes ocultos ni alimentos fuera de la vista.
- Licencia CC BY 4.0: permite uso comercial con atribución a Nutrition5k (Thames et al., CVPR 2021) y a DINOv2 de Meta (Apache-2.0); es necesario conservar los créditos.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en 2026, por lo que no hay validación independiente de las métricas publicadas.
- Sin soporte de texto: no puede interpretar instrucciones, preguntas ni contexto conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/food-photo-nutrition-dinov2
- Repositorio de código glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- DINOv2-base de Meta: https://huggingface.co/facebook/dinov2-base
- Dataset Nutrition5k (Thames et al., CVPR 2021): no disponible enlace directo en la información proporcionada
