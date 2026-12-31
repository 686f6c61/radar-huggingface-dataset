# HanzoHuang/MediaPipe-Pose-2023mar-RKNN3

## Resumen

MediaPipe Pose 2023mar RKNN3 es una exportación del modelo de estimación de pose de MediaPipe (versión de marzo de 2023) convertida al formato RKNN3 de Rockchip para ejecutarse en la NPU nativa del chip RK3572. El artefacto publicado por HanzoHuang contiene únicamente el modelo de landmarks, no el detector de personas: estima 33 puntos clave corporales sobre un único recorte que contenga a una persona completa.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un artefacto de despliegue concreto para visión por computador en hardware de borde. Su interés radica en que permite ejecutar estimación de pose de una sola persona sobre la NPU de un SoC Rockchip RK3572 sin cuantización, usando el runtime RKNN3 1.1.0.

El repositorio ocupa 0.0 GB según los metadatos de Hugging Face y no registra descargas ni likes en el momento de la consulta. La verificación publicada por el autor se limita a un único recorte de una persona, con una confianza reportada de 1.0 y una desviación máxima de 2,316 píxeles respecto a la referencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimación de landmarks corporales (MediaPipe Pose, marzo de 2023); topología interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 256 × 256 píxeles |
| Tipos de cuantizacion | no cuantizado (variante `nonquantized`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN3: grafo `pose.rknn` y pesos separados `pose.weight` |
| Entrada | RGB, `float32` en [0, 1], forma `(1, 256, 256, 3)`, canal en última dimensión |
| Salidas | 5 tensores; la salida 0 se reordena a `(39, 5)` y se usan las primeras 33 filas; la salida 1 es la confianza de pose |
| Runtime probado | RKNN3 1.1.0 sobre NPU nativa de RK3572 |
| Directorio de pesos | `RK3572/nonquantized/` |
| Tamano del repositorio | 0.0 GB (según metadatos) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es una conversión de un modelo existente, no un entrenamiento nuevo. Según la model card, se ha convertido el modelo ONNX "MediaPipe Pose March 2023" de OpenCV Zoo a un grafo RKNN3 no cuantizado con pesos separados, bajo licencia Apache 2.0, e incluye el aviso de licencia original (`UPSTREAM-LICENSE.txt`).

La información disponible no detalla el número de capas, el tipo de bloques, el número de parámetros ni el dataset de entrenamiento original. Tampoco se documenta ningún proceso de RLHF, DPO ni ajuste posterior. La única innovación técnica relevante desde el punto de vista del despliegue es el empaquetado en dos ficheros (`pose.rknn` y `pose.weight`) que deben cargarse conjuntamente y desde la misma revisión, y la exposición de cinco tensores de salida de los cuales el ejemplo de referencia utiliza únicamente los dos primeros.

El modelo cubre solo la fase de regresión de landmarks. La detección y el recorte de la persona deben realizarse fuera del modelo, lo que implica un pipeline en dos etapas cuando la imagen contiene varias personas.

## Capacidades

- Estimación de 33 puntos clave corporales para una única persona por recorte.
- Salida de coordenadas x e y en píxeles de la imagen con relleno (padding) más una puntuación de confianza de pose.
- Ejecución en NPU nativa del SoC Rockchip RK3572 mediante el runtime RKNN3 1.1.0.
- Preprocesado documentado: preservar la relación de aspecto y centrar el recorte sobre un lienzo cuadrado negro de 256 × 256.
- Postprocesado documentado: eliminar el relleno y reescalar las coordenadas al tamaño del recorte original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingües, de audio ni de modo de razonamiento explícito.
- No incluye detección de personas ni seguimiento entre fotogramas.

## Casos de uso

- Análisis de postura en dispositivos de borde con RK3572: el modelo se ejecuta sobre la NPU y devuelve 33 landmarks con confianza, lo que permite calcular ángulos articulares localmente sin enviar vídeo a la nube.
- Monitorización ergonómica en puesto de trabajo: tras detectar y recortar al trabajador, el modelo estima la posición de hombros, codos y muñecas para señalar posturas mantenidas; el coste de inferencia es bajo porque la entrada es fija de 256 × 256.
- Aplicaciones de fitness y rehabilitación: el seguimiento de ángulos de rodilla y cadera a partir de los landmarks permite contar repeticiones o validar ejercicios, con la salvedad de que hace falta un detector de personas previo.
- Control gestual y de movimiento en kioscos o paneles interactivos: el modelo aporta la base de puntos clave sobre los que se definen gestos; al ser una estimación de una sola persona, conviene restringir el encuadre a un único usuario.
- Verificación de imagen en cámaras de bajo consumo: un chequeo de que el sujeto está completo en el encuadre puede hacerse validando la confianza de pose y la coherencia de los landmarks (el autor reporta, por ejemplo, que la nariz queda por encima de ambos tobillos).
- Integración en pipelines de visión con OpenCV: al proceder del modelo ONNX de OpenCV Zoo, las convenciones de entrada y salida son familiares para equipos que ya trabajan con ese ecosistema y solo necesitan portar la inferencia a la NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de verificación publicados en la model card son los siguientes:

| Prueba | Condicion | Resultado |
|---|---|---|
| Confianza de pose | Un recorte con una persona | 1.0 |
| Desviacion maxima de landmarks | Comparacion con referencia CPU en imagen con relleno de 256 × 256 | 2,316 pixeles (limite de prueba: 3 pixeles) |
| Prueba de coherencia | Nose arriba de ambos tobillos | Correcta |

El autor indica explícitamente que estos resultados describen únicamente las entradas listadas y que no se han medido la precisión general ni el rendimiento (throughput).

## Requisitos de hardware

- Hardware de destino: placa Rockchip RK3572 con acceso a la NPU; es el único objetivo probado y documentado.
- Runtime: Rockchip RKNN3 1.1, con el ejecutable de proveedor `rknn3_model_test` instalado por separado y disponible en el `PATH`.
- Dependencias en el host: Python 3, NumPy y Pillow 9.1 o superior para el ejemplo de referencia.
- No se publica VRAM ni memoria NPU necesaria; el repositorio declara 0.0 GB de tamaño, pero ese dato corresponde al paquete de pesos descargado, no al consumo en ejecución.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el artefacto está en formato RKNN3, no en safetensors, GGUF ni ONNX.
- Opciones de despliegue: ejecución mediante `rknn3_model_test` sobre RK3572; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El ejemplo fija un tiempo máximo de 30 segundos por invocación de subproceso, pero no reporta tiempos medidos.
- No cabe en GPU de consumo en su formato actual: requeriría reconvertir a otro runtime, y no se proporciona el modelo intermedio.

## Comparativa con modelos similares

| Aspecto | MediaPipe Pose 2023mar RKNN3 | MediaPipe Pose 2023mar ONNX (OpenCV Zoo) | Otros modelos de pose en NPU Rockchip |
|---|---|---|---|
| Origen | Conversión del ONNX de OpenCV Zoo | Modelo original | no disponible en la información proporcionada |
| Formato | RKNN3 (`pose.rknn` + `pose.weight`) | ONNX | no disponible |
| Cuantización | No cuantizado | No aplica | no disponible |
| Hardware objetivo | NPU RK3572 | CPU / GPU / runtimes ONNX | no disponible |
| Landmarks de salida | 33 | 33 | no disponible |
| Entrada | 256 × 256 × 3, float32 en [0, 1] | 256 × 256 × 3, float32 en [0, 1] | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (según la model card) | no disponible |
| Precisión medida | 2,316 px de desviación máxima en un caso | Referencia usada para la comparación | no disponible |
| Throughput | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparación se limita al modelo de origen.

## Limitaciones y advertencias

- Solo estima los landmarks de una persona por recorte. En fotos de grupo es obligatorio detectar y recortar a cada persona por separado antes de la inferencia.
- El repositorio contiene únicamente el modelo de landmarks: no incluye detector de personas ni ningún pipeline de preprocesado más allá del ejemplo en Python.
- Validación muy limitada: un único caso probado, con una sola persona. El autor declara que no se han medido precisión general ni throughput.
- La desviación observada de 2,316 píxeles sobre una entrada de 256 × 256 es un error medido en un caso concreto, no una garantía de exactitud en dominios distintos (oclusión, escalas pequeñas, posturas extremas, iluminación adversa).
- El formato RKNN3 liga el artefacto a Rockchip RK3572 y al runtime RKNN3 1.1; no hay portabilidad documentada a otras plataformas.
- La entrada debe respetar estrictamente la codificación: RGB, `float32` en [0, 1], forma `(1, 256, 256, 3)` con el canal en último lugar, y recorte centrado sobre un cuadrado negro preservando la relación de aspecto. Un preprocesado distinto invalida los resultados.
- `pose.rknn` y `pose.weight` deben cargarse siempre desde la misma revisión; mezclar revisiones puede producir fallos silenciosos.
- La salida 0 se entrega con forma `(39, 5)` y solo las primeras 33 filas son landmarks válidos; usar las filas restantes daría resultados sin sentido.
- El ejemplo depende del ejecutable de proveedor `rknn3_model_test`, que no se distribuye en el repositorio y debe instalarse aparte.
- Licencia Apache 2.0, permisiva para uso comercial; se debe conservar el aviso de licencia original de OpenCV Zoo incluido en `UPSTREAM-LICENSE.txt`.
- Al no ser un modelo de lenguaje, no procede evaluar sesgos lingüísticos ni alucinación textual; los riesgos son de tipo perceptivo (errores de localización de articulaciones y falsos positivos de confianza).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/MediaPipe-Pose-2023mar-RKNN3
- Directorio de pesos RK3572 no cuantizados: https://huggingface.co/HanzoHuang/MediaPipe-Pose-2023mar-RKNN3/tree/main/RK3572/nonquantized
- Modelo original en OpenCV Zoo (MediaPipe Pose, marzo de 2023): https://github.com/opencv/opencv_zoo/tree/main/models/pose_estimation_mediapipe
- Aviso de licencia original incluido en el repositorio: `UPSTREAM-LICENSE.txt`
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
