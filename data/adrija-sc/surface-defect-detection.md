# adrija-sc/surface-defect-detection

## Resumen

Surface-defect-detection es un ensemble de tres redes U-Net para segmentacion semantica de defectos superficiales en imagenes industriales, publicado por el usuario adrija-sc en Hugging Face. El modelo se compone de un U-Net entrenado desde cero (`unet_scratch`), un U-Net con encoder ResNet-34 (`unet_resnet34`) y un U-Net con encoder ResNeXt-50 (`unet_resnext50`), todos implementados con la libreria segmentation-models-pytorch. El objetivo es la deteccion y segmentacion de cuatro clases de defectos sobre superficies industriales.

El repositorio se presenta como parte del proyecto DL-GenAI del IIT Madras (Milestone 4), lo que lo situa en un contexto academico y de practica guiada mas que en un producto listo para produccion. Incluye los pesos entrenados en formato PyTorch (`.pt`), un fichero de definicion de inferencia y demo Gradio (`app.py`), un JSON con los miembros del ensemble seleccionados en validacion y otro con umbrales por defecto, area minima y criterios de presencia por tipo de defecto.

La relevancia practica es acotada pero concreta: ofrece un pipeline completo de segmentacion de defectos con ensemble y post-procesado por umbrales, lo que puede servir como linea base reproducible para inspeccion visual automatizada. No se dispone de informacion sobre arquitectura detallada, datos de entrenamiento, licencia ni idiomas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres U-Net (scratch, ResNet-34, ResNeXt-50) sobre segmentation-models-pytorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), pesos en `models/*.pt` |

## Arquitectura y entrenamiento

La arquitectura es un ensemble de tres segmentadores U-Net con distintos encoders: uno entrenado desde cero, otro con encoder ResNet-34 y otro con encoder ResNeXt-50, construidos con segmentation-models-pytorch. La salida es una segmentacion semantica de cuatro clases de defectos superficiales. El repositorio incluye un fichero `final_members.json` que registra que miembros del ensemble se seleccionaron segun validacion, y un fichero `final_cutoffs.json` con umbrales por defecto de defecto, area minima y criterios de presencia, lo que indica un post-procesado por umbrales y filtrado por area sobre las mascaras predichas.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el regimen de aumento de datos, la funcion de perdida, ni si se aplicaron tecnicas de regularizacion o ajuste fino. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.), que no aplican a este tipo de modelo de vision.

## Capacidades

- Segmentacion semantica de imagenes para cuatro clases de defectos superficiales.
- Inferencia mediante ensemble de tres modelos U-Net con post-procesado por umbrales y area minima.
- Demo interactiva mediante Gradio incluida en `app.py`.
- Definicion de modelos e inferencia del ensemble en un unico fichero Python.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingue ni procesamiento de texto.
- No se documenta vision mas alla de la segmentacion de defectos ni modo de razonamiento.

## Casos de uso

- Inspeccion visual automatizada en linea de produccion: el ensemble segmenta defectos superficiales sobre imagenes de piezas y el post-procesado por umbrales y area minima permite descartar falsos positivos pequenos antes de activar una alerta.
- Control de calidad en fabricacion de superficies metalicas o textiles: las mascaras de cuatro clases permiten clasificar y localizar el tipo de defecto para trazabilidad por lote.
- Linea base reproducible en investigacion: el repositorio incluye pesos, definicion de modelos y criterios de seleccion del ensemble, lo que facilita reproducir y comparar resultados en experimentos academicos.
- Prototipado rapido con Gradio: `app.py` levanta una demo para validar visualmente el comportamiento del modelo sobre imagenes nuevas antes de integrarlo en un pipeline mayor.
- Pre-etiquetado de datasets de defectos: las segmentaciones generadas pueden usarse como etiquetas iniciales que un annotador humano revisa y corrige, reduciendo el coste de anotacion.
- Integracion en pipelines de vision con PyTorch: al ser pesos PyTorch estandar, el modelo puede cargarse en servicios de inferencia basados en TorchServe o en scripts propios para procesar lotes de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de tres U-Net con encoders ResNet-34 y ResNeXt-50, la inferencia cabe con holgura en GPUs consumer de 8 GB o mas, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; por tamano de los encoders, una RTX 3060 o superior seria suficiente en la practica, sin datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,3 GB) y la naturaleza de los encoders, aunque no se documenta.
- Opciones de despliegue: script propio con PyTorch y demo Gradio incluida en `app.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia de categoria, los segmentadores U-Net con encoders preentrenados de segmentation-models-pytorch (por ejemplo, variantes con ResNet-34 o ResNeXt-50) son la alternativa natural, pero no se aportan datos de rendimiento, contexto ni licencia de este modelo para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| surface-defect-detection | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Alternativas U-Net con encoder preentrenado | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor antes de cualquier despliegue en produccion.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que impide evaluar su representatividad y su comportamiento ante dominios distintos.
- Riesgo de alucinacion en el sentido de falsos positivos o segmentaciones erroneas: el propio pipeline aplica umbrales y area minima precisamente para mitigarlo, pero no se cuantifica su eficacia.
- El modelo esta especializado en cuatro clases de defectos superficiales; no es un segmentador generico ni un modelo de lenguaje, y no debe usarse fuera de ese dominio.
- No hay informacion sobre el rendimiento en imagenes con iluminacion, resolucion o condiciones de captura distintas a las del entrenamiento.
- Al ser un proyecto academico (IIT Madras, Milestone 4), no se garantiza mantenimiento, soporte ni actualizaciones.
- No se documentan requisitos de version de PyTorch ni de segmentation-models-pytorch, lo que puede provocar incompatibilidades al cargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrija-sc/surface-defect-detection
