# benjbritton/chactun-multiclass-detector

## Resumen

chactun-multiclass-detector es un modelo de deteccion de objetos y segmentacion de instancias desarrollado por el usuario benjbritton, orientado especificamente a la deteccion de estructuras arqueologicas en datos de teledeteccion aerea y LiDAR de la zona maya de Chactún (Campeche, Mexico). El modelo se construye sobre la libreria detectron2 y resuelve un problema muy concreto: identificar y delimitar multiples clases de elementos arqueologicos (plataformas, edificios, etc.) sobre mosaicos de alta resolucion, una tarea que tradicionalmente requiere interpretacion manual por parte de arqueologos.

A diferencia de los modelos de lenguaje, se trata de un detector visual especializado, sin capacidades de generacion de texto ni de razonamiento linguistico. Su relevancia radica en que automatiza un cuello de botella real en la arqueologia de paisaje: la revision de miles de teselas de imagen para localizar estructuras. El modelo se distribuye con acceso restringido (gated) bajo una licencia de uso responsable propia, y su repositorio ocupa aproximadamente 0,4 GB.

La informacion disponible no detalla la arquitectura interna concreta (backbone, cabezas, numero de parametros) ni el volumen de datos de entrenamiento, por lo que varios apartados de esta ficha se marcan como no disponibles. Los resultados declarados por el autor se refieren al split de evaluacion del conjunto Chactún ML-ready.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en detectron2 (detector de instancias); backbone y cabezas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | chactun-detector-responsible-use-1.0 (uso responsable, acceso restringido) |
| Formato de pesos | pesos de detectron2 (formato nativo de la libreria); no se indica safetensors ni GGUF |
| Tamano del repositorio | 0,4 GB |
| Tarea | image-segmentation / object-detection (instancias) |
| Dominio | Teledeteccion arqueologica, LiDAR, geoAI |

## Arquitectura y entrenamiento

El modelo se implementa con detectron2, el framework de deteccion y segmentacion de Facebook AI Research, y se publica como un detector de instancias multi-clase. La model card no especifica el backbone (por ejemplo, ResNet o ViT), el numero de clases finales, ni los hiperparametros de entrenamiento. Tampoco se documenta el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino desde un checkpoint preentrenado en COCO u otro corpus.

El conjunto de datos asociado es Chactún ML-ready, vinculado a la publicacion ECML PKDD 2021 (referencia arXiv:2208.03163), y la evaluacion se realiza sobre el split held-out de teselas 1765 a 2093. La innovacion principal no es arquitectonica sino de aplicacion: adaptar un detector generico de instancias a un dominio cientifico muy especifico con clases arqueologicas y datos de teledeteccion. No se documentan etapas de RLHF, DPO ni tecnicas de decodificacion, ya que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos e instancias sobre imagenes de teledeteccion aerea y LiDAR.
- Segmentacion de instancias multi-clase de estructuras arqueologicas.
- Salida de mascaras semanticas evaluables con IoU (se reporta IoU semantico de 0,7938 con convencion de umbral 0,70).
- Procesamiento por teselas de imagen de alta resolucion (el split de evaluacion abarca las teselas 1765 a 2093).
- Integracion con el ecosistema detectron2 para entrenamiento, inferencia y evaluacion.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de modalidad de audio o video.

## Casos de uso

- Inventario arqueologico automatizado: el modelo recorre mosaicos de teledeteccion por teselas y propone candidatos de estructuras, reduciendo la carga de revision manual por parte de los arqueologos antes de la validacion en campo.
- Priorizacion de prospeccion: a partir de las detecciones y su confianza, un equipo puede ordenar las zonas con mayor densidad de candidatos para dirigir las campanas de excavacion o de verificacion sobre el terreno.
- Control de calidad de anotaciones existentes: comparar las predicciones del detector con un inventario manual previo permite detectar estructuras omitidas o mal delimitadas en la cartografia arqueologica.
- Analisis de patrones de asentamiento: la salida de instancias segmentadas permite calcular densidades, tamanos y distribuciones espaciales de estructuras para estudios de paisaje a escala regional.
- Integracion en pipelines geoespaciales: al ser un modelo detectron2, puede encadenarse con herramientas de ortorrectificacion, teselado y sistemas de informacion geografica para generar capas vectoriales de estructuras.
- Docencia y reproducibilidad cientifica: sirve como referencia metodologica para aplicar detectores de instancias a dominios cientificos con pocos datos, usando el split publicado para comparar resultados entre equipos.
- Deteccion sobre nuevas areas con caracteristicas similares: con el ajuste fino adecuado, el modelo puede servir de punto de partida para regiones mayas vecinas, aunque requiere validacion previa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente), sobre el split held-out del conjunto Chactún ML-ready (teselas 1765 a 2093):

| Metrica | Valor |
|---|---|
| segm AP | 44,63 |
| segm AP50 | 69,30 |
| segm AP75 | 49,17 |
| IoU semantico (convencion de desafio, umbral 0,70) | 0,7938 |

No se han publicado en la informacion disponible resultados comparativos con otros detectores sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,4 GB y un detector detectron2 tipico, la inferencia cabe holgadamente en GPUs de consumo, aunque la cifra exacta depende del backbone y del tamano de tesela.
- GPU recomendadas: no disponibles; por el tamano del repositorio, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente para inferencia, y una A100 o H100 solo aportaria ventaja en procesamiento por lotes a gran escala.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: detectron2 como libreria principal; exportacion a otros runtimes no documentada. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chactun-multiclass-detector | Segmentacion de instancias arqueologicas | no disponible | no aplica | responsible-use-1.0 (gated) | Hugging Face, acceso restringido |
| Detectores genericos de detectron2 (Mask R-CNN, etc.) | Segmentacion de instancias general | variable | no aplica | Apache 2.0 / licencias de terceros | Publicos |
| Modelos de segmentacion remota tipo SAM | Segmentacion promptable general | no disponible | no aplica | Apache 2.0 (SAM) | Publicos |

No se dispone de comparativas cuantitativas con alternativas sobre el mismo conjunto de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado para arqueologia maya y teledeteccion; su uso fuera de ese contexto probablemente produzca resultados pobres.
- Acceso restringido: requiere aceptar las condiciones de la licencia chactun-detector-responsible-use-1.0 en Hugging Face, lo que puede limitar el uso comercial o la redistribucion.
- Resultados no verificados: las metricas del model-index estan marcadas como no verificadas y proceden del propio autor.
- Falta de documentacion tecnica: no se detallan backbone, numero de clases, datos de entrenamiento ni procedimiento de ajuste, lo que dificulta la reproducibilidad.
- Riesgo de falsos positivos y negativos en imagenes con condiciones distintas a las del conjunto de entrenamiento (iluminacion, vegetacion, resolucion).
- No apto para decisiones arqueologicas sin validacion humana: las detecciones deben confirmarse por especialistas antes de cualquier intervencion.
- Sin soporte linguistico ni de texto: no puede usarse como modelo conversacional ni como base para tareas de NLP.
- Posibles sesgos geograficos y de sensor: el rendimiento puede degradarse con datos de otras regiones o adquiridos con otros sensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benjbritton/chactun-multiclass-detector
- Paper de referencia (ECML PKDD 2021): https://arxiv.org/abs/2208.03163
- Documentacion de detectron2: https://github.com/facebookresearch/detectron2
