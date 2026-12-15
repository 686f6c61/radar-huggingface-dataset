# mobilint/YOLOv8m

## Resumen

YOLOv8m es la variante mediana de la familia YOLOv8 de Ultralytics, un detector de objetos de una sola etapa basado en una arquitectura CNN con cuello PAN-FPN y cabeza anchor-free. Este repositorio concreto, publicado por mobilint, no contiene los pesos originales en PyTorch sino una version cuantizada y compilada en formato MXQv7 para los aceleradores de IA de mobilint (plataforma Aries-RB), derivada del modelo base Ultralytics/YOLOv8.

El modelo resuelve la deteccion de objetos en imagenes con 80 clases del conjunto COCO, ofreciendo un equilibrio entre precision y coste computacional propio de la variante "m" (medium). Su relevancia actual radica en que demuestra el flujo de despliegue de YOLOv8 sobre hardware especializado: la model card reporta una retencion de precision del 99,5 % respecto al modelo original tras la cuantizacion, con un mAP50-95 de 0,49998 sobre las 5000 imagenes de COCO val2017.

El artefacto ocupa unos 32 MB (0,4 GB de repositorio completo) y soporta cuatro modos de ejecucion en el acelerador (`single`, `multi`, `global4`, `global8`). La licencia AGPL-3.0 heredada de Ultralytics condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de una etapa (YOLOv8, backbone C2f + cuello PAN-FPN, cabeza anchor-free) |
| Parametros totales | no disponible (la variante YOLOv8m original de Ultralytics tiene ~25,9 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | cuantizacion para acelerador mobilint (formato MXQv7); no se detalla el esquema numerico |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el modelo base esta en formato Ultralytics/ONNX |
| Tamano del artefacto | 31 983 477 bytes (~32 MB), SHA-256 `59fc194805633d3648b6f2d69d02251597a4f3e5bb82961ecf8929a1e8c6a259` |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| Entrada / tarea | Deteccion de objetos (bounding boxes), pipeline `object-detection` |

## Arquitectura y entrenamiento

YOLOv8 es un detector de objetos de una sola etapa. El backbone emplea bloques C2f con conexiones residuales y convoluciones separables en profundidad; el cuello combina caracteristicas multi-escala mediante un PAN-FPN, y la cabeza es anchor-free, prediciendo directamente distribuciones de cajas y clases sin anchors predefinidos. La variante "m" (medium) escala la profundidad y anchura de los canales respecto a las variantes n y s.

El repositorio de mobilint no entrena el modelo desde cero: parte de Ultralytics/YOLOv8 (relacion `quantized`), lo cuantiza y lo compila con su toolchain (hash `2ce0bc8a4676`) para la plataforma Aries-RB. La evaluacion de release (version 1.5.1, run `20261205T091459Z-57c27067`) se realizo sobre COCO val2017 completo (5000 muestras) con el protocolo `coco/coco-bbox-map@1`, obteniendo un mAP50-95 de 0,49998 y una retencion del 99,51 % frente al modelo de referencia. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de imagenes, aumentos, epocas) ni si hubo tecnicas de destilacion o ajuste fino adicional.

## Capacidades

- Deteccion de objetos en imagenes con las 80 clases de COCO (persona, vehiculo, animal, objetos cotidianos).
- Prediccion de bounding boxes con puntuaciones de confianza y clase, en modo anchor-free.
- Ejecucion en cuatro modos de aceleracion (`single`, `multi`, `global4`, `global8`) sobre hardware mobilint Aries-RB.
- Inferencia por lotes y en tiempo real, adecuada para flujos de vision por computador.
- No soporta generacion de texto, razonamiento, codigo ni tool calling: es exclusivamente un modelo de vision.
- No dispone de modo "thinking", vision-lenguaje, audio ni capacidades multilingues.

## Casos de uso

- Vigilancia y analitica de video en produccion: el modelo detecta personas y vehiculos en flujos de camaras IP; su tamano (~32 MB compilado) y los modos `multi`/`global8` permiten procesar varios streams por acelerador Aries-RB con baja latencia.
- Control de calidad en lineas de fabricacion: deteccion de piezas defectuosas o ausentes en imagenes industriales, con umbrales de confianza ajustables por clase; la retencion del 99,5 % tras cuantizacion reduce el riesgo de falsos negativos frente al modelo original.
- Conteo y seguimiento en retail: estimacion de aforo y analisis de flujos de clientes combinando el detector con un tracker aguas abajo; el mAP50-95 de ~0,50 sobre COCO es suficiente para objetos bien visibles en interior.
- Sistemas de asistencia a la conduccion (ADAS) en prototipos: deteccion de peatones, vehiculos y senales en tiempo real sobre hardware embebido; el formato MXQv7 esta optimizado para el acelerador, lo que facilita el despliegue en plataformas de bajo consumo.
- Procesamiento de imagenes aereas o de dron: deteccion de vehiculos y estructuras en fotogramas de alta resolucion, ejecutando el modelo en modo `global4`/`global8` para repartir la carga entre nucleos del acelerador.
- Automatizacion de inventario y logistica: localizacion de paquetes y palets en cintas transportadoras o almacenes, integrado en pipelines de vision con camaras fijas.
- Filtrado previo en pipelines multimodales: usar YOLOv8m como etapa de deteccion para recortar regiones de interes antes de pasarlas a un modelo de vision-lenguaje, reduciendo el coste computacional del sistema completo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP50-95 | 0,49998 | COCO val2017 (5000 muestras) | `coco/coco-bbox-map@1` |
| Retencion mAP50-95 | 99,51 % | COCO val2017 | frente al modelo de referencia |
| Release check | 1.5.1 (run `20261205T091459Z-57c27067`) | — | toolchain `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de mAP50, mAP75, latencia ni throughput por modo de ejecucion. Tampoco hay comparativas numericas con otras variantes de YOLOv8 en este repositorio.

## Requisitos de hardware

- El artefacto MXQv7 esta compilado especificamente para aceleradores mobilint Aries-RB; no es ejecutable directamente en GPU convencionales sin reconvertir al modelo base Ultralytics/YOLOv8.
- VRAM estimada: no disponible para el formato MXQv7 (depende de la memoria del acelerador Aries-RB). Para el modelo base YOLOv8m en FP32 se estiman ~100 MB de pesos, y ~50 MB en FP16; en INT8 ~25 MB, cifras orientativas no confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponibles para el artefacto; para el modelo base YOLOv8m cabe en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, usando el modelo base Ultralytics/YOLOv8 en lugar del MXQv7.
- Opciones de despliegue: runtime de mobilint para Aries-RB (formato MXQv7); para el modelo base, Ultralytics, ONNX Runtime, TensorRT, OpenVINO o TFLite.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8m (MXQv7) | no disponible (~25,9 M en el base) | imagen (640x640 tipico en YOLOv8) | mAP50-95 0,49998 en COCO val2017 | AGPL-3.0 | Hugging Face, solo para Aries-RB |
| Ultralytics YOLOv8s | ~11,2 M (dato externo no confirmado) | imagen | menor mAP que la variante m | AGPL-3.0 | Ultralytics / Hugging Face |
| Ultralytics YOLOv8l | ~43,7 M (dato externo no confirmado) | imagen | mayor mAP que la variante m | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv5m (Ultralytics) | ~21,2 M (dato externo no confirmado) | imagen | inferior a YOLOv8m en COCO | GPL-3.0 | Ultralytics / Hugging Face |

Nota: los datos de parametros y rendimiento de las alternativas no estan confirmados en la informacion proporcionada y se ofrecen como referencia de categoria; la unica cifra verificada en este repositorio es el mAP50-95 de 0,49998.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o distribucion del modelo o de obras derivadas exige liberar el codigo fuente bajo la misma licencia; para uso propietario es necesario contactar con Ultralytics para una licencia comercial.
- El artefacto MXQv7 solo funciona en hardware mobilint Aries-RB; no es portable a GPU o CPU sin volver al modelo base.
- La cuantizacion introduce una perdida de precision del ~0,5 % en mAP50-95; en dominios distintos de COCO el impacto puede ser mayor y no se ha medido.
- Riesgo de falsos negativos en objetos pequenos, ocluidos o con clases poco representadas en COCO (las 80 clases del dataset limitan la cobertura).
- Sesgos heredados del dataset COCO: sobrerrepresentacion de escenas urbanas y occidentales, menor rendimiento en condiciones de baja iluminacion o dominios industriales no vistos.
- No es un modelo de lenguaje: no genera texto ni responde preguntas; cualquier funcionalidad conversacional requiere integrarlo con otro modelo.
- Los modos `global4` y `global8` reparten la carga entre nucleos; el rendimiento real depende del modelo concreto de acelerador y no se publica throughput.
- Los datos de evaluacion provienen de un unico release check (version 1.5.1); no hay historial de estabilidad entre versiones del toolchain.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8m
- Repositorio de artefactos mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv8m
- Codigo fuente Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
