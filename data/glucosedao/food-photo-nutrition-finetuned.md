# GlucoseDao/food-photo-nutrition-finetuned

## Resumen

food-photo-nutrition-finetuned es un modelo de visión por computador desarrollado por GlucoseDAO (a través de su herramienta glucosuite-ml) que estima la composición nutricional de una comida a partir de una única fotografía. Concretamente, recibe una imagen RGB de 224 × 224 píxeles y devuelve cinco valores numéricos: peso en gramos, kilocalorías, carbohidratos, proteínas y grasas. El modelo parte de DINOv2-small de Meta (un vision transformer de unos 22 millones de parámetros) afinado de extremo a extremo con una capa lineal que mapea el token de resumen y la media de tokens de parche a esas cinco salidas.

El modelo está empaquetado en formato ONNX con un tamaño de repositorio de 0,1 GB (88 MB según la model card) y está diseñado explícitamente para ejecutarse de forma offline en un teléfono móvil. Forma parte del ecosistema GlucoSuite, orientado a aplicaciones de seguimiento de glucosa y diabetes. Su relevancia radica en la promesa de estimación nutricional en el dispositivo sin conexión, aunque la propia model card es inusualmente honesta sobre sus limitaciones: en fotos de móvil de personas reales (conjunto CGMacros) su error es peor que simplemente adivinar la comida media.

La licencia es Apache-2.0, lo que facilita su uso comercial, aunque el entrenamiento incorpora MM-Food-100K, cuya licencia OpenRAIL-M impone restricciones adicionales que conviene revisar. El modelo se publicó en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer DINOv2-small (Meta) afinado de extremo a extremo, con una capa lineal desde el token de resumen y la media de tokens de parche a 5 salidas |
| Parametros totales | Aproximadamente 22 millones (encoder DINOv2-small) mas la cabeza lineal |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 224 × 224 píxeles) |
| Tipos de cuantizacion | No disponible (el artefacto publicado es ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de imagen a numeros, sin componente de lenguaje) |
| Licencia | Apache-2.0 (con la salvedad de la licencia OpenRAIL-M de MM-Food-100K en los datos de entrenamiento) |
| Formato de pesos | ONNX (repositorio de 0,1 GB; modelo de 88 MB) |

## Arquitectura y entrenamiento

La red es un DINOv2-small de Meta (vision transformer de aproximadamente 22 millones de pesos, licencia Apache-2.0) afinado de extremo a extremo. Sobre el token de resumen y la media de los tokens de parche se aplica una única capa lineal que produce las cinco salidas. Cada salida se aprende como log(1 + valor), centrada y escalada, con una pérdida Huber calculada únicamente donde la foto dispone de esa etiqueta, lo que permite entrenar con datasets que no cubren todas las variables nutricionales.

El entrenamiento utilizó todas las fotos de entrenamiento de cuatro datasets de comida pesada (Nutrition5k, NutritionVerse-Real, Food Portion Benchmark solo para peso, OmniFood8K) más las 81.998 fotos de MM-Food-100K (comidas caseras y de restaurante; sus valores nutricionales son estimaciones de un modelo grande, no pesajes reales). En total, 93.959 fotos de entrenamiento, con un décimo de los platos reservado para monitorizar el progreso. Los hiperparámetros fueron: 8 épocas, batch de 48, AdamW con learning rate de 2e-05 para el encoder y 20 veces mayor para la cabeza, weight decay de 0,05, warm-up durante el primer décimo y decaimiento coseno, precisión media, y aumentación con recortes y volteos aleatorios. Se verificó que no hubiera fotos casi duplicadas de DFood-TJ ni de CGMacros en el entrenamiento. El código está en glucosuite-ml (`scripts/finetune_food_encoder.py`, commit 37cd23f) y el empaquetado en `scripts/food_finetuned_package.py`.

## Capacidades

- Regresión nutricional a partir de imagen: estima peso (g), kcal, carbohidratos (g), proteínas (g) y grasas (g) de una comida fotografiada.
- Entrada de imagen fija: float32 `[N, 3, 224, 224]`, RGB en [0, 1]; redimensionado del lado corto a 256 px y recorte central de 224 × 224; la normalización de color está incluida en el modelo.
- Salida numérica: float32 `[N, 5]` con los valores `mass_g, kcal, carbs_g, protein_g, fat_g`, nunca negativos.
- Inferencia offline en dispositivo: empaquetado en ONNX de 88 MB, pensado para ejecutarse en un teléfono sin conexión.
- Verificación de despliegue: incluye `reference.png` y `reference.json` con los números esperados y su tolerancia para comprobar que un teléfono calcula lo mismo que se midió.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen a números.

## Casos de uso

- Registro dietético asistido en aplicaciones móviles: el usuario fotografía su plato y la app muestra una estimación inicial de carbohidratos, kcal, proteínas y grasas que el usuario corrige manualmente; el tamaño de 88 MB y la inferencia offline lo hacen adecuado para ejecutarse en el propio teléfono.
- Aplicaciones de seguimiento de diabetes (ecosistema GlucoSuite): como punto de partida para estimar la carga de carbohidratos de una comida antes del cálculo de insulina, siempre con corrección humana y nunca como medición.
- Diarios alimentarios de bajo esfuerzo: capturar fotos de las comidas a lo largo del día para generar un registro aproximado de ingesta, útil en estudios observacionales donde la precisión absoluta importa menos que la tendencia.
- Filtrado y priorización de imágenes en pipelines de datos: preetiquetar grandes volúmenes de fotos de comida con valores nutricionales aproximados antes de una revisión humana o de un pesaje real.
- Educación nutricional: mostrar de forma inmediata una estimación orientativa del contenido calórico y de macronutrientes de un plato para concienciar sobre el tamaño de las raciones.
- Prototipado e investigación en visión aplicada a alimentación: servir de línea base reproducible (con código y pesos ONNX) para comparar nuevas técnicas de regresión nutricional frente a un modelo pequeño y desplegable en dispositivo.
- Comprobación de despliegue en dispositivos: usar `reference.png` y `reference.json` para validar que la implementación ONNX en un teléfono concreto reproduce los números de referencia.

## Benchmarks y rendimiento

Error absoluto medio con intervalo del 95 %, en comida no vista durante el entrenamiento (DFood-TJ: 3.280 fotos de comidas chinas, ninguna usada en entrenamiento):

| Modelo | Carbohidratos (g) | Grasas (g) | Proteínas (g) | kcal |
|---|---|---|---|---|
| Este modelo | 17,3 [16,8; 17,7] | 8,1 [7,7; 8,4] | 6,2 [6,0; 6,4] | 103,9 [100,7; 107,2] |
| Qwen4-35B-A3B (modelo visión-lenguaje grande) | 17,4 | 8,4 | 7,2 | 142 |
| Adivinar la media de DFood-TJ | 27,7 | 10,9 | 9,1 | 196 |

Error absoluto medio en carbohidratos sobre fotos de móvil de personas reales (CGMacros, nunca usado en entrenamiento):

| Modelo | Las 1.352 comidas | 516 comidas elegidas por los participantes |
|---|---|---|
| Este modelo | 33,1 [31,6; 34,9] | 26,4 [23,4; 30,2] |
| Qwen4-35B-A3B | 29,7 [28,2; 31,6] | 27,3 [24,2; 30,9] |
| Adivinar la media de la comida | 27,6 [26,4; 29,2] | 29,4 [26,4; 33,0] |

En fotos reservadas de los tipos de comida con los que se entrenó (60 platos de test de Nutrition5k): carbohidratos con error de 5,5 g, kcal con error de 37 y peso con error de 19 g. Con el redimensionado bilineal que usa la app, el error de carbohidratos en esos mismos 60 platos es de 5,51 g frente a 5,50 g con el redimensionado bicúbico del entrenamiento (`app_check.json`).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo ONNX ocupa 88 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos unos cientos de MB libres.
- GPU recomendadas: cualquier GPU moderna sirve; para servidor, A100, H100 o L4 son sobredimensionadas para este modelo. En dispositivo, la CPU o el acelerador neural del teléfono es el objetivo real.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (formato publicado); no se detallan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (carbohidratos, DFood-TJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| food-photo-nutrition-finetuned | ~22 M | Imagen 224 × 224 | 17,3 g de error absoluto medio | Apache-2.0 (datos con OpenRAIL-M) | ONNX, 88 MB, offline en móvil |
| Qwen4-35B-A3B | 35B totales (MoE) | Modelo visión-lenguaje de propósito general | 17,4 g de error absoluto medio | No disponible en la información | Modelo grande, no desplegable en móvil |
| Adivinar la media del dataset | No aplica | No aplica | 27,7 g de error absoluto medio | No aplica | Línea base trivial |

## Limitaciones y advertencias

- En fotos de móvil de personas reales (CGMacros), el error de carbohidratos (33,1 g) es peor que adivinar la media de la comida (27,6 g); el modelo debe usarse como número de partida a corregir, nunca como medición.
- No es un dispositivo médico; la model card lo califica explícitamente de código de investigación.
- El rendimiento depende del tipo de comida: funciona razonablemente en los tipos vistos en entrenamiento (Nutrition5k) pero se degrada en comidas fuera de distribución.
- Parte de los datos de entrenamiento (MM-Food-100K) tienen valores nutricionales estimados por un modelo grande, no pesados, lo que introduce ruido en las etiquetas.
- La licencia OpenRAIL-M de MM-Food-100K nombra usos no permitidos (por ejemplo, consejo médico sin un profesional); hay que revisarla antes de construir sobre el modelo.
- No dispone de componente de lenguaje ni capacidades multilingües, de tool calling ni de agentes.
- Riesgo de alucinación en sentido amplio: puede producir estimaciones plausibles pero incorrectas, especialmente en raciones grandes o composiciones ambiguas.
- No se detallan sesgos demográficos ni geográficos más allá de la composición de los datasets (predominio de comidas chinas en la evaluación DFood-TJ y de comidas de estudio en CGMacros).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/food-photo-nutrition-finetuned
- DINOv2-small (Meta): https://huggingface.co/facebook/dinov2-small
- Código glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Dataset Nutrition5k: https://github.com/google-research-datasets/Nutrition5k
- Dataset NutritionVerse-Real: https://www.kaggle.com/datasets/nutritionverse/nutritionverse-real
- Dataset Food Portion Benchmark: https://huggingface.co/datasets/issai/Food_Portion_Benchmark
- Paper OmniFood8K: https://arxiv.org/abs/2604.12356
- Dataset MM-Food-100K: https://huggingface.co/datasets/Humanbased-AI/MM-Food-100K
