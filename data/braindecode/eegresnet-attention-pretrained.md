# braindecode/eegresnet-attention-pretrained

## Resumen

`braindecode/eegresnet-attention-pretrained` es un checkpoint preentrenado de la arquitectura `EEGResNetAttention`, una red ResNet con atencion disenada para electroencefalografia (EEG). Lo publica la organizacion braindecode en el Hub de Hugging Face como espejo del checkpoint original de SenuaLab (`SenuaLab/EEG-IED-Detection`, carpeta `models/resnet_attention`), con licencia CC BY 4.0.

El modelo se entrena sobre el conjunto vEpiSet para deteccion de descargas epileptiformes interictales (IED, *interictal epileptiform discharge*), un problema clinico de clasificacion de senal EEG con fuertes implicaciones en el diagnostico de epilepsia. Con 4.999.138 parametros, es un modelo pequeno orientado a series temporales de EEG, no a texto: no es un modelo de lenguaje y no procesa instrucciones ni genera texto.

Su relevancia actual es de infraestructura: permite inicializar la clase `braindecode.models.EEGResNetAttention` con pesos preentrenados (159 de 161 tensores coinciden) y reentrenar solo la cabeza de clasificacion (`final_layer.weight`, `final_layer.bias`) para nuevas tareas de decodificacion EEG. El repo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con atencion para EEG (`EEGResNetAttention`, braindecode) |
| Parametros totales | 4.999.138 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de entrada configurable; el ejemplo de uso emplea `n_times=1000` a `sfreq=250`, es decir 4 s de senal) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de senal EEG, no de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 19,08 MB) |

## Arquitectura y entrenamiento

La arquitectura es `EEGResNetAttention`, un bloque ResNet adaptado a senales EEG con modulos de atencion, disponible en la libreria braindecode (PR `braindecode/braindecode#2032`). El modelo del ejemplo consume 19 canales (`n_chans=19`), 1000 muestras temporales (`n_times=1000`) a una frecuencia de muestreo de 250 Hz (`sfreq=250`) y produce 2 salidas (`n_outputs=2`), correspondientes a la clasificacion binaria IED / no IED.

El checkpoint se entrena sobre el conjunto de datos vEpiSet, descrito en Lin et al. (2025, *Scientific Data*): un dataset EEG para descargas epileptiformes interictales con informacion de distribucion espacial. La model card no detalla el numero de sujetos, horas de senal, esquema de aumento de datos ni si se empleo algun tipo de ajuste fino supervisado adicional; esa informacion no esta disponible. La conversion se verifico con la herramienta `neuraltrain` (conversor `eegresnet_attention`): 159 de 161 claves coinciden, faltan unicamente `final_layer.weight` y `final_layer.bias` (cabeza de tarea sin preentrenar) y no hay claves inesperadas.

## Capacidades

- Clasificacion de senal EEG en ventanas de 1000 muestras a 250 Hz con 19 canales.
- Deteccion de descargas epileptiformes interictales (IED) como tarea original (2 clases).
- Extraccion de caracteristicas espacio-temporales mediante capas ResNet y atencion.
- Inicializacion preentrenada para reentrenamiento (*fine-tuning*) con una nueva cabeza `final_layer`.
- Compatible con el ecosistema braindecode (`braindecode.models.EEGResNetAttention`) y con el cargador `neuraltrain.models.pretrained_converters.load_pretrained_with_converter`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion automatica de IED en registros EEG clinicos: el modelo clasifica ventanas de 4 s (1000 muestras a 250 Hz) en IED / no IED, reduciendo el trabajo de revision manual de neurologos en estudios de epilepsia.
- Pretratamiento para pipelines de diagnostico de epilepsia: se usa como extractor de caracteristicas y se afina la cabeza de clasificacion con datos propios de cada hospital.
- Investigacion en decodificacion EEG: el checkpoint sirve como inicializacion para tareas de BCI o clasificacion de estados mentales con 19 canales, aprovechando los 159 tensores preentrenados.
- Reproduccion de resultados de vEpiSet: permite replicar los experimentos del articulo de Lin et al. (2025) sin reentrenar desde cero.
- Evaluacion comparativa de arquitecturas EEG: sirve como linea base ResNet-Attention frente a otros modelos de braindecode (por ejemplo, redes convolucionales o transformers de senal).
- Despliegue en entornos con recursos limitados: con menos de 5 millones de parametros y un fichero de 19,08 MB, cabe en CPU y en GPU de gama baja para inferencia por lotes sobre registros historicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Parametros: 4.999.138 (fichero safetensors de 19,08 MB), por lo que la huella en memoria es minima.
- VRAM estimada: no disponible en la documentacion; por tamano, la inferencia en precision completa deberia ocupar del orden de decenas de MB, mas el coste de las activaciones de la ventana de entrada.
- GPU recomendadas: no disponible. Al tratarse de un modelo de menos de 5 millones de parametros, es viable en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: si; el autor no indica modelos concretos.
- Opciones de despliegue: la ruta documentada es la libreria `braindecode` con `load_pretrained_with_converter`; no se documentan exportaciones a ONNX, TorchScript, GGUF ni servidores de inferencia tipo vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La cabeza de clasificacion no esta preentrenada: faltan `final_layer.weight` y `final_layer.bias`, por lo que el checkpoint no es directamente utilizable para prediccion sin reentrenar esa capa.
- No es un modelo de lenguaje: no admite prompts, instrucciones, generacion de texto ni tool calling.
- Entrenado exclusivamente sobre vEpiSet; no hay evidencia en la informacion disponible de generalizacion a otros montajes de electrodos, frecuencias de muestreo distintas de 250 Hz o poblaciones diferentes.
- La configuracion documentada asume 19 canales y ventanas de 1000 muestras; otros valores requieren ajustar la arquitectura y pueden invalidar la carga de pesos.
- Riesgo de sobreajuste al dominio: al ser un modelo pequeno y especifico de una unica tarea, las predicciones fuera de ese dominio no son fiables.
- Licencia CC BY 4.0: permite uso comercial y modificaciones, pero exige atribucion y la indicacion de cambios; el uso clinico real requeriria validacion regulatoria adicional que no se documenta.
- Sesgos: no hay informacion disponible sobre la demografia de vEpiSet ni sobre posibles sesgos por sujeto, centro o dispositivo de registro.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y metadatos recien creados; conviene verificar el estado del PR `braindecode/braindecode#2032` antes de depender de la API.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/eegresnet-attention-pretrained
- Repositorio upstream (codigo): https://github.com/SenuaLab/EEG-IED-Detection
- Checkpoint upstream: https://huggingface.co/SenuaLab/EEG-IED-Detection/tree/main/models/resnet_attention
- PR de braindecode: `braindecode/braindecode#2032`
- Articulo vEpiSet: Lin, N. et al. (2025), *Scientific Data* 12:229, doi:10.1038/s41597-025-04523-8
