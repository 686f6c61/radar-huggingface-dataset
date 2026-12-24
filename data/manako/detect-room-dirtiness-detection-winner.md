# manako/Detect-room-dirtiness-detection-winner

## Resumen

`manako/Detect-room-dirtiness-detection-winner` es un modelo de deteccion de objetos en formato ONNX, publicado por el usuario `manako` como «elemento de libreria» derivado del repositorio ganador `CEOMark6/Dirtiness_Dec8888` (revision `71c6d66336cf29f5bef1f05645fd34d8984d6a73`), que a su vez fue convertido mediante el puente de subred con SHA `5cad999e904319e33944e83e7bc28ea6c1e7b14d`. Resuelve una tarea concreta: localizar visualmente suciedad y residuos en interiores, con cinco clases definidas (derrames de liquido, papelera, basura, moho y manchas).

Su relevancia radica en que es un artefacto de 9,91 MB de pesos dentro de un repositorio de 0,3 GB, con un rendimiento reportado de mAP50 = 0,7151 y una puntuacion `E` de 0,0722 en el punto de publicacion. Es un modelo pequeno, orientado a inferencia en runtime ONNX, sin documentacion de arquitectura ni datos de entrenamiento por parte del autor: la model card es un manifiesto automatico de publicacion.

No hay informacion sobre parametros, contexto (no aplica a un detector), idiomas ni licencia. Su interes es acotado: sirve como ejemplo de modelo de vision producido por un pipeline de mineria competitiva y auto-publicado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos, tipo de elemento `Detect`) |
| Parametros totales | no disponible (peso del fichero de pesos: 9,91 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision orientado a deteccion) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye ya en formato ONNX de 9,91 MB |
| Idiomas soportados | no aplica (modelo de vision); etiquetas de clase en ingles: `liquid spillage`, `bin`, `litter`, `mould`, `stain` |
| Licencia | no disponible |
| Formato de pesos | ONNX (runtime `onnxruntime`), segun las etiquetas del repositorio |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna (no se indica si es una familia YOLO, Faster R-CNN, DETR o similar), ni el numero de parametros, ni la resolucion de entrada. Lo unico documentado es que el modelo se ejecuta sobre `onnxruntime`, que su tipo de elemento es `Detect` y que su conjunto de etiquetas cubre cinco clases: `liquid spillage`, `bin`, `litter`, `mould` y `stain`.

El origen es un pipeline de mineria: el repositorio fuente es `CEOMark6/Dirtiness_Dec8888`, identificado como ganador (`subnet:winner`), y fue convertido y publicado como elemento de libreria por el puente de subred `5cad999e904319e33944e83e7bc28ea6c1e7b14d`, con manifiesto `manako/Detect-room-dirtiness-detection`. No hay informacion sobre volumen de tokens o imagenes de entrenamiento, composicion del dataset, aumentos de datos ni tecnicas de ajuste fino. La ultima evaluacion registrada es de tipo `synthetic_fixed`, ejecutada el 2026-12-16 en la ruta `benchmark/synthetic/0a99505b-58b8-4526-8e17-c46eebb8df95.json`, con mAP50 = 0,7151349637127052 y `E` = 0,07215394925565355.

## Capacidades

- Deteccion de objetos en imagenes de interiores con cinco etiquetas: `liquid spillage` (derrames de liquido), `bin` (papelera), `litter` (basura), `mould` (moho) y `stain` (manchas).
- Inferencia en runtime ONNX (`onnxruntime`), lo que permite ejecucion en CPU, GPU y dispositivos perifericos sin necesidad de un framework de entrenamiento.
- Modelo compacto: los pesos ocupan 9,91 MB, dentro de un repositorio de 0,3 GB, lo que reduce los requisitos de almacenamiento y memoria.
- Etiquetado de salida orientado a localizacion (bounding boxes), coherente con un elemento de tipo `Detect`.
- No hay indicacion de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de generacion de texto o codigo.
- No hay indicacion de modo de razonamiento ni etiquetas think.
- Capacidades multilingues: no aplican; las clases estan en ingles.

## Casos de uso

- Inspeccion de limpieza en comercios y oficinas: integrar el modelo en un pipeline que procese capturas de camaras fijas y emita alertas cuando se detecte `litter`, `liquid spillage` o `stain` por encima de un umbral de confianza, reduciendo revision manual.
- Control de higiene en entornos alimentarios: usar la clase `mould` para marcar superficies con indicios de moho en imagenes de inspeccion, como primera capa de triaje antes de una verificacion humana.
- Gestion de residuos en espacios publicos: detectar la clase `bin` para inventariar papeleras y cruzar su presencia con detecciones de `litter` en la misma escena, priorizando zonas con acumulacion.
- Robotica de servicios y limpieza autonoma: el formato ONNX de 9,91 MB permite desplegar el detector a bordo de robots o sistemas embebidos con presupuesto de memoria reducido para activar rutas de limpieza.
- Monitorizacion en obra y mantenimiento: detectar manchas y derrames en capturas periodicas para programar intervenciones, aprovechando la inferencia local con `onnxruntime` en hardware de borde.
- Filtrado previo en datasets de vision: usar el modelo como preetiquetador automatico de imagenes de interior para acelerar la anotacion de nuevas clases o la revision de conjuntos existentes.
- Prototipado rapido de demos: su tamano y su ejecucion en ONNX lo hacen apto para pruebas de concepto en CPU sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| mAP50 | 0,7151349637127052 | Registrado en el manifiesto de publicacion |
| E | 0,07215394925565355 | Registrado en el manifiesto de publicacion |
| Tipo de evaluacion | `synthetic_fixed` | Ejecutada el 2026-12-16T06:05:18.793854Z |
| Ruta del resultado | `benchmark/synthetic/0a99505b-58b8-4526-8e17-c46eebb8df95.json` | No publicada en el repositorio |
| Tamano de pesos | 9,911238 MB | Registrado en el manifiesto |

No se han publicado resultados de benchmarks adicionales (ni por clase, ni con otros conjuntos, ni comparativas con modelos de deteccion de referencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de 9,91 MB de pesos, el requisito de memoria es bajo y depende del tamano de lote y de la resolucion de entrada, ambos no especificados.
- GPU recomendadas: no disponibles; el modelo esta pensado para `onnxruntime`, sin requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: previsiblemente si en cualquier GPU de consumo o incluso en CPU, dado el tamano del artefacto, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: ONNX Runtime (unico runtime declarado en las etiquetas del repositorio). No hay indicacion de soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos de modelos comparables en la informacion disponible. El propio repositorio declara como antecedente el repositorio fuente `CEOMark6/Dirtiness_Dec8888`, pero no se ofrecen sus metricas ni su tamano, por lo que no es posible establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `manako/Detect-room-dirtiness-detection-winner` | no disponible (9,91 MB de pesos) | no aplica | mAP50 0,7151; E 0,0722 | no disponible | Hugging Face |
| `CEOMark6/Dirtiness_Dec8888` (fuente) | no disponible | no aplica | no disponible | no disponible | Hugging Face (enlace no verificado) |
| Otras alternativas de deteccion de suciedad | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es un manifiesto automatico sin descripcion de arquitectura, datos de entrenamiento ni guia de uso.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor o al repositorio fuente.
- Las cinco clases estan en ingles y el dominio es especifico (suciedad en interiores); el rendimiento fuera de ese dominio no esta medido.
- La unica evaluacion disponible es de tipo `synthetic_fixed`, lo que no garantiza generalizacion a imagenes reales de camaras o condiciones de iluminacion diversas.
- Riesgo de falsos positivos y negativos en escenas complejas: no hay datos por clase (AP por etiqueta) ni matriz de confusion.
- El origen es un pipeline de mineria competitiva con un puente de subred intermedio; la trazabilidad del dataset subyacente no se documenta, lo que dificulta auditar sesgos.
- No se especifica la resolucion de entrada ni el formato exacto de salida, por lo que la integracion requiere inspeccionar el modelo ONNX antes de usarlo en produccion.
- No apto como modelo de proposito general: solo realiza deteccion visual de las cinco clases declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manako/Detect-room-dirtiness-detection-winner
- Repositorio fuente declarado en el manifiesto: `CEOMark6/Dirtiness_Dec8888` (revision `71c6d66336cf29f5bef1f05645fd34d8984d6a73`); el manifiesto no proporciona URL verificable.
- Manifiesto de elemento: `manako/Detect-room-dirtiness-detection`; sin URL independiente disponible.
- Ruta de resultado de benchmark: `benchmark/synthetic/0a99505b-58b8-4526-8e17-c46eebb8df95.json`; sin URL publica disponible.
- Paper, blog, demo o repositorio adicional: no disponibles.
