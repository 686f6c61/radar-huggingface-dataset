# Longpipe/longpipe

## Resumen

Longpipe es un conjunto de modelos de matting de retrato en tiempo real desarrollado por Longpipe (longpipe.dev), distribuidos como exportaciones ONNX oficiales de los pesos de producción de su SDK. Resuelve el problema de la separación precisa de persona y fondo en vídeo en directo (videollamadas, streaming, fondos virtuales y desenfoque de fondo), incluyendo cabezas auxiliares de puntos clave faciales, malla facial de 478 puntos y flujo óptico para estabilidad temporal.

El modelo se organiza en cinco niveles (xs, small, medium, large, xl) que intercambian calidad por coste computacional. Cada nivel combina una red base pequeña (encoder EfficientNet-Lite más decoder) envuelta en un wrapper U-Net de alta resolución que refina los bordes a resolución de lienzo. Los tamaños de los grafos de matting van de 3,6 MB (xs) a 29,2 MB (xl), lo que permite ejecución en navegador mediante WebGPU/WebGL2 y en cualquier runtime de ONNX.

Su relevancia actual radica en que ofrece pesos con licencia MIT (código y pesos) verificados contra PyTorch (diferencia absoluta máxima ≤ 7e-5) y con un rendimiento declarado superior a MediaPipe en MAE e IoU sobre el conjunto de validación P3M-10K, además de ser más rápido en navegador pese a usar modelos de mayor tamaño. El repositorio ocupa 0,5 GB y la librería es ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder EfficientNet-Lite + decoder, envuelto en wrapper U-Net de alta resolucion para refinado de bordes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija por nivel) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | ONNX (float32, NCHW, batch 1) |

Detalle de niveles y tamanos:

| Nivel | Lienzo (horizontal, H×W) | Resolucion base | Tamano matting | Hardware previsto |
|---|---|---|---|---|
| xs | 240×384 | 80×128 | 3,6 MB | dispositivos de gama muy baja |
| small | 224×384 | 112×192 | 3,6 MB | Chromebooks y portatiles de gama baja |
| medium | 320×512 | 160×256 | 13,0 MB | gama media |
| large | 400×640 | 160×256 | 14,2 MB | portatiles de gama media |
| xl | 768×1280 | 192×320 | 29,2 MB | Apple Silicon y GPUs dedicadas |

## Arquitectura y entrenamiento

Cada nivel de Longpipe es una red base pequena formada por un encoder EfficientNet-Lite y un decoder, que produce un alfa a resolucion base, envuelta en un wrapper U-Net de alta resolucion que refina los bordes a resolucion de lienzo. Todos los modelos tienen forma de entrada fija y cada nivel se distribuye en version horizontal y vertical (H y W intercambiados). Las entradas son RGB en [0, 1], NCHW float32, batch 1, sin normalizacion media/desviacion estandar (la normalizacion ImageNet del modelo de landmarks esta incorporada en el grafo).

Ademas del grafo de matting, se incluyen cabezas auxiliares: `face` (5 mapas de calor de puntos clave faciales), `flow` (flujo optico hacia atras entre dos fotogramas del lienzo, para deformar el alfa anterior sobre el fotograma actual) y `landmark_mesh` (malla facial de 478 puntos a partir de un recorte de cara de 256×256, compartida por todos los niveles). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card remite a longpipe.dev/docs/licensing para la procedencia de los datos de entrenamiento.

## Capacidades

- Matting de retrato en tiempo real: genera un canal alfa [0, 1] a resolucion de lienzo para separar persona y fondo.
- Fondos virtuales y desenfoque de fondo en videollamadas y video en directo.
- Deteccion de 5 puntos clave faciales (ojo izquierdo, ojo derecho, nariz, comisura izquierda y derecha) mediante mapas de calor.
- Malla facial de 478 puntos a partir de un recorte de cara, para retoque y autoencuadre.
- Flujo optico hacia atras entre fotogramas para estabilidad temporal del alfa.
- Ejecucion multiplataforma via ONNX Runtime: Python, aplicaciones nativas, servidores, movil y `onnxruntime-web`.
- Alternativa a MediaPipe en el navegador, con pipeline GPU de copia cero en el SDK.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias de un LLM.

## Casos de uso

- Fondos virtuales en videollamadas: el modelo genera el alfa por fotograma y permite componer al usuario sobre una imagen o color, con el nivel `small` o `medium` para portatiles de gama media.
- Desenfoque de fondo en streaming en directo: el nivel `large` o `xl` ofrece bordes mas finos en resoluciones de hasta 400×640 o 768×1280, adecuado para OBS o navegadores con WebGPU.
- Integracion en aplicaciones web con `onnxruntime-web`: los ficheros ONNX permiten ejecutar el matting en el navegador sin SDK propietario, usando el nivel `xs` en dispositivos de gama muy baja.
- Procesado por lotes en servidor: con ONNX Runtime en Python se puede separar personas en imagenes o videos pregrabados para produccion de contenido o edicion automatizada.
- Retoque facial y autoencuadre: las cabezas `face` y `landmark_mesh` permiten centrar la cara en el encuadre y aplicar correcciones de posicion en tiempo real.
- Estabilizacion temporal de videos: la cabeza `flow` permite deformar el alfa del fotograma anterior sobre el actual y reducir parpadeos en el recorte.
- Aplicaciones moviles de fotografia o video: el nivel `xs` o `small`, con grafos de 3,6 MB, cabe en dispositivos de recursos limitados y se ejecuta con ONNX Runtime movil.

## Benchmarks y rendimiento

La model card declara que todos los niveles de Longpipe superan a MediaPipe en MAE e IoU sobre el conjunto de validacion P3M-10K (499 imagenes), y que el pipeline GPU del SDK es mas rapido que MediaPipe y BodyPix en navegador pese a ejecutar modelos mayores. Sin embargo, no se proporcionan los valores numericos concretos de MAE, IoU ni latencias en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| P3M-10K validacion (MAE, IoU) | no disponible (solo se indica que supera a MediaPipe) |
| Velocidad en navegador vs MediaPipe/BodyPix | no disponible (solo se indica que es mas rapido) |
| MMLU, HumanEval, GSM8K | no aplica (modelo de vision) |

## Requisitos de hardware

- VRAM estimada: no disponible; los grafos son pequenos (3,6 MB a 29,2 MB) y la memoria depende de la resolucion de lienzo y del runtime.
- GPU recomendadas: Apple Silicon y GPUs dedicadas para el nivel `xl`; gama media para `medium` y `large`; Chromebooks y portatiles de gama baja para `small`; dispositivos de gama muy baja para `xs`.
- Cabe en GPU de consumo: si, todos los niveles estan pensados para ejecucion en navegador y dispositivos de consumo; el nivel `xl` requiere Apple Silicon o GPU dedicada.
- Opciones de despliegue: ONNX Runtime (Python, nativo, movil), `onnxruntime-web`, SDK de navegador `npm install longpipe` con shaders WebGPU/WebGL2.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del runtime y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Longpipe | Matting de retrato + cabezas auxiliares | no disponible | Lienzo fijo de 224×384 a 768×1280 | MIT (codigo y pesos) | ONNX en Hugging Face, SDK npm |
| MediaPipe | Segmentacion/matting de persona | no disponible | no disponible | Apache 2.0 (segun proyecto) | SDK multiplataforma |
| BodyPix | Segmentacion de persona | no disponible | no disponible | Apache 2.0 (segun proyecto) | TensorFlow.js |

La model card indica que Longpipe supera a MediaPipe en MAE e IoU sobre P3M-10K y es mas rapido que MediaPipe y BodyPix en navegador, pero no se aportan cifras numericas para una comparacion cuantitativa detallada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un modelo de vision, los sesgos dependerian de la procedencia de los datos de entrenamiento, no detallada en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido de un LLM, pero el alfa puede fallar en bordes complejos (pelo, ropa fina) o en escenas con poca luz.
- La entrada tiene forma fija por nivel y orientacion; es necesario redimensionar el fotograma al lienzo antes de la inferencia.
- Las cabezas `face` y `flow` requieren seguir el procedimiento de recorte y soft-argmax descrito en la model card para evitar inestabilidad.
- La licencia MIT permite uso comercial, pero la procedencia de los datos de entrenamiento se remite a longpipe.dev/docs/licensing y debe revisarse para produccion.
- No se especifican cuantizaciones ni requisitos de memoria concretos, lo que limita la planificacion de despliegues en hardware muy restringido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Longpipe/longpipe
- Demo en navegador: https://longpipe.dev/demo
- Demo Space: https://huggingface.co/spaces/Longpipe/longpipe-demo
- SDK npm: https://www.npmjs.com/package/longpipe
- GitHub: https://github.com/sb2702/longpipe
- Documentacion de licencias y procedencia de datos: https://longpipe.dev/docs/licensing
