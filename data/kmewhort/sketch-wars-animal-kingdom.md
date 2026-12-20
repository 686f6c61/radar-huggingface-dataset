# kmewhort/sketch-wars-animal-kingdom

## Resumen

Sketch Wars Animal Kingdom es un modelo de reconocimiento de trazos (sketch recognition) desarrollado por kmewhort como componente del proyecto de codigo abierto Sketch Wars. No es un modelo de lenguaje: recibe una secuencia ordenada de trazos de lapiz —puntos con coordenadas x, y y marca temporal en milisegundos, agrupados por trazo— y devuelve una de 50 clases de animales o se abstiene. La entrada son datos vectoriales de trazo, no imagenes rasterizadas, lo que lo hace adecuado para dibujo incremental en tiempo real.

El modelo combina un backbone congelado denominado SketchNet con una cabeza clasificadora de dos capas entrenada sobre caracteristicas extraidas de ese backbone. Se distribuye en PyTorch (pesos separados de backbone y clasificador), en ONNX (opset 17, encoder y clasificador combinados para inferencia en navegador via WebGPU) y con un vocabulario auxiliar para un lector de comparacion open-vocabulary heredado. El repositorio ocupa aproximadamente 0,1 GB.

Su relevancia es acotada: es un artefacto de un juego concreto, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y con documentacion de evaluacion limitada a resultados de desarrollo. Resulta interesante como ejemplo de pipeline de reconocimiento de trazos en el navegador con WebGPU, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone SketchNet congelado mas cabeza clasificadora de dos capas (no es un transformer ni un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la entrada es una secuencia de hasta 250 tokens de trazo |
| Tipos de cuantizacion | no disponible; se distribuyen pesos PyTorch y un grafo ONNX opset 17 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx); etiquetas en labels.json y vocabulario en vocab.npz |

## Arquitectura y entrenamiento

La arquitectura es un encoder SketchNet congelado que produce caracteristicas a partir de la secuencia de trazos, seguido de una cabeza clasificadora de dos capas que emite 51 probabilidades softmax: 50 clases de animales mas una clase de rechazo colocada en ultima posicion en labels.json. El preprocesador de navegador genera dos tensores float32: `features` de forma [250, 8] y `last` de forma [1, 250], que selecciona el ultimo token valido. La salida `scores` contiene esas 51 probabilidades.

La cabeza de animales se entreno sobre caracteristicas de SketchNet congeladas usando datos de Quick, Draw!, ejemplos de PenGPT filtrados y bocetos de juego aumentados. No se documenta el numero de tokens ni el volumen del dataset de entrenamiento, ni si se emplearon tecnicas de ajuste por preferencias. El autor advierte explicitamente de que la exposicion del encoder a los datos no ha sido auditada, lo que impide descartar fuga de datos entre entrenamiento y evaluacion.

## Capacidades

- Clasificacion de bocetos de animales en 50 clases a partir de trazos vectoriales ordenados.
- Clasificacion de bocetos parciales: el modelo puede identificar un animal antes de que el dibujo este completo.
- Abtencion explicita: dispone de una clase de rechazo para entradas que no corresponden a ningun animal del conjunto.
- Entrada por trazos con marca temporal, agrupados por trazo de lapiz; no admite imagenes raster.
- Inferencia en navegador mediante ONNX opset 17 y WebGPU.
- Lector en Python para servidor local (services/animals.py).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni multimodalidad de vision sobre imagenes.

## Casos de uso

- Juego de dibujo en tiempo real en navegador: el modelo recibe los trazos del jugador mientras dibuja y devuelve la clase de animal con su probabilidad; el juego acepta unicamente un animal ganador con umbral del 22 %, lo que permite integrar la clasificacion en el bucle de juego sin servidor.
- Clasificacion incremental de bocetos parciales: al operar sobre secuencias de trazos y no sobre imagenes cerradas, permite dar retroalimentacion al usuario antes de terminar el dibujo.
- Filtrado de dibujos no validos: la clase de rechazo permite descartar entradas que no son animales; en los datos de desarrollo acepto 172 de 5.940 bocetos no-animales, una tasa de falsos positivos util como referencia para calibrar el umbral.
- Prototipado de reconocimiento de trazos en WebGPU: el grafo ONNX combinado sirve como ejemplo funcional de despliegue de un clasificador de trazos en el navegador sin backend.
- Recogida y etiquetado asistido de bocetos: el modelo puede preetiquetar trazos de Quick, Draw! o de sesiones de juego para construir conjuntos de datos etiquetados, con revision humana posterior.
- Comparacion open-vocabulary: el archivo vocab.npz alimenta un lector de comparacion heredado, util para contrastar el clasificador cerrado de 50 clases frente a un enfoque de vocabulario abierto.

## Benchmarks y rendimiento

Los unicos datos publicados son resultados de desarrollo sobre entradas archivadas, al umbral de despliegue:

| Metrica | Resultado |
|---|---|
| Animales identificados correctamente | 6.557 de 7.688 |
| Bocetos no-animales aceptados (falsos positivos) | 172 de 5.940 |
| Umbral de aceptacion en el juego | 22 % de probabilidad |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no procede aplicarlos a un modelo de clasificacion de trazos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB, por lo que el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el despliegue previsto es en navegador con WebGPU, lo que implica ejecucion en la GPU del cliente.
- Cabe en GPU consumer: si, dado el tamano del artefacto (0,1 GB); no se detallan modelos concretos.
- Opciones de despliegue: PyTorch (sketchnet.pt mas animals.pt), ONNX Runtime con opset 17 para navegador via WebGPU, y lector Python en servidor local segun la configuracion del juego.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de reconocimiento de trazos en la informacion disponible, ni metricas que permitan una comparacion cuantitativa con alternativas como clasificadores sobre Quick, Draw!.

## Limitaciones y advertencias

- Resultados de desarrollo: las cifras de 6.557/7.688 y 172/5.940 provienen de evaluacion interna y no de un conjunto de test independiente.
- Exposicion del encoder no auditada: el autor indica que no se ha auditado si SketchNet vio los datos de evaluacion, por lo que las metricas pueden estar optimistas.
- Cobertura desigual: Mongoose no tiene casos de test independientes y Deer tiene cobertura muy limitada.
- Sobreconfianza: el autor advierte de que las probabilidades pueden ser excesivamente confiadas, lo que afecta a la calibracion del umbral del 22 %.
- Entrada restringida: solo acepta secuencias de trazos con x, y y timestamp; las imagenes raster no estan soportadas.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial y la redistribucion no estan autorizados de forma explicita.
- Alcance limitado: 50 clases de animales y un unico idioma declarado (en); no es un modelo de proposito general.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kmewhort/sketch-wars-animal-kingdom
- Repositorio del proyecto: https://github.com/kmewhort/sketch-wars-animal-kingdom
- Configuracion del juego y modelos de reconocimiento: https://github.com/kmewhort/sketch-wars-animal-kingdom#recognition-models
- Lector Python: https://github.com/kmewhort/sketch-wars-animal-kingdom/blob/main/services/animals.py
- Preprocesador de navegador: https://github.com/kmewhort/sketch-wars-animal-kingdom/blob/main/web/src/animal-reader.ts
- Evaluacion y procedencia: https://github.com/kmewhort/sketch-wars-animal-kingdom/blob/main/docs/experiments/03-animals.md
- Creditos de dibujos: https://github.com/kmewhort/sketch-wars-animal-kingdom/blob/main/docs/drawings.md
