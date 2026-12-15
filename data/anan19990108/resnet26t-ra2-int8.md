# anan19990108/resnet26t-ra2-int8

## Resumen

ResNet26t-ra2 INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/resnet26t.ra2_in1k, publicada por el usuario anan19990108. Clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm. La cuantización emplea pesos y activaciones de 8 bits (W8A8) y el propio modelo incorpora la normalización, de modo que la entrada son bytes RGB sin procesar.

El interés de esta ficha radica en su orientación a despliegue en el borde: los tres artefactos pesan entre 15,51 y 15,70 MiB, lo que permite ejecutar clasificación de imágenes en dispositivos con recursos muy limitados. El autor publica mediciones de precisión frente al modelo FP32 en tres particiones de ImageNetV2 y de latencia en un SoC QCS8550, con reducciones de p95 de entre el 18,9 % y el 22,9 % respecto a una referencia reconstruida con la configuración por defecto de Qualcomm AI Hub.

Se trata de un artefacto de cuantización, no de un modelo entrenado desde cero: hereda la arquitectura y los pesos del checkpoint original de timm y solo añade el pipeline de cuantización y los formatos de exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet26t con entrenamiento RA2 (timm/resnet26t.ra2_in1k) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite y contexto QNN (context.bin) |

## Arquitectura y entrenamiento

El modelo base es un ResNet26t, una variante de ResNet con capas bottleneck y un número reducido de bloques, entrenado con el esquema de receta RA2 de timm sobre ImageNet-1k (1.000 clases). El autor no documenta el número de parámetros ni los detalles del dataset de entrenamiento original; esa información corresponde al checkpoint de timm referenciado.

La aportación de esta publicación es la cuantización: se generan tres artefactos independientes con pesos y activaciones de 8 bits, calibrados con un conjunto de 400 imágenes según la configuración por defecto W8A8 de Qualcomm AI Hub. El modelo integra la normalización en el grafo, acepta bytes RGB sin procesar (formato NCHW para ONNX y nativo, NHWC con signo para TFLite) y devuelve las cinco clases más probables con etiquetas y probabilidades cuantizadas. No se documenta ningún proceso de ajuste fino, destilación ni entrenamiento adicional tras la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224.
- Inferencia con entrada en bytes RGB sin preprocesado externo (normalización incluida en el modelo).
- Ejecución en CPU mediante ONNX Runtime y LiteRT, y en acelerador HTP de Qualcomm mediante QNN.
- Salida con Top-5 de identificadores de clase, etiquetas y probabilidades cuantizadas.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni agentes.
- No dispone de capacidades multilingües ni de modo de razonamiento.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el artefacto TFLite de 15,70 MiB se ejecuta con el delegado QNN en SoCs Qualcomm, lo que permite etiquetar fotos en local sin conexión y con latencias p95 en torno a 1 ms en QCS8550.
- Sistemas de visión industrial en Linux aarch64: el contexto nativo QNN (15,51 MiB) se integra con qnn-net-run y las librerías HTP para inspección de piezas en cadenas de producción con requisitos de latencia estrictos.
- Filtrado y moderación de contenido en servidores: el formato ONNX sobre ONNX Runtime en CPU permite descartar o etiquetar imágenes de forma masiva antes de pasarlas a modelos más costosos.
- Prototipado rápido de pipelines de visión: al incluir la normalización y aceptar bytes RGB, se elimina el preprocesado manual y se reduce el código necesario para integrar el clasificador en una aplicación.
- Clasificación previa en sistemas de recuperación de imágenes: usar el Top-5 como etiqueta auxiliar para indexar o enrutar consultas en un motor de búsqueda visual.
- Evaluación comparativa de cuantización: los datos publicados de precisión y latencia frente a FP32 y a una referencia W8A8 permiten usar el modelo como caso de estudio reproducible en proyectos de optimización de inferencia.
- Detección de objetos en dos etapas: emplear el clasificador como segunda etapa sobre regiones propuestas por un detector ligero, aprovechando su bajo coste computacional.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, comparación con el modelo FP32):

| Partición | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 64,24 % / 84,59 % | 64,00 % / 84,48 % | 64,00 % / 84,48 % | 64,00 % / 84,48 % |
| disjoint | 3.902 | 72,40 % / 91,88 % | 72,32 % / 91,44 % | 72,32 % / 91,44 % | 72,32 % / 91,44 % |
| topimages-confirm | 3.869 | 81,99 % / 96,15 % | 82,14 % / 96,28 % | 82,14 % / 96,28 % | 82,14 % / 96,28 % |

La pérdida relativa de cada ruta cuantizada es inferior a 1 punto porcentual. No se midió la validación completa de ImageNet-1k.

Latencia en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), p95 en milisegundos, extremo a extremo incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5, con 500 imágenes y 10 calentamientos por ejecución:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,511 | 1,165 | 22,9 % |
| tflite | 1,304 | 1,058 | 18,9 % |
| nativo | 2,977 | 2,343 | 21,3 % |

La referencia se reconstruyó a partir del mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para inferencia en CPU y en aceleradores integrados, con artefactos de en torno a 15,5 MiB.
- GPU recomendadas: no se documentan; los formatos soportados son CPU (ONNX Runtime, LiteRT) y el HTP de Qualcomm (QCS8550).
- Cabe en cualquier dispositivo con memoria suficiente para ~16 MiB de pesos más el runtime; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT con delegado QNN, y ejecución nativa con qnn-net-run y las librerías HTP (libQnnHtp.so y librerías DSP asociadas).
- Latencia y throughput estimados: p95 de 1,058 ms (TFLite), 1,165 ms (ONNX) y 2,343 ms (nativo) en QCS8550 HTP; el resto de plataformas no está medido.
- Entorno de referencia: Python 3.12 sobre Linux para los ejemplos; el paquete nativo requiere Linux aarch64 y QAIRT 2.47.0.260601114230.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet26t-ra2 INT8 (este) | no disponible | 224x224 RGB | 64,00 % Top-1 en ImageNetV2 mf | Apache-2.0 | ONNX, TFLite, QNN |
| timm/resnet26t.ra2_in1k (FP32) | no disponible | 224x224 RGB | 64,24 % Top-1 en ImageNetV2 mf | Apache-2.0 | safetensors |
| Referencia W8A8 de Qualcomm AI Hub | no disponible | 224x224 RGB | comprobada en 500 imágenes de diagnóstico | no disponible | no publicada |

No se dispone de datos de otros clasificadores cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet; no es un modelo generativo ni de propósito general.
- No se ha medido la validación completa de ImageNet-1k; las cifras de precisión provienen de tres particiones de ImageNetV2 y el solapamiento con el entrenamiento original es desconocido.
- El preprocesado usado en las mediciones difiere del de los benchmarks del editor y del paper original, por lo que las cifras no son directamente comparables con las publicadas para el modelo base.
- La latencia solo está medida en QCS8550 HTP; el rendimiento en otras plataformas no está documentado.
- La comparación de latencia se hace frente a una referencia reconstruida por el autor, no frente a un modelo publicado por Qualcomm.
- El despliegue nativo requiere librerías de runtime y DSP de Qualcomm suministradas aparte, con versiones concretas de QAIRT.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas de WordNet tienen su propia licencia recogida en THIRD_PARTY_LICENSES.txt.
- No se documentan sesgos ni riesgos de alucinación propios de un clasificador, pero la cuantización introduce una pérdida de precisión de hasta 1 punto porcentual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet26t-ra2-int8
- Modelo base: https://huggingface.co/timm/resnet26t.ra2_in1k
- Checkpoint original: https://huggingface.co/timm/resnet26t.ra2_in1k/resolve/3dbfc891fe1d40740d8d5586227bd64c3664383c/model.safetensors
- README del modelo base: https://huggingface.co/timm/resnet26t.ra2_in1k/blob/3dbfc891fe1d40740d8d5586227bd64c3664383c/README.md
- ONNX: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- TFLite: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- Contexto QNN: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
