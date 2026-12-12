# Kaushal00Vaid/mosquito-detection

## Resumen

Mosquito detection es un sistema de vision por computador en dos etapas para detectar mosquitos en fotografias de telefono movil y clasificar su especie entre seis clases: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus. Lo desarrolla el usuario Kaushal00Vaid y se publica bajo licencia AGPL-3.0 en Hugging Face, con la libreria Ultralytics como dependencia principal.

El pipeline combina un detector YOLO11l de una sola clase ("mosquito") a 640 px con test-time augmentation, seguido de dos clasificadores de imagen (ConvNeXt-Small y Swin-Base) que operan sobre un recorte cuadrado de 384 px y cuyas probabilidades se promedian. La confianza final es el producto de la confianza del detector por la probabilidad de clase, y el sistema emite una unica prediccion por imagen.

Es relevante como ejemplo de ensamblado practico detector-clasificador para una tarea de entomologia aplicada, con resultados de validacion publicados (mAP50 de 0,970 en el detector y 0,91 en la leaderboard publica del ensemble completo). No es un modelo de lenguaje ni un modelo fundacional: es un conjunto de pesos especializados de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO11l (una clase) + clasificadores ConvNeXt-Small y Swin-Base en ensemble |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos .pt y .safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | detector en .pt (Ultralytics); clasificadores en .safetensors |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. La primera etapa es un detector YOLO11l de Ultralytics con una unica clase ("mosquito"), resuelto a 640 px y con test-time augmentation integrado. La segunda etapa toma el recorte cuadrado a 384 px y lo pasa por dos clasificadores independientes, ConvNeXt-Small y Swin-Base, con flip augmentation; las probabilidades de ambos se promedian para obtener la clase final. La confianza se calcula como detector confidence x class probability y se devuelve una sola prediccion por imagen.

El ajuste fino parte de pesos preentrenados y se realiza sobre el conjunto de entrenamiento de la competicion (7500 imagenes) con un split estratificado de 5 folds agrupando duplicados, dejando el fold 0 como validacion. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion detallada del dataset, ni si hubo tecnicas de aumento adicionales mas alla del flip y el TTA.

## Capacidades

- Deteccion de objetos: localiza un mosquito en una fotografia de telefono movil mediante YOLO11l a 640 px.
- Clasificacion de especie en seis clases: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus.
- Ensemble de clasificadores: combina ConvNeXt-Small y Swin-Base promediando probabilidades para reducir varianza.
- Estimacion de confianza calibrada como producto de confianza del detector y probabilidad de clase.
- Test-time augmentation en el detector y flip augmentation en los clasificadores.
- Una unica prediccion por imagen (no soporta multiples mosquitos en la misma foto).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Vigilancia entomologica ciudadana: una app movil puede enviar fotos de mosquitos capturados por usuarios y el pipeline devuelve especie y confianza, permitiendo mapear la distribucion de vectores en tiempo casi real.
- Triaje en campanas de salud publica (uso no clinico): priorizar imagenes con alta confianza en especies vectoras como aegypti o anopheles para revision por expertos, reduciendo el volumen de fotos a inspeccionar manualmente.
- Investigacion academica en ecologia de vectores: procesar lotes de imagenes de trampas o capturas para estimar abundancia relativa por especie, usando el detector como filtro y el clasificador como etiquetador debil.
- Educacion y divulgacion: una herramienta interactiva que, a partir de una foto, explique que especie es probable y por que, con la confianza del modelo como indicador de incertidumbre.
- Preprocesado en pipelines de vision: usar el detector YOLO11l como etapa de localizacion para recortar la region del mosquito antes de pasarla a otros modelos o a un revisor humano.
- Control de calidad de datasets: aplicar el ensemble a un corpus de imagenes para detectar etiquetas erroneas o duplicados, aprovechando la confianza combinada como senal de revision.
- Despliegue en dispositivos con GPU modesta: al ser un detector y dos clasificadores de tamano medio, puede ejecutarse en estaciones de trabajo con una sola GPU consumer para procesamiento por lotes.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Leaderboard publica, ensemble completo | 0,91 |
| Detector solo, validacion mAP50 | 0,970 |
| Detector solo, validacion mAP50-95 | 0,739 |
| Detector + ConvNeXt solo, validacion class-weighted mAP50 | 0,904 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval o GSM8K (no aplican a un modelo de vision), ni latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos (repo de 1,1 GB) y la arquitectura (YOLO11l + ConvNeXt-Small + Swin-Base), es razonable esperar un consumo moderado, pero no se han publicado cifras.
- GPU recomendadas: no disponible; el autor no especifica hardware de referencia.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo, pero no confirmado en la informacion disponible.
- Opciones de despliegue: Ultralytics (libreria declarada) para el detector; los clasificadores en .safetensors requieren un runtime compatible con timm/safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de deteccion y clasificacion de especies de mosquito con los que contrastar parametros, contexto, rendimiento y licencia. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Clases raras mucho mas debiles: aegypti y anopheles tienen muy pocas muestras de entrenamiento, por lo que su rendimiento es notablemente inferior al de las clases mayoritarias.
- Una sola prediccion por imagen: no detecta ni clasifica multiples mosquitos en la misma fotografia.
- No apto para decisiones medicas ni de salud publica: el propio autor lo advierte explicitamente.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados o servicios en red requiere revisar el cumplimiento con asesoria legal.
- Riesgo de alucinacion en sentido amplio: el modelo puede asignar una especie con alta confianza a un recorte que no sea un mosquito o a una imagen de baja calidad, ya que la confianza es un producto de dos etapas y no una calibracion probabilistica formal.
- Sesgo de dominio: entrenado sobre un conjunto de competicion de 7500 imagenes; el rendimiento puede degradarse con camaras, iluminacion o regiones geograficas distintas a las del dataset.
- Dependencia de Ultralytics: el detector usa la libreria Ultralytics, sujeta a sus propios terminos de licencia, que conviene verificar ademas de la AGPL-3.0 del modelo.
- Sin soporte de texto ni multilingue: no es un modelo de lenguaje y no puede usarse para tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaushal00Vaid/mosquito-detection
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
