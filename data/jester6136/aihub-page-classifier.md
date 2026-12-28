# jester6136/aihub-page-classifier

## Resumen

`jester6136/aihub-page-classifier` es un conjunto de clasificadores de imagen ligeros en formato ONNX publicados por el usuario jester6136, orientados a la identificacion automatica del tipo de pagina en expedientes registrales de tierras vietnamitas escaneados. No es un modelo generativo: recibe una pagina escaneada a 320x320 y devuelve probabilidades sobre un conjunto cerrado de clases documentales, junto con un vector de features de 1280 dimensiones.

El paquete se compone de tres ficheros: `gcn.onnx`, que discrimina portada de certificado de uso del suelo, pagina interior y "otro"; `form.onnx`, que clasifica la pagina en siete categorias (don, don_co_quan, xac_nhan, phu_luc, phieu, cccd y khac); y `heads.npz`, con cabezas lineales que identifican paginas de documento de identidad y realizan una segunda comprobacion del expediente usando paginas vecinas como contexto.

Su relevancia es practica y acotada: demuestra un patron de despliegue en CPU con MobileNetV3-large exportado a ONNX para preprocesado documental en pipelines de digitalizacion, con un coste de inferencia bajo. La model card advierte de que no se ha publicado el dataset de entrenamiento ni los pesos originales en otro formato, de que la licencia no esta disponible y de que las metricas de exactitud se midieron sobre etiquetas generadas por un asistente de IA sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-large (clasificador de imagen convolucional), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 3x320x320 por pagina) |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en ONNX sin cuantizacion declarada) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`gcn.onnx`, `form.onnx`) y `heads.npz` para las cabezas lineales |

## Arquitectura y entrenamiento

La model card describe modelos "small CPU" basados en MobileNetV3-large y exportados a ONNX. La entrada es un tensor `float32` de forma `(N, 3, 320, 320)` con valores en el rango 0..1, correspondiente a una pagina enderezada encajada sobre un cuadrado blanco; la normalizacion se aplica dentro del grafo ONNX. La salida de `gcn.onnx` es un vector de probabilidades (`prob`) sobre tres clases, mas un vector `feat` de 1280 dimensiones.

El entrenamiento se realizo sobre expedientes escaneados privados que no se han publicado. No se especifica el numero de imagenes, la composicion del dataset, el numero de epocas, la funcion de perdida ni si hubo tecnicas de augmentation, distilacion o ajuste fino. Las cabezas lineales de `heads.npz` operan sobre las features de 1280 dimensiones y sobre informacion de paginas vecinas, lo que introduce un componente de clasificacion secuencial a nivel de expediente en lugar de pagina individual.

## Capacidades

- Clasificacion de paginas escaneadas en tres clases con `gcn.onnx`: portada de certificado de uso del suelo, pagina interior y "otro".
- Clasificacion de plantillas documentales en siete clases con `form.onnx`: don, don_co_quan, xac_nhan, phu_luc, phieu, cccd y khac.
- Extraccion de features de 1280 dimensiones (`feat`) para reutilizarlas en cabezas lineales propias.
- Clasificacion de paginas de documento de identidad mediante la cabeza lineal incluida en `heads.npz`.
- Clasificacion contextual de expedientes completos combinando paginas vecinas, tambien en `heads.npz`.
- Inferencia en CPU y en lotes (`N` variable en el eje batch).
- No genera texto, no realiza OCR y no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Preprocesado de digitalizacion de archivos registrales: se usa `gcn.onnx` como filtro previo para separar portadas de certificados, paginas interiores y material no pertinente antes de pasar las imagenes a un motor de OCR.
- Enrutamiento de formularios administrativos: `form.onnx` asigna cada pagina a una de las siete categorias y permite construir lotes separados por tipo de documento en un sistema de gestion documental.
- Segmentacion de expedientes completos: la cabeza contextual de `heads.npz` decide si un conjunto de paginas pertenece a un expediente de certificado, aprovechando la informacion de paginas adyacentes y reduciendo falsos positivos respecto a la clasificacion pagina a pagina.
- Deteccion de paginas de documento de identidad: la cabeza lineal sobre `feat` marca paginas tipo CCCD, util para separar datos personales y aplicar politicas de acceso o redaccion.
- Control de calidad en digitalizacion masiva: al devolver probabilidades por clase en formato ONNX, permite derivar una puntuacion de confianza y enviar a revision manual las paginas por debajo de un umbral configurable.
- Indexacion por tipo documental en buscadores internos: las clases predichas se almacenan como metadatos junto al identificador de escaneo, de modo que las consultas puedan filtrar por "don", "phieu" o "phu_luc" sin abrir las imagenes.
- Ejecucion en entornos sin GPU: al ser un MobileNetV3-large exportado a ONNX con entrada de 320x320, puede correr en servidores de bajo coste o en equipos de campo del proceso de digitalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara que la exactitud se midio con etiquetas generadas por un asistente de IA, no revisadas por una persona, sobre documentos de fuentes similares a las de entrenamiento, y que las plantillas de formulario muy distintas a las vistas durante el entrenamiento se clasifican mal hasta que se etiquetan y se reentrenan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en cifras; el autor describe los modelos como "small CPU models", por lo que la ejecucion esta prevista en CPU.
- GPU recomendadas: no se indican; al ser un MobileNetV3-large en ONNX, cualquier GPU con soporte de ONNX Runtime seria suficiente, aunque no hay validacion publicada.
- Encaje en GPU de consumo: no confirmado explicitamente por el autor, pero el perfil declarado (CPU, entrada 320x320, ficheros pequenos) apunta a una huella muy reducida.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con carga de `gcn.onnx`, `form.onnx` y las cabezas lineales de `heads.npz`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados para comparar con alternativas concretas del mismo ambito (clasificacion de paginas de documentos administrativos vietnamitas). Como referencia generica de categoria, los clasificadores de imagen tipo MobileNetV3-large frente a ResNet-50 o EfficientNet-B0 comparten el mismo uso de despliegue en CPU/GPU, pero no hay informacion proporcionada para comparar parametros exactos, contexto, rendimiento, licencia ni disponibilidad de este paquete frente a esos modelos.

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jester6136/aihub-page-classifier | MobileNetV3-large ONNX | no disponible | no disponible | no disponible | no disponible | ONNX en Hugging Face |
| Alternativas de clasificador documental | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no existe autorizacion explicita para uso comercial, redistribucion ni modificacion, lo que bloquea su adopcion en produccion sin aclaracion previa del autor.
- Los modelos solo emiten clases de pagina: no leen ni generan texto, por lo que no sustituyen a un OCR.
- El dataset de entrenamiento es privado y no se publica; no se puede auditar su composicion, tamano ni posibles sesgos.
- Las etiquetas de evaluacion se generaron con un asistente de IA sin revision humana, por lo que las cifras de exactitud declaradas tienen fiabilidad limitada.
- Se declara degradacion significativa con plantillas de formulario muy distintas a las de entrenamiento; cualquier cambio de formato administrativo exige reetiquetado y reentrenamiento.
- Alcance limitado al vietnamita y a expedientes registrales de tierras; el rendimiento fuera de ese dominio no ha sido validado.
- Riesgo de clasificacion erronea en paginas de baja calidad de escaneo, aunque no hay cifras publicadas al respecto.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de terceros ni casos de uso confirmados.

## Enlaces

- https://huggingface.co/jester6136/aihub-page-classifier
