# ai-journey-india/fasal-doctor-scratch-cnn

## Resumen

Fasal Doctor Scratch CNN es un clasificador de imagenes de hojas de cultivo desarrollado por Raj y Bhavesh Patil dentro del proyecto ai-journey-india. Se trata de una red neuronal convolucional pequena (1.178.099 parametros, 4,7 MB) entrenada desde cero (sin pesos preentrenados) sobre el dataset PlantVillage para identificar 19 condiciones (sanas o con enfermedad) en hojas de maiz, pimiento, patata y tomate.

El modelo es la linea base del proyecto Fasal Doctor; la version desplegada en la demo publica es EfficientNet-B0. Su relevancia es principalmente educativa y metodologica: sirve para aprender como funciona una CNN y como punto de comparacion frente a arquitecturas preentrenadas. La propia model card advierte de forma explicita que no sustituye a un agronomo: alcanza un 96,15% de accuracy en fotos de laboratorio, pero solo un 17,5% en fotos de campo reales (PlantDoc), apenas por encima del 13,3% de predecir siempre la clase mas frecuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con 4 bloques de dos convoluciones 3x3 (32, 64, 128, 256 filtros), batch norm, ReLU, average pooling, dropout y una capa lineal |
| Parametros totales | 1.178.099 (1,18 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 128x128 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi (etiquetas de salida en ingles e hindi) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica de cuatro bloques, cada uno con dos convoluciones 3x3 y normalizacion por lotes seguida de ReLU, con 32, 64, 128 y 256 filtros respectivamente. Tras los bloques aplica average pooling, dropout y una unica capa lineal que produce 19 puntuaciones correspondientes a cuatro cultivos y sus estados (sano o enfermedad). La entrada es una imagen RGB de 128x128 con valores normalizados entre 0 y 1; los nombres de clase se almacenan en los metadatos de `model.safetensors`.

El entrenamiento se realizo desde pesos aleatorios sobre PlantVillage (17.576 imagenes de entrenamiento, 4.104 de validacion y 4.235 de test, con separacion por hoja para evitar fuga entre splits; se descartaron 724 fotos demasiado cercanas a una de test). Se uso una unica GPU RTX 3050 Ti de portatil (4 GB) en fp16, batch de 64, optimizador AdamW con one-cycle y pico de learning rate 2e-3, durante unos 3,5 minutos y un maximo de 10 epocas (se conservo la novena por mejor macro-F1 en validacion). El data augmentation incluyo volteos, rotaciones de hasta 30 grados, zoom y variaciones de brillo, contraste y saturacion, y las clases raras tuvieron mayor peso en la perdida.

## Capacidades

- Clasificacion de imagenes de una hoja en 19 clases: 4 cultivos (maiz, pimiento, patata, tomate) sanos o con enfermedad.
- Salida con etiqueta en ingles y en hindi, mas una puntuacion de confianza.
- Inferencia muy ligera: latencia p95 de 17 ms en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No es un modelo multimodal generativo: solo entrada de imagen y salida de etiqueta.
- No detecta si la imagen contiene una hoja o una planta distinta de las cuatro cubiertas.

## Casos de uso

- Educacion y aprendizaje: es un ejemplo compacto y reproducible para ensenar el ciclo completo de entrenamiento de una CNN (preprocesado, augmentation, balanceo de clases, evaluacion macro-F1) en una GPU de consumo.
- Linea base de comparacion: permite medir cuanto mejora una arquitectura preentrenada (EfficientNet-B0) frente a un modelo entrenado desde cero en el mismo dataset y condiciones.
- Prototipado rapido en dispositivos de bajo recurso: con 4,7 MB y 17 ms de latencia p95 en CPU, puede integrarse en demostraciones o pruebas de concepto en portatil o Raspberry Pi sin GPU.
- Clasificacion en entornos controlados de laboratorio: util para etiquetar fotos de hojas tomadas sobre fondo uniforme, donde el modelo alcanza un 96,15% de accuracy y 0,951 de macro-F1.
- Filtrado o triaje previo en pipelines de vision: puede actuar como primer clasificador barato antes de enviar imagenes a un modelo mayor o a revision humana.
- Investigacion sobre brecha laboratorio-campo: sirve para reproducir y cuantificar la caida de rendimiento entre PlantVillage y PlantDoc (96,15% frente a 17,5%).
- Demo educativa bilingue (ingles/hindi) de diagnostico de enfermedades en cultivos para talleres o material divulgativo.

## Benchmarks y rendimiento

| Modelo | Accuracy lab | Macro-F1 lab | Accuracy campo | Macro-F1 campo | Latencia CPU p95 |
|---|---|---|---|---|---|
| Scratch CNN | 96,15% | 0,951 | 17,5% | 0,145 | 17 ms |
| EfficientNet-B0 | 98,63% | 0,984 | 28,8% | 0,253 | 26 ms |

Evaluacion en laboratorio: 4.235 fotos de PlantVillage, 19 clases. Evaluacion en campo: 1.380 fotos de PlantDoc, las 15 clases comunes a ambos conjuntos. Como referencia, predecir siempre la clase mas frecuente en campo daria un 13,3% de accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo pesa 4,7 MB en precision completa y la entrada es de 128x128.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (incluida la RTX 3050 Ti de 4 GB usada en entrenamiento) es mas que suficiente.
- Cabe en cualquier GPU consumer, e incluso en CPU o dispositivos embebidos.
- Opciones de despliegue: inferencia directa con PyTorch (script `src/predictor.py` del repositorio), exportacion a ONNX o TorchScript para servir en CPU; no hay formatos GGUF ni integracion con vLLM/Ollama/TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 17 ms p95 en CPU (medido por los autores); el throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy lab | Accuracy campo | Licencia |
|---|---|---|---|---|---|
| Fasal Doctor Scratch CNN | 1,18 M | 128x128 RGB | 96,15% | 17,5% | CC BY-SA 3.0 |
| Fasal Doctor EfficientNet-B0 | no disponible | no disponible | 98,63% | 28,8% | no disponible |
| Clasificador mayoritario (referencia) | no aplica | no aplica | no disponible | 13,3% | no aplica |

No se dispone en la informacion proporcionada de otros modelos comparables de clasificacion de enfermedades de plantas con los que contrastar parametros y licencia.

## Limitaciones y advertencias

- Brecha laboratorio-campo muy grande: 96,15% en PlantVillage frente a 17,5% en PlantDoc, apenas mejor que el 13,3% de la clase mayoritaria.
- Dependencia del fondo: al pintar de gris la mesa alrededor de la hoja, la accuracy en laboratorio cae del 96% al 60%.
- Cobertura limitada: solo cuatro cultivos y 19 condiciones; ante cualquier otra planta o una imagen sin hoja, el modelo sigue asignando una de sus 19 clases.
- Cuatro clases nunca se probaron en campo: maiz sano, patata sana, arana roja y mancha diana.
- Riesgo de alucinacion de etiqueta: al ser un clasificador cerrado sin clase "desconocido", siempre devuelve una prediccion aunque la imagen no corresponda.
- Restriccion de licencia: CC BY-SA 3.0 exige atribucion y compartir bajo la misma licencia cualquier trabajo derivado; conviene revisar implicaciones para uso comercial.
- No debe usarse para decisiones agronomicas reales (que fumigar o que plantas arrancar); la propia model card recomienda confirmar con un Krishi Vigyan Kendra local.
- Sesgos de dominio: entrenado exclusivamente con fotos de PlantVillage, con condiciones de iluminacion y fondo homogeneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/fasal-doctor-scratch-cnn
- Demo (Space): https://huggingface.co/spaces/ai-journey-india/fasal-doctor
- Modelo EfficientNet-B0 del proyecto: https://huggingface.co/ai-journey-india/fasal-doctor-efficientnet-b0
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey
- Dataset PlantVillage: https://huggingface.co/datasets/mohanty/PlantVillage
- Paper PlantVillage: https://doi.org/10.3389/fpls.2016.01419
- Dataset PlantDoc: https://github.com/pratikkayal/PlantDoc-Dataset
- Paper PlantDoc: https://doi.org/10.1145/3371158.3371196
