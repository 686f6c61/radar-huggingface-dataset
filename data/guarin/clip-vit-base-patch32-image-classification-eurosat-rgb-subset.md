# guarin/clip-vit-base-patch32-image-classification-eurosat-rgb-subset

## Resumen

El modelo `guarin/clip-vit-base-patch32-image-classification-eurosat-rgb-subset` es un ajuste fino (fine-tuning) del conocido CLIP ViT-B/32 de OpenAI, adaptado especificamente para la clasificacion de imagenes de satelite del dataset EuroSAT en su variante RGB. Lo publica el usuario de Hugging Face "guarin" y esta pensado como un clasificador de imagenes de uso directo mediante el pipeline `image-classification` de la libreria transformers.

Se trata, por tanto, de un modelo de vision por computador y no de un modelo de lenguaje: no genera texto ni mantiene conversaciones, sino que asigna una de las clases de EuroSAT (tipicamente diez categorias de uso del suelo, como bosque, rio, zona residencial o cultivo) a una imagen de entrada. Su relevancia practica reside en que parte de un backbone CLIP ya preentrenado a gran escala y lo especializa en un dominio concreto de teledeteccion, lo que permite obtener un clasificador ligero (unos 87,5 millones de parametros) y facil de desplegar.

La informacion publicada por el autor es muy escasa: la model card es la plantilla autogenerada por Hugging Face y no aporta detalles sobre datos de entrenamiento, hiperparametros, metricas ni licencia. Por tanto, esta ficha se apoya en los metadatos del repositorio y en el conocimiento general de la arquitectura CLIP ViT-B/32, marcando explicitamente como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (Vision Transformer con patch de 32x32, encoder de imagen) |
| Parametros totales | 87.463.690 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; el texto asociado en CLIP se limita a 77 tokens, no documentado en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a fp16, int8 o int4 mediante herramientas genericas, no documentado por el autor) |
| Idiomas soportados | no disponible (no es un modelo linguistico; las etiquetas de clase estan en el dataset EuroSAT) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura CLIP (Contrastive Language-Image Pretraining) descrita en el paper arXiv:1910.09700, en su variante ViT-B/32: un Vision Transformer de tamano "base" que divide la imagen en parches de 32x32 pixeles. El repositorio incluye la tarea `image-classification`, lo que indica que sobre el backbone CLIP se ha anadido una cabeza de clasificacion ajustada para el conjunto EuroSAT (variante RGB), sustituyendo o adaptando la proyeccion original hacia el espacio conjunto imagen-texto.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion exacta del subconjunto "rgb-subset", el numero de epocas, la tasa de aprendizaje, el uso de aumento de datos ni si se congelaron capas del backbone. Tampoco se documenta si hubo alguna fase de refinamiento adicional. Todo ello figura como "no disponible" en la model card, que es la plantilla estandar sin rellenar.

## Capacidades

- Clasificacion de imagenes de satelite en las categorias del dataset EuroSAT (uso del suelo: bosque, rio, autopista, zona industrial, cultivo, etc., segun la configuracion del subconjunto RGB).
- Extraccion de caracteristicas visuales mediante el backbone ViT-B/32, reutilizable para otras tareas de vision.
- Inferencia directa a traves del pipeline `image-classification` de transformers.
- Compatible con los endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision adicionales (deteccion, segmentacion) ni modos especiales.

## Casos de uso

- Clasificacion automatica de imagenes Sentinel-2 en RGB: dado un recorte de imagen satelital, el modelo devuelve la categoria de uso del suelo mas probable, util para inventarios rapidos de cobertura terrestre.
- Preetiquetado en pipelines de anotacion geoespacial: usar el modelo como primer filtro para etiquetar grandes volumenes de teselas y reducir el trabajo manual de revision.
- Monitorizacion de cambios en el territorio: clasificar imagenes de la misma zona en distintas fechas y comparar las etiquetas para detectar transiciones (por ejemplo, de cultivo a zona urbana).
- Prototipado rapido en teledeteccion: al ser un modelo pequeno (0,7 GB de repo) y cargarse con transformers, sirve para validar hipotesis en cuadernos de investigacion sin infraestructura pesada.
- Filtrado de datasets: clasificar imagenes candidatas antes de incorporarlas a un corpus mayor, descartando las que no pertenecen a las clases de interes.
- Educacion y demostraciones: ejemplo didactico de fine-tuning de CLIP sobre un dataset de vision por satelite, adecuado para cursos de aprendizaje automatico aplicado.
- Integracion en servicios de analisis de imagenes: al ser compatible con endpoints de Hugging Face, puede exponerse como API para clasificar imagenes enviadas por clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion rellenada ni metricas de precision, recall, F1 o exactitud sobre el conjunto de test de EuroSAT.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,35 GB para los pesos (87,5 M de parametros); en fp16, unos 0,18 GB. El consumo real depende del tamano de lote y de la resolucion de entrada (CLIP ViT-B/32 usa 224x224).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090, T4 o incluso una GPU integrada con suficiente memoria pueden ejecutarlo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline de transformers, TorchServe, Triton, ONNX Runtime, o endpoints de Hugging Face. No se documenta soporte especifico para vLLM, llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; al ser un ViT-B/32, la inferencia por imagen es del orden de milisegundos en GPU moderna, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guarin/clip-vit-base-patch32-image-classification-eurosat-rgb-subset | 87,5 M | imagen 224x224 (ViT-B/32) | Clasificacion EuroSAT RGB | no disponible | Hugging Face |
| openai/clip-vit-base-patch32 | ~151 M (vision + texto) | imagen 224x224, texto 77 tokens | Vision-lenguaje zero-shot | MIT (segun OpenAI) | Hugging Face |
| ResNet-50 preentrenado en ImageNet | ~25,6 M | imagen variable | Clasificacion generica | varía (torchvision) | torchvision |
| Modelos especificos de teledeteccion (p. ej. fine-tunes de ViT sobre EuroSAT) | variable | imagen variable | Clasificacion EuroSAT | variable | Hugging Face |

La comparacion con `openai/clip-vit-base-patch32` es la mas directa: este ajuste deriva de ese backbone y lo especializa en EuroSAT, sacrificando la capacidad zero-shot general por un rendimiento previsiblemente mayor en las clases de EuroSAT (no confirmado por el autor). Frente a ResNet-50, el ViT-B/32 ofrece una arquitectura transformer con mayor capacidad de representacion, a costa de mas parametros y mas computo.

## Limitaciones y advertencias

- La model card no documenta sesgos; al entrenar sobre EuroSAT (imagenes de satelite de una region concreta, tipicamente europea), el modelo puede generalizar mal a otras zonas geograficas, sensores o condiciones de iluminacion.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- El subconjunto "rgb-subset" sugiere que se ha entrenado solo con las bandas RGB, descartando bandas infrarrojas que en teledeteccion aportan informacion relevante; esto limita la precision frente a modelos que usan el cubo multiespectral completo.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- No hay informacion sobre el proceso de entrenamiento ni sobre validacion, por lo que no se puede evaluar la robustez ni el sobreajuste.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni razonamiento; su uso esta limitado a clasificacion de imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guarin/clip-vit-base-patch32-image-classification-eurosat-rgb-subset
- Paper de CLIP: https://arxiv.org/abs/1910.09700
- Dataset EuroSAT (referencia): https://github.com/phelber/EuroSAT
- Calculadora de impacto de ML citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
