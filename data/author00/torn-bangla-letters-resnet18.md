# author00/torn-bangla-letters-resnet18

## Resumen

El modelo `torn-bangla-letters-resnet18` es una familia de cinco checkpoints basados en ResNet-18 desarrollados por el usuario author00 para una tarea de investigacion muy concreta: la clasificacion de letras basicas del alfabeto bangla a partir de fragmentos de documentos manuscritos rotos. Dado un conjunto de 2, 3 o 4 trozos de una letra, el modelo debe determinar cual de las 50 letras basicas era el original, sin necesidad de reconstruir fisicamente el documento. El problema que aborda es relevante para pipelines de digitalizacion de archivos historicos y documentos danados, donde la reconstruccion geometrica es costosa y a menudo inviable.

La arquitectura es una ResNet-18 estandar adaptada a entrada de un solo canal (escala de grises) de 64 x 64 pixeles, con una primera capa convolucional de 3 x 3 con stride 1 y max-pooling conservado, y una cabeza de clasificacion de 50 clases. Los modelos de conjunto (E3) anaden un mecanismo de fusion sobre las representaciones de cada fragmento mediante pooling de media, maximo o atencion, lo que permite procesar los trozos en cualquier orden sin reensamblarlos geometricamente.

El modelo es relevante en el contexto de investigacion en OCR robusto y vision por computador aplicada a escrituras no latinas, y destaca por su enfoque de "set model" para fusion de fragmentos. No obstante, se trata de un artefacto de investigacion con limitaciones explicitas: solo se han probado roturas simuladas, con una unica semilla de entrenamiento y sobre un unico dataset de escaneos limpios. El tamano del repositorio es de 0,2 GB y la licencia es MIT para codigo y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN) con variante SetFusion para modelos de conjunto |
| Parametros totales | no disponible (ResNet-18 estandar, aproximadamente 11,2 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 64 x 64 x 1 canal) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en punto flotante PyTorch `.pt`) |
| Idiomas soportados | no disponible (el modelo clasifica caracteres bangla, no procesa texto) |
| Licencia | MIT (codigo y pesos); el dataset BanglaLekha-Isolated tiene sus propios terminos |
| Formato de pesos | `.pt` (checkpoint PyTorch con diccionario `model` y `args`) |

## Arquitectura y entrenamiento

Los cinco checkpoints comparten una columna vertebral ResNet-18 modificada para entrada de un canal a 64 x 64 pixeles: la primera convolucion es de 3 x 3 con stride 1 y se mantiene el max-pooling, a diferencia de la ResNet-18 original de ImageNet. La salida es un vector de 50 logits correspondiente a las 50 letras basicas bangla. Los modelos E3 (mean, max y attention pooling) se construyen como modelos de conjunto que reciben un tensor `(B, K, 1, 64, 64)` con K fragmentos y una mascara booleana `(B, K)` que indica que piezas son reales, y fusionan las representaciones por pooling antes de clasificar. Los modelos de conjunto parten del modelo E2 y se entrenan hasta 10 epocas adicionales.

El entrenamiento se realizo sobre BanglaLekha-Isolated (letras basicas, clases 1-50), con una division 80/10/10 por escritor para evitar fuga de informacion entre splits (79.159 / 9.912 / 9.879 imagenes). Las roturas se generan con un simulador de roturas del repositorio de GitHub, y los benchmarks de test son fijos para 2, 3 y 4 piezas. Se entrenaron 30 epocas con batch 256, early stopping y sin volteo horizontal (ya que el volteo cambia las letras bangla). Solo se uso una semilla (semilla 0), por lo que no hay barras de error entre semillas.

## Capacidades

- Clasificacion de imagenes de letras bangla manuscritas en 50 clases (letras basicas 01-50).
- Clasificacion de fragmentos individuales de letras rotas (modelo E2), con precision del 71,8 % a 2 piezas, 53,2 % a 3 piezas y 41,9 % a 4 piezas.
- Clasificacion de conjuntos de fragmentos en cualquier orden mediante pooling de media, maximo o atencion (modelos E3), alcanzando hasta 94,7 % a 2 piezas, 93,7 % a 3 piezas y 92,3 % a 4 piezas.
- Procesamiento de entrada en escala de grises normalizada a [0, 1] e invertida (tinta clara sobre fondo oscuro).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto.
- No dispone de modo de razonamiento (thinking), vision general, audio ni generacion de texto.

## Casos de uso

- Digitalizacion de archivos historicos danados: el modelo E3 con max pooling puede clasificar letras bangla a partir de fragmentos escaneados de documentos rasgados, permitiendo indexar contenido sin reconstruir fisicamente el papel. Es adecuado porque procesa conjuntos de piezas en cualquier orden y tolera hasta 4 fragmentos con precision superior al 92 %.
- Preprocesamiento en pipelines de OCR para escritura bangla: usar el modelo como clasificador de caracteres aislados en un sistema OCR mayor, alimentando las letras ya segmentadas y, opcionalmente, sus fragmentos cuando la segmentacion falla por roturas.
- Investigacion en vision por computador aplicada a escrituras no latinas: el modelo sirve como linea base reproducible para experimentos de clasificacion de conjuntos (set classification) y fusion de caracteristicas, con codigo y simulador de roturas disponibles.
- Evaluacion de robustez frente a oclusiones: los modelos E2 y E3 permiten estudiar como degrada la precision al aumentar el numero de piezas (de 2 a 4), util para disenar sistemas tolerantes a fragmentacion.
- Docencia y prototipado en clasificacion de imagenes: el checkpoint E0 (95,8 % en letras completas) es un ejemplo sencillo de ResNet-18 de un canal para ensenar fine-tuning y evaluacion por escritor.
- Benchmark de metodos de pooling para conjuntos: los tres checkpoints E3 (mean, max, attention) permiten comparar estrategias de agregacion con diferencias minimas documentadas (94,7 / 94,5 / 94,4 a 2 piezas), util para validar decisiones de arquitectura.

## Benchmarks y rendimiento

Resultados de top-1 accuracy (%) en el split de test (9.879 letras, 50 clases, escritores no vistos en entrenamiento; ruido de muestreo aproximado de ±0,5 puntos):

| Metodo | 2 piezas | 3 piezas | 4 piezas |
|---|---|---|---|
| E0 letras completas (sin rotura) | 95,8 | - | - |
| E2, una pieza aleatoria | 71,8 | 53,2 | 41,9 |
| E3, media de predicciones por pieza (modelo E2) | 89,4 | 86,3 | 82,1 |
| E3 set model, mean pooling | 94,4 | 93,3 | 92,2 |
| E3 set model, max pooling | 94,7 | 93,7 | 92,3 |
| E3 set model, attention pooling | 94,5 | 93,7 | 92,0 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; la model card solo incluye la comparacion interna entre variantes y la linea base de reensamblaje geometrico (que no es un modelo y no se incluye en el repositorio).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para una ResNet-18 en punto flotante de 32 bits con entrada de 64 x 64; los pesos ocupan aproximadamente 45 MB por checkpoint (0,2 GB el repositorio completo con cinco checkpoints).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 pueden ejecutar el modelo con holgura.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequenos; el cuello de botella es el preprocesado de imagenes, no el modelo.
- Opciones de despliegue: PyTorch nativo (carga directa del checkpoint `.pt`), exportacion a TorchScript u ONNX para servir con ONNX Runtime, o conversion a TensorRT para latencia minima. No hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la model card; por el tamano del modelo se espera latencia de milisegundos por lote en GPU y throughput alto, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros modelos en la informacion proporcionada. Como referencia cualitativa de la misma categoria (clasificacion de caracteres manuscritos bangla), se podrian considerar arquitecturas CNN similares entrenadas sobre BanglaLekha-Isolated, pero no se dispone de datos de rendimiento, parametros ni licencia de esas alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torn-bangla-letters-resnet18 (este) | no disponible (ResNet-18) | no aplica (vision) | 95,8 % letras completas; 92,3-94,7 % con 2-4 piezas | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se han probado roturas simuladas: el simulador del repositorio genera las roturas, y el salto a papel real (fibras, pliegues, iluminacion, fotos de movil) no esta evaluado. Un test con fotos reales (E5) esta planificado pero no se ha recogido datos reales.
- Una unica semilla de entrenamiento (semilla 0), por lo que no hay barras de error entre semillas y la variabilidad del entrenamiento no esta cuantificada.
- Un unico dataset (escaneos limpios de letras aisladas) y una unica columna vertebral (ResNet-18); la generalizacion a otros dominios o arquitecturas no esta validada.
- Solo cubre las 50 letras basicas bangla, no caracteres compuestos ni palabras.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificacion erronea en fragmentos ambiguos o muy degradados (precision del 41,9 % con una sola pieza de 4 en el modelo E2).
- Sesgos conocidos: no documentados en la model card; la division por escritor mitiga el sesgo de escritor, pero no se analizan sesgos por estilo de escritura, calidad de escaneo o demografia.
- Restricciones de licencia: codigo y pesos son MIT, pero el dataset BanglaLekha-Isolated tiene sus propios terminos y no esta cubierto por la licencia MIT; si se usa el dataset debe citarse a Biswas et al.
- Para produccion: no usar como sistema OCR completo sin validacion en datos reales; el modelo clasifica letras aisladas, no lineas ni documentos completos, y requiere un pipeline externo de segmentacion y preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/author00/torn-bangla-letters-resnet18
- Repositorio de codigo, simulador de roturas, benchmarks y write-up: https://github.com/Sejuty/torn-bangla-letters
- Dataset BanglaLekha-Isolated (Biswas et al., Mendeley Data / Data in Brief): no se proporciona URL directa en la model card.
