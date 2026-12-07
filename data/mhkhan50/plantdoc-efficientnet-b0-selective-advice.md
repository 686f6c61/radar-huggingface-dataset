# MHkhan50/plantdoc-efficientnet-b0-selective-advice

## Resumen

PlantDoc EfficientNet-B0 Selective Advice es un clasificador de imagenes para diagnostico de enfermedades en hojas de cultivo, desarrollado por MHkhan50. No es un modelo de lenguaje, sino un ensamblado de tres redes EfficientNet-B0 preentrenadas en ImageNet y afinadas sobre las fotografias de campo del dataset PlantDoc, cuya media de probabilidades softmax asigna cada imagen a una de 28 clases de cultivo-enfermedad. Su particularidad es que incorpora umbrales de confianza calibrados que determinan cuando el modelo responde y cuando deriva la foto a un agronomo humano, un enfoque de prediccion selectiva (abstencion) poco habitual en modelos de vision publicados en Hugging Face.

El modelo resuelve un problema concreto: en un escenario de campo, un clasificador que acierta el 68,6 % de las veces pero nunca duda es peligroso, mientras que uno que responde con el 89,2 % de acierto en la mitad de las fotos y deriva el resto puede integrarse en un flujo de asesoramiento agricola con supervision humana. Esa es exactamente la propuesta del autor: un umbral del 90 % de fiabilidad responde al 50,5 % de las imagenes con precision 0,892, y un umbral del 80 % responde al 75,9 % con precision 0,802.

La relevancia actual es limitada pero clara para nichos de agricultura de precision: es un prototipo de investigacion reproducible (codigo, auditoria de fuga de datos y resultados completos en GitHub), con licencia CC BY 4.0 y pesos en safetensors, que demuestra como empaquetar un clasificador de vision con una capa de decision basada en confianza. No es un modelo fundacional ni compite con los grandes modelos multimodales; su valor esta en el diseno del mecanismo de abstencion y en la transparencia metodologica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, familia EfficientNet) via timm |
| Parametros totales | no disponible (EfficientNet-B0 estandar, aproximadamente 5,3 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos en precision completa, safetensors) |
| Idiomas soportados | no aplica (clasificacion de imagenes); etiquetas de clase en ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (tres ficheros, uno por semilla) + config.json |
| Numero de clases | 28 clases de cultivo-enfermedad |
| Preprocesado de entrada | redimensionar a 288, recorte central a 256, normalizacion ImageNet |
| Ensamblado | media de softmax de 3 semillas (0, 1, 2) |
| Umbrales de abstencion | 0,320 (objetivo 80 %) y 0,597 (objetivo 90 %) |
| Tamano del repo | 0,0 GB (indicado en Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres EfficientNet-B0 creados con `timm.create_model("efficientnet_b0", num_classes=28)`, inicializados con pesos de ImageNet y afinados de forma independiente con las semillas 0, 1 y 2 sobre las fotografias de campo del dataset PlantDoc (Singh et al., 2020, CODS-COMAD). La inferencia combina las tres salidas softmax mediante media aritmetica antes de aplicar el umbral de decision. El preprocesado es el habitual de ImageNet: redimensionado a 288 pixeles, recorte central a 256 y normalizacion con media y desviacion estandar de ImageNet.

El entrenamiento se realizo en una Mac con backend MPS a precision completa, replicando el mismo split, semillas y schedule de un estudio previo ejecutado en GPU de Kaggle (que obtuvo 0,714 con el mismo metodo). El autor documenta una auditoria de fuga de datos: 16 fotos de test oficiales resultaron ser copias de fotos de entrenamiento (11 de ellas con etiqueta distinta) y fueron eliminadas antes de evaluar, dejando 220 fotos de test limpias. No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos especificas; la innovacion tecnica destacable no esta en la arquitectura sino en la calibracion de umbrales de confianza sobre fotos de entrenamiento retenidas para decidir cuando el modelo se abstiene.

## Capacidades

- Clasificacion de imagenes de hojas de cultivo en 28 clases de cultivo-enfermedad (diagnostico exacto de enfermedad).
- Prediccion selectiva con abstencion: devuelve una etiqueta solo si la confianza media supera un umbral configurable; en caso contrario, indica derivacion a agronomo.
- Dos modos de operacion calibrados: umbral 0,320 orientado a cobertura (responde al 75,9 % con precision 0,802) y umbral 0,597 orientado a precision (responde al 50,5 % con precision 0,892).
- Clasificacion a nivel de cultivo (precision reportada de 0,87 en el estudio original) y distincion sano frente a enfermo (0,93 en el estudio original).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de vision.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Triaje de fotos en una app de asesoramiento agricola: el usuario envia una foto de hoja y el modelo responde con el diagnostico solo si la confianza supera 0,597; en caso contrario, la app muestra "consulta con un agronomo". Es adecuado porque el umbral esta calibrado empiricamente para mantener precision cercana al 90 % en las respuestas emitidas.
- Pre-filtrado en un servicio de diagnostico con supervision humana: un operador recibe solo las fotos que el modelo deriva (aproximadamente la mitad con el umbral del 90 %), reduciendo la carga de revision manual sin sacrificar calidad en las respuestas automaticas.
- Investigacion en prediccion selectiva: el modelo sirve como caso de estudio reproducible de como calibrar umbrales de abstencion en clasificadores de vision, con codigo y auditoria de fuga publicados en GitHub.
- Prototipado de agricultura de precision en invernadero o parcela: captura con movil, inferencia local con los tres EfficientNet-B0 (modelos pequenos que caben en CPU o GPU de consumo) y decision de derivacion integrada en el flujo de campo.
- Docencia y experimentacion con timm: ejemplo completo de fine-tuning de EfficientNet-B0, ensemble por semillas y evaluacion con intervalos de confianza, util para cursos de vision aplicada.
- Benchmark de referencia para clasificacion de enfermedades de plantas: permite comparar metodos futuros sobre el mismo split limpio de PlantDoc (220 fotos de test) y con el mismo protocolo de abstencion.
- Auditoria de calidad de datasets: el codigo de deteccion de duplicados entre train y test (16 fotos, 11 con etiqueta distinta) es reutilizable para limpiar otros datasets de vision en agricultura.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre las 220 fotos de test limpias de PlantDoc (estos pesos):

| Metodo | Precision exacta de enfermedad | Intervalo / notas |
|---|---|---|
| Semilla 0 | 0,668 | individual |
| Semilla 1 | 0,673 | individual |
| Semilla 2 | 0,659 | individual |
| Media de 3 semillas, todas respondidas | 0,686 | [0,627, 0,745] |
| Estudio previo en GPU de Kaggle (mismo metodo) | 0,714 | diferencia de 6 fotos, dentro del intervalo |

Rendimiento con umbrales de abstencion (calibrados sobre fotos de entrenamiento retenidas):

| Objetivo | Umbral | Fotos respondidas | Precision en respondidas |
|---|---|---|---|
| 80 % | 0,320 | 75,9 % | 0,802 |
| 90 % | 0,597 | 50,5 % | 0,892 |

Otras metricas del estudio original (no recalculadas para estos pesos): precision a nivel de cultivo 0,87; distincion sano/enfermo 0,93; 2,3 % de hojas enfermas clasificadas como sanas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; tres EfficientNet-B0 en precision completa ocupan del orden de decenas de MB de pesos, por lo que la inferencia cabe en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o una RTX 3060 son mas que suficientes, y el autor entreno en una Mac con MPS.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.), y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch + timm + safetensors (via indicada por el autor); exportacion a ONNX o TorchScript no documentada pero viable; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Clases | Enfoque de abstencion | Licencia |
|---|---|---|---|---|---|
| PlantDoc EfficientNet-B0 Selective Advice (este) | EfficientNet-B0 x3 (ensemble) | no disponible (B0 estandar) | 28 | Si, umbrales calibrados 0,320 / 0,597 | CC BY 4.0 |
| EfficientNet-B0 base (timm, ImageNet) | EfficientNet-B0 | no disponible | 1000 (ImageNet) | No | Apache 2.0 (tipica en timm) |
| Clasificadores PlantDoc genericos | ResNet / EfficientNet / ViT segun estudio | variable | 27-28 segun split | No documentado | variable |

No se dispone de datos de benchmarks comparativos directos con alternativas en la informacion proporcionada; la comparacion con EfficientNet-B0 base es estructural (misma arquitectura, distinto cabezal y datos), y la comparacion con otros clasificadores de PlantDoc queda como "no disponible" al no haber resultados publicados en la informacion facilitada.

## Limitaciones y advertencias

- Un solo dataset (PlantDoc) y un solo split: la generalizacion a otras condiciones de campo, camaras o paises no esta validada.
- Varias clases tienen menos de cinco fotos de test, por lo que las metricas por clase son estadisticamente fragiles.
- Las etiquetas no fueron revisadas por un agronomo, segun el propio autor.
- El autor lo describe explicitamente como prototipo de investigacion, no como servicio agronomico: no debe usarse para decisiones de tratamiento sin supervision humana.
- Riesgo de error grave: el 2,3 % de hojas enfermas del estudio original se clasificaron como sanas, un fallo con consecuencias potenciales en campo.
- El intervalo de confianza de la precision global es amplio ([0,627, 0,745]) y la diferencia con el estudio en GPU (6 fotos) esta dentro de ese intervalo, lo que indica alta varianza por el tamano reducido del test.
- Sesgos conocidos: no documentados en la informacion; cabe esperar sesgo hacia las especies y condiciones representadas en PlantDoc.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el dataset PlantDoc no se incluye en el repo y debe obtenerse por separado bajo su propia licencia (tambien CC BY 4.0).
- El modelo solo clasifica entre las 28 clases conocidas; una imagen fuera de distribucion puede recibir una etiqueta con alta confianza si el softmax no esta bien calibrado, aunque el mecanismo de umbral mitiga parcialmente este riesgo.
- Repo practicamente vacio en Hugging Face (0,0 GB indicados, 0 descargas): la disponibilidad y el mantenimiento de los pesos no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/plantdoc-efficientnet-b0-selective-advice
- Codigo, auditoria de fuga y resultados completos: https://github.com/MHKhan50/smart-farming-advisory-agents
- Dataset PlantDoc (Singh et al., 2020, CODS-COMAD; CC BY 4.0): no se incluye en el repo; referencia citada en la model card, sin URL directa en la informacion proporcionada.
