# habiba-mohamed5/egyptian-traffic-models

## Resumen
`egyptian-traffic-models` es un repositorio de pesos de deteccion de objetos publicado por el usuario `habiba-mohamed5`, asociado al proyecto de monitorizacion de trafico egipcio `egyptian-traffic-monitor`. Contiene un detector `vehicle_best.pt` basado en YOLO11n con seis clases de vehiculo (coche, camion, autobus, motocicleta, bicicleta y autorickshaw) y archivos auxiliares como metricas de validacion, un video de demostracion de 75 segundos sobre imagenes de El Cairo y un clip de 10 segundos para la demo en navegador.

El modelo se apoya en anotaciones de COCO 2017 (CC BY 4.0) para las cinco clases de vehiculo occidentales y en un conjunto publico de deteccion de autorickshaws de origen indio. El autor advierte explicitamente de que los pesos no se entrenaron con imagenes de calles egipcias, de modo que la demo de El Cairo es una prueba de transferencia y no una medida de precision. En el momento de redactar esta ficha, la ponderacion de accidentes (un detector separado de dos clases) aun no estaba incluida.

Su relevancia actual es limitada pero concreta: es un experimento de transferencia cero sobre un dominio de trafico muy especifico (El Cairo), publicado con licencia abierta CC BY-SA 4.0 y con una demo ejecutable en el navegador. Las descargas y los "likes" son 0 y el tamano del repositorio es de 0,0 GB, lo que sugiere que los archivos de pesos pueden no estar efectivamente subidos o que son de tamano despreciable en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (familia Ultralytics YOLO11, variante nano) |
| Parametros totales | no disponible (la familia YOLO11n suele rondar los 2,6 M, dato no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`vehicle_best.pt`) |

## Arquitectura y entrenamiento
El detector `vehicle_best.pt` emplea la arquitectura YOLO11n, una red convolucional de deteccion en una sola pasada con tres cabezas de prediccion a distintas escalas. El modelo predice cajas delimitadoras y clases para seis categorias: `car`, `truck`, `bus`, `motorcycle`, `bicycle` y `autorickshaw`. La model card no detalla si se emplearon tecnicas de aumento de datos, anclas, funcion de perdida o hiperparametros de entrenamiento, ni el numero de epocas.

Los datos de entrenamiento provienen de las anotaciones de COCO 2017 (CC BY 4.0) para las cinco clases vehiculares generales, mas un conjunto publico de deteccion de autorickshaws (CC BY 4.0) cuyas imagenes son de auto-rickshaws indios. El autor indica que los pesos no se entrenaron con imagenes de calles egipcias y que la demostracion con video de El Cairo debe interpretarse como una prueba de transferencia, no como una precision medida. Ademas, la metrica `mAP50` de 0,95 para la clase `autorickshaw` es un valor de dominio (in-domain), ya que el conjunto de autorickshaws es el mismo dominio que el de entrenamiento.

No se menciona uso de datasets adicionales, refinamiento con RLHF/DPO (no aplica a un detector), datos sinteticos ni tecnicas como decodificacion especulativa. El repositorio tambien prevé anadir pesos de un detector separado de dos clases para accidentes de trafico (conjunto publico de accidentes, CC BY 4.0) cuando finalice el entrenamiento.

## Capacidades
- Deteccion de objetos en imagenes y video para seis clases: `car`, `truck`, `bus`, `motorcycle`, `bicycle` y `autorickshaw`.
- Inferencia sobre video en tiempo real, segun la demo sobre imagenes de El Cairo y el clip de 10 segundos para navegador.
- Ejecucion en navegador mediante la demo estatica de Hugging Face Space del proyecto.
- Metricas de validacion publicadas: `mAP50` de 0,614 y `mAP50-95` de 0,418 sobre un conjunto de 1.169 imagenes retenidas para las cinco clases de COCO; `mAP50` de 0,95 para la clase `autorickshaw` en dominio.
- No dispone de capacidades de generacion de texto, lenguaje natural, razonamiento, codigo, matematicas, audio ni vision-language.
- No dispone de `tool calling`, soporte de agentes ni modos de pensamiento.
- Capacidad multilingue: no disponible (modelo de vision; las etiquetas estan en ingles).

## Casos de uso
- Monitorizacion de trafico en video de una sola camara: el modelo puede ejecutarse sobre secuencias .mp4 o flujos de camara y contar vehiculos por clase, lo que es adecuado porque YOLO11n ofrece inferencia de baja latencia en GPUs de consumo y en CPU moderada.
- Prototipado de demos interactivas: el proyecto incluye una demo en navegador con `sample.mp4`, de modo que un desarrollador puede mostrar la deteccion sin infraestructura de servidor, usando el modelo directamente en el espacio estatico de Hugging Face.
- Investigacion de transferencia cero: dado que el detector no fue entrenado con imagenes de El Cairo, resulta util como linea base para medir cuanto se degrada un detector entrenado en COCO cuando se aplica a trafico egipcio, y para justificar un reentrenamiento con datos locales.
- Deteccion de autorickshaws en contextos urbanos: la clase `autorickshaw` es poco comun en los detectores genericos, y el modelo la incorpora con una metrica de dominio de 0,95 de `mAP50` sobre el conjunto indio de entrenamiento, lo que lo hace util como punto de partida para ese tipo de vehiculo.
- Analisis de aforo y ocupacion de vias: con las predicciones de cajas se pueden derivar conteos por franja horaria y estimaciones de densidad en una carretera, una aplicacion tipica en estudios de movilidad con presupuesto reducido.
- Integracion en pipelines de vision con Ultralytics: al ser un archivo `.pt` convencional, el modelo se puede cargar con la libreria de Ultralytics y encadenar con seguimiento multiobjeto (por ejemplo, ByteTrack) para tareas de conteo y analisis de flujo.
- Pruebas de concepto para deteccion de accidentes: aunque la ponderacion de accidentes no esta incluida todavia, el diseno del repositorio indica que se anadira un detector separado de dos clases; cuando este disponible, el mismo esquema de demo en navegador podria extenderse a alertas basicas de accidente.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| mAP50 | 0,614 | 1.169 imagenes retenidas (cinco clases COCO) |
| mAP50-95 | 0,418 | 1.169 imagenes retenidas (cinco clases COCO) |
| mAP50 autorickshaw | 0,95 | dominio de entrenamiento (auto-rickshaws indios) |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos de referencia (por ejemplo, YOLO11n original en COCO val2017 ni sobre datos egipcios). Las cifras anteriores provienen de `vehicle_metrics.json` segun la model card. No hay datos de latencia, throughput ni precision por clase.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; un detector YOLO11n con pesos PyTorch suele requerir menos de 2 GB en FP16 para lotes pequenos, pero es una estimacion generica no confirmada por el autor.
- GPU recomendadas: no disponibles en la model card; por la familia YOLO11n son razonables GPUs de consumo (por ejemplo, RTX 3060 en adelante) para inferencia en tiempo real, y A100/H100 para procesamiento de video en lote.
- Cabida en GPU de consumo: previsiblemente si, dado el tamano de la variante nano, aunque no hay mediciones publicadas por el autor.
- Opciones de despliegue: Ultralytics (formato `.pt` nativo), exportacion a ONNX o TensorRT (no documentada por el autor), y demo en navegador mediante Hugging Face Spaces estatico segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `habiba-mohamed5/egyptian-traffic-models` (YOLO11n) | no disponible (familia nano) | no aplica | mAP50 0,614 / mAP50-95 0,418 en 1.169 imagenes retenidas | CC BY-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| YOLO11n oficial (Ultralytics) | no disponible en esta ficha | no aplica | no disponible | AGPL-3.0 / licencia comercial Ultralytics | Publico via Ultralytics |
| Detectores COCO genericos (por ejemplo, las variantes nano de YOLOv8 o YOLO11) | no disponible en esta ficha | no aplica | no disponible | depends del modelo (AGPL-3.0 o MIT) | Publico |
| Detector de autorickshaws indio (conjunto publico CC BY 4.0) | no disponible | no aplica | no disponible | CC BY 4.0 | no disponible |

No se dispone de mediciones equiparables para una comparativa numerica fiable con los modelos anteriores.

## Limitaciones y advertencias
- El modelo no fue entrenado con imagenes de calles egipcias; la demo con video de El Cairo es una prueba de transferencia y no refrenda una precision medida en ese dominio. Es esperable una caida notable respecto a las cifras de validacion.
- La metrica de 0,95 de `mAP50` para `autorickshaw` es un valor de dominio: el conjunto de auto-rickshaws indios es el mismo sobre el que se entreno, y no representa el rendimiento sobre vehiculos de tres ruedas egipcios.
- No hay metricas por clase, por lo que no se conoce el rendimiento individual en `truck`, `bus`, `motorcycle` o `bicycle` dentro del conjunto retenido.
- La ponderacion de accidentes aun no esta incluida en el repositorio; no debe asumirse capacidad de deteccion de accidentes.
- El repositorio figura con tamano 0,0 GB y 0 descargas en la fecha de consulta: los archivos de pesos podrian no estar disponibles o estar en otro lugar; conviene verificar la integridad de `vehicle_best.pt` antes de usarlo.
- La licencia CC BY-SA 4.0 obliga a atribuir y a que las obras derivadas se compartan bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran abrir su codigo o sus datos.
- Las etiquetas de clase estan en ingles y no hay soporte multilingue; cualquier interfaz en arabe o castellano debe gestionarse en la capa de aplicacion.
- Al ser un detector basado en datos de COCO, hereda los sesgos de composicion y condiciones de iluminacion de ese conjunto, incluidos sesgos de encuadre y de tipo de vehiculo de paises occidentales.
- Riesgo de mundo abierto: el modelo puede confundir clases o emitir falsos positivos en escenas de trafico egipcio muy diferentes a las de COCO; sin datos de validacion locales no se puede cuantificar.
- No hay informacion sobre calibracion, umbrales confiables ni documentacion de postprocesado, lo que obliga a ajustar umbrales de confianza y NMS por cuenta del usuario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/habiba-mohamed5/egyptian-traffic-models
- Repositorio del proyecto: https://github.com/Habiba-Mohamed5/egyptian-traffic-monitor
- Demo en navegador: https://habiba-mohamed5-egyptian-traffic-demo.static.hf.space

No se han encontrado en la busqueda web otros enlaces (papers, blogs o demos adicionales) asociados a este modelo.
