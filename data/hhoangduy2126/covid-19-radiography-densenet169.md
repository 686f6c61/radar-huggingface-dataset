# hhoangduy2126/covid-19-radiography-densenet169

## Resumen

El modelo `hhoangduy2126/covid-19-radiography-densenet169` es un clasificador de imágenes de radiografía de tórax fine-tuneado a partir de la arquitectura `densenet169` de `torchvision`. Lo desarrolla el usuario de Hugging Face `hhoangduy2126` y resuelve una tarea de clasificación de cuatro clases sobre radiografías de tórax: `COVID`, `Lung_Opacity`, `Normal` y `Viral Pneumonia`. Se entrena sobre el dataset público `tawsifurrahman/covid19-radiography-database`.

No es un modelo de lenguaje ni un modelo generativo: es una red convolucional densa (DenseNet-169) de 12,6 millones de parámetros y 0,1 GB de pesos, orientada exclusivamente a inferencia de clasificación de imágenes médicas a 224x224 píxeles en RGB. Su relevancia es acotada: se trata de un baseline reproducible y ligero, útil como referencia para experimentos de clasificación de patologías pulmonares en imágenes de rayos X, no como herramienta clínica.

El modelo reporta métricas internas sobre su propio split de test: una accuracy de 0,9631 y un macro-F1 de 0,9712. Estos valores son los declarados por el autor en la model card y no han sido validados de forma independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-169 (torchvision), red convolucional densa con conexiones residuales concatenadas |
| Parametros totales | 12.649.540 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto; etiquetas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json` |
| Entrada | Imagen RGB 224x224, normalización mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225] |
| Clases de salida | 4: `COVID`, `Lung_Opacity`, `Normal`, `Viral_Pneumonia` |
| Tamaño del repositorio | 0,1 GB |
| Framework | PyTorch (torchvision) |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-169, una CNN con bloques densos en los que cada capa recibe como entrada las salidas de todas las capas anteriores del mismo bloque mediante concatenación. Se parte de los pesos preentrenados de `torchvision.models.densenet169` y se sustituye la capa clasificadora final por una `nn.Linear` con 4 salidas. La entrada es de 224x224 píxeles en RGB con la normalización estándar de ImageNet.

El entrenamiento es en dos fases: 2 épocas de warmup con la cabeza clasificadora congelada y `lr=0.001`, seguidas de hasta 8 épocas de fine-tuning completo con `lr=0.0001` y paciencia de 3 épocas. Se usa batch size de 32 por GPU, precisión mixta FP16 (AMP) y pesos de clase (`use_class_weights=True`) para compensar el desbalance entre clases. El dataset de origen es `tawsifurrahman/covid19-radiography-database`, con 535 imágenes de COVID, 902 de opacidad pulmonar, 1529 normales y 201 de neumonía viral en el conjunto de test reportado. No se documentan técnicas de aumento de datos, número exacto de tokens (no aplica) ni otros detalles del pipeline más allá de los indicados.

## Capacidades

- Clasificación de radiografías de tórax en cuatro categorías: COVID-19, opacidad pulmonar, normal y neumonía viral.
- Salida de probabilidades por clase mediante softmax sobre 4 logits.
- Inferencia sobre imágenes RGB de 224x224 píxeles con la normalización especificada.
- Compatible con el ecosistema `torchvision` y `safetensors` para carga directa del `state_dict`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking) ni de visión más allá de la clasificación de imagen.
- No procesa audio ni vídeo.

## Casos de uso

- Baseline de referencia para investigación en clasificación de patologías pulmonares: sirve como punto de partida para comparar arquitecturas más grandes o modernas (ViT, ConvNeXt) sobre el mismo dataset de radiografías.
- Prototipado rápido de pipelines de triaje de imágenes: al ser un modelo de 0,1 GB y 12,6 M de parámetros, se puede desplegar en un servidor modesto para clasificar lotes de radiografías y filtrar casos sospechosos antes de la revisión de un radiólogo.
- Docencia y demostraciones de fine-tuning: el flujo de dos fases (warmup de cabeza + fine-tuning completo) y el uso de pesos de clase son un ejemplo didáctico reproducible de entrenamiento con desbalance de clases.
- Validación de técnicas de explicabilidad: la model card incluye visualizaciones Grad-CAM, por lo que el modelo es adecuado para experimentar con mapas de atención y comprobar qué regiones de la radiografía activan la predicción.
- Pruebas de integración en entornos con restricciones de cómputo: al caber en GPU de consumo y en CPU, se puede usar para validar pipelines de inferencia (preprocesado, normalización, postprocesado de etiquetas) antes de escalar a modelos mayores.
- Generación de datasets etiquetados de forma automática (con revisión humana): útil para preetiquetar grandes volúmenes de radiografías y acelerar la anotación manual, dado su bajo coste de inferencia.
- Comparación de métricas entre datasets: permite reproducir el split del dataset de Tawsifur Rahman y contrastar resultados con otros trabajos que usen la misma base de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre su split de test (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| Mejor macro-F1 de validación | 0,9572 |
| Accuracy de test | 0,9631 |
| Macro-F1 de test | 0,9712 |

Desglose por clase en test:

| Clase | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| COVID | 0,9962 | 0,9813 | 0,9887 | 535 |
| Lung_Opacity | 0,9441 | 0,9357 | 0,9399 | 902 |
| Normal | 0,9580 | 0,9699 | 0,9639 | 1529 |
| Viral Pneumonia | 1,0000 | 0,9851 | 0,9925 | 201 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (12,6 M de parámetros, ~50 MB de pesos) más el espacio de activaciones para un batch pequeño; en la práctica, cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no requiere GPU de datacenter; funciona en RTX 3060, RTX 4060, RTX 4090, T4, A100 o H100 sin problema. También es viable en CPU para lotes pequeños.
- Cabe en cualquier GPU de consumo actual e incluso en GPUs integradas para inferencia por imagen individual.
- Opciones de despliegue: PyTorch nativo con `torchvision` y `safetensors`; exportación a TorchScript u ONNX para servir con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Métricas declaradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| covid-19-radiography-densenet169 (este) | 12,6 M | Imagen 224x224 | Test accuracy 0,9631; macro-F1 0,9712 | Apache 2.0 | Hugging Face |
| DenseNet-121 fine-tuneado sobre COVID-19 Radiography | no disponible | Imagen 224x224 | no disponible | variable | múltiples repositorios en Hugging Face |
| ResNet-50 fine-tuneado sobre COVID-19 Radiography | no disponible | Imagen 224x224 | no disponible | variable | múltiples repositorios en Hugging Face |
| CheXNet (DenseNet-121, 14 patologías) | ~7 M | Imagen 224x224 | no disponible en esta ficha | investigación | pesos públicos |

No se dispone de datos verificables de benchmarks de los modelos alternativos en la información proporcionada; la comparativa es estructural y de licencia, no de rendimiento.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no ha sido validado por la comunidad ni auditado de forma independiente.
- Las métricas reportadas proceden del propio autor y de su split de test; pueden no generalizar a otras poblaciones, equipos de rayos X o protocolos de adquisición.
- No es una herramienta diagnóstica: no debe usarse para decisiones clínicas sin validación regulatoria y supervisión médica.
- Riesgo de sesgo por el dataset de origen: la distribución de clases está desbalanceada (201 imágenes de neumonía viral frente a 1529 normales) y la composición demográfica del dataset no se documenta.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: la clase `Lung_Opacity` presenta el F1 más bajo (0,9399) y es la más propensa a confusión.
- Limitación de idioma: las etiquetas y la documentación están en inglés; no hay soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza médica del modelo exige cumplir la normativa aplicable (por ejemplo, MDR en la UE) antes de cualquier despliegue real.
- El modelo solo clasifica cuatro clases; no detecta otras patologías ni proporciona localizaciones (las Grad-CAM son visualizaciones, no segmentaciones).
- No se documentan cuantizaciones ni optimizaciones de despliegue; el rendimiento en producción no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hhoangduy2126/covid-19-radiography-densenet169
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
- Documentación de `torchvision.models.densenet169`: https://pytorch.org/vision/stable/models/densenet.html
- Documentación de `safetensors`: https://huggingface.co/docs/safetensors
- Documentación de `huggingface_hub`: https://huggingface.co/docs/huggingface_hub
