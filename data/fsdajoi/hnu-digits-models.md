# fsdajoi/HNU-Digits-Models

## Resumen

HNU Digits Models es una coleccion de pesos de ensamblados de pequenas redes neuronales convolucionales (CNN) destinadas a la clasificacion de digitos manuscritos de 28x28 pixeles en 10 clases. El modelo lo publica el usuario fsdajoi en Hugging Face y esta vinculado a la competicion del curso HNU Digits, cuyo cuaderno descarga automaticamente estos ficheros cuando no estan presentes en la carpeta de trabajo. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un artefacto de inferencia acotado a una tarea de vision muy concreta.

El repositorio contiene tres carpetas (v4, v5 y v6) con archivos NumPy que empaquetan los pesos de diez instancias de una arquitectura denominada ResNetSmall, combinadas mediante un promedio softmax de igual peso. Cada carpeta incluye variantes `public` y `private`: la primera se entrena solo con los datos de entrenamiento de la competicion y MNIST, mientras que la segunda incorpora ademas imagenes del `test.csv` publico con etiquetas de referencia aproximadas. La version v6 es byte a byte identica a v5, ya que los experimentos adicionales no superaron el criterio de validacion preinscrito.

La relevancia de esta ficha es limitada fuera del contexto docente para el que fue creada: no hay model card con especificaciones de rendimiento, no se declara licencia, no se especifican idiomas (la tarea es de vision) y el tamano del repositorio es de 0,0 GB segun Hugging Face. Aun asi, se documenta aqui de forma rigurosa para que cualquier evaluador pueda decidir rapidamente si le resulta util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNetSmall (CNN), ensamblado de 10 modelos con promedio softmax de igual peso |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes 28x28) |
| Tipos de cuantizacion | no disponible (pesos en NumPy float, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | no disponible |
| Formato de pesos | archivos NumPy `.npz` (sin pickle, `allow_pickle=False`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN denominada ResNetSmall, definida en el cuaderno de la competicion y resumida en `model_config.json`. Cada entrada del ensamblado es un modelo independiente; la prediccion final se obtiene tomando el argmax del promedio de las probabilidades softmax de los diez modelos. La entrada es un tensor float32 de forma (N, 1, 28, 28) con los pixeles normalizados como `pixel / 255`.

El entrenamiento de la variante `public` utiliza los datos de entrenamiento de la competicion (`train_hnu.csv`) mas MNIST, y segun la model card nunca se entrena con datos de test. La variante `private` anade las imagenes del `test.csv` publico con etiquetas de referencia aproximadas, y esta pensada solo para nuevos ficheros de test que no solapen con el test publico. Los metadatos de `manifest.json` incluyen SHA-256, tamano y huella del conjunto de entrenamiento y de la configuracion. No se documentan numero de tokens (no aplica), composicion exacta del dataset, ni uso de RLHF/DPO (no procede en esta tarea).

## Capacidades

- Clasificacion de imagenes de digitos manuscritos de 28x28 pixeles en 10 clases (0-9).
- Inferencia por ensamblado: promedio softmax de diez modelos ResNetSmall.
- Carga de pesos mediante NumPy sin pickle, con comprobacion de integridad por SHA-256 en el cuaderno de la competicion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Docencia y competiciones de vision por computador: el ensamblado sirve como linea base reproducible para estudiantes que compiten en la tarea HNU Digits, ya que el cuaderno descarga los pesos automaticamente con verificacion de integridad.
- Clasificacion de formularios escaneados con digitos manuscritos: el modelo puede procesar recortes de 28x28 normalizados para reconocer codigos postales, numeros de cuenta o casillas numericas en digitalizaciones de documentos.
- Preprocesado en pipelines de OCR: como etapa especifica de reconocimiento de digitos cuando un OCR general falla en caligrafia, usando la variante `public` para evitar fuga de datos del test.
- Validacion de modelos de reconocimiento de digitos: el ensamblado de diez ResNetSmall permite comparar contra el una implementacion propia en tareas de MNIST o similares.
- Reproduccion de experimentos: la carpeta v5 incluye huella de version de codigo y hash del contenido de MNIST, lo que facilita la reproducibilidad en entornos de investigacion.
- Prototipado rapido en CPU: al ser modelos pequenos en NumPy, se pueden ejecutar sin GPU para demos o pruebas de concepto de clasificacion de digitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,0 GB) y la arquitectura (diez ResNetSmall sobre 28x28), la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente, aunque no es necesaria.
- Cabe en GPU consumer: si, en cualquier modelo (por ejemplo, GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: carga directa con NumPy y PyTorch segun el fragmento de la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a esta tarea).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HNU Digits Models | no disponible | no aplica | Clasificacion de digitos 28x28 | no disponible | Hugging Face (fsdajoi/HNU-Digits-Models) |
| LeNet-5 clasico | ~60 K | no aplica | Clasificacion de digitos MNIST | variable segun implementacion | Multiples repositorios |
| CNN generica para MNIST | variable | no aplica | Clasificacion de digitos MNIST | variable | Multiples repositorios |

No se dispone de datos de rendimiento del modelo como para establecer una comparativa cuantitativa con alternativas; la comparacion anterior es meramente cualitativa y de categoria.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- La variante `private` incorpora etiquetas aproximadas del test publico; usarla con ficheros de test que solapen con el test publico invalida cualquier evaluacion.
- El modelo solo clasifica digitos manuscritos de 28x28; no generaliza a otras tareas de vision ni a texto.
- No hay datos publicados de precision, sesgos ni tasas de alucinacion (no aplica el concepto de alucinacion en clasificacion, pero si el de errores de clasificacion).
- El repositorio no incluye datos crudos, etiquetas ni informacion personal, segun la model card.
- La version v6 es identica a v5; no debe interpretarse como una mejora.
- No se especifican idiomas porque la tarea no es linguistica; la ficha lo refleja como "no disponible".

## Enlaces

- Hugging Face: https://huggingface.co/fsdajoi/HNU-Digits-Models
