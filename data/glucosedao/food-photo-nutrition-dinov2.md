# GlucoseDao/food-photo-nutrition-dinov2

## Resumen

GlucoseDao/food-photo-nutrition-dinov2 es un modelo de regresion visual que estima cinco valores nutricionales (peso en gramos, energia en kilocalorias, carbohidratos, proteinas y grasas) a partir de una fotografia cenital de un plato de comida. Lo desarrolla GlucoseDAO y se distribuye como un unico fichero ONNX de 166 MiB en float16, pensado para ejecutarse en un telefono Android o un reloj Wear OS mediante onnxruntime, sin conexion a internet ni clave de API.

El modelo no es una red neuronal entrenada de extremo a extremo: reutiliza el backbone DINOv2-base de Meta congelado (sin reentrenar) para extraer un vector de 1.536 dimensiones por imagen, y sobre ese vector aplica cinco cabezas lineales independientes entrenadas con regresion ridge sobre 2.755 fotografias del dataset Nutrition5k. El resultado es un pipeline ligero y determinista, con un coste de inferencia muy bajo, pero con una capacidad de generalizacion muy limitada fuera de la distribucion de entrenamiento.

Su relevancia actual reside en el ecosistema GlucoSuite: es el modelo "grande" de la coleccion de modelos de nutricion que caben en el limite de 200 MiB de la aplicacion GlucoWatch. La propia documentacion lo presenta como punto de partida para fine-tuning con fotos propias, no como un contador de comidas listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2-base congelado (ViT) + 5 cabezas lineales de regresion ridge |
| Parametros totales | No disponible (backbone DINOv2-base de aproximadamente 86 M, mas 5 cabezas lineales de 1.536 entradas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | Pesos almacenados en float16; aritmetica en float32 |
| Idiomas soportados | No disponible (modelo de imagen a valores numericos, sin salida de texto) |
| Licencia | cc-by-4.0 (el backbone DINOv2-base es Apache-2.0) |
| Formato de pesos | ONNX (fichero unico de 166 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un extractor de caracteristicas visuales seguido de regresores lineales. La parte de imagen es DINOv2-base de Meta, usado tal cual y sin reentrenar, que convierte la fotografia en un vector de 1.536 numeros combinando el token de resumen y el promedio de los parches. Sobre ese vector se entrenan cinco modelos lineales independientes (regresion ridge), uno por cada salida nutricional, con 2.755 fotografias de entrenamiento de Nutrition5k. Los hiperparametros se seleccionaron mediante validacion cruzada que nunca divide un mismo plato entre entrenamiento y validacion.

El preprocesado de entrada es fijo: se redimensiona el lado corto a 256 px con interpolacion bicubica, se recorta centralmente a 224x224 px y se normalizan los pixeles RGB al rango 0-1. La salida es un tensor float32 de forma [N, 5] con el orden masa (g), kcal, carbohidratos (g), proteinas (g) y grasas (g), con valores truncados a cero por debajo. El cambio de float32 a float16 en los pesos (de 330,5 MiB a 166 MiB) se realizo para cumplir el limite de 200 MiB de la aplicacion movil, con un impacto maximo de 0,02 en el error medio de cada salida.

## Capacidades

- Estimacion de cinco valores nutricionales simultaneos a partir de una foto: peso del plato, energia, carbohidratos, proteinas y grasas.
- Inferencia totalmente local en dispositivo (telefono o portatil) con onnxruntime, sin conexion a red.
- Ejecucion por lotes: la entrada admite N imagenes en un unico tensor [N, 3, 224, 224].
- Integracion con la aplicacion GlucoWatch para Android y Wear OS.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Sin capacidades multilingues: la salida son numeros, no texto.
- No dispone de modo de razonamiento ni de salida explicativa.

## Casos de uso

- Registro rapido de comidas en aplicaciones moviles de diabetes: el modelo cabe en 166 MiB y se ejecuta en el telefono con onnxruntime, permitiendo estimar carbohidratos de un plato sin enviar la foto a la nube.
- Punto de partida para fine-tuning con fotos propias: al ser un backbone congelado mas cabezas lineales, sustituir las cabezas y reentrenarlas con imagenes de la cocina o comedor del usuario es rapido y barato en computo.
- Prototipado de pipelines de vision nutricional: sirve para validar la infraestructura de captura, preprocesado y despliegue ONNX antes de invertir en un modelo mayor.
- Aplicaciones de wearables con recursos muy limitados: el bajo coste de inferencia permite ejecutar la estimacion en relojes Wear OS o dispositivos embebidos sin GPU.
- Investigacion sobre regresion visual con backbones congelados: permite comparar el rendimiento de cabezas lineales frente a modelos de vision-lenguaje en tareas de estimacion de porciones.
- Filtro previo en sistemas de recomendacion dietetica: como primera estimacion de energia y macros para descartar o priorizar imagenes antes de un analisis mas costoso.

## Benchmarks y rendimiento

Resultados sobre 60 platos de test de Nutrition5k nunca vistos en entrenamiento (fotos cenitales, preparadas como en la aplicacion):

| Salida | Error medio del modelo | Error medio de adivinar la media del plato |
|---|---|---|
| Peso | 29 g | 118 g |
| Energia | 56 kcal | 174 kcal |
| Carbohidratos | 5,7 g | 13,3 g |
| Proteinas | 4,5 g | 15,1 g |
| Grasas | 5,1 g | 11,7 g |

Resultados sobre comidas de otras distribuciones:

| Test | Carbohidratos: este modelo | Carbohidratos: adivinar la media |
|---|---|---|
| DFood-TJ (3.280 fotos de comidas chinas) | 24,4 g | 27,7 g |
| CGMacros (1.352 comidas fotografiadas con movil) | 34,7 g | 27,6 g |

En el Food Portion Benchmark (otros alimentos y platos), el error de peso es de aproximadamente 260 g, peor que adivinar la media (190 g). Para comparar, modelos de vision-lenguaje grandes como Codex, Kimi y Qwen tienen errores de 113 a 144 g en esos mismos platos. En CGMacros, el modelo Qwen4-35B-A3B obtiene 29,7 g de error en carbohidratos frente a los 34,7 g de este modelo, y la correlacion de Spearman de este modelo en esa prueba es de -0,07 (no ordena las comidas por carbohidratos).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB; el fichero ONNX ocupa 166 MiB en float16 y la aritmetica es float32.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta consumer (RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer y en dispositivos moviles: disenado explicitamente para telefonos Android y relojes Wear OS.
- Opciones de despliegue: onnxruntime (Python, Android, iOS), integracion en GlucoWatch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Nutrition5k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlucoseDao/food-photo-nutrition-dinov2 | DINOv2-base (~86 M) + 5 cabezas lineales | Imagen 224x224 | Error de 29 g en peso, 5,7 g en carbohidratos | cc-by-4.0 (backbone Apache-2.0) | Hugging Face, ONNX |
| Modelos de vision-lenguaje grandes (Codex, Kimi, Qwen) | Decenas de miles de millones | Imagen + texto | Error de 113-144 g en peso en platos ajenos | Variable | APIs o pesos abiertos |
| Qwen4-35B-A3B | 35B totales (MoE) | Imagen + texto | 29,7 g de error en carbohidratos en CGMacros | No disponible | No disponible |

La comparativa con modelos de vision-lenguaje es la unica referencia disponible en la documentacion del autor; no se han publicado comparaciones con otros modelos especificos de estimacion nutricional.

## Limitaciones y advertencias

- Sesgo de dominio severo: entrenado con unas 2.750 comidas de una unica cafeteria de Google en California, fotografiadas desde arriba. Sobre comida de otros lugares el rendimiento cae por debajo de adivinar la media (error de peso de 260 g frente a 190 g en el Food Portion Benchmark).
- En fotos de movil de usuarios reales (CGMacros) predice de media 27 g por debajo en carbohidratos y no ordena las comidas por contenido de carbohidratos (Spearman -0,07).
- Riesgo de estimaciones erroneas en produccion: la propia documentacion lo describe como punto de partida para fine-tuning, no como contador de comidas listo para usar.
- Dependencia del preprocesado: requiere recorte central 224x224 y normalizacion 0-1; desviaciones en el encuadre o la iluminacion degradan la salida.
- Sin salida textual ni explicabilidad: devuelve cinco numeros sin indicar alimentos detectados ni nivel de confianza.
- Licencia cc-by-4.0: permite uso comercial con atribucion; el backbone DINOv2-base es Apache-2.0.
- No apto para decisiones clinicas sin validacion: errores de decenas de gramos en carbohidratos son relevantes para el calculo de dosis de insulina.
- El modelo no esta verificado aun en la aplicacion GlucoWatch (su comprobacion esta en cola, segun la documentacion).

## Enlaces

- Hugging Face: https://huggingface.co/GlucoseDao/food-photo-nutrition-dinov2
- Backbone DINOv2-base: https://huggingface.co/facebook/dinov2-base
- Aplicacion GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Ultima release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Instrucciones de instalacion en telefono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Coleccion GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Codigo de entrenamiento (glucosuite-ml): https://github.com/GlucoseDAO/glucosuite-ml
