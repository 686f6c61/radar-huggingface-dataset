# EchoForgeEF/Glaux-v0

## Resumen

Glaux v0 es un clasificador de imagenes ligero desarrollado por Charles Tao (EchoForgeEF) que reconoce ocho etiquetas cotidianas (Apple, Beer, Bowl, Filtered, Handsoap, Spoon, Yogurt y Nothing) a partir de una entrada RGB de 224x224. Se basa en MobileNetV2 con pesos `IMAGENET1K_V2` de torchvision y fue reentrenado mediante transfer learning sobre 220 fotografias caseras (177 de entrenamiento y 43 de validacion) el 22 de diciembre de 2026 en Google Colab.

El modelo esta disenado para inferencia en dispositivo: se distribuye en formato Core ML (float16) para iPad, iPhone y Mac, y en ONNX (int8 y fp32) para Raspberry Pi 4 y otras CPU. En un iPad Air con chip M2 el Neural Engine procesa aproximadamente 6 ms por fotograma, lo que permite clasificacion en directo a 30 fps desde la camara. Su relevancia es la de un ejemplo reproducible y autocontenido de transfer learning extremo con un modelo de 2,2 millones de pesos, no la de un reconocedor general de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional con bloques invertidos residuales y convoluciones separables en profundidad) |
| Parametros totales | 2,2 millones de pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 224 x 224 RGB) |
| Tipos de cuantizacion | float16 (Core ML), int8 estatica (ONNX Runtime) y fp32 (ONNX) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`GlauxModel.mlpackage`) y ONNX (`model_int8.onnx`, `model_fp32.onnx`) |

## Arquitectura y entrenamiento

MobileNetV2 es una red convolucional de 19 bloques que sustituye convoluciones densas por convoluciones separables en profundidad y usa bloques residuales invertidos con cuello de botella lineal. En Glaux v0 se toman los pesos `IMAGENET1K_V2` de torchvision (con licencia BSD 3-Clause, copiada en `LICENSE-torchvision.txt`) y se sustituye la cabeza de 1000 clases por una nueva de 8 etiquetas.

El entrenamiento se hizo en dos etapas de 6 epocas cada una. En la primera solo se entrena la cabeza nueva con tasa de aprendizaje 1e-3. En la segunda se descongelan la cabeza y los ultimos 5 de los 19 bloques del backbone, con tasa de aprendizaje 1e-4. Los primeros 14 bloques permanecen con los pesos originales de ImageNet. El conjunto de datos tiene 220 fotos (Apple 30, Beer 30, Bowl 30, Spoon 30, Yogurt 30, Handsoap 26, Filtered 22, Nothing 22), divididas en 80/20 de forma aleatoria dentro de cada etiqueta, con aumentos de recorte aleatorio, volteo horizontal y perturbaciones de brillo, contraste, saturacion y tono. Se conserva la epoca que mejor resultado obtuvo en las fotos reservadas. La version int8 se genero con cuantizacion estatica de ONNX Runtime calibrada sobre 100 fotos de entrenamiento. Las fotos no se han publicado.

## Capacidades

- Clasificacion de imagenes en 8 categorias restringidas: Apple, Beer, Bowl, Filtered (un dispensador de agua filtrada), Handsoap, Spoon, Yogurt y Nothing.
- Entrada fija de 224 x 224 RGB con recorte central y normalizacion mediante la media y la desviacion de `model_info.json`.
- Inferencia en dispositivo orientada a tiempo real: la version Core ML incluye normalizacion y softmax internas y devuelve `classLabel` y `classLabel_probs`.
- Uso con el framework Vision de Apple configurando `imageCropAndScaleOption = .centerCrop`.
- Ejecucion en Python con ONNX Runtime, `huggingface_hub`, Pillow y numpy.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento ni de deteccion de objetos con cajas o segmentacion.

## Casos de uso

- Clasificacion de objetos de cocina en un iPad: la aplicacion captura fotogramas a 30 fps y consulta el modelo en el Neural Engine con unas 6 ms por fotograma. El umbral de 0,6 sobre la probabilidad maxima evita mostrar una etiqueta cuando el modelo no esta seguro.
- Prototipado de interfaces de vision en Raspberry Pi 4: la variante `model_int8.onnx` de 2,7 MB se ejecuta con ONNX Runtime sobre CPU y sirve para integrar una camara CSI con un bucle de inferencia simple.
- Automatizacion domestica o de laboratorio con inventario acotado: el modelo distingue entre recipientes, cubiertos o productos concretos siempre que pertenezcan a las ocho clases aprendidas.
- Demostracion educativa de transfer learning: el repositorio documenta el numero exacto de fotos por clase, las dos etapas de ajuste y el criterio de seleccion de epoca, lo que permite reproducir el flujo completo con el mismo script en Colab.
- Validacion de pipeline de cuantizacion: comparar resultados de `model_fp32.onnx` (9,1 MB) frente a `model_int8.onnx` (2,7 MB) sobre el mismo conjunto reservado permite medir el coste de la cuantizacion estatica.
- Filtro de seguridad por umbral en camaras domesticas: una probabilidad maxima inferior a 0,6 se interpreta como "not sure", lo que absorbe la mayoria de las falsas detecciones descritas por el autor, aunque no todas.
- Prototipo de aplicacion iOS o macOS con Xcode y Vision, usando `GlauxModel.mlpackage` directamente en un proyecto, sin dependencias externas.

## Benchmarks y rendimiento

| Fichero | Plataforma | Tamano | Fotos reservadas correctas |
|---|---|---|---|
| `GlauxModel.mlpackage` | iPad, iPhone, Mac | 4,6 MB | 43 de 43 (medido antes de la conversion) |
| `model_int8.onnx` | Raspberry Pi 4 y otras CPU | 2,7 MB | 43 de 43 |
| `model_fp32.onnx` | Cualquier entorno con ONNX Runtime | 9,1 MB | 43 de 43 |

Latencia medida por el autor: aproximadamente 6 ms por fotograma en un iPad Air con chip M2, incluyendo el recorte de la imagen de camara. No se han publicado resultados sobre conjuntos de referencia publicos como MMLU, HumanEval o GSM8K, que no resultan aplicables a una tarea de clasificacion de imagenes.

## Requisitos de hardware

- El modelo completo ocupa 2,2 millones de parametros: la variante fp32 son 9,1 MB y la int8 son 2,7 MB, por lo que cabe en cualquier GPU de consumo actual y en portatiles, aunque el despliegue previsto es en CPU o en Neural Engine.
- GPU recomendadas: ninguna especifica; el autor documenta ejecucion en iPad Air (M2) via Neural Engine y en Raspberry Pi 4 via CPU, ademas de cualquier equipo con ONNX Runtime (CPU o GPU).
- Despliegue en Apple (iPad, iPhone, Mac con iOS 17 o macOS 14 o superior) mediante Core ML dentro de Xcode, o con el comando `hf download` para descargar `GlauxModel.mlpackage`.
- Despliegue en Python o Linux con ONNX Runtime; el ejemplo del autor usa `onnxruntime`, `huggingface_hub`, Pillow y numpy.
- No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de clasificacion.
- Latencia: unos 6 ms por fotograma en iPad Air (M2); no se publican cifras de throughput en el resto de plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glaux v0 | 2,2 millones | 224 x 224 RGB | 8 clases caseras | Apache-2.0 | Core ML y ONNX en Hugging Face |
| MobileNetV2 (torchvision, ImageNet) | 3,5 millones | 224 x 224 RGB | 1000 clases | BSD 3-Clause | PyTorch y torchvision |
| MobileNetV3-Small (torchvision) | 2,5 millones | 224 x 224 RGB | 1000 clases | BSD 3-Clause | PyTorch y torchvision |
| EfficientNet-B0 (torchvision) | 5,3 millones | 224 x 224 RGB | 1000 clases | BSD 3-Clause | PyTorch y torchvision |

Glaux v0 sacrifica la generalidad de los modelos de ImageNet a cambio de una especializacion muy estrecha sobre ocho etiquetas y un despliegue listo para Core ML y ONNX cuantizado.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el resultado 43 de 43 no equivale a un 100 % de precision: las fotos reservadas se seleccionaron al azar de las mismas sesiones que las de entrenamiento, por lo que algunas son casi duplicados, y ademas se usaron para elegir la epoca final. El conjunto es de solo 43 imagenes.
- No se ha evaluado sobre fotos tomadas otro dia ni en otra habitacion o lugar; cabe esperar un rendimiento peor fuera de las condiciones de captura originales.
- El modelo no sabe cuando no sabe: debe elegir entre ocho etiquetas. En 1000 fotos de flores, ninguna relacionada con las clases aprendidas, la version int8 asigno una de sus etiquetas con confianza de al menos el 60 % en el 11 % de los casos, mayoritariamente "Apple".
- La clase "Nothing" tiene solo 22 fotos, asi que una escena vacia en un lugar distinto puede confundirse con otra clase.
- El aprendizaje se hizo sobre objetos concretos, no sobre categorias: un yogur de otra marca o un bolso distinto puede no reconocerse.
- El repositorio aparece con un tamano de 0,0 GB en la ficha de Hugging Face, aunque los ficheros declarados suman varios megabytes; conviene verificar la descarga.
- La licencia Apache-2.0 permite uso comercial, pero los pesos base de torchvision portan BSD 3-Clause, cuyos terminos debe respetarse en la redistribucion junto con `LICENSE-torchvision.txt`.
- Las fotografias de entrenamiento no se publican, por lo que la reproducibilidad exacta de los resultados no es posible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EchoForgeEF/Glaux-v0
- Paper de MobileNetV2 (Sandler et al., 2018): https://arxiv.org/abs/1801.04381
- Repositorio de torchvision (pesos de ImageNet): https://github.com/pytorch/vision
- Web del autor: https://stickmancharles.com
- Web del proyecto EchoForgeEF: https://echoforgeef.com
- Perfil del colaborador Lily Tao: https://huggingface.co/lily-luna-tao
