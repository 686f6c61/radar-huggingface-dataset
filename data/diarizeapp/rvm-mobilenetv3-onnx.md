# diarizeapp/rvm-mobilenetv3-onnx

## Resumen

RVM MobileNetV3 ONNX es una exportación a formato ONNX del modelo Robust Video Matting (RVM) de PeterL1n, orientada a la eliminación de fondo en tiempo real para retratos y vídeo. El modelo original emplea una arquitectura recurrente que propaga información temporal entre fotogramas, lo que permite obtener máscaras alfa (alpha matting) suaves y estables sin necesidad de un chroma key ni de un fondo verde. Esta versión concreta la mantiene el usuario diarizeapp para su integración en la herramienta `diarize`, con resolución automática de variantes según el hardware disponible.

El paquete incluye dos grafos ONNX: una variante en fp16 pensada para CUDA y DirectML, y una variante en fp32 para CPU con instrucciones SIMD. Existe además un repositorio complementario con una exportación para NPU (QNN). El modelo se distribuye bajo licencia GPL-3.0, lo que condiciona su uso en productos propietarios.

La relevancia de esta ficha radica en que ofrece un pipeline de matting listo para producción en formato ONNX, ejecutable con onnxruntime en múltiples backends, y con un tamaño contenido (MobileNetV3 como encoder) que lo hace apto para inferencia en tiempo real en hardware de consumo. No obstante, la información pública disponible sobre esta exportación concreta es muy limitada: no hay descargas, no hay benchmarks publicados y el repositorio figura con tamaño 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MobileNetV3 con decoder recurrente (RVM, Robust Video Matting) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 y fp32 (grafos ONNX preexportados); no se documentan otras |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo subyacente, Robust Video Matting, combina un encoder convolucional MobileNetV3 con un decoder recurrente que mantiene un estado oculto entre fotogramas. Esta recurrencia permite que la máscara alfa de cada fotograma se beneficie de la información de los anteriores, reduciendo el parpadeo y las inconsistencias temporales típicas del matting por fotograma independiente. El resultado es una matting de vídeo con bordes suaves (incluido pelo y detalles finos) y con un coste computacional moderado gracias al backbone ligero.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes procesadas, ni sobre si se aplicaron técnicas de refinamiento posteriores en esta exportación concreta. La model card únicamente documenta la procedencia (exportación desde PeterL1n/RobustVideoMatting) y los artefactos incluidos. La innovación técnica destacable es la propia naturaleza recurrente del matting y la disponibilidad de grafos ONNX listos para ejecución en CUDA, DirectML, CPU SIMD y NPU (este último en repositorio aparte).

## Capacidades

- Generación de máscaras alfa (alpha matting) para separar primer plano de fondo en imágenes y vídeo.
- Eliminación de fondo en tiempo real para retratos y videollamadas.
- Procesamiento recurrente de secuencias de vídeo, con propagación temporal del estado entre fotogramas.
- Ejecución multiplataforma mediante onnxruntime: CUDA, DirectML, CPU SIMD y NPU (variante QNN).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente visual.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general (solo matting) ni audio.

## Casos de uso

- Videollamadas y conferencias con sustitución de fondo: el modelo genera la máscara alfa por fotograma y permite componer al usuario sobre un fondo virtual, con la ventaja de que la recurrencia evita parpadeos entre fotogramas consecutivos.
- Herramientas de edición de vídeo y postproducción: se puede usar para extraer un recorte limpio del sujeto (incluido pelo) y aplicarlo sobre nuevas capas, aprovechando la variante fp16 en GPU para acelerar el renderizado.
- Aplicaciones móviles o de escritorio de retoque fotográfico: la variante fp32 para CPU SIMD permite ejecutar el matting sin GPU dedicada, lo que facilita el despliegue en equipos de gama media.
- Creación de contenido para streaming: integración en pipelines de captura en directo donde se necesita baja latencia y estabilidad temporal, con backend DirectML en Windows o CUDA en Linux/Windows.
- Procesamiento por lotes de vídeo en servidores: la exportación ONNX permite orquestar la inferencia con onnxruntime en contenedores, escalando horizontalmente según la carga.
- Integración en la herramienta `diarize`: el repositorio está mantenido por diarizeapp para la resolución automática de modelos según el hardware, por lo que encaja como componente de un pipeline mayor de procesamiento de medios.
- Prototipado rápido en investigación: al ser un grafo ONNX autocontenido, se puede cargar en Python con onnxruntime y evaluar el matting sin depender del framework original de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un backbone MobileNetV3 con decoder recurrente, la huella es moderada, pero no se documentan cifras concretas.
- GPU recomendadas: la model card menciona CUDA y DirectML para la variante fp16, sin especificar modelos de GPU concretos.
- ¿Cabe en GPU de consumo? No se confirma en la documentación; el uso de MobileNetV3 sugiere que sí es viable en GPUs de consumo, pero es una inferencia no verificada.
- Opciones de despliegue: onnxruntime (CUDA, DirectML, CPU SIMD) y, mediante el repositorio complementario, backend QNN para NPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/rvm-mobilenetv3-onnx | no disponible | no aplica | no disponible | GPL-3.0 | Hugging Face (ONNX) |
| PeterL1n/RobustVideoMatting (original) | no disponible | no aplica | no disponible en esta ficha | GPL-3.0 (según modelo base) | Hugging Face / repositorio del autor |
| diarizeapp/rvm-mobilenetv3-onnx-qnn | no disponible | no aplica | no disponible | no disponible | Hugging Face (ONNX QNN) |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de matting como MODNet o BackgroundMattingV2; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones de copyleft: el uso en productos propietarios o distribuidos sin liberar el código puede ser problemático; conviene revisar la compatibilidad antes de integrarlo comercialmente.
- No hay benchmarks publicados para esta exportación, por lo que el rendimiento real en distintos hardware es incierto.
- El repositorio figura con 0 descargas y tamaño 0.0 GB, lo que sugiere que los artefactos pueden no estar disponibles o que la métrica no refleja el contenido real; verificar antes de depender de él en producción.
- Riesgo de artefactos en bordes con fondos complejos o con movimiento rápido del sujeto, inherente al matting recurrente.
- No es un modelo de texto ni multilingüe; no debe evaluarse con métricas de NLP.
- La información sobre sesgos, dataset de entrenamiento y condiciones de uso no está documentada en la model card.
- Al ser una exportación de terceros, puede haber divergencias numéricas respecto al modelo original en PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/rvm-mobilenetv3-onnx
- Modelo base: https://huggingface.co/PeterL1n/RobustVideoMatting
- Repositorio NPU complementario: https://huggingface.co/diarizeapp/rvm-mobilenetv3-onnx-qnn
- Perfil del autor: https://huggingface.co/diarizeapp
