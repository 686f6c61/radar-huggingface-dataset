# lasya29/ecosort-mask2former-fold0-onnx

## Resumen

EcoSort Mask2Former Swin-L (fold 0) es un modelo de segmentacion semantica de imagenes desarrollado por el usuario lasya29 y publicado en Hugging Face bajo licencia Apache 2.0. Su tarea es detectar residuo no organico (seco) dentro de fotografias de contenedores de residuo organico (humedo), un problema concreto de clasificacion en origen y control de calidad de residuos. El modelo distingue tres clases: fondo (0), organico (1) y no organico (2), y devuelve una mascara de probabilidades con la misma resolucion que la entrada.

La arquitectura subyacente es Mask2Former con backbone Swin-L, un transformer de segmentacion universal que formula la tarea como prediccion de mascaras y etiquetas mediante consultas aprendidas. El artefacto publicado es una exportacion ONNX cuantizada a INT8, pensada para ejecutarse en el navegador, con una unica pasada de 512x512 píxeles por imagen en el modo rapido. El modelo se entreno sobre el dataset TU Wien Smart Trash Can y se valido con un conjunto de test bloqueado de 67 fotografias.

El interes practico del modelo reside en su formato: un ONNX INT8 de aproximadamente 0,3 GB que puede desplegarse en cliente sin backend de GPU, lo que facilita integrar la deteccion de impropios en aplicaciones de campo, quioscos o dispositivos de borde. La model card reporta un mIoU del 94,74 % en modo rapido INT8, con un IoU de 89,25 % para la clase no organico, y cifras superiores para el modelo completo en PyTorch en modo preciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask2Former con backbone Swin-L (transformer de segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 512x512) |
| Tipos de cuantizacion | INT8 (artefacto ONNX publicado); el modelo original en PyTorch se distribuye en su precision nativa |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); el modelo completo en PyTorch referenciado en la model card no se detalla en formato |

## Arquitectura y entrenamiento

Mask2Former es un transformer de segmentacion que unifica segmentacion semantica, de instancias y panoptica mediante un conjunto de consultas de mascara que predicen directamente mascaras binarias y etiquetas de clase, evitando postprocesado heuristico como NMS. El backbone Swin-L aporta representaciones jerarquicas multiescala, y el decoder usa atencion enmascarada sobre las caracteristicas del backbone. La entrada esperada es `pixel_values` en float32 con forma [N, 3, 512, 512], normalizada en RGB con media y desviacion estandar de ImageNet, y la salida es `probs` en float32 con forma [N, 3, 512, 512].

El entrenamiento se realizo sobre el dataset TU Wien Smart Trash Can, con un esquema de validacion por folds (este artefacto corresponde al fold 0). La model card no detalla el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos, balanceo de clases o ajuste fino adicional. Tampoco se especifica el proceso de cuantizacion INT8 (calibracion, herramientas empleadas) mas alla de que el artefacto publicado es una exportacion ONNX INT8. La innovacion destacable es el propio empaquetado: un modelo de segmentacion de gama alta convertido a ONNX INT8 y orientado a inferencia en navegador, con un modo rapido de una sola pasada y un modo preciso con ventana deslizante y flip que solo esta disponible en PyTorch.

## Capacidades

- Segmentacion semantica de imagenes en tres clases: fondo, organico y no organico.
- Deteccion de residuo no organico (impropios) dentro de fotografias de contenedores de organico.
- Salida de probabilidades por pixel a resolucion 512x512, apta para umbralizar y generar mascaras.
- Inferencia en navegador mediante ONNX Runtime Web u otros runtimes ONNX en cliente, gracias a la exportacion INT8.
- Modo rapido (una pasada 512x512) y modo preciso (ventana deslizante con flip) descritos en la model card, este ultimo solo en la version PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- Capacidades multilingues: no aplica.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Control de calidad en contenedores de organico: el modelo segmenta la imagen de la boca o el interior del contenedor y marca las regiones de residuo no organico, permitiendo a un operario o a un sistema automatico decidir si el contenedor requiere intervencion. Su salida por pixel facilita localizar visualmente el impropio sobre la foto original.
- Aplicacion movil de inspeccion en campo: al ser un ONNX INT8 de 0,3 GB, puede ejecutarse en el navegador o en un dispositivo de borde sin GPU dedicada, de modo que el tecnico fotografia el contenedor y obtiene la mascara de impropios en el propio dispositivo, sin enviar imagenes a un servidor.
- Quiosco o pantalla interactiva de educacion ambiental: el modelo puede mostrar en tiempo real que partes de la imagen corresponden a residuo seco dentro del organico, como refuerzo formativo para el usuario.
- Prefiltrado en pipelines de recogida selectiva: integrado en un flujo de revision de imagenes capturadas por sensores en camiones o puntos limpios, el modelo descarta rapidamente imagenes sin impropios y prioriza las que requieren revision humana, reduciendo la carga de inspeccion manual.
- Auditoria y trazabilidad de campanas de reciclaje: la mascara de no organico por imagen permite generar metricas agregadas de contaminacion del contenedor de organico por ruta, barrio o franja horaria, utiles para informes municipales.
- Prototipado rapido de soluciones de vision en navegador: al ser un ONNX listo para ejecutar, sirve como base para demos y pruebas de concepto de segmentacion semantica en web sin infraestructura de servidor, y como punto de partida para ajustar el modelo a otros flujos de residuos.
- Investigacion en segmentacion aplicada a residuos: el artefacto y las metricas reportadas (mIoU 94,74 % en INT8, 96,41 % en PyTorch) permiten reproducir y comparar variantes de cuantizacion o de backbone en el mismo dataset.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card y se refieren al conjunto de test bloqueado de 67 fotografias del dataset TU Wien Smart Trash Can. No se han publicado resultados de benchmarks estandar (COCO, ADE20K, etc.) en la informacion disponible.

| Configuracion | Precision | Modo | mIoU | IoU clase no organico |
|---|---|---|---|---|
| ONNX INT8 (artefacto publicado) | INT8 | Rapido (una pasada 512x512) | 94,74 % | 89,25 % |
| Modelo completo PyTorch | Nativa | Preciso (ventana deslizante + flip) | 96,41 % | 92,75 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano del repositorio es de 0,3 GB, lo que da una cota superior aproximada del peso del artefacto ONNX INT8; la memoria de trabajo en runtime dependera del backend y de la resolucion de entrada.
- GPU recomendadas: al ser un modelo orientado a navegador y a inferencia en cliente, no requiere GPU de datacenter. Puede ejecutarse en CPU y en GPUs de consumo; para lotes grandes en servidor, una RTX 4090 o una A100 acelerarian el throughput, pero no son requisitos.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna con suficiente memoria para el runtime ONNX; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), y en servidor cualquier runtime compatible con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la familia Mask2Former con backbone Swin-L es la misma arquitectura base que emplean otras implementaciones de segmentacion semantica publicadas en Hugging Face, pero no se han facilitado metricas de terceros para contrastar en el mismo dataset.

| Modelo | Parametros | Contexto/entrada | mIoU (dataset propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoSort Mask2Former Swin-L fold 0 (INT8 ONNX) | no disponible | 512x512 | 94,74 % (INT8, modo rapido) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entreno y evaluo exclusivamente con fotografias de contenedores; la model card indica explicitamente que no se ha probado en fotografias de cintas transportadoras, por lo que su generalizacion a otros entornos de captura es incierta.
- El conjunto de test es pequeno (67 imagenes), lo que limita la robustez estadistica de las metricas reportadas y aumenta el riesgo de sobreajuste a las condiciones del dataset TU Wien.
- El modo preciso (ventana deslizante + flip) solo esta disponible en la version PyTorch; el artefacto ONNX INT8 publicado usa el modo rapido, con menor mIoU y menor IoU de la clase no organico.
- La cuantizacion INT8 puede degradar la calibracion de las probabilidades por pixel; conviene validar el umbral de decision en el dominio de despliegue antes de produccion.
- No se documentan sesgos conocidos, composicion del dataset ni posibles desequilibrios de clase; la clase no organico es la minoria en el escenario de uso, lo que puede afectar a la sensibilidad en imagenes con poco impropio.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de falsos positivos y falsos negativos en la segmentacion, especialmente con residuos translucidos, reflectantes o de color similar al organico.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte; conviene revisar las condiciones del dataset TU Wien Smart Trash Can si se redistribuye el modelo o se reentrena.
- El modelo no procesa lenguaje, por lo que no admite instrucciones en texto ni integracion directa en pipelines de agentes conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lasya29/ecosort-mask2former-fold0-onnx
- Dataset TU Wien Smart Trash Can: no disponible en la informacion proporcionada
- Paper de Mask2Former: no disponible en la informacion proporcionada
- Repositorio o demo del autor: no disponible en la informacion proporcionada
