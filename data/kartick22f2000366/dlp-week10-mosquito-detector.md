# kartick22f2000366/dlp-week10-mosquito-detector

## Resumen

El modelo `kartick22f2000366/dlp-week10-mosquito-detector` es un sistema de vision por computador en dos etapas orientado a la deteccion y clasificacion de mosquitos por especie. Lo publica el usuario kartick22f2000366 en Hugging Face como entregable de la semana 10 de un curso de deep learning (DLP). No es un modelo de lenguaje: es un pipeline compuesto por un detector de un solo objeto y un clasificador de imagen, empaquetados en un repositorio de 0,6 GB.

La primera etapa es un detector YOLO26 de clase unica, basado en Ultralytics y guardado como `detector.pt`, que localiza el mosquito en la imagen. La segunda etapa es un ensemble de clasificadores ConvNeXt-Small con pesos preentrenados en ImageNet-22k y ajustados a 384x384, implementados con timm y almacenados como ficheros `classifier_fold*.safetensors`. El clasificador asigna la especie a partir del recorte de 384x384 generado por el detector.

El interes practico esta en el ambito de la vigilancia entomologica y la salud publica: permite automatizar el triaje de capturas de trampa para distinguir especies como *Aedes aegypti* o *Aedes albopictus*, vectores de arbovirus, frente a otros generos. La documentacion publicada es minima: no hay informacion sobre licencia, idiomas, pipeline ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: detector YOLO26 (Ultralytics) + clasificador ConvNeXt-Small (timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `detector.pt` (PyTorch/Ultralytics) y `classifier_fold*.safetensors` (timm) |
| Entrada | Imagen; recorte de 384x384 para el clasificador |
| Clases de salida | aegypti, albopictus, anopheles, culex, culiseta, japonicus/koreicus |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un pipeline en cascada de vision. La etapa de deteccion emplea YOLO26, la familia de detectores de Ultralytics, configurada con una unica clase (mosquito), de modo que su tarea es proponer la caja delimitadora del insecto. La etapa de clasificacion toma el recorte, lo reescala a 384x384 y lo pasa por un ensemble de modelos ConvNeXt-Small inicializados con pesos `convnext_small.fb_in22k_ft_in1k_384` de timm, es decir, preentrenados en ImageNet-22k y ajustados a 384x384. El uso de varios ficheros `classifier_fold*` sugiere un esquema de validacion cruzada por pliegues cuyas predicciones se agregan en inferencia.

La model card indica que todos los ajustes necesarios para la inferencia estan en `config.json`, lo que apunta a un diseno reproducible con umbrales de deteccion, tamanos de recorte y agregacion del ensemble parametrizados. No se documentan el volumen de datos de entrenamiento, la composicion del dataset, el numero de epocas ni si hubo aumento de datos o tecnicas de ajuste fino mas alla del fine-tuning supervisado. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal u otras), algo esperable en un modelo de vision de este tipo.

## Capacidades

- Deteccion de mosquitos en imagenes mediante un detector YOLO26 de clase unica.
- Clasificacion de la especie a partir del recorte del insecto en seis categorias: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus.
- Ensemble de clasificadores por pliegues para la etiqueta final de especie.
- Inferencia configurable a traves de `config.json`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking), vision general, audio ni otras modalidades fuera de la imagen.

## Casos de uso

- Vigilancia entomologica automatizada: procesar las capturas de trampas de mosquitos y clasificar la especie para estimar la composicion poblacional por zona y fecha, sustituyendo el recuento manual.
- Monitorizacion de vectores de arbovirus: detectar de forma temprana la presencia de *Aedes aegypti* y *Aedes albopictus* en puntos de muestreo, especies clave en la transmision de dengue, zika y chikungunya.
- Salud publica y control de plagas: priorizar inspecciones y tratamientos en las zonas donde el clasificador identifica especies de interes sanitario.
- Investigacion ecologica: generar series temporales de abundancia por especie a partir de imagenes de trampa, con el detector aislando cada individuo y el clasificador etiquetandolo.
- Aplicaciones ciudadanas o de ciencia participativa: permitir que usuarios envien fotos de mosquitos y obtener una identificacion preliminar de la especie para su validacion por expertos.
- Automatizacion de flujos de laboratorio: integrar el pipeline en un proceso por lotes que recorra directorios de imagenes, recorte cada mosquito y emita un CSV con especie y coordenadas de la caja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repositorio (0,6 GB) y la naturaleza de los modelos (YOLO26 y ConvNeXt-Small), el conjunto cabe holgadamente en GPUs de consumo, aunque no se confirma la cifra exacta.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA suficiente para Ultralytics y timm deberia poder ejecutar el pipeline.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano de los pesos, si bien no se documenta que GPU concretas se han probado.
- Opciones de despliegue: no disponible; el formato `detector.pt` es compatible con Ultralytics y los `safetensors` con timm, pero no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; se trata de un modelo especifico de un curso, sin benchmarks publicados ni alternativas identificadas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dlp-week10-mosquito-detector | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin marco legal claro y requiere contactar con el autor.
- No hay informacion sobre sesgos: el rendimiento puede degradarse con especies, sexos, estados de conservacion o condiciones de iluminacion no representados en el entrenamiento.
- Riesgo de falsos positivos y negativos tanto en la deteccion como en la clasificacion, sin metricas publicadas que permitan cuantificarlo.
- El detector es de clase unica: no distingue mosquitos de otros insectos similares, lo que puede generar detecciones espurias.
- El clasificador trabaja sobre recortes de 384x384; imagenes de baja resolucion o insectos pequenos pueden reducir la precision.
- No hay informacion sobre el dataset de entrenamiento, su procedencia ni su cobertura geografica, lo que limita la confianza en la generalizacion.
- Modelo de vision sin capacidades de texto, agentes ni tool calling; no debe emplearse fuera de su dominio.
- La documentacion es minima y no incluye instrucciones de uso detalladas mas alla de la referencia a `config.json`.

## Enlaces

- Hugging Face: https://huggingface.co/kartick22f2000366/dlp-week10-mosquito-detector
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
