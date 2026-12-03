# Hadassah13/labellens-sticky-trap-detector

## Resumen

LabelLens sticky-trap detector es un modelo de deteccion de objetos basado en YOLO26-s (Ultralytics) afinado para localizar y clasificar insectos sobre trampas cromotropicas amarillas de invernadero. Lo desarrolla Hadassah13 como modelo de referencia del caso de estudio de trampas pegajosas del proyecto LabelLens, una herramienta de pre-etiquetado asistido para anotacion de imagenes. El modelo detecta tres clases: mosca blanca (plaga), Macrolophus y Nesidiocoris (ambos depredadores beneficiosos).

El problema que resuelve es el conteo manual de insectos en fotografias de trampas de alta resolucion (5184 x 3456 px, unos 18 megapixeles), una tarea lenta y propensa a error en el monitoreo integrado de plagas. El modelo se entreno para pre-etiquetar fotos completas mediante inferencia por teselas de 640 px con solapamiento del 20 %, de modo que un anotador humano solo revisa y corrige las detecciones en lugar de dibujar cada caja desde cero.

Es relevante porque demuestra que un detector ligero de la familia YOLO, entrenado con pocos recursos (unas 2 horas en una Colab T4), alcanza mAP50 de 0.844 en trampas no vistas y reduce el tiempo de anotacion simulado en un 59 %, muy por encima de un enfoque zero-shot como YOLOE (mAP50 de 0.03 a 0.05) sobre el mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada por teselas de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no especificado en la model card (pesos Ultralytics, presumiblemente `.pt`; no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de YOLO26-s preentrenado en COCO y se afina para deteccion de insectos. YOLO26-s es un detector de una etapa de la familia Ultralytics, con backbone y cabeza de deteccion convolucionales; la model card no detalla la configuracion interna de capas ni el numero de parametros. La inferencia se plantea sobre teselas de 640 px extraidas de fotos de 5184 x 3456 px con un 20 % de solapamiento, fusionando las detecciones con NMS.

El entrenamiento uso la version corregida del dataset Yellow Sticky Traps (Nieuwenhuizen et al., 2019; correccion de Deserno y Briassouli, 2021, CC0), dividido por imagen en 198 trampas de entrenamiento, 43 de validacion y 43 de test. Las fotos se cortaron en teselas de 640 px con 20 % de solapamiento y se conservo un 10 % de teselas vacias como fondo. Se entrenaron 60 epocas con batch 16, aumentacion de volteo horizontal y vertical, en una Colab T4 durante aproximadamente 2 horas. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica insectos sobre trampas amarillas.
- Clasificacion en tres clases: whitefly (mosca blanca, plaga), macrolophus y nesidiocoris (depredadores beneficiosos).
- Inferencia por teselas: pensado para fotos de muy alta resolucion, procesadas en recortes de 640 px con solapamiento y fusion NMS.
- Conteo agregado: a confianza 0.35 el conteo de mosca blanca queda dentro del 2 % del conteo real (816 frente a 800 en el conjunto de test).
- Integracion con LabelLens: se puede cargar como modelo especifico de proyecto con deteccion por teselas activada.
- Uso programatico via la libreria Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, razonamiento multi-paso, texto ni audio: es exclusivamente un detector de vision.

## Casos de uso

- Pre-etiquetado en anotacion de datasets agricolas: el modelo genera cajas candidatas sobre fotos de trampas y el anotador solo valida o corrige, con un ahorro simulado del 59 % del tiempo de anotacion.
- Monitoreo integrado de plagas en invernadero: contar moscas blancas por trampa a lo largo del tiempo para decidir umbrales de tratamiento, usando el conteo agregado por imagen.
- Seguimiento de depredadores beneficiosos: cuantificar Macrolophus y Nesidiocoris para evaluar la eficacia de sueltas de control biologico frente a la plaga.
- Control de calidad de muestreos manuales: comparar el conteo del modelo con el conteo humano para detectar trampas mal fotografiadas o recuentos anomalos.
- Investigacion agronomica a escala: procesar lotes de miles de fotos de trampas de experimentos de campo, ya que el modelo funciona sobre teselas y no requiere redimensionar la foto completa.
- Integracion en pipelines de vision con Ultralytics: desplegar el detector en scripts Python o en la propia aplicacion LabelLens para flujos de anotacion asistida en produccion.
- Prototipado rapido en hardware modesto: al ser un YOLO-s, permite entrenar y ejecutar variantes en GPUs de consumo, util para equipos con recursos limitados.

## Benchmarks y rendimiento

Resultados sobre 43 trampas de test no vistas, fotos completas con inferencia por teselas:

| Metrica | Valor |
|---|---|
| mAP50 | 0.844 |
| mAP50-95 | 0.360 |
| AP50 whitefly | 0.737 |
| AP50 macrolophus | 0.868 |
| AP50 nesidiocoris | 0.926 |

Comparacion adicional aportada por el autor: a confianza 0.35, el conteo de mosca blanca queda dentro del 2 % del real (816 frente a 800) y el ahorro de tiempo de anotacion simulado es del 59 %. El enfoque zero-shot YOLOE alcanza solo mAP50 de 0.03 a 0.05 en las mismas trampas. No se han publicado otros benchmarks (tipo COCO, MMLU o HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante s de YOLO26 y la entrada de 640 px, es previsible que quepa en GPUs de consumo, aunque no se confirma en la model card.
- GPU de entrenamiento documentada: Colab T4, con unas 2 horas para 60 epocas y batch 16.
- GPU recomendadas: no disponibles; el autor no especifica recomendaciones de despliegue.
- Cabe en GPU de consumo: probablemente si, al tratarse de un modelo YOLO de variante s, pero no confirmado.
- Opciones de despliegue: libreria Ultralytics en Python; integracion en LabelLens con deteccion por teselas. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en trampas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LabelLens sticky-trap detector | YOLO26-s afinado | no disponible | no aplica | mAP50 0.844 | AGPL-3.0 | Hugging Face |
| YOLOE (zero-shot) | Detector zero-shot | no disponible | no aplica | mAP50 0.03-0.05 | no disponible | no disponible |
| YOLO26-s preentrenado en COCO | Detector generico | no disponible | no aplica | no evaluado en este dominio | AGPL-3.0 (Ultralytics) | Ultralytics |

La comparacion con YOLOE es la unica aportada por el autor y muestra una diferencia muy amplia a favor del afinado especifico. No hay datos de otros detectores de insectos en trampas en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en trampas amarillas de invernadero y en tres clases concretas; no generaliza a otras trampas, cultivos o especies sin reentrenamiento.
- La resolucion importa: los insectos miden unos 50 px en la foto original, por lo que hay que inferir sobre teselas de 640 px; usar la foto redimensionada degradara las detecciones.
- mAP50-95 de 0.360 indica que la localizacion fina de las cajas es mejorable, aunque el conteo agregado sea preciso.
- Riesgo de falsos positivos y negativos en teselas con fondos sucios, reflejos o insectos solapados; no se documentan analisis de error.
- Sesgos conocidos: no se describen en la model card; el dataset de origen (CC0) puede no representar todas las condiciones de iluminacion o variedades de trampa.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte si se distribuye o se ofrece como servicio en red; revisar compatibilidad para uso comercial propietario.
- El repositorio figura con 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el tamano no se ha reportado; conviene verificar la disponibilidad del archivo antes de integrarlo.
- Sin soporte de texto, razonamiento ni tool calling: no es un modelo de lenguaje y no debe evaluarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hadassah13/labellens-sticky-trap-detector
- Repositorio LabelLens: https://github.com/Hadassahcme13/labellens
- Ultralytics (arquitectura y entrenamiento): no disponible enlace directo en la informacion proporcionada
- Dataset Yellow Sticky Traps (Nieuwenhuizen et al., 2019; correccion de Deserno y Briassouli, 2021): no disponible enlace directo en la informacion proporcionada
