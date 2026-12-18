# DKAI-Tech/thyroid-nodule-mask-rcnn

## Resumen

`DKAI-Tech/thyroid-nodule-mask-rcnn` es un modelo de segmentacion de instancias basado en Mask R-CNN, desarrollado por DKAI-Tech y entrenado sobre el conjunto de datos VNPT-AI/ThyroidXL para la deteccion y delineado de nodulos tiroideos en imagenes de ecografia (ultrasonido). No es un modelo de lenguaje: se trata de un checkpoint de vision por computador orientado a imagen medica, con pipeline `object-detection` y empaquetado en PyTorch (0,4 GB de peso en el repositorio).

El modelo aborda un problema concreto de radiologia: localizar cada nodulo tiroideo y producir su mascara de instancia, lo que permite medir area, eje mayor, eje menor y relaciones de aspecto de forma automatica. Es relevante ahora porque la segmentacion asistida por IA en ecografia tiroidea reduce la variabilidad interobservador en la caracterizacion de nodulos (sistemas tipo TI-RADS) y acelera flujos de trabajo de cribado.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es `thyroidxl-research-noncommercial`, por lo que su uso queda limitado a investigacion y queda excluido el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN (detector de dos etapas con rama de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen; sin capacidades linguisticas) |
| Licencia | thyroidxl-research-noncommercial (uso no comercial, solo investigacion) |
| Formato de pesos | PyTorch (checkpoint nativo; repo de 0,4 GB) |

## Arquitectura y entrenamiento

Mask R-CNN es una arquitectura de deteccion de objetos de dos etapas que extiende Faster R-CNN con una rama paralela de mascaras: una red troncal convolucional extrae caracteristicas de la imagen, una Region Proposal Network genera propuestas de regiones y, sobre cada region de interes, se aplican cabeceras de clasificacion, regresion de caja y prediccion de mascara binaria por instancia. Esto permite al modelo separar nodulos individuales aunque se solapen o aparezcan multiples lesiones en el mismo plano ecografico.

El entrenamiento se realizo sobre el dataset VNPT-AI/ThyroidXL, segun los metadatos del repositorio. No se dispone de informacion detallada sobre el numero de imagenes, la composicion del conjunto, el esquema de aumentos, la funcion de perdida exacta, la resolucion de entrada ni si hubo ajuste fino desde pesos preentrenados en COCO u otro corpus. Tampoco se documentan innovaciones tecnicas adicionales (por ejemplo, mecanismos de atencion, decodificacion especulativa o tecnicas de aprendizaje auto-supervisado) en la informacion proporcionada.

## Capacidades

- Deteccion de nodulos tiroideos en imagenes de ecografia, devolviendo cajas delimitadoras por instancia.
- Segmentacion de instancias: genera una mascara binaria por cada nodulo detectado, lo que permite calculos morfometricos (area, perimetro, ejes).
- Clasificacion de la region detectada como nodulo frente a fondo, con puntuacion de confianza asociada a cada deteccion.
- Procesamiento de imagenes individuales o lotes segun el pipeline de inferencia de PyTorch.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general fuera del dominio ecografico tiroideo, tool calling, agentes, modo de razonamiento ni procesamiento de audio.
- Soporte multilingue: no aplica, al no ser un modelo linguistico.

## Casos de uso

- Cribado asistido en consulta de endocrinologia: el modelo segmenta cada nodulo en la ecografia y entrega la mascara para que el especialista mida area y ejes de forma objetiva, reduciendo la variabilidad entre exploradores.
- Cuantificacion morfometrica automatizada: a partir de la mascara de instancia se calculan area, eje mayor, eje menor y relacion de aspecto, magnitudes que alimentan escalas de riesgo tipo TI-RADS.
- Seguimiento longitudinal de nodulos: comparar la mascara y el area entre exploraciones sucesivas del mismo paciente para detectar crecimiento significativo de forma cuantitativa.
- Generacion de conjuntos de datos etiquetados: usar las mascaras predichas como preanotacion en flujos de etiquetado humano, acelerando la creacion de corpus de investigacion sobre ecografia tiroidea.
- Investigacion en imagen medica: banco de pruebas para estudiar tecnicas de deteccion de instancias en ultrasonido, donde el bajo contraste y el ruido de speckle complican la segmentacion.
- Formacion y docencia: visualizar la delineacion automatica de nodulos como apoyo en la ensenanza de radiologia y endocrinologia, siempre en entorno no comercial.
- Integracion en pipelines de investigacion clinica: procesamiento por lotes de estudios ecograficos para estudios retrospectivos, con la salvedad de que la licencia restringe el uso a investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de metricas como mAP, IoU, Dice, sensibilidad o especificidad para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,4 GB, lo que sugiere que el checkpoint cabe holgadamente en GPU de consumo, aunque el consumo real depende del tamano de entrada y del backbone, no documentados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repo, es plausible ejecutarlo en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: probablemente si, dado el peso del repositorio, aunque no se documenta el pico de memoria durante la inferencia.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo). Cabria exportar a TorchScript u ONNX, pero no se menciona en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este checkpoint que permitan una comparativa cuantitativa fiable. Como alternativas de la misma categoria (segmentacion de nodulos tiroideos en ecografia) podrian considerarse variantes de U-Net, nnU-Net o Mask R-CNN entrenadas sobre otros corpus, pero no se han proporcionado resultados comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DKAI-Tech/thyroid-nodule-mask-rcnn | no disponible | no aplica | no disponible | thyroidxl-research-noncommercial | gated en Hugging Face |
| Alternativas (U-Net / nnU-Net / Mask R-CNN en otros corpus) | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Licencia `thyroidxl-research-noncommercial`: prohibido el uso comercial; cualquier aplicacion clinica en produccion requiere una licencia distinta, no disponible en la informacion proporcionada.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la reproducibilidad.
- Dominio muy acotado: el modelo solo esta entrenado para ecografia tiroidea; no debe esperarse buen rendimiento en otras modalidades (TC, RM, radiografia) ni en otras localizaciones anatomicas.
- Riesgo de falsos positivos y falsos negativos: no se han publicado metricas de sensibilidad ni especificidad, por lo que no puede evaluarse su fiabilidad clinica.
- Dependencia de la calidad de la imagen: la ecografia presenta ruido de speckle, sombras acusticas y variabilidad de operador; el comportamiento del modelo ante imagenes de baja calidad no esta documentado.
- Sesgos potenciales derivados del dataset VNPT-AI/ThyroidXL: no se documenta la distribucion demografica, el tipo de ecografo ni la prevalencia de nodulos, lo que limita la generalizacion.
- No es un dispositivo medico: no se ha documentado validacion regulatoria ni ensayos clinicos; su uso en decision clinica debe ser exclusivamente asistencial y bajo supervision profesional.
- No apto para uso en produccion clinica sin validacion local, calibracion de umbrales y evaluacion prospectiva.
- No se documentan requisitos de preprocesado (normalizacion, redimensionado) ni el formato exacto de entrada, lo que dificulta la reproduccion.

## Enlaces

- Hugging Face: https://huggingface.co/DKAI-Tech/thyroid-nodule-mask-rcnn
- Dataset referenciado: VNPT-AI/ThyroidXL (mencionado en los tags del repositorio; no se ha proporcionado URL directa)
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
