# 23F2002602/surfaceguard-industrial-defect-segmentation

## Resumen

SurfaceGuard es un sistema de segmentacion semantica de defectos superficiales en imagenes de banda de acero (steel strip), desarrollado por el usuario 23F2002602 y publicado en Hugging Face. El modelo segmenta cuatro tipos de defecto (defect_a, defect_b, defect_c y defect_d) sobre imagenes en escala de grises de 128 x 800 pixeles. No es un modelo unico, sino un ensemble de dos segmentadores con cabezas auxiliares de deteccion de presencia de defecto a nivel de imagen.

El sistema combina EfficientNet-B3 con FPN y ResNet-34 con U-Net++, ambos entrenados con la libreria segmentation-models-pytorch. Cada modelo produce cuatro canales de mascara con activacion sigmoide y cuatro probabilidades de presencia. La prediccion final aplica test-time augmentation con volteos horizontal, vertical y combinado, mezcla las salidas por clase de defecto, aplica una compuerta de presencia y un umbral de probabilidad, y elimina componentes conectados por debajo de un area minima.

Es relevante como ejemplo de pipeline de inspeccion industrial automatizada listo para desplegar con demo Gradio, aunque se trata de un artefacto experimental sin licencia declarada, sin benchmarks oficiales y con un unico punto de validacion sobre 855 imagenes. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de EfficientNet-B3 + FPN y ResNet-34 + U-Net++ (segmentation-models-pytorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 128 x 800 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pt) con diccionario que contiene la clave `state` |
| Entrada | Imagen en escala de grises 128 x 800, replicada a 3 canales con normalizacion ImageNet |
| Salida | 4 mascaras sigmoides (una por clase de defecto) y 4 probabilidades de presencia |
| Tarea | Segmentacion semantica multi-clase (4 clases) |
| Libreria | segmentation-models-pytorch |

## Arquitectura y entrenamiento

El sistema es un ensemble de dos redes de segmentacion. La primera es un EfficientNet-B3 como encoder con cabecera FPN como decoder; la segunda es un ResNet-34 como encoder con U-Net++ como decoder. Ambas incorporan una cabeza auxiliar de clasificacion a nivel de imagen que predice la presencia de cada tipo de defecto. La salida de cada red son cuatro canales de mascara con activacion sigmoide y cuatro probabilidades de presencia, lo que permite una compuerta de decision que descarta predicciones de mascara cuando la cabeza de presencia indica ausencia del defecto.

El entrenamiento se realizo en un entorno Kaggle, segun indica la model card, y los checkpoints conservan metadatos de esa ejecucion (solo se usa la entrada `state` para inferencia). No se detalla el numero de tokens ni de imagenes de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos mas alla del test-time augmentation con volteos. La inferencia combina las predicciones de la imagen original y sus volteos horizontal, vertical y combinado, mezcla las salidas por clase segun pesos seleccionados, aplica la compuerta de presencia y el umbral de probabilidad, y realiza eliminacion de componentes conectados pequenos. Los pesos por clase, reglas de post-procesado y resumen de validacion se almacenan en `inference_config.json`.

## Capacidades

- Segmentacion semantica de cuatro clases de defecto superficial en imagenes de banda de acero.
- Deteccion de presencia de defecto a nivel de imagen mediante cabezas auxiliares.
- Ensemble de dos arquitecturas con test-time augmentation (volteos horizontal, vertical y combinado).
- Post-procesado configurable: umbral de probabilidad, compuerta de presencia y filtrado por area de componentes conectados.
- Demo interactiva con Gradio para inferencia sobre una imagen de banda por vez.
- Carga programatica de checkpoints en Python con `torch.load` y `weights_only=True`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Inspeccion automatizada en linea de produccion de acero: el modelo recibe tiras de imagen de 128 x 800 y devuelve mascaras por clase de defecto, adecuado para integrarse en un sistema de vision industrial que descarte bobinas defectuosas antes del envio.
- Control de calidad post-laminacion: la compuerta de presencia permite clasificar rapidamente si una tira contiene algun defecto antes de ejecutar la segmentacion completa, reduciendo carga computacional en lineas con alto volumen.
- Generacion de datos etiquetados para reentrenamiento: las mascaras predichas pueden usarse como pseudo-etiquetas para ampliar el conjunto de entrenamiento de un modelo mayor, dado el bajo coste de inferencia del ensemble.
- Analisis de causa raiz: la segmentacion por clase (defect_a a defect_d) permite agregar estadisticas por tipo de defecto y correlacionarlas con parametros del proceso de laminacion.
- Prototipado rapido con Gradio: el script `app.py` permite a ingenieros de planta validar visualmente el comportamiento del modelo sobre imagenes reales sin escribir codigo.
- Integracion en pipelines de investigacion: la carga directa de los checkpoints con segmentation-models-pytorch facilita comparar el ensemble con otras arquitecturas sobre el mismo dataset de bandas de acero.
- Auditoria de lotes historicos: el modelo puede reprocesar archivos de imagenes almacenados para detectar defectos no identificados en inspecciones manuales previas.

## Benchmarks y rendimiento

La model card reporta una metrica surrogate de validacion local sobre un split de ranking retenido de 855 imagenes. No es una puntuacion oficial de competicion.

| Metrica | Valor |
|---|---|
| Surrogate de validacion local | 0,6995 |
| Dice de primer plano (foreground Dice) | 0,6138 |
| Puntuacion de falsos positivos | 0,9498 |
| Precision en predicciones vacias | 0,7988 |
| Imagenes del split de validacion | 855 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de segmentacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los encoders (EfficientNet-B3 y ResNet-34) y la resolucion de entrada (128 x 800), se estima un consumo moderado, probablemente inferior a 4 GB en FP32 para cada modelo por separado.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente para ejecutar el ensemble secuencialmente; una NVIDIA T4, RTX 3060 o superior es adecuada.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3050, RTX 3060, RTX 4060 y superiores, aunque no hay confirmacion oficial en la model card.
- Opciones de despliegue: inferencia directa con PyTorch y segmentation-models-pytorch; demo con Gradio (`app.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput estimados: no disponibles. El test-time augmentation con cuatro variantes (original mas tres volteos) multiplica por cuatro el coste de inferencia por imagen.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de la categoria, cabria comparar con otros segmentadores de defectos industriales basados en U-Net, DeepLabV3+ o Mask R-CNN, pero no se han encontrado datos concretos de alternativas en la informacion disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SurfaceGuard (este modelo) | no disponible | 128 x 800 pixeles | no disponible | Hugging Face |
| Alternativas de segmentacion industrial | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; es un riesgo legal importante para produccion.
- El modelo solo maneja cuatro clases de defecto predefinidas (defect_a a defect_d) y no generaliza a otros tipos de defecto sin reentrenamiento.
- La entrada esta fijada a imagenes en escala de grises de 128 x 800 pixeles; imagenes con otra relacion de aspecto o color se remuestrean, lo que puede degradar la precision.
- El surrogate de validacion (0,6995) es una metrica interna del notebook, no una puntuacion oficial; el Dice de primer plano de 0,6138 indica margen de mejora en la calidad de segmentacion.
- No hay informacion sobre sesgos del dataset de entrenamiento, composicion ni posibles desequilibrios entre clases de defecto.
- Riesgo de alucinacion en el sentido de falsos positivos o mascaras espurias, parcialmente mitigado por la compuerta de presencia y el filtrado de componentes pequenos.
- El repositorio no registra descargas ni likes, y fue creado y actualizado el mismo dia (2026-12-10), lo que sugiere un artefacto experimental sin validacion externa.
- No se documentan requisitos de version de PyTorch ni de segmentation-models-pytorch, lo que puede causar problemas de reproducibilidad.
- El ensemble y el test-time augmentation cuadruplican el coste computacional respecto a un unico modelo.

## Enlaces

- Hugging Face: https://huggingface.co/23F2002602/surfaceguard-industrial-defect-segmentation
- Repositorio de segmentation-models-pytorch (libreria utilizada): https://github.com/qubvel-org/segmentation_models.pytorch
- Documentacion de Gradio (demo): https://www.gradio.app/docs
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
