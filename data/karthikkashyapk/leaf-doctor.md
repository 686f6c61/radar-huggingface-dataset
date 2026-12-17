# karthikkashyapk/leaf-doctor

## Resumen

`karthikkashyapk/leaf-doctor` es un modelo de clasificacion de imagenes publicado en Hugging Face por el usuario karthikkashyapk, con arquitectura Vision Transformer (ViT) y pipeline `image-classification`. Por el nombre del identificador, el modelo esta orientado a la deteccion o diagnostico de enfermedades en hojas de plantas, un caso de uso tipico de vision por computador aplicada a la agricultura. El repositorio cuenta con 5.524.995 parametros, lo que lo situa en la gama de ViT pequenos (compatible con configuraciones como ViT-Base).

La relevancia practica del modelo es limitada en el momento de redactar esta ficha: el repositorio no tiene descargas ni likes registrados, la model card es una plantilla autogenerada sin contenido tecnico cumplimentado y el tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos podrian no estar disponibles o no haberse subido correctamente. Se trata, por tanto, de un modelo experimental o de un trabajo en curso cuyo uso en produccion no esta justificado sin una verificacion previa del autor.

A pesar de la ausencia de documentacion, la ficha recoge los metadatos disponibles del Hub (arquitectura, parametros, pipeline, tags) y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | 5.524.995 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagenes, sin contexto textual) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea visual, no textual) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer (ViT), segun los tags del Hub (`vit`) y la referencia al paper arXiv:1910.09700 (Lacoste et al., 2019, sobre impacto ambiental del aprendizaje automatico, citado en la plantilla de la model card). Con 5.524.995 parametros, el modelo encaja en la familia de ViT de tamano pequeno/medio, aunque no se especifica la configuracion exacta de capas, dimensiones ocultas ni resolucion de entrada.

No hay informacion sobre el conjunto de datos de entrenamiento, el numero de imagenes, las clases objetivo, el regimen de entrenamiento (precision, hiperparametros, epocas) ni si se aplicaron tecnicas de aumento de datos o ajuste fino desde un checkpoint preentrenado. La model card no documenta ningun proceso de RLHF, DPO ni innovacion tecnica adicional. Toda esta seccion debe considerarse "no disponible".

## Capacidades

- Clasificacion de imagenes: el pipeline declarado en el Hub es `image-classification`, por lo que el modelo produce etiquetas de clase a partir de una imagen de entrada.
- Dominio probable: diagnostico de enfermedades en hojas de plantas, inferido del identificador `leaf-doctor`; no confirmado por el autor.
- Generacion de texto: no disponible (no es un modelo de lenguaje).
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (modelo visual).
- Modo thinking, vision avanzada o audio: no disponible.

## Casos de uso

- Clasificacion automatica de enfermedades foliares en agricultura de precision: el modelo recibiria imagenes de hojas capturadas con movil o dron y devolveria la clase de enfermedad o estado sano, siempre que el autor confirme las clases entrenadas y la exactitud alcanzada.
- Integracion en una aplicacion movil de diagnostico agricola: al ser un ViT de ~5,5 M de parametros, el modelo es lo bastante pequeno para ejecutarse en dispositivos con recursos limitados mediante ONNX Runtime o TensorFlow Lite, una vez convertido.
- Filtrado previo en pipelines de inspeccion de cultivos: como clasificador rapido, podria descartar imagenes sanas antes de enviar los casos dudosos a un modelo mayor o a un agronomo humano.
- Etiquetado asistido de datasets agricolas: el modelo podria emplearse para preanotar imagenes de hojas y acelerar la construccion de conjuntos de datos supervisados, sujeto a revision humana.
- Monitorizacion en invernaderos con camaras fijas: clasificacion periodica de capturas para detectar brotes tempranos de patologias foliares.
- Prototipado academico de vision por computador: como ejemplo de ViT pequeno para experimentos de ajuste fino en tareas de clasificacion botanica.

En todos los casos, la viabilidad real depende de que el autor publique los pesos, la lista de clases y las metricas de evaluacion, datos que hoy no estan disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 5,5 M de parametros, mas el coste de activaciones de la imagen de entrada; en la practica, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no requiere hardware de datacenter.
- Compatibilidad con GPU consumer: si, en practicamente cualquier tarjeta moderna; tambien es viable en CPU.
- Opciones de despliegue: transformers (pipeline `image-classification`), ONNX Runtime, TorchScript, TensorFlow Lite tras conversion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes.
- Latencia y throughput estimados: no disponibles; para un ViT de este tamano se espera latencia de milisegundos por imagen en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karthikkashyapk/leaf-doctor | 5.524.995 | Clasificacion de imagenes (probable diagnostico foliar) | no aplica | no disponible | Repositorio sin descargas; peso del repo 0.0 GB |
| ViT-Base (google/vit-base-patch16-224) | ~86 M | Clasificacion de imagenes generica (ImageNet) | no aplica | Apache 2.0 | Publico y ampliamente usado |
| ViT-Small (google/vit-base-patch16-224-in21k variantes pequenas) | ~22 M | Clasificacion de imagenes | no aplica | Apache 2.0 | Publico |
| ResNet-50 | ~25 M | Clasificacion de imagenes | no aplica | BSD/Apache segun implementacion | Publico |

La comparativa es aproximada: no hay datos de rendimiento del modelo evaluado, por lo que solo se comparan parametros, tarea y disponibilidad. Los modelos de referencia de Google y las implementaciones de ResNet estan ampliamente documentados y disponibles, mientras que `leaf-doctor` carece de documentacion y de evidencia de pesos utilizables.

## Limitaciones y advertencias

- Model card sin cumplimentar: todos los campos tecnicos aparecen como "[More Information Needed]", incluida la descripcion, los datos de entrenamiento y la evaluacion.
- Licencia no disponible: no se puede asumir uso comercial; cualquier despliegue en produccion requiere confirmacion explicita del autor.
- Repositorio de 0.0 GB: es posible que los pesos no esten subidos o que el repositorio este vacio; debe verificarse antes de cualquier uso.
- Sin metricas de evaluacion: no hay exactitud, F1 ni matriz de confusion publicadas, por lo que no es posible valorar la fiabilidad del clasificador.
- Clases desconocidas: se desconoce que enfermedades o estados detecta y con que granularidad.
- Sesgos y dominio: al no documentarse el dataset de entrenamiento, no se puede evaluar el sesgo por especie vegetal, iluminacion, fondo o tipo de camara.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje y no debe emplearse para tareas textuales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karthikkashyapk/leaf-doctor
- Paper citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact#compute
