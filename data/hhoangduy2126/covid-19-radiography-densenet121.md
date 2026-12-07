# hhoangduy2126/covid-19-radiography-densenet121

## Resumen

COVID-19 Radiography Classification es un clasificador de imagenes de radiografia de torax basado en DenseNet-121, publicado por el usuario hhoangduy2126 en Hugging Face. El modelo se ha ajustado finamente sobre el dataset público COVID-19 Radiography Database (tawsifurrahman) para resolver una tarea de clasificacion de cuatro clases: `COVID`, `Lung_Opacity`, `Normal` y `Viral Pneumonia`. No es un modelo de lenguaje ni un modelo generativo: es un clasificador de vision puro con 7.041.604 parametros entrenables, construido con `torchvision.models.densenet121` y exportado en formato safetensors.

El modelo se presenta explicitamente como una linea base (baseline) de referencia, con una configuracion de entrenamiento sencilla y reproducible: dos etapas de ajuste fino, FP16 AMP y pesos de clase para compensar el desbalanceo del dataset. Alcanza un Macro-F1 de 0,9691 en test y una exactitud de 0,9602, lo que lo convierte en un punto de partida util para quien quiera comparar arquitecturas o estrategias de aumento de datos en clasificacion de patologia pulmonar en radiografia.

Su relevancia practica es acotada pero clara: sirve como referencia reproducible para investigacion en imagen medica, como ejemplo de pipeline completo (descarga de pesos, carga de config, preprocesado y Grad-CAM) y como base para experimentos de interpretabilidad. No debe confundirse con un sistema de diagnostico clinico: su licencia Apache 2.0 permite uso comercial, pero sus limitaciones de validacion externa son importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (torchvision), red convolucional densamente conectada |
| Parametros totales | 7.041.604 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (state_dict de PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121 de `torchvision`, una CNN con bloques densos en los que cada capa recibe las salidas de todas las capas anteriores del mismo bloque. La cabeza de clasificacion original se sustituye por una capa lineal de 4 salidas. La entrada es de 224x224 pixeles en RGB, normalizada con media `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]` (estadisticos de ImageNet). El modelo incluye un `config.json` con `num_classes`, `label_names` y los parametros de preprocesado, lo que facilita la reproducibilidad de la inferencia.

El entrenamiento se realizo en dos etapas: 2 epocas de warmup con la cabeza congelada y `lr=0.001`, seguidas de hasta 8 epocas de ajuste fino completo con `lr=0.0001` y paciencia de 3 epocas. Se uso batch size de 32 por GPU (efectivo 32 en una sola GPU), precision mixta FP16 AMP y pesos de clase (`use_class_weights=True`) para mitigar el desbalanceo entre las cuatro categorias. El dataset de entrenamiento es COVID-19 Radiography Database, con 535 imagenes de COVID, 902 de Lung_Opacity, 1529 de Normal y 201 de Viral Pneumonia en el conjunto de test reportado. No se documentan tecnicas de aumento de datos, inicializacion con pesos de ImageNet ni estrategias de validacion cruzada.

## Capacidades

- Clasificacion de imagenes de radiografia de torax en cuatro clases: `COVID`, `Lung_Opacity`, `Normal` y `Viral Pneumonia`.
- Salida de probabilidades por clase mediante softmax, apta para umbralizacion y analisis de confianza.
- Preprocesado integrado y documentado en `config.json` (tamano de imagen, media y desviacion).
- Interpretabilidad mediante Grad-CAM, con visualizaciones incluidas en el repositorio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Linea base para investigacion en clasificacion de patologia pulmonar: sirve como referencia reproducible para comparar nuevas arquitecturas (ViT, EfficientNet, ConvNeXt) sobre el mismo dataset y las mismas metricas.
- Docencia y tutoriales de vision medica: el pipeline de descarga de pesos, carga de `config.json`, preprocesado y Grad-CAM es un ejemplo completo y autocontenido para cursos de deep learning aplicado.
- Experimentos de interpretabilidad: las visualizaciones Grad-CAM permiten analizar que regiones de la radiografia activan la prediccion y estudiar sesgos de atencion del modelo.
- Prototipado de sistemas de triaje asistido: en un entorno de investigacion, puede usarse para priorizar revision de radiografias con alta probabilidad de opacidad o neumonia, siempre con validacion humana.
- Benchmarking de estrategias de desbalanceo: dado que el dataset es desigual (201 imagenes de Viral Pneumonia frente a 1529 de Normal), el modelo sirve para evaluar tecnicas de pesos de clase, oversampling o focal loss.
- Generacion de datasets etiquetados de forma asistida: las predicciones con alta confianza pueden usarse para preetiquetar nuevas radiografias y acelerar la anotacion manual, con revision posterior.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test:

| Metrica | Valor |
|---|---|
| Best Validation Macro-F1 | 0,9586 |
| Test Accuracy | 0,9602 |
| Test Macro-F1 | 0,9691 |

Desglose por clase:

| Clase | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| COVID | 0,9870 | 0,9907 | 0,9888 | 535 |
| Lung_Opacity | 0,9538 | 0,9146 | 0,9338 | 902 |
| Normal | 0,9507 | 0,9719 | 0,9612 | 1529 |
| Viral Pneumonia | 0,9901 | 0,9950 | 0,9926 | 201 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (7 millones de parametros, unos 28 MB de pesos, mas activaciones y buffers de inferencia por lote).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia puntual con latencia de decenas de milisegundos por imagen.
- Cabe en cualquier GPU de consumo: GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, e incluso en GPUs integradas modestas.
- Opciones de despliegue: PyTorch nativo (script de ejemplo de la model card), TorchServe, ONNX Runtime tras exportacion, o integracion en pipelines de FastAPI. No hay versiones GGUF ni soporte directo en llama.cpp u Ollama (no aplica a un modelo de vision).
- Latencia y throughput estimados: no disponibles de forma oficial; en una GPU moderna se espera inferencia por debajo de 10 ms por imagen a batch 1, y cientos de imagenes por segundo en batch grande, aunque son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DenseNet-121 COVID) | 7,04 M | 224x224 RGB | 4 | Apache 2.0 | Hugging Face |
| ResNet-50 ajustado a radiografia de torax | ~25,6 M | 224x224 RGB | variable | variable | Comun en la literatura |
| EfficientNet-B0 ajustado a radiografia de torax | ~5,3 M | 224x224 RGB | variable | variable | Comun en la literatura |

No se dispone de resultados de benchmarks comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de linea base con entrenamiento corto (hasta 10 epocas efectivas) y sin validacion externa en hospitales o cohortes independientes; el rendimiento en datos reales de otro centro puede degradarse.
- El conjunto de test reportado procede del mismo dataset que el entrenamiento, por lo que las metricas pueden estar optimistas respecto a un escenario clinico real.
- Riesgo de sesgo por desbalanceo de clases: Viral Pneumonia tiene solo 201 imagenes de test frente a 1529 de Normal, lo que limita la robustez de las metricas para esa clase.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos con consecuencias clinicas; no debe usarse como dispositivo medico sin validacion regulatoria.
- No es un sistema de diagnostico: no sustituye la lectura de un radiologo ni ha sido validado para decision clinica.
- Limitaciones de idioma no aplican (no procesa texto), pero la documentacion esta parcialmente en vietnamita.
- La licencia Apache 2.0 permite uso comercial, pero el uso clinico requiere cumplimiento regulatorio adicional (por ejemplo, marcado CE o aprobacion FDA) que el modelo no aporta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hhoangduy2126/covid-19-radiography-densenet121
- Dataset de entrenamiento: https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
- Documentacion de DenseNet en torchvision: https://pytorch.org/vision/stable/models/densenet.html
- Documentacion de safetensors: https://huggingface.co/docs/safetensors
