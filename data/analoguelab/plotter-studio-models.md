# analoguelab/plotter-studio-models

## Resumen

`analoguelab/plotter-studio-models` es un repositorio de pesos convertidos a ONNX para el pipeline [analog-plotter](https://github.com/vuanaloguelab/analog-plotter), una herramienta orientada a la generacion de bocetos y trazados de tipo plotter a partir de imagenes. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un paquete de artefactos de inferencia que agrupa dos redes independientes: un generador de bocetos Anime2Sketch y un detector de caras YuNet.

El componente principal, `anime2sketch.onnx`, es la conversion del generador de Anime2Sketch (Mukosame/Anime2Sketch, licencia MIT) desde el checkpoint original `netG.pth` (espejo en Hugging Face de chinoll/anime2sketch), realizada con torch 2.2.2 y onnx 1.16.2. La conversion fue verificada contra la referencia en PyTorch con una diferencia maxima de 1,4e-05, lo que indica una fidelidad numerica alta. El segundo componente, `yunet.onnx`, es el detector facial YuNet procedente de opencv_zoo (Apache-2.0).

La relevancia de este repositorio es acotada y practica: permite ejecutar ambos modelos sin dependencia de PyTorch, lo que facilita el despliegue en entornos ligeros o embebidos dentro del pipeline de dibujo. El tamano total del repositorio es de 0,2 GB y no cuenta con descargas ni likes en el momento de la consulta. No hay informacion sobre licencia global del repositorio, idiomas ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes convolucionales independientes: generador Anime2Sketch (estilo GAN/encoder-decoder) y detector facial YuNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX, presumiblemente FP32) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible a nivel de repositorio; componentes individuales: Anime2Sketch MIT, YuNet Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: unicamente convierte y empaqueta pesos ya existentes. `anime2sketch.onnx` corresponde al generador de Anime2Sketch, una red de tipo generador (arquitectura de la familia GAN, derivada de los trabajos de Mukosame) que transforma una imagen RGB de entrada de 1x3x512x512 con valores en [-1,1] en un boceto de 1x1x512x512 tambien en [-1,1]. La conversion se realizo con torch 2.2.2 y onnx 1.16.2, y se valido numericamente contra la implementacion de referencia en PyTorch con una diferencia maxima de 1,4e-05, lo que confirma que la exportacion preserva el comportamiento del modelo original.

`yunet.onnx` es el detector facial YuNet de opencv_zoo, un detector ligero basado en CNN disenado para inferencia en tiempo real en CPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens (no aplica) ni sobre tecnicas de RLHF o DPO, ya que no son modelos de lenguaje. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia conversion a ONNX.

## Capacidades

- Generacion de bocetos a partir de imagenes: `anime2sketch.onnx` produce un trazado de lineas (sketch) de 512x512 a partir de una imagen RGB de entrada.
- Deteccion de caras: `yunet.onnx` localiza rostros en imagenes, util para preprocesar o encuadrar antes del paso de bocetado.
- Inferencia sin PyTorch: ambos modelos se ejecutan mediante runtime ONNX, lo que reduce dependencias y facilita el despliegue.
- Integracion en pipeline de plotter: los pesos estan pensados para el flujo de analog-plotter, orientado a la generacion de trazados fisicos.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: no es un modelo de lenguaje.
- No dispone de vision general, audio ni otras modalidades mas alla del procesamiento de imagen descrito.

## Casos de uso

- Generacion de bocetos para plotter: usar `anime2sketch.onnx` para convertir una foto o ilustracion en un sketch de lineas que despues se vectoriza y se envia a un plotter de dibujo. Es adecuado porque la salida ya esta normalizada en [-1,1] y tiene un tamano fijo de 512x512.
- Preprocesado de retratos: emplear `yunet.onnx` para detectar y recortar la cara antes de pasarla al generador de bocetos, mejorando el encuadre del resultado.
- Automatizacion de arte generativo: integrar ambos modelos en un script por lotes que procese carpetas de imagenes y produzca sketches de forma desatendida, aprovechando la ausencia de dependencia de PyTorch.
- Despliegue en entornos ligeros: ejecutar los modelos con ONNX Runtime en dispositivos de bajos recursos o en contenedores minimos, ya que el repositorio completo ocupa 0,2 GB.
- Prototipado de herramientas de dibujo: usar los pesos como base para experimentar con pipelines de conversion imagen a linea en aplicaciones de escritorio o web.
- Verificacion de conversiones: servir como referencia para comparar la salida ONNX con la salida PyTorch original, dado que el autor documenta la diferencia maxima observada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al tratarse de modelos de vision de 512x512 y un detector ligero, la huella es reducida y cabe en GPUs de gama baja o incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es mas que suficiente; el detector YuNet esta disenado para CPU.
- Cabe en GPU de consumo: si, previsiblemente en practicamente cualquier GPU de consumo actual; no se dispone de cifras exactas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), OpenCV DNN para YuNet, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| analoguelab/plotter-studio-models | Pesos ONNX (Anime2Sketch + YuNet) | no disponible | no aplica | no disponible (componentes MIT y Apache-2.0) | Hugging Face |
| Mukosame/Anime2Sketch | Generador de sketches (PyTorch) | no disponible | no aplica | MIT | GitHub |
| opencv_zoo YuNet | Detector facial | no disponible | no aplica | Apache-2.0 | GitHub (opencv_zoo) |

La comparativa se limita a los modelos de origen, ya que este repositorio no aporta arquitecturas nuevas sino conversiones. Frente a los originales en PyTorch, la ventaja es la portabilidad a ONNX; la desventaja es la ausencia de documentacion sobre licencia global y de datos de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K.
- La licencia del repositorio no esta declarada; solo se conocen las licencias de los componentes individuales (MIT para Anime2Sketch, Apache-2.0 para YuNet), por lo que el uso comercial del paquete completo requiere verificacion adicional.
- No hay informacion sobre sesgos, ya que no se documentan los datasets de entrenamiento de los modelos originales.
- Riesgo de artefactos en la generacion de sketches ante entradas fuera de distribucion (imagenes no anime o con resoluciones distintas de 512x512).
- El detector YuNet puede fallar en caras pequenas, ocluidas o en angulos extremos, limitacion propia del modelo original.
- No se dispone de datos de latencia ni de throughput, lo que impide garantizar requisitos de produccion en tiempo real.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/analoguelab/plotter-studio-models
- Pipeline analog-plotter: https://github.com/vuanaloguelab/analog-plotter
- Anime2Sketch original (Mukosame): https://github.com/Mukosame/Anime2Sketch
- Espejo de Anime2Sketch en Hugging Face (chinoll): https://huggingface.co/chinoll/anime2sketch
- YuNet en opencv_zoo: https://github.com/opencv/opencv_zoo
