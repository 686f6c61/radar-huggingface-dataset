# Kukurudza-Viktoria/resnet50-rocov2-18-concepts

## Resumen

ResNet-50 Concept Detector for Radiology Images es un clasificador multi-etiqueta de imagenes radiologicas desarrollado por Viktoria Kukurudza y Mariia Krasniukevych en el marco de un proyecto academico de la Ukrainian Catholic University (curso de IA, 2026), con Yaroslav Prytula como mentor. El modelo predice 18 conceptos UMLS (CUI) curados manualmente que cubren modalidad de imagen, region anatomica y proyeccion, y se concibio como modulo de deteccion de conceptos dentro de un pipeline mayor de evaluacion de modelos vision-lenguaje para captioning radiologico: las etiquetas predichas se inyectan en el prompt del VLM para mejorar la generacion de descripciones.

Tecnicamente es una ResNet-50 preentrenada en ImageNet cuyo clasificador final se sustituye por una cabeza lineal de 18 salidas, entrenada con BCEWithLogitsLoss sobre el split de entrenamiento de ROCOv2 (59.958 imagenes). Con 23,6 millones de parametros y un repo de 0,1 GB, es un modelo ligero y facil de desplegar, orientado a investigación y no a uso clinico.

Su relevancia radica en que demuestra que un backbone CNN clasico, sin componentes generativos, puede alcanzar un F1 micro de 0,929 y un F1 por muestra de 0,944 en la deteccion de conceptos radiologicos del test de ROCOv2, superando una variante entrenada sobre 1947 CUI y recortada a 18. La licencia Apache 2.0 facilita su reutilizacion como componente auxiliar en sistemas de captioning medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (backbone CNN con conexiones residuales), cabeza lineal de 18 salidas |
| Parametros totales | 23.598.034 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de imagen; las etiquetas son conceptos UMLS en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + config.json |

## Arquitectura y entrenamiento

El modelo parte de una ResNet-50 preentrenada en ImageNet y reemplaza su capa fully connected final por una capa lineal de 18 unidades, una por concepto UMLS. La funcion de perdida es BCEWithLogitsLoss, adecuada para clasificacion multi-etiqueta con etiquetas no mutuamente excluyentes. El entrenamiento se realizo durante 3 epocas con AdamW (learning rate 1e-4, weight decay 1e-2), scheduler coseno y precision mixta. Las aumentaciones aplicadas fueron RandomResizedCrop con escala 0,8-1,0, RandomRotation de ±10 grados y ColorJitter.

Los datos de entrenamiento proceden del split train de ROCOv2 (59.958 imagenes) con etiquetas de concepto anotadas manualmente para los 18 CUI seleccionados. Se fijo un umbral de decision global de 0,35, ajustado sobre el split de validacion para maximizar el F1 promediado por muestra. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de vision.

## Capacidades

- Clasificacion multi-etiqueta de imagenes radiologicas en 18 conceptos UMLS de modalidad, region anatomica y proyeccion.
- Deteccion de modalidad de imagen con F1 entre 0,94 y 0,99 segun la model card.
- Salida de probabilidades por concepto (sigmoide) y umbral configurable (0,35 por defecto).
- Integracion como modulo de enriquecimiento de prompts para modelos vision-lenguaje en tareas de captioning radiologico.
- Procesamiento de imagenes RGB redimensionadas a un tamano configurable (image_size en config.json) con normalizacion estandar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador puro.
- No dispone de capacidades multilingues, de audio ni de modo thinking.

## Casos de uso

- Deteccion de conceptos como preprocesado de captioning radiologico: el modelo predice modalidad, region y proyeccion, y esas etiquetas se concatenan al prompt de un VLM para anclar la descripcion generada y reducir alucinaciones anatomicas.
- Filtrado y organizacion de repositorios de imagenes medicas: clasificar automaticamente miles de imagenes de ROCOv2 u otras fuentes por modalidad y region para construir indices de busqueda o datasets etiquetados.
- Auditoria de calidad de datasets: comparar las etiquetas predichas con las anotaciones manuales para detectar imagenes mal etiquetadas o conceptos infrarepresentados.
- Enrutamiento en pipelines de imagen medica: dirigir cada imagen al modulo de analisis adecuado (por ejemplo, radiografia de torax frente a ecografia) segun la modalidad detectada.
- Generacion de metadatos estructurados en formato UMLS CUI: producir campos de metadatos interoperables para sistemas de gestion documental clinica o de investigacion.
- Baseline de investigacion en clasificacion multi-etiqueta medica: servir como referencia ligera y reproducible (3 epocas, ResNet-50) frente a la que comparar arquitecturas mas complejas.
- Prototipado rapido en entornos con recursos limitados: al ocupar 0,1 GB y 23,6 M de parametros, puede ejecutarse en CPU o en GPU de consumo para pruebas de concepto.

## Benchmarks y rendimiento

Resultados en el split test de ROCOv2 (9.927 imagenes), segun la model card:

| Modelo | Micro F1 | Macro F1 | Samples F1 |
|---|---|---|---|
| ResNet-50 entrenada en 1947 CUI, recortada a 18 | 0,9182 | 0,7961 | 0,9316 |
| Este modelo (entrenada en 18 CUI) | 0,9290 | 0,8214 | 0,9443 |

La model card indica ademas que los conceptos de modalidad de imagen se detectan con F1 entre 0,94 y 0,99, y que los conceptos mas raros (por ejemplo C0205106, con solo 29 imagenes de entrenamiento) siguen siendo dificiles. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo no realiza tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (23,6 M de parametros, unos 94 MB de pesos) mas el espacio de activaciones para una imagen; holgado en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, T4 o incluso GPUs integradas son suficientes.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1050 en adelante), y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (torchvision + safetensors), TorchServe, ONNX Runtime tras exportacion, o como microservicio con FastAPI. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador CNN.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet-50, 18 CUI) | 23,6 M | no aplica | Micro F1 0,9290; Samples F1 0,9443 en ROCOv2 test | Apache 2.0 | Hugging Face |
| ResNet-50 sobre 1947 CUI recortada a 18 | no disponible (ResNet-50) | no aplica | Micro F1 0,9182; Samples F1 0,9316 en ROCOv2 test | no disponible | Referencia interna de la model card |
| Otros clasificadores multi-etiqueta radiologicos | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica comparacion documentada es la variante entrenada sobre 1947 CUI y recortada a 18, que el modelo supera en las tres metricas. No se dispone de datos de benchmarks frente a otros clasificadores publicos en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente que no esta destinado a diagnostico clinico.
- Sesgos potenciales derivados de ROCOv2: la distribucion de modalidades, regiones y proyecciones del dataset condiciona el rendimiento; conceptos poco representados (como C0205106, con 29 imagenes) presentan F1 bajo.
- Riesgo de falsos positivos y negativos en conceptos raros o en imagenes atipicas; el umbral global de 0,35 puede no ser optimo para todas las etiquetas.
- Limitacion de idioma: las etiquetas son conceptos UMLS en ingles y el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza medica del modelo y la advertencia de la model card desaconsejan su uso en produccion clinica sin validacion adicional.
- Solo 3 epocas de entrenamiento y un unico backbone: no se documenta validacion externa fuera de ROCOv2, por lo que la generalizacion a otros dominios radiologicos es incierta.
- No se documentan cuantizaciones ni formatos alternativos de despliegue, lo que limita opciones de optimizacion en entornos restringidos.

## Enlaces

- Hugging Face: https://huggingface.co/Kukurudza-Viktoria/resnet50-rocov2-18-concepts
- Dataset ROCOv2 (Zenodo): https://doi.org/10.5281/zenodo.10821435
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
