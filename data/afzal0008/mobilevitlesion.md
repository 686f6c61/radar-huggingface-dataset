# AFZAL0008/MobileViTLesion

## Resumen

MobileViTLesion es un modelo de clasificacion de imagenes publicado por el usuario AFZAL0008 en Hugging Face. A pesar del nombre, no se trata de un modelo de la familia MobileViT: es un ajuste fino (fine-tuning) de google/mobilenet_v2_1.0_224, una red convolucional MobileNetV2 de 2.269.513 parametros, entrenada sobre un dataset de tipo imagefolder. El pipeline declarado en el Hub es image-classification.

El modelo se presenta como un clasificador orientado, segun su nombre, a la deteccion de lesiones en imagenes, aunque la model card no documenta la tarea concreta, las clases ni el origen de los datos. El entrenamiento se realizo con el Trainer de Transformers durante 10 epocas, con una tasa de aprendizaje de 5e-05, batch de 16 y el optimizador AdamW fused, alcanzando una perdida de validacion final de 0.8342.

Su relevancia actual es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y con una model card generada automaticamente que deja sin completar las secciones de descripcion, usos previstos y datos. Resulta util unicamente como ejemplo de fine-tuning ligero de MobileNetV2 para clasificacion de imagenes, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional), base google/mobilenet_v2_1.0_224 |
| Parametros totales | 2.269.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision; sin etiquetas de idioma) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red neuronal convolucional con bloques residuales invertidos y convoluciones separables en profundidad, en su variante 1.0 de 224x224 píxeles. El modelo parte de los pesos preentrenados de google/mobilenet_v2_1.0_224 y se ajusta para clasificacion de imagenes sobre un dataset de tipo imagefolder.

El entrenamiento se realizo con Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3 (versiones declaradas en la model card). Hiperparametros: learning rate de 5e-05, batch de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal y 10 epocas. La perdida de entrenamiento descendio de 1.0713 a 0.7170 y la de validacion de 1.1899 a 0.8342, con minimo intermedio de 0.7455 en la epoca 7. No se documenta el numero de imagenes, las clases ni si hubo aumento de datos. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un clasificador de vision.

## Capacidades

- Clasificacion de imagenes: salida de etiquetas de clase sobre imagenes de entrada de 224x224.
- Ajuste especifico al dominio del dataset imagefolder empleado en el entrenamiento, segun el nombre orientado a lesiones.
- No soporta generacion de texto ni razonamiento: es un modelo exclusivamente de vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de pensamiento (thinking mode), vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes dermatologicas en prototipos de investigacion: el modelo puede recibir imagenes de 224x224 y devolver una etiqueta de clase; su tamano de 2,27 millones de parametros permite ejecutarlo en CPU o en GPUs muy modestas para pruebas de concepto.
- Filtrado previo en pipelines de triaje: como clasificador binario o multiclase de bajo coste, podria descartar imagenes sin interes antes de pasarlas a un modelo mayor; su reducido coste computacional lo hace adecuado para etapas de precribado.
- Validacion de un flujo de fine-tuning: sirve como referencia reproducible (semilla 42, 10 epocas, AdamW) para ensenar o probar el proceso de ajuste de MobileNetV2 con el Trainer de Transformers.
- Clasificacion en dispositivos con recursos limitados: al ser MobileNetV2 1.0, es viable su despliegue en movil o edge si se exporta a formatos ligeros, aunque el autor no documenta dicha exportacion.
- Experimentos academicos de comparacion de arquitecturas: permite contrastar el rendimiento de una CNN ligera frente a modelos de vision mas grandes sobre el mismo dataset de imagenes.
- Base para un clasificador de imagenes personalizado: un desarrollador puede reutilizar los pesos y reentrenar con su propio dataset imagefolder para una tarea concreta, partiendo de un modelo ya ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index declara una entrada para MobileViTLesion con la lista de resultados vacia. El unico dato cuantitativo es la perdida de validacion final de 0.8342 tras 10 epocas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (FP32), dado que el modelo tiene 2,27 millones de parametros; en FP16 o cuantizado seria aun menor.
- GPU recomendadas: cualquier GPU, incluidas integradas; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, incluso en tarjetas de gama baja, y tambien en CPU.
- Opciones de despliegue: Transformers (pipeline image-classification), exportacion a ONNX o TorchScript mediante herramientas estandar; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileViTLesion (AFZAL0008) | 2.269.513 | Clasificacion de imagenes | no aplica | other | Hugging Face, 0 descargas |
| google/mobilenet_v2_1.0_224 | no disponible en la informacion | Clasificacion de imagenes (ImageNet) | no aplica | no disponible en la informacion | Hugging Face (modelo base) |
| Modelos MobileViT de Apple | no disponible en la informacion | Clasificacion de imagenes | no aplica | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita al modelo base declarado, google/mobilenet_v2_1.0_224, del que MobileViTLesion es un ajuste fino. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dataset imagefolder no se describe, por lo que se desconocen sesgos de dominio, demograficos o de adquisicion de imagen.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza, especialmente fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no procesa texto; no hay informacion sobre idiomas ni sobre el rango de imagenes admitidas.
- Restricciones de licencia: la licencia es "other", sin texto de licencia publicado en la informacion disponible; debe consultarse el repositorio antes de cualquier uso comercial.
- Caveats para produccion: la model card esta generada automaticamente y contiene secciones sin completar ("More information needed"); no hay resultados de benchmarks, ni metricas de precision o recall, ni descripcion del dataset; el modelo tiene cero descargas y cero likes; el nombre sugiere un uso medico (lesiones) sin ninguna validacion clinica documentada, por lo que no debe emplearse en entornos sanitarios reales.
- El nombre MobileViTLesion puede inducir a error, ya que la arquitectura real es MobileNetV2, no MobileViT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AFZAL0008/MobileViTLesion
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
