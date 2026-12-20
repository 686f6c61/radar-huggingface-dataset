# ImSakushi/typer-text-detect

## Resumen

Moji (publicado como `ImSakushi/typer-text-detect`) es un modelo de deteccion y segmentacion de texto especializado en manga, manhwa, webtoons y comics, desarrollado por ImSakushi y utilizado como motor de la funcion "Detect Text" de TypeR Studio. Se basa en Ultralytics YOLO11 en su variante de segmentacion (YOLO11s-seg), por lo que combina deteccion de cajas delimitadoras con mascaras de pixeles para cada bloque de rotulacion.

El modelo resuelve un problema concreto del flujo de traduccion y retoque de comics: separar la rotulacion (dialogos en bocadillos, texto libre, efectos de sonido y texto sobre objetos) del arte original, de modo que cada bloque pueda seleccionarse, recortarse para OCR o limpiarse de forma independiente. Clasifica las detecciones en cuatro categorias (`text_bubble`, `text_free`, `sfx`, `text_object`) y devuelve caja, clase, confianza y mascara por bloque.

Es relevante porque la mayoria de detectores genericos de texto no distinguen entre dialogo y onomatopeyas dibujadas sobre la escena, ni manejan bien la rotulacion vertical japonesa o los formatos de tira larga de webtoon. El repositorio ocupa aproximadamente 0,1 GB e incluye pesos PyTorch (`.pt`) y una exportacion ONNX con dimensiones dinamicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (Ultralytics), deteccion de instancias con rama de segmentacion y prototipos de mascara |
| Parametros totales | no disponible (variante s de YOLO11-seg; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a lado largo de 1280 px y padding a multiplos de 32) |
| Tipos de cuantizacion | no disponible (se distribuye exportacion ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | ja, en (etiquetas de idioma del repo; el modelo detecta rotulacion, no realiza OCR) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`typer-text-detect-v5.onnx`) |

## Arquitectura y entrenamiento

El modelo es un YOLO11s-seg de Ultralytics, una red de deteccion de instancias en una sola etapa con cabeza de segmentacion basada en prototipos de mascara. La exportacion ONNX de la version v5 devuelve dos tensores: `output0` con forma `[1, 40, N]` (centro x/y, ancho/alto en pixeles de entrada, cuatro puntuaciones de clase y 32 coeficientes de mascara) y `output1` con forma `[1, 32, H/4, W/4]` (prototipos de mascara). El postprocesado requiere NMS entre clases con IoU 0,7, combinacion lineal de prototipos por caja, deshacer el padding, interpolacion a resolucion original, recorte a la caja y umbral en cero.

El autor no detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento especificas o ajuste fino por etapas. Si se documenta el conjunto de evaluacion: 169 paginas verificadas manualmente procedentes de 49 titulos excluidos del entrenamiento, mayoritariamente en japones y con pocos webtoons. Las versiones v4 devuelven solo cajas y puntuaciones de clase; la v5 anade mascaras de rotulacion.

## Capacidades

- Deteccion de bloques de texto en manga, manhwa, webtoons y comics, con caja delimitadora y puntuacion de confianza.
- Segmentacion por pixeles: devuelve una mascara binaria por bloque a la resolucion original de la pagina, util para limpieza o inpainting.
- Clasificacion en cuatro clases: `text_bubble` (dialogo en bocadillos, pensamientos y cajas de narracion), `text_free` (narracion sobre el arte, notas al margen, numeros de pagina, marcas de agua), `sfx` (efectos de sonido dibujados en la escena) y `text_object` (rotulacion en carteles, pantallas de movil, ropa, libros).
- Manejo de rotulacion vertical japonesa y horizontal, y separacion de bloques contiguos dentro de un mismo bocadillo.
- No realiza OCR ni traduccion: solo localiza y segmenta. La lectura, traduccion y redibujado son pasos posteriores del pipeline.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente perceptivo.
- Exportacion ONNX con dimensiones dinamicas y soporte de inferencia via Ultralytics y via ONNX Runtime.

## Casos de uso

- Traduccion de manga en produccion: usar las cajas para recortar cada bloque y enviarlo a un motor de OCR, y las mascaras para limpiar el texto original antes de rotular la traduccion. La separacion entre `text_bubble` y `sfx` permite traducir dialogos conservando las onomatopeyas.
- Localizacion de webtoons de tira larga: dividir la tira en tiles solapados, ejecutar inferencia con `imgsz=1280` y fusionar detecciones duplicadas en las costuras; el modelo mantiene la rotulacion lo bastante grande para detectarla.
- Retoque y limpieza de paginas escaneadas: usar las mascaras para generar selecciones precisas y aplicar inpainting solo sobre los pixeles de letra, minimizando el dano al arte subyacente.
- Clasificacion de activos en un estudio de comics: separar automaticamente paginas con rotulacion de dialogo frente a efectos de sonido para priorizar tareas de traduccion.
- Integracion en herramientas de escritorio o web: el export ONNX con dimensiones dinamicas permite ejecutar el modelo en el dispositivo del usuario dentro de editores como TypeR Studio, sin enviar paginas a la nube.
- Filtrado previo en pipelines de OCR a gran escala: descartar regiones sin texto o marcar paginas con rotulacion sobre objetos (carteles, pantallas) que requieren tratamiento distinto.
- Deteccion de marcas de agua y notas al margen: la clase `text_free` recoge este tipo de rotulacion, aunque con menor fiabilidad (F1 de 74,2 %).

## Benchmarks y rendimiento

Evaluacion sobre 169 paginas verificadas manualmente de 49 titulos no vistos en entrenamiento, con umbral de confianza 0,45 e IoU de caja de al menos 0,5. Cada fila por clase exige la etiqueta correcta; la fila combinada ignora la etiqueta entre las tres primeras clases.

| Tipo de texto | Bloques | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Bubble | 725 | 98,5 % | 97,2 % | 97,8 % |
| Free text | 187 | 81,0 % | 68,4 % | 74,2 % |
| Sound effect | 259 | 77,5 % | 82,2 % | 79,8 % |
| Object | 18 | 58,3 % | 38,9 % | 46,7 % |
| **Tres primeras clases combinadas, ignorando etiquetas** | **1.171** | **94,8 %** | **93,0 %** | **93,9 %** |

No se han publicado resultados comparativos con otros detectores de texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con YOLO11s-seg y entrada de 1280 px, la inferencia cabe en GPUs de consumo de 4-8 GB; el repo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060 o superior) para inferencia en tiempo real por pagina; A100/H100 solo serian utiles para procesar lotes grandes de paginas.
- Cabe en GPU de consumo: si, incluidas RTX 2060, RTX 3050, RTX 4060 y superiores. Tambien es viable en CPU con ONNX Runtime, con mayor latencia.
- Opciones de despliegue: Ultralytics (`pip install ultralytics`), ONNX Runtime para la exportacion `typer-text-detect-v5.onnx`, y la aplicacion TypeR Studio en modo local u online.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Moji (ImSakushi/typer-text-detect) | Deteccion y segmentacion de rotulacion en comics | no disponible (YOLO11s-seg) | Imagen 1280 px lado largo | F1 combinado 93,9 % en su test propio | AGPL-3.0 |
| Ultralytics YOLO11 | Deteccion/segmentacion generica de objetos | no disponible | Imagen configurable | No especifico para comics | AGPL-3.0 |
| Detectores de texto genericos (p. ej. basados en EAST o DBNet) | Deteccion de texto en escenas naturales | no disponible | Imagen variable | No disponible | Variable |

No se dispone de datos de comparativas publicadas frente a otros detectores especializados en comics en la informacion proporcionada.

## Limitaciones y advertencias

- La clase `text_object` tiene muy pocos ejemplos en el test (18 bloques) y un F1 de 46,7 %; su rendimiento real es incierto.
- Puede fallar en marcas de agua tenues, notas manuscritas pequenas y confundir lineas de movimiento con efectos de sonido.
- El conjunto de evaluacion es mayoritariamente japones y contiene pocos webtoons; el rendimiento en otros idiomas o formatos no esta validado.
- El modelo no hace OCR ni traduccion: cualquier flujo completo necesita motores adicionales.
- Licencia AGPL-3.0: el uso en servicios de red puede obligar a liberar el codigo fuente bajo la misma licencia; revisar implicaciones antes de uso comercial cerrado.
- En webtoons largos es necesario trocear la imagen en tiles solapados y fusionar detecciones en las costuras; la inferencia directa sobre tiras muy largas degrada la deteccion.
- Los umbrales recomendados varian segun el caso: `conf=0.35` para letra pequena o manuscrita (mas falsos positivos) y `conf=0.45` como valor por defecto.
- Para limpieza fina de puntuacion y trazos de pincel conviene inspeccionar a tamano completo y expandir la seleccion unos pixeles antes de rellenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImSakushi/typer-text-detect
- Aplicacion TypeR Studio: https://typer.hayasaku.fr
- Repositorio Ultralytics (modelo base YOLO11): https://github.com/ultralytics/ultralytics
- Ejemplos incluidos en el repo: `examples/manga.png`, `examples/webtoon.png`, `examples/manga-moji.jpg`, `examples/webtoon-moji.jpg`
