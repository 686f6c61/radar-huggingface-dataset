# devmobx/food-classifier-efficientnet-b3

## Resumen

`devmobx/food-classifier-efficientnet-b3` es un modelo de clasificacion de imagenes de comida desarrollado por el usuario devmobx. Se trata de un EfficientNet-B3 preentrenado en ImageNet-1k (via `timm/efficientnet_b3.ra2_in1k`) y ajustado con fastai sobre el dataset Food-101, que contiene 101 categorias de platos. El modelo resuelve la tarea de clasificar una imagen en una de esas 101 clases.

El ajuste se realizo durante 20 epocas con imagenes redimensionadas a 192 px, usando `RandomSplitter` con una particion 80/20 del conjunto de entrenamiento oficial y reservando el conjunto de test oficial para la evaluacion final. El autor declara una precision del 77,8 % en Food-101. El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato de serializacion de fastai (`.pkl`), no en safetensors ni GGUF.

Es relevante para desarrolladores que necesiten un clasificador de platos listo para usar en aplicaciones de recetas, nutricion o analisis de menus, con una arquitectura CNN bien conocida y un coste de inferencia moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B3 (CNN, variante `ra2_in1k` de timm) |
| Parametros totales | no disponible (EfficientNet-B3 estandar: aproximadamente 12 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pkl` (serializacion de fastai `load_learner`) |
| Entrada | imagen RGB, 192 px (tamano de entrenamiento) |
| Numero de clases | 101 (Food-101) |
| Libreria | fastai |
| Modelo base | `timm/efficientnet_b3.ra2_in1k` |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional EfficientNet-B3, una arquitectura que escala de forma compuesta profundidad, anchura y resolucion mediante bloques MBConv con atencion squeeze-and-excitation. La variante `ra2_in1k` de timm incorpora tecnicas de aumento de datos tipo RandAugment durante el preentrenamiento en ImageNet-1k, lo que suele mejorar la transferencia a tareas downstream.

El ajuste fino se realizo con fastai sobre Food-101: 20 epocas, imagenes a 192 px y una particion 80/20 del conjunto de entrenamiento oficial mediante `RandomSplitter`. El conjunto de test oficial se reservo para la evaluacion final. No se dispone de informacion sobre hiperparametros concretos (learning rate, scheduler, funcion de perdida, aumentos aplicados en el ajuste) ni sobre el numero exacto de imagenes de entrenamiento utilizadas.

## Capacidades

- Clasificacion de imagenes de comida en 101 categorias de Food-101.
- Salida de etiqueta predicha junto con probabilidades por clase (via `learn.predict`).
- Inferencia sobre imagenes individuales en Python con fastai (`load_learner` + `PILImage`).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo de vision sin componente de lenguaje).
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de fotos de platos en una aplicacion movil de recetas: el modelo recibe una imagen del usuario y devuelve la categoria de comida, que puede usarse para recuperar recetas asociadas. Es adecuado por su tamano reducido y su precision razonable en 101 clases.
- Analisis de menus fotografiados: en un pipeline que primero detecta platos en la imagen y luego recorta cada region, el clasificador asigna una categoria a cada plato para generar un resumen del menu.
- Etiquetado automatico de inventarios de imagenes en un blog de cocina: procesar lotes de fotos para asignar categorias y facilitar la busqueda por tipo de plato.
- Control de calidad en una base de datos de recetas: detectar imagenes cuyo contenido no coincide con la categoria declarada, marcando discrepancias para revision humana.
- Filtrado de contenido en plataformas de comida a domicilio: clasificar imagenes subidas por usuarios para verificar que corresponden a comida y asignar una categoria inicial.
- Prototipado rapido de un sistema de recomendacion culinaria: usar la categoria predicha como senal de entrada para un motor de recomendaciones, gracias a la simplicidad de carga con fastai.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (Food-101) | 0,778 (77,8 %) |
| Error rate (Food-101) | 0,222 (22,2 %) |
| Epocas de ajuste | 20 |
| Tamano de imagen | 192 px |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de EfficientNet-B3 (aproximadamente 12 M de parametros) y entrada de 192 px, cabe holgadamente en GPU consumer con 4 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, T4, L4, A10, A100, H100). Para inferencia en CPU es viable aunque mas lenta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: fastai (`load_learner`) en Python; exportacion a TorchScript o ONNX no documentada en la informacion disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para este modelo frente a alternativas. Como referencia cualitativa de la categoria, existirian otros clasificadores de Food-101 basados en EfficientNet o ViT, pero no se incluyen cifras porque no estan en la informacion disponible.

| Modelo | Parametros | Contexto | Accuracy Food-101 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| devmobx/food-classifier-efficientnet-b3 | no disponible (aprox. 12 M) | no aplica | 77,8 % (declarado) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precision declarada (77,8 %) no esta verificada (`verified: false` en el model-index); conviene reproducir la evaluacion antes de usarlo en produccion.
- El modelo solo reconoce las 101 clases de Food-101; cualquier imagen fuera de ese conjunto se asignara a una de esas clases, con riesgo de falsos positivos.
- Entrenado con imagenes a 192 px; el rendimiento puede degradarse con imagenes de mayor resolucion sin el preprocesado adecuado.
- No se documentan sesgos demograficos ni geograficos, pero Food-101 tiene una distribucion de platos sesgada hacia cocina occidental; el rendimiento en cocinas poco representadas puede ser inferior.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza; se recomienda umbral de confianza y revision humana en aplicaciones sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `timm/efficientnet_b3.ra2_in1k` y el dataset Food-101 tienen sus propias condiciones que conviene revisar.
- El formato de pesos es `.pkl` de fastai, lo que limita el despliegue fuera del ecosistema Python/fastai salvo conversion manual.
- No hay informacion sobre cuantizacion ni sobre exportacion a formatos estandar (ONNX, TorchScript).

## Enlaces

- Hugging Face: https://huggingface.co/devmobx/food-classifier-efficientnet-b3
- Modelo base en timm: https://huggingface.co/timm/efficientnet_b3.ra2_in1k
- Dataset Food-101: https://huggingface.co/datasets/ethz/food101
