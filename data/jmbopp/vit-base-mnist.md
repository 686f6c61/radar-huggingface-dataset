# Jmbopp/vit-base-mnist

## Resumen

vit-base-mnist es un modelo de clasificacion de imagenes obtenido mediante fine-tuning de google/vit-base-patch16-224, un Vision Transformer base con parches de 16x16 y resolucion de entrada de 224x224. Lo publica el usuario Jmbopp en Hugging Face y esta pensado para la clasificacion de digitos manuscritos del conjunto MNIST, es decir, diez clases (digitos del 0 al 9). El modelo conserva la arquitectura y el numero de parametros del checkpoint original, 85.806.346 parametros, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es acotada: se trata de un artefacto de fine-tuning generado automaticamente con el Trainer de Transformers, sin model card completada, sin descripcion de datos de entrenamiento y sin resultados de benchmarks declarados en el model-index. Aporta, eso si, una metrica de evaluacion concreta en la model card: una perdida de validacion de 0,0139 y una exactitud de 0,9958 sobre el conjunto de evaluacion. El repositorio ocupa 13,7 GB, un tamano desproporcionado para un modelo de 85 millones de parametros, lo que sugiere que incluye checkpoints intermedios del entrenamiento ademas de los pesos finales.

Por tanto, debe evaluarse como una demostracion tecnica de fine-tuning de un ViT sobre MNIST y no como un modelo listo para produccion: carece de documentacion sobre el dataset, el preprocesado, la tokenizacion de imagen y las limitaciones, y sus contadores publicos de uso son cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), parches de 16x16, resolucion 224x224 |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de google/vit-base-patch16-224: un transformer encoder de vision que divide la imagen de entrada en parches de 16x16 pixeles, los proyecta linealmente a un espacio de embeddings y anade un token de clasificacion cuyo estado final alimenta la cabeza de clasificacion. El checkpoint base tiene 85.806.346 parametros, coherente con la configuracion ViT-Base (12 capas, 12 cabezas de atencion, dimension oculta 768). El fine-tuning adapta la cabeza de clasificacion a las diez clases de MNIST.

Los hiperparametros documentados en la model card son: learning rate de 2e-5, batch de entrenamiento de 16, batch de evaluacion de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal, una sola epoca y entrenamiento con precision mixta nativa (AMP). El entrenamiento registro 3.750 pasos, con una perdida de entrenamiento que baja de 0,1339 en el paso 200 a 0,0120 en el paso 3.750. La model card no especifica el dataset de entrenamiento (indica "unknown dataset"), ni el numero de tokens o imagenes, ni si hubo RLHF, DPO o aumentacion de datos. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de imagenes en 10 clases, orientada a digitos manuscritos de tipo MNIST.
- Inferencia mediante el pipeline image-classification de Transformers.
- Compatibilidad con endpoints (tag endpoints_compatible en el repositorio).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un clasificador puro.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Reconocimiento de digitos manuscritos en formularios digitalizados: el modelo clasifica recortes de un solo digito en una de las diez clases, adecuado para digitalizar cupones, encuestas en papel o formularios escaneados cuando el recorte ya esta aislado.
- Lectura de codigos postales o numeros de documento en pipelines de digitalizacion: se puede encadenar un detector de digitos previo y usar este ViT como clasificador por region, aprovechando su exactitud declarada de 0,9958 en validacion.
- Prototipo educativo de vision por computador: sirve como ejemplo de fine-tuning de un ViT con el Trainer de Transformers, util en cursos y talleres para ilustrar el flujo completo de entrenamiento y evaluacion.
- Verificacion de calidad de OCR: como clasificador auxiliar que valida o corrige la salida de un motor OCR en recortes de digitos, comparando la prediccion del modelo con la del OCR.
- Clasificacion de bajo coste en el borde: con 85 millones de parametros, el modelo cabe en GPUs de consumo y puede desplegarse en estaciones locales para tareas de conteo o clasificacion de digitos sin enviar imagenes a la nube.
- Linea base en experimentos de comparacion de arquitecturas: sirve como referencia de fine-tuning de ViT-Base frente a CNN clasicas en tareas de digitos manuscritos, dado que la model card documenta la curva de perdida y exactitud por pasos.
- Demostracion de integracion con endpoints de Hugging Face: al estar marcado como endpoints_compatible, puede desplegarse como endpoint gestionado para pruebas de integracion de un pipeline de clasificacion.

## Benchmarks y rendimiento

La model card no declara resultados en el model-index (la lista de resultados esta vacia). Los unicos datos disponibles son las metricas de validacion registradas durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion (final) | 0,0139 |
| Exactitud de validacion (final) | 0,9958 |
| Perdida de validacion (mejor, paso 3.600) | 0,0142 |
| Exactitud de validacion (mejor, paso 3.600) | 0,9960 |
| Pasos de entrenamiento | 3.750 |
| Epocas | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos sobre MNIST.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 0,35 GB solo para pesos (85,8 millones de parametros), mas activaciones y memoria del framework; en la practica, menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,17 GB para pesos, mas overhead; inferior a 1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de gama alta estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline de Transformers, TGI (Text Generation Inference no aplica; para vision se usaria un servidor de inferencia generico), endpoints de Hugging Face, ONNX Runtime tras exportacion, o TorchScript. No hay variantes GGUF ni soporte documentado de llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un ViT-Base a 224x224, la latencia por imagen en GPU moderna es del orden de milisegundos, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jmbopp/vit-base-mnist | 85,8 M | Clasificacion de digitos (10 clases) | Imagen 224x224 | Apache 2.0 | Hugging Face, 0 descargas |
| google/vit-base-patch16-224 | 85,8 M | Clasificacion ImageNet (1.000 clases) | Imagen 224x224 | Apache 2.0 | Hugging Face, ampliamente usado |
| CNN tipo LeNet-5 para MNIST | del orden de decenas de miles | Clasificacion de digitos (10 clases) | Imagen 28x28 | variable | Multiples implementaciones publicas |
| ResNet-18 ajustado a MNIST | 11,2 M | Clasificacion de digitos (10 clases) | Imagen variable | variable | Multiples implementaciones publicas |

La comparacion cuantitativa de exactitud frente a estas alternativas no esta disponible en la informacion proporcionada. Como referencia estructural, este modelo reutiliza un ViT-Base preentrenado en ImageNet y lo adapta a MNIST, lo que implica un coste computacional muy superior al de una CNN pequena para una tarea de baja complejidad visual.

## Limitaciones y advertencias

- Model card incompleta: el dataset de entrenamiento figura como desconocido, no hay descripcion de usos previstos ni de limitaciones, y la propia model card pide revisarla y completarla.
- Sin resultados de benchmarks en el model-index: la exactitud de 0,9958 procede de la validacion durante el entrenamiento y no de un conjunto de test independiente documentado.
- Dominio muy estrecho: solo clasifica diez clases de digitos; no es un modelo de proposito general y fallara en cualquier otra tarea de vision o lenguaje.
- Riesgo de sobreajuste al preprocesado: no se documenta como se redimensionaron las imagenes de MNIST (28x28) a la entrada de 224x224 del ViT, lo que puede provocar degradacion si el preprocesado en produccion difiere del usado en entrenamiento.
- Sesgos: no hay informacion sobre la composicion demografica o de estilo de escritura del dataset, por lo que no se puede evaluar el sesgo frente a distintos estilos de caligrafia, idiomas de escritura o calidad de escaneo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en entradas fuera de distribucion (imagenes que no son digitos).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Repositorio de 13,7 GB para un modelo de 85,8 millones de parametros: indica la presencia de checkpoints intermedios; conviene descargar solo los archivos necesarios para evitar consumos de disco y ancho de banda innecesarios.
- Sin mantenimiento aparente: cero descargas y cero likes en el momento de la consulta, y fechas de creacion y actualizacion muy proximas, lo que sugiere un artefacto de experimentacion personal mas que un modelo mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jmbopp/vit-base-mnist
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Documentacion del pipeline image-classification de Transformers: https://huggingface.co/docs/transformers/main/en/tasks/image_classification
- Documentacion del Trainer de Transformers: https://huggingface.co/docs/transformers/main/en/main_classes/trainer
- Paper original de Vision Transformer (ViT): https://arxiv.org/abs/2010.11929
- Conjunto de datos MNIST: https://huggingface.co/datasets/ylecun/mnist
