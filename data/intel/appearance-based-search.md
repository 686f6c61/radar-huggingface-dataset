# Intel/appearance-based-search

## Resumen

Appearance-Based Search es un caso de uso de analitica metropolitana publicado por Intel en Hugging Face que permite localizar en video a cualquier persona cuya apariencia visible coincida con un conjunto de atributos descritos. No es un modelo unico, sino un pipeline de dos etapas sobre OpenVINO que combina `person-detection-retail-0013` (deteccion de personas) y `person-attributes-recognition-crossroad-0230` (clasificacion de atributos de apariencia), ambos procedentes del Open Model Zoo de Intel.

El problema que resuelve es concreto: en lugar de comparar contra una foto de referencia (reconocimiento facial o re-identificacion), el operador describe *como es* la persona ("hombre con mochila y gorro") y el pipeline resalta solo a quienes cumplen esa descripcion. Cada persona detectada se evalua sobre ocho atributos binarios (genero, bolso, mochila, gorro, manga larga, pantalon largo, pelo largo y abrigo/chaqueta), se umbraliza y se compara con la consulta.

Es relevante ahora porque demuestra un patron de despliegue de vision por computador en hardware de consumo y edge (CPU, GPU integrada y NPU) usando OpenVINO y DLStreamer, con licencia MIT y sin dependencia de GPUs de datacenter. El repositorio es ligero (0,0 GB reportados) y las descargas son modestas (98), lo que indica un artefacto de referencia mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de personas (person-detection-retail-0013) + clasificador de atributos (person-attributes-recognition-crossroad-0230) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16 (precisones soportadas declaradas) |
| Idiomas soportados | en (etiquetas de atributos en ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (.xml + .bin); modelos base originales en Caffe / PyTorch |
| Framework de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU |
| Clases detectadas | Personas + 8 atributos de apariencia |
| Atributos | is_male, has_bag, has_backpack, has_hat, has_longsleeves, has_longpants, has_longhair, has_coat_jacket |
| Pipeline HF | image-classification |
| Libreria | openvino |

## Arquitectura y entrenamiento

El pipeline encadena dos redes convolucionales de deteccion/clasificacion procedentes del Open Model Zoo. La primera, `person-detection-retail-0013`, localiza todas las personas de la escena y devuelve cajas delimitadoras con su confianza. La segunda, `person-attributes-recognition-crossroad-0230`, recibe cada recorte de persona y emite ocho salidas binarias (capa de salida "453") correspondientes a los atributos de apariencia. El sample aplica un umbral de confianza de deteccion de 0,6 y un umbral de presencia de atributo de 0,5, y conserva solo las personas que satisfacen todos los atributos requeridos en la consulta.

No se detallan en la informacion disponible los datos de entrenamiento (numero de imagenes, composicion del dataset, tecnicas de aumento) ni si hubo ajuste fino adicional. Los modelos base provienen de Caffe y PyTorch y se distribuyen como modelos OpenVINO IR en FP16. La innovacion practica del artefacto no esta en la arquitectura neuronal sino en el patron de busqueda por atributos: la consulta se expresa como un diccionario de Python en el que `True` exige el atributo, `False` exige su ausencia y la omision lo ignora, lo que permite construir filtros combinados sin reentrenar nada.

## Capacidades

- Deteccion de personas en video con cajas delimitadoras y puntuacion de confianza.
- Clasificacion de ocho atributos binarios de apariencia por persona detectada: genero, bolso, mochila, gorro, manga larga, pantalon largo, pelo largo y abrigo/chaqueta.
- Busqueda por descripcion de atributos mediante consultas tipo diccionario (`{"has_longhair": True}`, `{"is_male": True, "has_hat": True}`).
- Filtrado combinado: exige presencia (`True`), ausencia (`False`) o indiferencia (omision) de cada atributo.
- Seleccion de fotogramas: el sample guarda el frame con mayor numero de personas coincidentes y dibuja caja verde sobre cada match.
- Ejecucion en CPU, GPU integrada y NPU cambiando la cadena `device` en el codigo.
- Integracion con DLStreamer para pipelines de video.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni audio: es un pipeline discriminativo de vision.

## Casos de uso

- Busqueda de personas de interes en grabaciones: un operador introduce "hombre con mochila y gorro" y el pipeline recorre el archivo de video resaltando solo los fotogramas con coincidencias, lo que reduce el material a revision manual.
- Objetos perdidos: localizar a la persona que portaba un bolso o mochila concreto en un intervalo de camaras, filtrando por `has_bag` o `has_backpack`.
- Analitica de retail: contar compradores con rasgos de apariencia especificos (por ejemplo, con abrigo) a lo largo del tiempo para estudios de afluencia estacional.
- Analitica de transporte publico: estimar el numero de pasajeros con mochila o pelo largo en una estacion, agregando detecciones por franja horaria.
- Triaje operativo: reducir un archivo grande de camaras a una lista corta de clips candidatos antes de la revision humana, usando combinaciones de atributos como prefiltro.
- Despliegue en edge sin GPU dedicada: ejecutar el pipeline en CPU o NPU de un equipo compacto gracias a OpenVINO, con FP16 para reducir latencia y memoria.
- Prototipado de sistemas de videovigilancia: servir como referencia reproducible (script de descarga y sample incluidos) para validar una arquitectura de busqueda por atributos antes de invertir en modelos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, mAP ni latencia para el pipeline ni para los modelos base.

## Requisitos de hardware

- VRAM estimada: no disponible. Los modelos son ligeros (detector retail y clasificador de atributos de Open Model Zoo) y se ejecutan en FP16; el repositorio reporta 0,0 GB, por lo que el peso en disco es minimo.
- GPU recomendadas: no se especifican modelos concretos. El pipeline declara soporte para CPU, GPU y NPU mediante OpenVINO, lo que incluye GPUs integradas Intel.
- Cabe en GPU de consumo: si, en el sentido de que no requiere GPU dedicada; esta pensado para CPU, iGPU y NPU. No se detallan modelos de GPU discretas validados.
- Opciones de despliegue: runtime de OpenVINO, DLStreamer y el sample `openvino_sample.py`; el script `export_and_quantize.sh` descarga los modelos en FP16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de pipeline).
- Latencia y throughput: no disponibles. Dependen del dispositivo (CPU, GPU o NPU), de la resolucion del video y de los umbrales configurados.

## Comparativa con modelos similares

| Modelo | Tipo | Atributos | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/appearance-based-search | Pipeline deteccion + atributos (OpenVINO) | 8 atributos binarios | Video / imagen | MIT | Hugging Face, Open Model Zoo |
| person-detection-retail-0013 (solo) | Detector de personas | Ninguno | Imagen | Open Model Zoo (ver terminos) | Open Model Zoo |
| person-attributes-recognition-crossroad-0230 (solo) | Clasificador de atributos | 8 atributos binarios | Recorte de persona | Open Model Zoo (ver terminos) | Open Model Zoo |
| Modelos de re-identificacion (ReID) | Embeddings de apariencia | No aplica (similitud) | Recorte de persona | variable | variable |

La comparativa se limita a los componentes del propio pipeline, ya que la informacion disponible no incluye otros modelos de busqueda por atributos con los que contrastar parametros, contexto o rendimiento. Los modelos de re-identificacion resuelven un problema distinto (comparar contra una referencia) y no se dispone de datos para una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo ocho atributos binarios: la busqueda no cubre color de ropa, altura, edad, calzado ni otros rasgos; la granularidad es gruesa.
- Atributos binarios y umbralizados: falsos positivos y negativos son probables en condiciones de oclusion, poca luz, angulos desfavorables o resolucion baja; los umbrales (0,6 deteccion, 0,5 atributo) son configurables pero no se documenta su calibracion.
- Riesgo de sesgo: el atributo `is_male` y los rasgos de apariencia pueden reflejar sesgos del dataset de entrenamiento; no se documenta la composicion demografica de los datos.
- Privacidad: la model card advierte explicitamente que el reconocimiento de atributos de apariencia procesa datos biometricamente adyacentes; el despliegue debe cumplir GDPR, BIPA y normativa aplicable, con consentimiento y politicas de retencion.
- Uso comercial: la licencia del artefacto es MIT, pero los modelos base proceden del Open Model Zoo y deben verificarse sus terminos especificos antes de un uso en produccion.
- Idioma: las etiquetas y la documentacion estan en ingles; no hay soporte multilingue.
- No es un modelo generativo ni de lenguaje: no admite tool calling, agentes ni razonamiento; cualquier expectativa en ese sentido es erronea.
- Documentacion incompleta: no hay benchmarks, datos de entrenamiento ni latencias publicadas, lo que dificulta una evaluacion cuantitativa previa al despliegue.
- Validacion: la model card indica que la validacion previa uso el stack de desarrollo RC1; conviene reproducirla con la version estable de OpenVINO y DLStreamer.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/appearance-based-search
- Script de descarga y cuantizacion: https://huggingface.co/Intel/appearance-based-search/resolve/main/export_and_quantize.sh
- person-detection-retail-0013 (OpenVINO docs): https://docs.openvino.ai/2024/omz_models_model_person_detection_retail_0013.html
- person-attributes-recognition-crossroad-0230 (Open Model Zoo): https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/person-attributes-recognition-crossroad-0230/README.md
- Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo
- OpenVINO: https://docs.openvino.ai/
- Intel (web corporativa): https://www.intel.com/content/www/us/en/homepage.html
