# MHkhan50/plantdoc-efficientnet-b0-selective-advice

## Resumen

PlantDoc EfficientNet-B0 Selective Advice es un clasificador de imagenes para enfermedades foliares en cultivos, publicado por Muzammal Hussain (MHkhan50) y entrenado sobre el conjunto de datos PlantDoc. El modelo resuelve un problema concreto de vision aplicada a la agricultura: identificar una de 28 clases de cultivo-enfermedad a partir de fotografias de campo y, ademas, decidir cuando la prediccion es lo bastante fiable como para responder y cuando debe derivarse la consulta a un agronomo. Su valor diferencial no esta en la arquitectura sino en el mecanismo de prediccion selectiva (rechazo por umbral de confianza), orientado a evitar falsos positivos en un dominio donde una recomendacion agronomica erronea tiene coste real.

Tecnicamente es un ensemble de tres EfficientNet-B0 preentrenados en ImageNet y afinados sobre PlantDoc con las semillas 0, 1 y 2, cuyas probabilidades softmax se promedian. Los pesos se distribuyen en formato `safetensors` y la libreria de referencia es `timm`. El repositorio ocupa 0.0 GB y los pesos no se han reentrenado en GPU: se recalcularon en un Mac con backend MPS.

La relevancia actual es metodologica: el autor publica junto al modelo una auditoria de fuga de datos (16 imagenes del test oficial son copias de imagenes de entrenamiento, 11 de ellas con etiqueta distinta y eliminadas antes de evaluar) y umbrales calibrados que no se ajustan el test. Es un ejemplo oportuno de documentacion honesta de rendimiento real frente a metricas infladas por fugas en conjuntos de datos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN con compound scaling), preentrenada en ImageNet y afinada; ensemble de 3 instancias con semillas 0, 1 y 2 |
| Parametros totales | no disponible en la informacion proporcionada (EfficientNet-B0 estandar: ~5,3 M por instancia, ~15,9 M en el ensemble de 3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada 288 redimensionado y recorte central de 256 con normalizacion ImageNet) |
| Tipos de cuantizacion | no disponible; el autor indica entrenamiento y pesos en precision completa (full precision en MPS). No se documentan variantes GGUF, ONNX ni INT8 |
| Idiomas soportados | no disponible (la tarea es clasificacion de imagenes; no hay procesamiento de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `safetensors` (`efficientnet_b0_seed0.safetensors`, `seed1`, `seed2`) mas `config.json` con la lista de clases y los umbrales |

Otros datos verificables: `pipeline_tag` image-classification, libreria `timm`, 28 clases de cultivo-enfermedad, 176 descargas, 2 likes, repositorio creado el 2026-12-06 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo es una red convolucional EfficientNet-B0 con cabecera de clasificacion de 28 clases, inicializada con pesos de ImageNet y afinada sobre fotografias de campo de PlantDoc. El pipeline de inferencia redimensiona a 288, aplica un recorte central de 256 y normaliza con las estadisticas de ImageNet. Para cada imagen se calculan las probabilidades softmax de las tres instancias y se promedian; la clase final es la de mayor probabilidad media. El umbral de derivacion se compara contra el maximo de esa media.

Los pesos subidos a Hugging Face se reentrenaron en un Mac con MPS en precision completa, usando la misma particion, semillas y plan de entrenamiento que un estudio previo del autor ejecutado en GPU de Kaggle (que obtuvo 0,714 con el mismo metodo). El autor atribuye la diferencia de 0,686 a 0,714 a seis imagenes y la considera dentro del intervalo de confianza. La contribucion metodologica destacable es la calibracion de umbrales sobre fotografias de entrenamiento reservadas (held-out) y no sobre el test, junto con la auditoria de duplicados y etiquetas contradictorias en PlantDoc.

## Capacidades

- Clasificacion de imagen de hoja en 28 clases de cultivo-enfermedad de PlantDoc.
- Prediccion selectiva: el modelo emite una clase solo si la confianza media supera el umbral configurado (0,320 para el umbral etiquetado como "80%" y 0,597 para el "90%"); en caso contrario indica derivacion a agronomo.
- Ensemble de 3 semillas que reduce varianza del softmax y mejora la precision respecto a una sola semilla (0,686 frente a 0,659-0,673 en la metrica de enfermedad exacta).
- Salida de probabilidades por clase reutilizable para analisis posterior, umbrales propios o integracion en un sistema de triaje.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues: es un clasificador discriminativo puro.

## Casos de uso

- Triaje de fotografias en aplicacion movil de campo: el agricultor fotografia una hoja y la aplicacion muestra un diagnostico solo cuando la confianza supera el umbral; si no, registra la imagen para revision humana. El umbral "90%" responde al 50,5% de las fotos con una precision de 0,892, lo que encaja con un flujo donde conviene abstenerse a menudo.
- Priorizacion de casos en soporte agronomico remoto: el clasificador pre-etiqueta lotes de imagenes recibidas por correo o WhatsApp y ordena la cola de los agronomos por probabilidad y clase, reservando su tiempo para las imagenes derivadas.
- Filtro previo en un pipeline de inspeccion semiautomatica en invernadero: las capturas con confianza alta se agrupan por sintoma para detectar brotes incipientes y las dudosas se envian a revision con la imagen a resolucion nativa.
- Etiquetado asistido para construir nuevos conjuntos de datos: el ensemble propone clase y nivel de confianza; las muestras de confianza baja se convierten en candidatas a anotacion para ampliar cobertura de clases con menos de cinco fotos de test.
- Linea base reproducible en investigacion agronomica: el repositorio incluye auditoria de fuga y umbrales calibrados fuera del test, lo que lo hace util como referencia honesta al comparar clasificadores sobre PlantDoc.
- Demo o prototipado en CPU: el modelo se carga con `timm` y `torch` sin GPU dedicada y con pesos de ~20 MB por instancia, adecuado para pruebas de concepto embebidas en una web o en un portatil.
- Control de calidad de la propia derivacion: con dos umbrales publicados, un operador puede comparar cobertura y precision (75,9%/0,802 frente a 50,5%/0,892) y elegir el punto de operacion segun el coste del error.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 220 fotografias limpias de test de PlantDoc, tras eliminar 16 imagenes duplicadas del entrenamiento (11 con etiqueta distinta):

| Metrica | Valor |
|---|---|
| Enfermedad exacta, semilla 0 | 0,668 |
| Enfermedad exacta, semilla 1 | 0,673 |
| Enfermedad exacta, semilla 2 | 0,659 |
| Enfermedad exacta, ensemble de 3 semillas, todo respondido | 0,686 [0,627, 0,745] |
| Umbral "80%" (0,320): fotos respondidas / precision en respondidas | 75,9% / 0,802 |
| Umbral "90%" (0,597): fotos respondidas / precision en respondidas | 50,5% / 0,892 |
| Referencia del mismo metodo en GPU de Kaggle (estudio previo) | 0,714 |

Datos del estudio previo que el autor advierte que no se recalcularon para estos pesos: precision de cultivo 0,87, sano frente a enfermo 0,93 y un 2,3% de hojas enfermas etiquetadas como sanas. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a un clasificador de imagen, ni comparativas contra otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU viable: son tres EfficientNet-B0 (del orden de 5,3 M de parametros y ~0,39 GFLOPs por instancia con entrada de 224x224, algo mayor a 256), con un peso de ~20 MB por fichero en precision completa. El autor ejecuto el reentrenamiento en un Mac con MPS, lo que indica que el desarrollo no exige GPU dedicada.
- VRAM estimada: no disponible en la informacion proporcionada. Por tamano de red, una GPU consumer de gama media-baja (6-8 GB) es sobrada y una RTX 4090 o superior no aportaria mejora significativa salvo en procesamiento por lotes muy grandes.
- GPU recomendadas: no se publican recomendaciones del autor. Cualquier GPU con CUDA (por ejemplo GTX 1650, RTX 3050, RTX 4060, A100) puede servir; el cuello de botella sera la carga de imagenes y el preprocesado, no la red.
- Cabe holgadamente en GPU consumer y en dispositivos edge; tambien en CPU con latencias de decenas de milisegundos por imagen en configuraciones modernas.
- Opciones de despliegue: la model card solo documenta carga manual con `timm`, `torch` y `safetensors` via `huggingface_hub`. No se documentan exportaciones a ONNX, TorchServe, vLLM, llama.cpp, Ollama ni TGI (ninguna es aplicable a un CNN de 28 clases salvo la exportacion a ONNX, que no se menciona).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. A titulo referencial, el propio autor compara contra su propio estudio en GPU de Kaggle (0,714), que corresponde al mismo metodo y no a un modelo distinto. No se dispone de datos de otros clasificadores sobre PlantDoc (por ejemplo ResNet-50, ViT o YOLO clasificador) en el material proporcionado, por lo que la comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHkhan50/plantdoc-efficientnet-b0-selective-advice | no disponible (~15,9 M en 3 instancias EfficientNet-B0) | no aplica | 0,686 (enfermedad exacta) y hasta 0,892 con 50,5% de cobertura | CC BY 4.0 | Hugging Face, 176 descargas |
| Estudio del mismo autor en GPU de Kaggle | no disponible | no aplica | 0,714 | no disponible | no disponible |
| Otros modelos sobre PlantDoc | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Un unico conjunto de datos (PlantDoc) y una unica particion; varias clases tienen menos de cinco fotografias de test, por lo que el intervalo de confianza de 0,686 es amplio ([0,627, 0,745]).
- Las etiquetas de PlantDoc no fueron revisadas por un agronomo; 11 imagenes duplicadas tenian etiqueta contradictoria, senal de ruido de etiquetado en el origen.
- El propio autor lo describe como prototipo de investigacion, no como servicio agronomico; no debe usarse como recomendacion de tratamiento sin supervision profesional.
- Tasa de falsos negativos relevante: un 2,3% de hojas enfermas se clasificaron como sanas en el estudio previo (no recalculado para estos pesos).
- Con el umbral "90%" se deriva a agronomo cerca del 49,5% de las fotografias, lo que limita la cobertura de cualquier automatizacion completa.
- Sesgos geograficos y de dominio probables: PlantDoc contiene fotos de campo con condiciones de captura, camaras y especies de un origen concreto; el rendimiento fuera de esa distribucion no esta medido.
- No hay informacion sobre idiomas, y no aplica: no hay componente de texto ni de generacion. No existen datos de robustez frente a cambios de iluminacion, oclusion o desenfoque.
- Licencia CC BY 4.0 en los pesos y en PlantDoc (Singh et al., 2020, CODS-COMAD): permite uso comercial y derivados con atribucion, incluida la cita bibliografica del modelo. El conjunto de datos PlantDoc no se distribuye en el repositorio.
- Los umbrales etiquetados como "80%" y "90%" son valores calibrados empiricamente (0,320 y 0,597), no probabilidades interpretables como nivel de confianza en sentido estricto; conviene recalibrarlos si se cambia el dominio de imagenes.
- El entrenamiento se hizo en MPS con precision completa; no hay validacion en otras precisiones ni evidencia de que FP16 o INT8 conserven los umbrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/plantdoc-efficientnet-b0-selective-advice
- Repositorio con codigo, auditoria de fuga y resultados completos: https://github.com/MHKhan50/smart-farming-advisory-agents
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Dataset PlantDoc (Singh et al., 2020, CODS-COMAD, CC BY 4.0): no incluido en el repositorio; no se proporciona URL en la informacion disponible.
