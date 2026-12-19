# GlucoseDao/food-photo-nutrition-finetuned

## Resumen

GlucoseDao/food-photo-nutrition-finetuned es un modelo de vision por computador especializado en estimar el valor nutricional de una comida a partir de una unica fotografia. Lo desarrolla GlucoseDAO, un proyecto centrado en herramientas abiertas para personas con diabetes, y forma parte de la coleccion GlucoSuite de modelos disenados para ejecutarse en telefono o reloj. El modelo recibe una imagen RGB de 224 x 224 pixeles y devuelve cinco valores numericos: peso en gramos, kilocalorias, carbohidratos, proteinas y grasas.

Tecnicamente es un ajuste fino completo (end-to-end) de facebook/dinov2-small, un vision transformer de aproximadamente 22 millones de pesos, al que se anade una capa lineal que mapea el token de resumen y la media de los tokens de parche a las cinco salidas. El resultado se distribuye en formato ONNX con un peso de unos 88 MB, lo que permite inferencia offline en un telefono movil sin conexion a servidor.

Su relevancia actual radica en que demuestra que un modelo pequeno de vision, ajustado con datos pesados de porciones, puede igualar a modelos de lenguaje y vision de gran tamano en alimentos no vistos procedentes de un dataset nutricional, mientras se ejecuta en el dispositivo. No obstante, el propio autor advierte de que en fotos casuales de usuarios reales el error supera al de simplemente adivinar la media de una comida, por lo que debe tratarse como codigo de investigacion y no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv2-small) con cabeza lineal de regresion a 5 salidas |
| Parametros totales | Aproximadamente 22 millones (backbone DINOv2-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, entrada fija de 224 x 224 pixeles) |
| Tipos de cuantizacion | No disponible (distribucion en ONNX; el autor no detalla variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Entrada | float32 [N, 3, 224, 224], RGB en rango [0, 1] |
| Salida | float32 [N, 5]: mass_g, kcal, carbs_g, protein_g, fat_g |
| Tamano del repositorio | 0.1 GB |
| Modelo base | facebook/dinov2-small |

## Arquitectura y entrenamiento

El modelo parte de DINOv2-small de Meta (licencia Apache-2.0), un vision transformer de unos 22 millones de pesos. Sobre el backbone se anade una unica capa lineal que toma el token de resumen y la media de los tokens de parche para producir las cinco salidas de regresion. Cada salida se aprende como log(1 + valor), centrada y escalada, con una perdida Huber calculada unicamente en las fotos que tienen esa etiqueta disponible. El preprocesado de color se realiza dentro del propio modelo.

El entrenamiento se hizo de extremo a extremo sobre 93,959 fotografias procedentes de cuatro datasets de alimentos pesados (Nutrition5k, NutritionVerse-Real, Food Portion Benchmark, solo para peso, y OmniFood8K) mas las 81,998 fotos de MM-Food-100K, que incluye comidas caseras y de restaurante. Cabe senalar que los valores nutricionales de MM-Food-100K son estimaciones de un modelo grande, no pesajes reales. Los autores comprobaron que no hubiera fotos casi duplicadas de DFood-TJ ni de CGMacros en el conjunto de entrenamiento. La configuracion fue de 8 epocas, batch 48, optimizador AdamW con tasa de aprendizaje 2e-05 para el encoder y 20 veces mayor para la cabeza, weight decay 0.05, warm-up en el primer decimo y decaimiento coseno, precision media, recortes y volteos aleatorios, reservando un decimo de los platos para seguimiento.

## Capacidades

- Estimacion de cinco magnitudes nutricionales a partir de una foto: peso (g), kilocalorias, carbohidratos (g), proteinas (g) y grasas (g).
- Inferencia offline en telefono movil mediante ONNX, con un peso de unos 88 MB.
- Integracion en la aplicacion GlucoWatch para Android y Wear OS, verificada en el emulador de Android.
- Entrada de camara de telefono con preprocesado fijo: redimensionado del lado corto a 256 px y recorte central de 224 x 224.
- Salidas restringidas a valores no negativos.
- No dispone de generacion de texto, tool calling, capacidades de agente ni soporte multilingue; es un regresor de imagen a cinco numeros.

## Casos de uso

- Registro rapido de comidas en aplicaciones de diabetes: el usuario fotografia el plato y la app obtiene una estimacion inicial de carbohidratos y calorias que despues el usuario corrige, aprovechando que el modelo corre en el propio telefono sin conexion.
- Seguimiento nutricional en relojes Wear OS: por su tamano reducido y formato ONNX, el modelo puede ejecutarse en el dispositivo emparejado para dar una referencia inmediata tras la foto.
- Educacion y concienciacion alimentaria: una app puede mostrar una estimacion aproximada de porciones y macros para ayudar al usuario a entender el contenido de un plato, siempre presentada como orientativa.
- Investigacion en vision nutricional: el modelo sirve como linea base reproducible bajo licencia Apache-2.0 para comparar metodos de regresion de macros desde imagen.
- Prototipado de pipelines de imagen a texto en ONNX: el contrato de entrada y salida es claro (tensor RGB y tensor de cinco valores), lo que facilita integrarlo en demos y pruebas de extremo a extremo.
- Evaluacion de robustez en dominio cruzado: util para estudiar la brecha entre fotos controladas de datasets y fotos casuales de usuarios reales, un problema abierto en este campo.

## Benchmarks y rendimiento

Resultados publicados en la model card. Error absoluto medio con intervalo de confianza al 95 % en alimentos no vistos del dataset DFood-TJ (3,280 fotos de comidas chinas, ninguna usada en entrenamiento):

| Modelo | Carbohidratos (g) | Grasa (g) | Proteina (g) | kcal |
|---|---|---|---|---|
| Este modelo | 17.3 [16.8, 17.7] | 8.1 [7.7, 8.4] | 6.2 [6.0, 6.4] | 103.9 [100.7, 107.2] |
| Qwen4-35B-A3B | 17.4 | 8.4 | 7.2 | 142 |
| Adivinar la media de DFood-TJ | 27.7 | 10.9 | 9.1 | 196 |

Resultados en fotos casuales de telefono del dataset CGMacros (1,352 comidas, carbohidratos segun registro de los participantes, nunca usadas en entrenamiento). Error absoluto medio de carbohidratos:

| Modelo | Todas las 1,352 comidas | 516 comidas elegidas por los participantes |
|---|---|---|
| Este modelo | 33.1 [31.6, 34.9] | 26.4 [23.4, 30.2] |
| Qwen4-35B-A3B | 29.7 [28.2, 31.6] | 27.3 [24.2, 30.9] |
| Adivinar la media de la comida | 27.6 [26.4, 29.2] | 29.4 [26.4, 33.0] |

En 60 platos de test de Nutrition5k, del tipo de comida visto en entrenamiento, el error es de 5.5 g en carbohidratos, 37 kcal y 19 g de peso. Con el redimensionado bilineal que usa la app, el error en carbohidratos es 5.51 g frente a 5.50 g con el redimensionado bicubico del entrenamiento.

## Requisitos de hardware

- Inferencia en CPU de telefono movil: el modelo pesa unos 88 MB en ONNX y esta verificado en el emulador de Android dentro de GlucoWatch.
- VRAM estimada en GPU: no disponible; por tamano (aproximadamente 22 millones de parametros) cabria en cualquier GPU consumer, pero no se publican cifras de VRAM ni throughput.
- GPU recomendadas: no disponible; el diseno apunta a ejecucion en dispositivo movil, no a servidores con A100 o H100.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque el autor no lo documenta.
- Opciones de despliegue: ONNX Runtime en Android y Wear OS; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el unico dato de verificacion es que la app produce el resultado esperado del archivo reference.png en el emulador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (carbohidratos, DFood-TJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DINOv2-small ajustado) | Aprox. 22 M | Imagen 224 x 224 | 17.3 g de error | Apache-2.0 | ONNX en Hugging Face |
| Qwen4-35B-A3B | 35 B totales, 3 B activos (MoE) | Modelo de lenguaje y vision de gran tamano | 17.4 g de error | No disponible en la informacion | No disponible en la informacion |
| Adivinar la media del dataset | 0 | No aplica | 27.7 g de error | No aplica | Trivial |

El modelo iguala en precision a un modelo de lenguaje y vision de 35 mil millones de parametros en alimentos no vistos de un dataset nutricional, con una fraccion minima del coste computacional, pero pierde frente a ese mismo modelo y frente a adivinar la media en fotos casuales de usuarios reales.

## Limitaciones y advertencias

- En fotos casuales de telefono (CGMacros) el error de carbohidratos es de 33.1 g, peor que adivinar la media de la comida (27.6 g). Debe usarse como punto de partida a corregir, nunca como medicion.
- El autor lo declara explicitamente codigo de investigacion, no dispositivo medico; no debe emplearse para decisiones de dosificacion de insulina ni tratamiento.
- Parte de los datos de entrenamiento (MM-Food-100K) tienen valores nutricionales estimados por un modelo grande, no pesados, lo que introduce ruido en las etiquetas.
- El modelo solo devuelve cinco numeros; no identifica el plato ni justifica la estimacion, lo que dificulta la deteccion de errores por parte del usuario.
- El preprocesado esta fijado (redimensionado del lado corto a 256 px y recorte central de 224 x 224); fotos con encuadres distintos pueden degradar la precision.
- No se documentan sesgos por tipo de cocina o region; el entrenamiento combina datasets de varios paises, pero la evaluacion se centra en comidas chinas y en un estudio concreto.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza experimental y la falta de validacion clinica desaconsejan su uso en produccion sanitaria.
- No hay informacion sobre cuantizacion ni sobre rendimiento en otros formatos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/food-photo-nutrition-finetuned
- Modelo base DINOv2-small: https://huggingface.co/facebook/dinov2-small
- Aplicacion GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Instrucciones de instalacion de la app de telefono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Ultima release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Coleccion GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Dataset Nutrition5k: https://github.com/google-research-datasets/Nutrition5k
- Dataset NutritionVerse-Real: https://www.kaggle.com/datasets/nutritionverse/nutritionverse-real
- Dataset Food Portion Benchmark: https://huggingface.co/datasets/issai/Food_Portion_Benchmark
- Dataset MM-Food-100K: https://huggingface.co/datasets/Humanbased-AI/MM-Food-100K
- Paper OmniFood8K: https://arxiv.org/abs/2604.12356
- Codigo glucosuite-ml: el enlace aparece truncado en la model card ("https://git..."), no disponible completo
