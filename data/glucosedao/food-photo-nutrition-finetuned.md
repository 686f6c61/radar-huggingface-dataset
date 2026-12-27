# GlucoseDao/food-photo-nutrition-finetuned

## Resumen

GlucoseDao/food-photo-nutrition-finetuned es un modelo de vision por computador desarrollado por GlucoseDAO que estima informacion nutricional a partir de una unica fotografia de comida. Concretamente, toma una imagen RGB de 224x224 y devuelve cinco valores numericos: peso de la porcion en gramos, kilocalorias, hidratos de carbono, proteinas y grasas. El modelo parte de DINOv2-small de Meta (un Vision Transformer de unos 22 millones de parametros, licencia Apache-2.0) y se ha afinado de extremo a extremo con unas 93.959 fotografias de alimentos procedentes de cuatro conjuntos de datos pesados y de MM-Food-100K.

Su relevancia radica en que se distribuye en formato ONNX con un tamano de repositorio de 0,1 GB (el autor indica 88 MB), lo que permite inferencia offline en un telefono movil. Forma parte de la coleccion glucosuite de GlucoseDAO y esta pensado para integrarse en GlucoWatch, una aplicacion de codigo abierto para Android y Wear OS orientada a personas con diabetes y a la estimacion de hidratos de carbono. El propio autor advierte que se trata de codigo de investigacion y no de un dispositivo medico, y que en fotografias reales de usuarios el modelo puede rendir peor que simplemente suponer la media de una comida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small) con una capa lineal de salida desde el token de resumen y la media de tokens de parche |
| Parametros totales | Aproximadamente 22 millones (backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; entrada fija de 224x224 px) |
| Tipos de cuantizacion | No disponible de forma explicita; el repo se distribuye en ONNX, sin listado de variantes cuantizadas |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en DINOv2-small, un Vision Transformer de Meta con unos 22 millones de pesos. Sobre ese backbone se anade una unica capa lineal que toma el token de resumen y la media de los tokens de parche y produce las cinco salidas nutricionales. Cada salida se modela como log(1 + valor), centrada y escalada, y se entrena con perdida Huber calculada unicamente en aquellas fotografias que tienen etiqueta para ese campo. La normalizacion de color se incluye dentro del propio modelo, de modo que la entrada es directamente `pixels` en float32 con forma `[N, 3, 224, 224]` y valores RGB en el rango [0, 1].

El entrenamiento se realizo de extremo a extremo durante 8 epocas, con tamano de lote 48, optimizador AdamW (tasa 2e-05 para el codificador y 20 veces mayor para la cabeza, con weight decay 0,05), warm-up durante la primera decima parte del entrenamiento seguido de decaimiento coseno, precision media, recortes aleatorios y volteos horizontales. Se usaron 93.959 fotografias de entrenamiento (el 10 % de los platos se reservo para monitorizar el progreso) provenientes de Nutrition5k, NutritionVerse-Real, Food Portion Benchmark (solo peso), OmniFood8K y las 81.998 imagenes de MM-Food-100K. El autor indica que se comprobo que no hubiera fotos casi duplicadas de los conjuntos de evaluacion DFood-TJ ni CGMacros.

## Capacidades

- Estimacion de informacion nutricional a partir de una fotografia de comida en una sola pasada: peso, kilocalorias, hidratos, proteinas y grasas.
- Salida numerica continua con restriccion de no negatividad para los cinco valores.
- Inferencia offline en dispositivo movil mediante ONNX, sin conexion a servidor.
- Procesamiento de imagenes con preprocesado fijo: redimensionado del lado corto a 256 px, recorte central de 224x224, normalizacion interna.
- Capacidad multilingue: no aplica; el modelo no procesa ni genera texto.
- Razonamiento, codigo, matematicas, tool calling, agentes, modo pensamiento, vision generativa o audio: no disponibles (el modelo es un regresor visual, no un modelo generativo de texto).
- Cualquier capacidad especial adicional: no disponible.

## Casos de uso

- Registro de comidas en aplicaciones de diabetes tipo 1 y tipo 2: el usuario fotografia el plato y el modelo devuelve una estimacion inicial de hidratos que la app muestra como punto de partida editable. Encaja porque el modelo corre en el telefono sin red y su salida esta pensada explicitamente como numero a corregir, no como medicion.
- Diario nutricional automatico en apps de salud: integracion en el flujo de registro diario para rellenar calorias y macros de cada comida, con un aviso claro de que el valor ha de revisarse a mano.
- Integracion en GlucoWatch (Android y Wear OS): el modelo ya esta pensado para ejecutarse en la app del telefono emparejado con el reloj, con verificacion realizada en el emulador Android.
- Educacion nutricional y control de porciones: estimacion orientativa del tamano de porcion en gramos para pacientes que aprenden a calibrar sus raciones.
- Filtros y busqueda en catalogos de recetas: anotacion automatica previa de imagenes de platos con valores nutricionales aproximados para enriquecer una base de datos, siempre con revision humana.
- Prototipado de investigacion en vision aplicada a alimentos: punto de partida ligero (88 MB) para experimentos de regresion visual en televisores, moviles o sistemas embebidos con recursos limitados.
- Comprobacion de regresion en pipelines de CI: el repo incluye `reference.png` y `reference.json` con numeros esperados y tolerancia para verificar que el despliegue en telefono produce los mismos resultados medidos.

## Benchmarks y rendimiento

Los datos publicados en la model card se centran en error absoluto medio (MAE) sobre tres conjuntos de evaluacion no vistos en entrenamiento.

Conjunto DFood-TJ (3.280 fotos de comidas chinas no vistas), MAE con intervalo de confianza al 95 %:

| Modelo | Carbohidratos (g) | Grasas (g) | Proteinas (g) | kcal |
|---|---|---|---|---|
| Este modelo | 17,3 [16,8; 17,7] | 8,1 [7,7; 8,4] | 6,2 [6,0; 6,4] | 103,9 [100,7; 107,2] |
| Qwen4-35B-A3B (VLM grande) | 17,4 | 8,4 | 7,2 | 142 |
| Adivinar la media de DFood-TJ | 27,7 | 10,9 | 9,1 | 196 |

Conjunto CGMacros (fotos de movil de participantes en un estudio), MAE de hidratos:

| Modelo | 1.352 comidas totales | 516 comidas elegidas por los propios participantes |
|---|---|---|
| Este modelo | 33,1 [31,6; 34,9] | 26,4 [23,4; 30,2] |
| Qwen4-35B-A3B | 29,7 [28,2; 31,6] | 27,3 [24,2; 30,9] |
| Adivinar la media de una comida | 27,6 [26,4; 29,2] | 29,4 [26,4; 33,0] |

Sobre 60 platos de test de Nutrition5k (fotografias del tipo de comida con el que se entreno): error de 5,5 g en carbohidratos, 37 kcal y 19 g en peso. El autor indica que con redimensionado bilineal (el usado en la app) el error en carbohidratos pasa de 5,50 g a 5,51 g sobre esos mismos 60 platos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo pesa 88 MB y el repositorio ocupa 0,1 GB, por lo que cabe holgadamente en cualquier GPU moderna; en FP32 serian del orden de decenas de MB de activaciones para una sola imagen.
- GPU recomendadas: cualquier GPU consumer reciente, incluidas las integradas en telefono y en placas de gama media. En escritorio, RTX 3060 o superior sobra ampliamente; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU y tambien en CPU y en Android con ONNX.
- Opciones de despliegue: ONNX Runtime (forma principal, verificada en emulador Android), integracion directa en la app GlucoWatch. Otras opciones como vLLM, llama.cpp u Ollama no aplican a este tipo de modelo (no es un LLM).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | MAE hidratos en CGMacros (g) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (DINOv2-small afinado) | aprox. 22 M | Imagen 224x224 | 5 valores numericos | 33,1 en todas; 26,4 en eleccion propia | Apache-2.0 | ONNX, 88 MB, app GlucoWatch |
| Qwen4-35B-A3B | 35 B totales, A3B activos (MoE) | Imagen y texto | Texto generado | 29,7 en todas; 27,3 en eleccion propia | no disponible en la model card | VLM de gran tamano, no pensado para movil |
| Qwen4-35B-A3B como referencia del autor | igual que la fila anterior | igual | igual | igual | no disponible | igual |
| Otros modelos de nutricion a partir de foto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- En fotografias reales de usuarios (CGMacros) el error en hidratos (33,1 g) es peor que adivinar la media de la comida (27,6 g). El propio autor lo advierte de forma explicita.
- El modelo no puede pesar un plato: el peso en gramos es una estimacion visual y en algunas comidas no es mejor que una suposicion.
- El error medio en carbohidratos ronda los 17 g en comidas no vistas del tipo de comida con el que se entreno, lo que lo hace inutil como sustituto de una medicion.
- Salida de cinco numeros sin intervalos de confianza ni nivel de certeza por prediccion.
- Se trata de codigo de investigacion, no de un dispositivo medico. No debe usarse para tomar decisiones de dosificacion de insulina sin revision profesional.
- El conjunto MM-Food-100K tiene etiquetas nutricionales estimadas por un modelo grande, no pesadas; su licencia es OpenRAIL-M y las condiciones de redistribucion del modelo afinado con esos datos no se detallan en la model card.
- La normalizacion de color esta embebida; usar preprocesados distintos (por ejemplo, redimensionado bilineal frente al bicubico del entrenamiento) cambia ligeramente el resultado, aunque el autor documenta diferencias minimas.
- No hay datos de sesgo por tipo de cocina, pais o condicion de iluminacion mas alla de lo reportado para DFood-TJ y CGMacros.
- No se especifica si el modelo cubre todos los idiomas o regiones culinarias; la model card no lista idiomas soportados.
- Cuantizacion: no se documentan variantes cuantizadas oficiales; cualquier cuantizacion adicional corre por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/food-photo-nutrition-finetuned
- Modelo base DINOv2-small: https://huggingface.co/facebook/dinov2-small
- Coleccion GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Aplicacion GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Ultima release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Instrucciones de instalacion en telefono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Dataset Nutrition5k: https://github.com/google-research-datasets/Nutrition5k
- Dataset NutritionVerse-Real: https://www.kaggle.com/datasets/nutritionverse/nutritionverse-real
- Dataset Food Portion Benchmark: https://huggingface.co/datasets/issai/Food_Portion_Benchmark
- Dataset MM-Food-100K: https://huggingface.co/datasets/Humanbased-AI/MM-Food-100K
- Paper OmniFood8K: https://arxiv.org/abs/2604.12356
