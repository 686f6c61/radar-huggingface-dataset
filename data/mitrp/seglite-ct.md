# mitrp/seglite-ct

## Resumen
SegLite-CT es un modelo de segmentacion de tomografias computarizadas (TC) de cuerpo entero desarrollado por mitrp (University of Washington, grupo de radiologia). Segmenta las 117 estructuras anatomicas de la tarea `total` del dataset TotalSegmentator con una unica red convolucional dilatada de 4,2 millones de parametros y 8 MB de pesos, procesando el examen completo en una sola pasada.

Su relevancia radica en la relacion rendimiento-recursos: sobre las 89 exploraciones del particion de test de TotalSegmentator alcanza un Dice de 0,812 (frente a 0,806 del modelo de 3 mm de TotalSegmentator, que tiene 49,1 M de parametros), con un tiempo mediano de 0,55 s por examen y 1,0 GB de memoria GPU maxima, frente a 13,5 s y 5,0 GB del modelo de referencia. Ademas de ejecutarse en GPU y CPU, puede ejecutarse dentro de un navegador web, lo que reduce drasticamente la barrera de acceso a segmentacion anatomica volumetrica.

Incluye dos variantes: SegLite-CT 3 mm (4,2 M) y SegLite-CT 1.5 mm (4,26 M, la red de 3 mm mas una etapa de detalle de dos convoluciones). La precision de frontera es inferior a la del modelo de 1,5 mm de TotalSegmentator, que sigue siendo la opcion recomendada cuando la exactitud del contorno es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional dilatada de una sola pasada; la variante 1.5 mm anade una etapa de detalle de dos convoluciones |
| Parametros totales | 4,2 M (variante 3 mm); 4,26 M (variante 1.5 mm) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo volumetrico de imagenes; procesa el examen completo en una pasada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): `seglite_ct_3mm.pt` y `seglite_ct_1p5mm_adapter.pt`; configuracion en `config.json` |

## Arquitectura y entrenamiento
SegLite-CT es una red de segmentacion volumetrica basada en convoluciones dilatadas que opera sobre la TC completa de cuerpo entero en una unica pasada de inferencia, sin necesidad de remuestreo a una resolucion de trabajo de 3 mm como hace el modelo de referencia de TotalSegmentator. La variante de 1,5 mm reutiliza la red de 3 mm y le anade una etapa de detalle con dos convoluciones adicionales, lo que solo anade 60.000 parametros (4,26 M en total). La salida es un unico fichero NIfTI multilabel sobre la rejilla de vóxeles de la imagen de entrada, con la numeracion de etiquetas de la tarea `total` de TotalSegmentator.

El entrenamiento se realizo sobre la particion de entrenamiento del dataset publico TotalSegmentator CT, utilizando sus segmentaciones de referencia para las 117 estructuras. No se ha indicado en la informacion disponible el numero de tokens o examenes utilizados, la composicion exacta del conjunto, ni si se aplicaron tecnicas de refinamiento adicionales o aumento de datos.

## Capacidades
- Segmentacion semantica 3D de cuerpo entero: etiqueta 117 estructuras anatomicas del estandar TotalSegmentator (`total`).
- Inferencia en una sola pasada sobre la TC completa, sin ventana deslizante ni agregacion de parches.
- Salida en NIfTI multilabel sobre la rejilla de vóxeles original de la imagen de entrada.
- Ejecucion en GPU (CUDA), CPU y en navegador web (via el demonstrador publicado en GitHub Pages).
- Dos niveles de detalle seleccionables: 3 mm para velocidad y recursos minimos; 1,5 mm para mayor exactitud de volumen.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo, tool calling ni soporte multilingue.

## Casos de uso
- Segmentacion de cuerpo entero en investigacion epidemiologica: procesar cohortes grandes de TC (miles de estudios) en un tiempo minimo, ya que 0,55 s por examen y 1,0 GB de memoria GPU permiten encajar lotes amplios en una sola GPU sin cuello de botella.
- Preprocesamiento para pipelines de analisis de imagen medica: obtener mascaras rapidas de organos y tejidos para normalizacion de intensidades, extraccion de radiomica o calculo de volumenes antes de pasos de mayor coste computacional.
- Inferencia en entornos sin GPU: la opcion `-d cpu` permite ejecutar el modelo en servidores de datos hospitalarios donde no se dispone de aceleradores, con tiempos de unos pocos segundos por examen.
- Despliegue en aplicaciones web y clientes ligeros: el modelo puede ejecutarse en una pagina web en un portatil o movil, lo que habilita herramientras de visualizacion y anotacion sin servidor de inferencia dedicado.
- Control de calidad automatizado: segmentar organos clave (pulmones, higado, corazon) en segundos para detectar estudios mal adquiridos, artefactos o submarcas antes de su lectura diagnostica, dentro del marco de investigacion.
- Educacion y documentacion anatomica: generar mapas anatomicos de cuerpo entero a partir de TC de demostracion para atlas interactivos y material didactico.

## Benchmarks y rendimiento
Resultados sobre las 89 exploraciones de la particion de test del dataset TotalSegmentator CT a resolucion nativa (media sobre 117 estructuras; tiempo mediano por examen en una GPU):

| Modelo | Parametros | Dice | Surface Dice (3 mm) | Tiempo | Memoria GPU pico |
|---|---|---|---|---|---|
| TotalSegmentator 3 mm | 49,1 M | 0,806 | 0,933 | 13,5 s | 5,0 GB |
| SegLite-CT 3 mm | 4,2 M | 0,812 | 0,902 | 0,55 s | 1,0 GB |
| SegLite-CT 1.5 mm | 4,26 M | 0,842 | 0,907 | 0,67 s | 1,9 GB |
| TotalSegmentator 1.5 mm | No disponible | 0,930 | 0,957 | 86 s | 9,0 GB |

Interpretacion del autor: el solapamiento volumetrico de SegLite-CT 3 mm esta a la altura del modelo de 3 mm de TotalSegmentator, pero la exactitud de frontera es inferior; ambas variantes quedan muy por debajo del modelo de 1,5 mm de TotalSegmentator, que sigue siendo la herramienta a usar cuando la precision del contorno es critica.

## Requisitos de hardware
- Memoria GPU pico medida en inferencia: 1,0 GB en la variante 3 mm y 1,9 GB en la variante 1,5 mm.
- Tamano de pesos: 8 MB (variante 3 mm), 4,26 M de parametros; la variante 1,5 mm suma 60.000 parametros adicionales.
- Cabe sin problema en cualquier GPU consumer moderna (RTX 4090, RTX 3080, RTX 2080), en GPUs de datacenter (A100, H100) y tambien en CPU.
- Modo CPU disponible sin GPU (`-d cpu`), con tiempo de pocos segundos por examen segun el autor.
- Despliegue: paquete Python `seglite-ct` instalable desde GitHub; interfaz de linea de comandos (`seglite-ct -i ct.nii.gz -o seg.nii.gz -w 3mm`) y API Python (`load_model`, `segment_nifti`).
- Ejecucion en navegador disponible en la demo publicada. No se describe soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con un modelo de segmentacion de imagenes, no un LLM.
- Rendimiento: 0,55 s por examen en GPU (variante 3 mm) y 0,67 s (1,5 mm); los tiempos concretos por hardware no estan detallados.

## Comparativa con modelos similares

| Modelo | Parametros | Dice | Surface Dice (3 mm) | Tiempo | Memoria GPU pico | Licencia |
|---|---|---|---|---|---|---|
| TotalSegmentator 3 mm | 49,1 M | 0,806 | 0,933 | 13,5 s | 5,0 GB | (no especificada en la fuente) |
| TotalSegmentator 1.5 mm | No disponible | 0,930 | 0,957 | 86 s | 9,0 GB | (no especificada en la fuente) |
| SegLite-CT 3 mm | 4,2 M | 0,812 | 0,902 | 0,55 s | 1,0 GB | Apache 2.0 |
| SegLite-CT 1.5 mm | 4,26 M | 0,842 | 0,907 | 0,67 s | 1,9 GB | Apache 2.0 |

SegLite-CT compite directamente con la tarea `total` de TotalSegmentator: reduce parametros en un factor de 11,7 y consume 5 veces menos memoria GPU pico que la configuracion de 3 mm, con un Dice ligeramente superior. Cede en Surface Dice (0,902 frente a 0,933). Frente a TotalSegmentator 1.5 mm pierde entre 0,088 y 0,118 puntos de Dice a cambio de ser mas de 100 veces mas rapido. No se han identificado en la informacion disponible otros modelos comparables de segmentacion de cuerpo entero de estas caracteristicas.

## Limitaciones y advertencias
- Uso solo en investigacion: no es un dispositivo medico; no debe emplearse para diagnostico, decisiones de tratamiento ni ninguna otra aplicacion clinica.
- Exactitud de frontera inferior a la de TotalSegmentator 1.5 mm: Surface Dice 3 mm de 0,902-0,907 frente a 0,957. Si la exactitud del contorno es critica (planificacion radioterapica, medidas morfometricas finas), debe usarse el modelo de 1,5 mm de TotalSegmentator.
- Rendimiento promedio sobre 117 estructuras: el Dice global de 0,812 puede ocultar un rendimiento muy inferior en estructuras pequenas o de bajo contraste.
- Entrenado solo sobre el dataset TotalSegmentator CT; el comportamiento en TC con protocolos, contrastes o patologias no representados puede degradarse.
- No se documentan sesgos, estudios de robustez, ni validacion externa fuera del conjunto de test del propio dataset.
- No es un modelo de lenguaje: no aplican consideraciones de idioma, alucinacion textual o tool calling; los riesgos relevantes son de segmentacion erronea.
- Licencia Apache 2.0: permite uso comercial bajo sus terminos, pero la restriccion de uso medico investigacional del aviso del autor debe respetarse independientemente de la licencia.
- Tiempos y cifras de rendimiento medidos con 89 examenes; puede haber variabilidad con examenes de mayor tamano o campos de vision reducidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: comunidad y validacion independiente aun inexistentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mitrp/seglite-ct
- Paper (arXiv:2612.32524): https://arxiv.org/abs/2612.32524
- Codigo y paquete Python: https://github.com/uw-rad-mitrp/seglite-ct
- Demo en navegador: https://uw-rad-mitrp.github.io/seglite-ct/
