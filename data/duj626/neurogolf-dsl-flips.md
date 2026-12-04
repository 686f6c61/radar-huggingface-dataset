# duj626/neurogolf-dsl-flips

## Resumen

NeuroGolf DSL Flips es un paquete de cuatro programas ONNX que implementan dos operadores de transformacion de rejillas: volteo horizontal y volteo vertical. No es un modelo de lenguaje ni una red neuronal entrenada: son grafos compilados de forma determinista a partir de un DSL (lenguaje especifico de dominio) desarrollado en el proyecto OpenKaggle NeuroGolf, orientado a la sintesis de programas para tareas de transformacion de rejillas. Cada operador se conserva en dos variantes de implementacion archivadas (Phase 4 y DSL v2), con 10 y 9 nodos ONNX respectivamente.

El interes de esta publicacion es fundamentalmente documental y de trazabilidad. Los cuatro ficheros conservan los bytes exactos del archivo de artefactos de Kaggle (version 1), con hashes SHA-256 verificados contra el manifiesto original, y sirven como ejemplo compacto e inspeccionable de como un grafo serializado mas pequeno puede tener un coste registrado mayor bajo el sistema de puntuacion de la competicion. El paquete esta curado por Jiayi Du a partir de contribuciones de OpenKaggle y se distribuye bajo licencia CC BY 4.0.

No debe confundirse con un modelo de vision general ni con un solucionador ARC: los operadores sirven a una representacion de rejilla fija (tensor float32 de forma `[1, 10, 30, 30]` con canales one-hot de color) y las constantes de los grafos no contienen ejemplos de rejillas. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX compilado (DSL), sin tensores entrenados |
| Parametros totales | 0 (no hay pesos aprendidos; solo constantes 0, 1 y una secuencia de indices enteros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; entrada fija `[1, 10, 30, 30]`) |
| Tipos de cuantizacion | No disponible (tensores float32 en la interfaz; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta declarada; el artefacto no procesa lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (IR 10, opset 11 de dominio por defecto); ficheros de 1.657 bytes (Phase 4) y 1.540 bytes (DSL v2) |

## Arquitectura y entrenamiento

Cada programa es un grafo ONNX aciclico de 9 o 10 nodos construido con operadores estandar. El flujo logico es: derivar la extension activa de la rejilla (altura y anchura reales dentro del tensor de 30x30), construir la secuencia de indices invertida en el eje correspondiente y recoger el resultado mediante un gather. Las constantes del grafo se limitan a cero, uno y la secuencia de indices enteros; no hay matrices de pesos ni sesgos.

No existe entrenamiento, ajuste fino, RLHF ni DPO: los programas se generan por compilacion determinista desde primitivas del DSL de OpenKaggle. Las dos variantes archivadas (Phase 4 y DSL v2) corresponden a distintos estados del compilador y del buscador de programas. La variante v2 tiene menos nodos y menos bytes, pero un coste registrado mayor en el scorer de la competicion (948 frente a 832), lo que ilustra que bytes de fichero, numero de nodos y coste de puntuacion son magnitudes distintas. La publicacion no reejecuta el evaluador ni reclama una puntuacion nueva, y no se establece la reconstruccion byte a byte de los estados antiguos del compilador.

## Capacidades

- Volteo horizontal de una rejilla codificada como tensor one-hot `[1, 10, 30, 30]`.
- Volteo vertical de la misma representacion de rejilla.
- Deteccion de la extension activa de la rejilla (altura y anchura) ignorando el relleno de ceros.
- Ejecucion determinista: misma entrada, misma salida, sin muestreo ni no determinismo.
- Inspeccion estatica completa del grafo (estructura, nodos, constantes) por su tamano reducido.
- Trazabilidad de artefactos mediante hashes SHA-256 y manifiesto de rutas originales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No soporta vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de pipelines ONNX: los cuatro grafos sirven como casos de prueba minimos para validar que un runtime (ONNX Runtime, por ejemplo) carga y ejecuta correctamente grafos con IR 10 y opset 11 antes de desplegar modelos mayores.
- Pruebas de regresion de compiladores de DSL: al conservar los bytes exactos de dos estados del compilador, permiten comprobar si una refactorizacion reproduce el mismo grafo o lo altera, comparando estructura y hashes.
- Docencia sobre representaciones one-hot de rejillas: el ejemplo incluido en la model card (rejilla de 2x3 convertida a tensor de 10 canales) ilustra de forma compacta como se codifica una rejilla de colores y como se recupera con `argmax`.
- Auditoria de sistemas de puntuacion: la discrepancia entre tamano de fichero, numero de nodos y coste registrado (832 frente a 948) sirve para estudiar como un scorer de competicion pondera distintas metricas de un grafo.
- Preprocesado en tareas de transformacion de rejillas: los operadores de volteo pueden encadenarse como pasos deterministas dentro de un pipeline mayor de aumento de datos o normalizacion geometrica, siempre con la representacion fija de 30x30.
- Reproducibilidad de artefactos de competicion: el manifiesto y los hashes permiten a un tercero verificar que un fichero descargado coincide con el original archivado en Kaggle, sin depender de la disponibilidad de la fuente primaria.
- Integracion ligera en CPU: con 1.540-1.657 bytes por programa, el coste de despliegue en el proveedor `CPUExecutionProvider` es practicamente nulo, adecuado para entornos con recursos muy limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card esta vacio y la publicacion no reejecuta el evaluador de la competicion. Los unicos datos numericos son los costes historicos registrados en los informes de origen (Phase 4: 832 frente a la linea base `v4_plus3` de 1.076; DSL v2: 948 frente a `v4_plus4` de 1.014), que no constituyen benchmarks de rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los grafos operan sobre un unico tensor de 1 x 10 x 30 x 30 float32 (36.000 bytes) y no contienen pesos.
- GPU recomendadas: no se requiere GPU; el ejemplo de la model card usa `CPUExecutionProvider`.
- Cabe en cualquier GPU consumer, e incluso en CPU sin aceleracion dedicada.
- Opciones de despliegue: ONNX Runtime (probado en el ejemplo), cualquier runtime compatible con ONNX IR 10 y opset 11.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones y la publicacion no ejecuto inferencia como parte del archivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroGolf DSL Flips | 0 (sin pesos) | Entrada fija 30x30 | ONNX | CC BY 4.0 | Hugging Face |
| NeuroGolf program validation records | No disponible | No aplica | Dataset | No disponible | Hugging Face (dataset) |
| Artefactos originales OpenKaggle NeuroGolf 2026 | No disponible | No aplica | ONNX | No disponible | Kaggle (version 1) |

No se conocen otros modelos o paquetes comparables de la misma categoria en la informacion disponible. Las alternativas mas cercanas son el dataset de registros de validacion del mismo autor y el archivo de artefactos original de Kaggle, que no son modelos sino fuentes de datos y artefactos.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de vision general: solo implementa dos transformaciones geometricas sobre una representacion de rejilla fija.
- La interfaz esta fijada a `[1, 10, 30, 30]` float32; no admite otras resoluciones ni otros formatos de entrada sin modificar el grafo.
- Las constantes de los grafos no contienen ejemplos de rejillas, por lo que no hay datos de entrenamiento ni de calibracion que auditar.
- La publicacion no reejecuto el evaluador ni valido la inferencia; los costes historicos proceden de informes de origen y no estan vinculados a digests de grafo.
- No se establece la reconstruccion byte a byte de los estados antiguos del compilador, lo que limita la reproducibilidad completa desde el codigo fuente actual.
- Riesgo de alucinacion: no aplica, al no haber generacion de texto; el riesgo equivalente es un uso indebido del operador sobre representaciones distintas a la esperada, que produciria salidas silenciosamente incorrectas.
- Sesgos conocidos: no documentados; el comportamiento es determinista y verificable por inspeccion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; debe conservarse el aviso de origen en `LICENSE-ARTIFACTS` y citar variante, ruta original y SHA-256 al comparar el artefacto.
- Quedan fuera del paquete las rejillas de tareas de competicion, los binarios de otros participantes y las reescrituras heredadas task285/task366.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duj626/neurogolf-dsl-flips
- Dataset de registros de validacion: https://huggingface.co/datasets/duj626/neurogolf-program-validation-records
- Archivo de artefactos original en Kaggle: https://www.kaggle.com/datasets/jahyee/openkaggle-neurogolf-2026-onnx-artifacts/versions/1
- Snapshot del codigo fuente de OpenKaggle: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/tree/38e070cb3378e3413280a5cf453b6af860ef6f62
- Compilador del DSL: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/tools/dsl/compiler.py
- Primitivas del DSL: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/tools/dsl/primitives.py
- Runner de Phase 4: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/tools/dsl/run_phase4.py
- Runner de busqueda v2: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/tools/dsl/run_v2_search.py
- Informe de Phase 4: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/reports/dsl_phase4_results.csv
- Informe de v2: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/reports/dsl_v2_search_results.csv
