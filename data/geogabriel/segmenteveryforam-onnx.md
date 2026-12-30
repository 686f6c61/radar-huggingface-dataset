# Geogabriel/SegmentEveryForam-onnx

## Resumen

SegmentEveryForam-onnx (SEF) es un paquete de tres modelos ONNX para segmentacion de imagenes de foraminiferos, desarrollado por Geogabriel como parte del proyecto SegmentEveryForam. Incluye una U-Net propia ajustada al dominio (8,7 MB) y los dos componentes exportados de SAM 2.1 Tiny (encoder de 134 MB y decoder de 21 MB) para su ejecucion en navegador mediante ONNX Runtime Web.

El objetivo es permitir que investigadores de micropaleontologia segmenten muestras de foraminiferos sin enviar imagenes a servidores: la pagina descarga los pesos y ejecuta la inferencia en local, lo que reduce friccion operativa y facilita el cumplimiento de politicas de confidencialidad de datos cientificos. Su relevancia radica en democratizar el etiquetado de microfosiles con un flujo 100 % cliente y en un modelo de 164 MB totales, viable en equipos modestos.

La U-Net devuelve probabilidades de interior, borde y fondo sobre teselas de 256 px, mientras que el encoder/decoder SAM 2.1 Tiny acepta prompts de caja y punto sobre entradas de 1024 x 1024 y produce tres mascaras candidatas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de tres redes: U-Net (segmentacion semantica) y SAM 2.1 Tiny (encoder de imagenes tipo Hiera + prompt encoder y mask decoder tipo Transformer) |
| Parametros totales | No disponible; tamano de artefactos: U-Net 8,7 MB, encoder SAM 134 MB, decoder SAM 21 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; resolucion de entrada: 256 px por tesela (U-Net) y 1024 x 1024 (SAM 2.1 Tiny) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos ONNX en precision de exportacion, sin indicar si son FP32 o FP16 |
| Idiomas soportados | No aplica (modelo de vision, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, simplificado con onnxslim) |

## Arquitectura y entrenamiento

La U-Net forma parte de SegmentEveryForam y esta ajustada para producir, sobre teselas de 256 px, tres mapas de probabilidad (interior, borde y fondo) de foraminiferos. Se exporto a ONNX desde el checkpoint de Keras `best_val_loss.keras` usando el backend TensorFlow (`model.export(format="onnx")`). Segun el autor, en las imagenes de ejemplo de SEF coincide con el modelo Keras en los 12,3 millones de pixeles evaluados, con una diferencia maxima de probabilidad de 3,7e-6.

SAM 2.1 Tiny procede de `facebook/sam2.1-hiera-tiny` y se exporto dividido en encoder (entrada 1024 x 1024) y decoder (prompt encoder + mask decoder con `multimask_output=True`). Tras la simplificacion con `onnxslim`, el autor reporta mascaras identicas pixel a pixel frente a SAM 2.1 en PyTorch para 36 prompts de caja.

No hay informacion sobre numero de tokens, composicion del dataset de entrenamiento, proceso de optimizacion (RLHF/DPO no aplica) ni detalles de la funcion de perdida o del esquema de aumento de datos.

## Capacidades

- Segmentacion de imagenes de foraminiferos mediante U-Net con mapas de probabilidad de interior, borde y fondo sobre teselas de 256 px.
- Segmentacion guiada por prompts de caja y de punto con SAM 2.1 Tiny, devolviendo tres mascaras candidatas por prompt.
- Ejecucion integra en navegador con ONNX Runtime Web, sin envio de imagenes a servidores.
- Flujo hibrido: la U-Net puede generar candidatos y SAM 2.1 refinar o validar mascaras.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Etiquetado asistido de laminas de micropaleontologia: el investigador carga una imagen y obtiene mascaras de foraminiferos con la U-Net; los granos dudosos se corrigen con prompts de caja o punto en SAM 2.1 sin salir del navegador.
- Analisis confidencial de muestras: al ejecutarse en local con ONNX Runtime Web, imagenes de yacimientos o de clientes no se transmiten a terceros, lo que encaja con acuerdos de confidencialidad.
- Docencia y talleres: los alumnos abren la pagina, descargan los 164 MB de pesos y experimentan con segmentacion de microfosiles en un portatil sin instalar CUDA ni PyTorch.
- Control de calidad de datasets: se comparan las mascaras de la U-Net y de SAM 2.1 sobre las mismas teselas para detectar anotaciones inconsistentes antes de entrenar modelos aguas abajo.
- Calculo de morfometria: a partir de las mascaras de interior y borde se extraen area, perimetro y relaciones de aspecto de cada ejemplar para estudios de biometria de poblaciones.
- Pipelines de investigacion reproducibles: los scripts de exportacion de la rama `browser-test` permiten regenerar los ONNX desde los checkpoints y verificar la equivalencia con Keras y PyTorch.
- Procesado por lotes en entornos sin GPU: los modelos ONNX se pueden ejecutar con ONNX Runtime en CPU para preprocesar colecciones de imagenes historicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas de equivalencia funcional: coincidencia total en 12,3 millones de pixeles y diferencia maxima de probabilidad de 3,7e-6 frente al modelo Keras, e identidad pixel a pixel con SAM 2.1 en PyTorch para 36 prompts de caja.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 164 MB de pesos ONNX en total, la huella en memoria es reducida para modelos de segmentacion; el encoder SAM a 1024 x 1024 domina el pico de activaciones.
- GPU recomendadas: no disponibles. El paquete esta disenado para ONNX Runtime Web, por lo que puede ejecutarse sobre WebGPU o WASM en GPU integrada o CPU.
- Compatibilidad con GPU de consumo: por el tamano de los artefactos (8,7 MB + 134 MB + 21 MB), es esperable que quepa en cualquier GPU de consumo actual; el autor no publica medidas concretas.
- Opciones de despliegue: ONNX Runtime Web en navegador (objetivo principal) y ONNX Runtime en escritorio para CPU o GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Resolucion de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegmentEveryForam-onnx (U-Net + SAM 2.1 Tiny) | U-Net + SAM 2.1 en ONNX | 8,7 MB + 134 MB + 21 MB | 256 px (U-Net) y 1024 x 1024 (SAM) | Apache-2.0 | Hugging Face, ejecucion en navegador |
| facebook/sam2.1-hiera-tiny | SAM 2.1 Tiny en PyTorch | No disponible en la informacion | 1024 x 1024 | Apache-2.0 | Repositorio de Meta |
| SegmentEveryForam (Keras) | U-Net | No disponible en la informacion | 256 px por tesela | Apache-2.0 | GitHub del proyecto |
| Segmenteverygrain | U-Net base del proyecto | No disponible en la informacion | No disponible | Apache-2.0 | GitHub de Zoltan Sylvester |

## Limitaciones y advertencias

- Modelo de dominio especifico: la U-Net esta ajustada a foraminiferos y no se garantiza su comportamiento en otras clases de imagenes.
- Riesgo de alucinacion de mascaras: SAM 2.1 puede devolver segmentaciones plausibles pero incorrectas ante prompts ambiguos, objetos solapados o imagenes de baja resolucion; conviene revisar las tres mascaras candidatas.
- Sin datos de evaluacion publicados: no hay metricas de IoU, F1 ni comparativas cuantitativas frente a otros segmentadores, por lo que el rendimiento real en produccion no esta validado fuera de las pruebas de equivalencia del autor.
- Exportacion SAM 2.1 fijada a 1024 x 1024: imagenes de otra resolucion requieren redimensionado previo.
- Licencia Apache-2.0: permite uso comercial, pero conviene citar SEF y conservar los avisos de atribucion de Segmenteverygrain y SAM 2.1 segun sus licencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; el paquete es reciente y carece de validacion por parte de la comunidad.
- La inferencia en navegador depende del soporte de ONNX Runtime Web y de las capacidades del navegador (WASM o WebGPU); el rendimiento puede variar mucho segun el dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/Geogabriel/SegmentEveryForam-onnx
- Repositorio SegmentEveryForam: https://github.com/Geogabriel/SegmentEveryForam
- Segmenteverygrain: https://github.com/zsylvester/segmenteverygrain
- SAM 2 (Meta AI): https://github.com/facebookresearch/sam2
- Modelo base SAM 2.1 Tiny: `facebook/sam2.1-hiera-tiny`
- Zenodo (concept DOI): https://doi.org/10.5281/zenodo.24554300
