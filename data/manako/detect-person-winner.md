# manako/Detect-Person-winner

## Resumen

Detect-Person-winner es un modelo de deteccion de objetos publicado en Hugging Face por el usuario manako. Se trata de un artefacto derivado de una competicion (subnet) de mineros: el autor lo describe como "winning miner converted into a library element", es decir, la conversion del modelo ganador de un minero concreto (repositorio de origen `luckai22/person-003-a6c4`, revision `b50e4f3f1cf8d31d290f2b187529003e3e974c7b`) en un elemento reutilizable de biblioteca mediante un "subnet bridge". Su unica tarea es la deteccion de personas (`object:person`).

El modelo se distribuye en formato ONNX y esta construido sobre la familia Ultralytics YOLO, segun las etiquetas de la model card (`model:ultralytics-yolo`). El repositorio ocupa 0,3 GB y la puntuacion registrada en el manifiesto indica un mAP50 de 0,798 y un error E de 0,0808, con un tamano de pesos de aproximadamente 9,87 MB. La ultima evaluacion registrada es de tipo `synthetic_fixed`, ejecutada el 10 de diciembre de 2026.

Es relevante como ejemplo del flujo de publicacion automatizada de modelos ganadores en subnets de deteccion: un pipeline que toma el checkpoint de un minero, lo convierte a ONNX y lo expone como elemento de biblioteca con metadatos de benchmark. No obstante, la informacion publica es muy escasa (2 descargas, 0 likes, sin pipeline declarado ni licencia), por lo que debe tratarse como un artefacto experimental y no como un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO (detector de objetos de una etapa), exportado a ONNX |
| Parametros totales | no disponible (pesos de aproximadamente 9,87 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el artefacto se publica en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; la clase detectada es "person") |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card identifica el tipo de runtime como `ultralytics-yolo`, lo que situa el modelo en la familia de detectores YOLO mantenidos por Ultralytics: una red convolucional de una sola etapa que predice cajas delimitadoras y clases directamente sobre una piramide de caracteristicas multi-escala. El artefacto distribuido es una exportacion ONNX, lo que permite inferencia con ONNX Runtime y otros motores compatibles sin depender del framework de entrenamiento original. El modelo esta especializado en una unica clase, `person`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, la resolucion de entrada, las tecnicas de aumento de datos ni si hubo ajuste fino posterior. Los metadatos del manifiesto indican que el modelo proviene de un repositorio ganador de un minero (`luckai22/person-003-a6c4`) y que fue convertido mediante un "subnet bridge" con SHA `5cad999e904319e33944e83e7bc28ea6c1e7b14d`; el elemento de manifiesto de origen es `manak0/Detect-Person`. La evaluacion registrada es de tipo `synthetic_fixed`, lo que sugiere un conjunto de validacion sintetico y fijo, no un benchmark publico estandar.

## Capacidades

- Deteccion de personas en imagenes: salida de cajas delimitadoras con puntuacion de confianza para la clase `person`.
- Inferencia via ONNX Runtime y motores compatibles con ONNX (incluido el export de Ultralytics).
- Modelo de una sola clase: no detecta otras categorias de objetos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un detector visual, no un modelo de lenguaje.
- No dispone de capacidades multilingues, de texto, audio ni modo de razonamiento.
- No se documentan capacidades de segmentacion, pose ni tracking; solo deteccion de cajas.

## Casos de uso

- Conteo de personas en imagenes fijas: el modelo devuelve cajas para la clase `person`, lo que permite contar ocupantes en una escena sin necesidad de un detector generico multi-clase.
- Filtrado previo en pipelines de analitica de video: al ser un ONNX ligero (aproximadamente 9,87 MB), puede ejecutarse por fotograma como etapa de cribado antes de modelos mas costosos.
- Prototipos de control de aforo: integrado en un servicio ONNX Runtime, puede estimar el numero de personas en capturas de camaras fijas para demos o validaciones internas.
- Anonimizacion de imagenes: las cajas de personas permiten aplicar desenfoque o pixelado sobre las regiones detectadas antes de publicar material fotografico.
- Etiquetado asistido: uso como pre-anotador en herramientas de etiquetado para generar cajas iniciales de personas que un humano revisa y corrige.
- Pruebas de concepto en el borde (edge): su tamano reducido permite desplegarlo en dispositivos con recursos limitados mediante ONNX Runtime, siempre que se valide su precision en el dominio objetivo.
- Evaluacion comparativa de subnets: util como referencia para comparar el rendimiento de modelos ganadores de la misma competicion frente a detectores genericos.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del manifiesto del autor y corresponden a una evaluacion `synthetic_fixed`:

| Metrica | Valor |
|---|---|
| mAP50 | 0,7981 |
| E (error) | 0,0808 |
| Tamano de pesos | 9,87 MB |
| Tipo de benchmark | synthetic_fixed |
| Fecha de ejecucion | 2026-12-10 |

No se han publicado resultados en benchmarks publicos estandar (COCO, VOC, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con pesos de aproximadamente 9,87 MB, la huella de memoria es muy reducida y dominada por las activaciones de la imagen de entrada.
- GPU recomendadas: cualquier GPU moderna compatible con ONNX Runtime o CUDA; no se documentan requisitos especificos.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque no se han publicado mediciones.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT mediante conversion desde ONNX, y el ecosistema Ultralytics si se reconstruye el modelo desde el artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detect-Person-winner | no disponible (9,87 MB de pesos) | no aplica | mAP50 0,798 en benchmark sintetico propio | no disponible | Hugging Face (2 descargas) |
| YOLOv8n (Ultralytics) | aproximadamente 3,2 M | no aplica | mAP50 COCO documentado por Ultralytics | AGPL-3.0 / licencia comercial | Amplia, muy extendida |
| YOLOv5s (Ultralytics) | aproximadamente 7,2 M | no aplica | mAP50 COCO documentado por Ultralytics | GPL-3.0 / licencia comercial | Amplia, muy extendida |

La comparacion con YOLOv8n y YOLOv5s es orientativa por familia arquitectonica; no se dispone de una evaluacion comun que permita comparar directamente el mAP50 de este artefacto con esos modelos.

## Limitaciones y advertencias

- Modelo de una sola clase: no detecta nada que no sea `person`; usarlo como detector generico daria falsos negativos sistematicos.
- El unico benchmark es `synthetic_fixed` y propio del autor; no hay validacion en datasets publicos, por lo que la generalizacion a dominios reales es desconocida.
- Licencia no declarada: no hay garantia de uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Procedencia de competicion: el modelo es el checkpoint de un minero convertido automaticamente, sin documentacion de entrenamiento, datos ni sesgos.
- Riesgo de sesgo y de falsos positivos/negativos en escenas con oclusiones, multitudes, poca luz o resoluciones distintas a las de entrenamiento.
- Sin informacion sobre resolucion de entrada esperada, umbrales de confianza recomendados ni post-procesado (NMS) asociado.
- Popularidad practicamente nula (2 descargas, 0 likes) y sin pipeline declarado: tratar como artefacto experimental.
- No apto para vigilancia o decisiones automatizadas sobre personas sin revision humana y sin evaluacion legal y etica previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manako/Detect-Person-winner
- Repositorio ganador de origen (referenciado en la model card): https://huggingface.co/luckai22/person-003-a6c4
- Elemento de manifiesto de origen (referenciado en la model card): https://huggingface.co/manak0/Detect-Person
- Ultralytics (framework de la familia YOLO): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
