# Comexp/tape-ml

## Resumen

TAPe+ML v3.5 es una arquitectura compacta de vision por computador desarrollada por Comexp Research Lab que integra en un nucleo compartido tres tareas: deteccion de objetos, segmentacion de instancias y clasificacion de imagenes. Su propuesta diferencial es el despliegue sin GPU: la documentacion del autor indica un paquete base de 4,2 MB, menos de 100.000 parametros y ejecucion en un solo nucleo de CPU, lo que permite anadir vision a camaras y software existentes en dispositivos de borde.

El modelo se distribuye como producto propietario. Los pesos no se publican en el repositorio de Hugging Face; el acceso se realiza mediante la API REST de Comexp, modelos descargables bajo licencia para despliegue local en Docker, aplicacion de escritorio o acuerdos OEM. Existe una demo en Spaces y un catalogo de modelos listos para usar que cubren 80 clases COCO, segmentacion por instancia, clasificacion en 1.000 etiquetas y modelos especialistas (vehiculos en imagenes aereas, alveolos vacios en blisters, mascaras de personas en multitudes).

Es relevante por su enfoque en eficiencia extrema de parametros y coste de despliegue, mas que por rendimiento bruto. La model card no aporta especificaciones de arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que la evaluacion tecnica queda limitada a lo declarado por el fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nucleo compartido para deteccion, segmentacion de instancias y clasificacion (detalles internos no disponibles) |
| Parametros totales | Menos de 100.000 (segun la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de vision; no aplica ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida basada en etiquetas de clase) |
| Licencia | Propietaria; pesos no distribuidos en el repositorio |
| Formato de pesos | No disponible (no se publican pesos; acceso via API REST y paquetes de despliegue local) |

## Arquitectura y entrenamiento

La model card describe TAPe+ML como una arquitectura compacta de vision por computador con un nucleo compartido que resuelve simultaneamente deteccion de objetos, segmentacion de instancias y clasificacion de imagenes. No se detalla el tipo de bloque (transformer, CNN, hibrido u otro), la resolucion de entrada, el esquema de decodificacion ni el numero de capas. El dato cuantitativo disponible es el presupuesto de parametros: menos de 100.000, con un paquete base de despliegue de 4,2 MB y ejecucion en CPU de un solo nucleo.

Tampoco hay informacion sobre el corpus de entrenamiento (numero de imagenes, composicion, procedencia), sobre tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo discriminativo de vision) ni sobre metodos de aumento de datos. El flujo de personalizacion que documenta el autor consiste en etiquetar manualmente o revisar anotaciones automaticas de unas decenas de imagenes por clase, entrenar o afinar el modelo y validar falsos negativos y falsos positivos en imagenes no vistas, incluyendo condiciones de iluminacion pobre, oclusion parcial y escenas sin el objeto objetivo. Se cita un modelo especialista entrenado con imagenes diurnas, de baja luz y termicas para deteccion de embarcaciones y boyas.

## Capacidades

- Deteccion de objetos con etiqueta, puntuacion de confianza, caja delimitadora en coordenadas de pixel y contorno poligonal.
- Segmentacion de instancias con una mascara de pixeles independiente por objeto.
- Clasificacion de imagenes devolviendo las cinco etiquetas mas probables de un conjunto de 1.000 con sus confianzas.
- Seguimiento de objetos entre fotogramas cuando se conecta una fuente de video compatible.
- Modelos especialistas: vehiculos en fotografias aereas, alveolos vacios en envases blister y mascaras individuales de personas en multitudes.
- Entrenamiento y ajuste con imagenes propias a partir de unas decenas de imagenes etiquetadas por clase.
- Ejecucion en CPU sin GPU, orientada a dispositivos de borde y servidores on-premise.
- Sin capacidades declaradas de generacion de texto, razonamiento, codigo, matematicas, tool calling conversacional ni audio.

## Casos de uso

- Vigilancia maritima y navegacion nocturna: el caso documentado de Night Eye entrena el modelo con imagenes diurnas, de baja luz y termicas y usa las coordenadas devueltas para resaltar embarcaciones y boyas de navegacion en la pantalla del operador.
- Control de calidad en linea de produccion: con imagenes etiquetadas de piezas o defectos, se entrena un modelo de deteccion y se integra en el bucle de la camara para marcar unidades fuera de tolerancia sin necesidad de GPU en planta.
- Inspeccion de envases farmaceuticos: el modelo especialista de alveolos vacios en blisters permite descartar envases incompletos directamente en el sistema de vision existente.
- Conteo de personas y analitica de aforo: la segmentacion de instancias por persona en multitudes proporciona mascaras individuales utiles para conteo, ocupacion y analisis de flujo en espacios publicos.
- Analisis de imagenes aereas: la deteccion de vehiculos en fotografias aereas sirve para inventario de flota, ocupacion de aparcamientos y monitorizacion de trafico a partir de vuelos periodicos.
- Retrofitting de camaras IP existentes: el despliegue en Docker sobre hardware de borde o en modo escritorio permite anadir deteccion y seguimiento a instalaciones ya operativas sin cambiar los equipos de captura.
- Prototipado rapido via API: con la clave de API de un plan de pago se envian imagenes por HTTPS al endpoint `/api/recognise` y se recibe un JSON con el array `objects`, lo que permite validar casos de uso antes de comprometer un despliegue local.
- Automatizacion documental de inventario: la clasificacion en 1.000 etiquetas con las cinco probabilidades principales sirve para triaje automatico de fotografias en catalogos y archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mAP, IoU, precision/recall ni comparaciones cuantitativas con otros modelos. El autor remite a una discusion de benchmarking independiente en el repositorio, sin cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU. No se dispone de estimaciones de memoria RAM mas alla del tamano del paquete base de 4,2 MB.
- GPU recomendadas: ninguna; el valor declarado es la ausencia de GPU.
- Compatibilidad con GPU de consumo: no aplica segun el fabricante; no se documenta ruta de aceleracion GPU.
- Opciones de despliegue: API REST en la nube de Comexp, aplicacion de escritorio para Windows, macOS y Linux con el modelo COCO, contenedor Docker en dispositivo de borde o servidor on-premise, integracion en sistemas de camara y acuerdo OEM para incrustarlo en hardware o software.
- Latencia y throughput estimados: no disponible. Solo se indica inferencia en un unico nucleo de CPU, sin valores de milisegundos por imagen ni imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Contexto/Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAPe+ML v3.5 (Comexp) | Menos de 100.000 | Deteccion, segmentacion de instancias, clasificacion, seguimiento | Paquete base 4,2 MB | Propietaria | API REST y despliegue local bajo licencia; pesos no publicos |
| YOLO (familia Ultralytics, versiones nano) | No disponible en la informacion proporcionada | Deteccion y segmentacion | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados en el material proporcionado para construir una comparativa cuantitativa con alternativas concretas; los valores de la primera fila son los unicos documentados.

## Limitaciones y advertencias

- No hay especificaciones de arquitectura, datos de entrenamiento ni benchmarks, lo que impide evaluar rendimiento y riesgo de forma independiente.
- Propietario y sin pesos publicados: no es posible auditar el modelo, reproducir resultados ni desplegarlo sin adquirir una licencia.
- La licencia exacta no esta disponible; el uso comercial, la redistribucion y los terminos OEM requieren consultar los planes de Comexp.
- La API en la nube esta limitada a planes de pago: el ejemplo de la model card exige una `TAPEML_API_KEY` de un plan de pago.
- Los modelos personalizados requieren un `project_id` y el uso del endpoint `/api/detect`, con una dependencia directa de la plataforma del proveedor.
- Riesgo de falsos negativos y falsos positivos en condiciones adversas: el propio autor recomienda validar en imagenes no vistas con iluminacion pobre, oclusion parcial y escenas sin el objeto objetivo.
- Las instalaciones totalmente aisladas (air-gapped) requieren una configuracion separada, no documentada en el material disponible.
- No se documentan sesgos conocidos, cobertura idiomatica ni comportamiento fuera de los dominios COCO y especialistas listados.
- El seguimiento de objetos entre fotogramas depende de que la fuente de video sea compatible; no se detalla el criterio de compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comexp/tape-ml
- Organizacion Comexp en Hugging Face: https://huggingface.co/Comexp
- Demo en Spaces: https://huggingface.co/spaces/Comexp/TAPeML-Demo
- Discusion sobre benchmarking independiente: https://huggingface.co/Comexp/tape-ml/discussions/1
- Marketplace de modelos: https://ml.comexp.net/marketplace
- Documentacion de la API REST: https://ml.comexp.net/business/developers
- Descarga y despliegue local: https://ml.comexp.net/download
- Planes y precios: https://ml.comexp.net/plans
- Creacion de proyectos de entrenamiento: https://ml.comexp.net/create
- Conexion de camaras: https://ml.comexp.net/cameras
- Estudio de caso de Night Eye: https://ml.comexp.net/blogs/from-night-vision-to-object-recognition-how-night-eye-added-computer-vision-with
- Referencia ArXiv declarada en los tags: arxiv:2609.20869 (sin URL verificada en la informacion proporcionada)
