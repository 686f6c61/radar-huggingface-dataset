# anan19990108/yolo26m-cls-int8

## Resumen

YOLO26m-cls-int8 es un paquete de modelos de clasificacion de imagenes derivado del checkpoint oficial YOLO26m de Ultralytics, cuantizado a INT8 y exportado a tres formatos de ejecucion: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm. El modelo clasifica recortes RGB de 224x224 en las 1.000 clases de ImageNet y esta pensado para despliegue en dispositivos con aceleradores Qualcomm (SoC ID 603, AArch64 Linux con QAIRT 2.47.0), aunque tambien funciona en CPU mediante ONNX Runtime y LiteRT.

El paquete lo publica el usuario anan19990108 y no es un modelo entrenado desde cero: es una cuantizacion post-entrenamiento (PTQ) del checkpoint base Ultralytics/YOLO26, con transformaciones de grafo documentadas en el repositorio. Su relevancia practica reside en que ofrece artefactos listos para produccion en edge (11,46 MiB en ONNX y TFLite, 11,36 MiB el contexto HTP) con perdidas de precision inferiores a un punto porcentual respecto a FP32 en las tres distribuciones de evaluacion reportadas.

El modelo esta bajo licencia AGPL-3.0, lo que condiciona su uso comercial en productos propietarios. No dispone de idiomas ni de capacidades de generacion de texto: es exclusivamente un clasificador de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificacion (familia YOLO26, variante cls), cuantizada a INT8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones en 8 bits, bias y acumulacion en INT32) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (context.bin) |

## Arquitectura y entrenamiento

La arquitectura corresponde al checkpoint oficial de clasificacion YOLO26m de Ultralytics, una red convolucional disenada para clasificar recortes de 224x224 en 1.000 clases de ImageNet. Sobre ese checkpoint se aplica una cuantizacion post-entrenamiento a INT8 con una receta de calibracion determinista documentada en el repositorio (`examples/rebuild/README.md`). Los pesos y las activaciones neuronales se ejecutan en 8 bits sobre el HTP de Qualcomm, mientras que el preprocesado JPEG y el ranking de salida se ejecutan en el host.

Las transformaciones de grafo aplicadas al modelo (incluida una codificacion de atencion soportada necesaria para el despliegue) estan descritas en el ejemplo de reconstruccion del autor. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento del checkpoint base, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino adicionales. El autor indica que el solapamiento con el conjunto de entrenamiento de ImageNet es desconocido.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet a partir de recortes RGB de 224x224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate y contexto QNN nativo sobre HTP.
- Ejecucion en CPU mediante los ejemplos Python incluidos (ONNX y TFLite).
- Salida con las cinco etiquetas y probabilidades de mayor puntuacion en el ejemplo de referencia.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de entrada de audio o video.

## Casos de uso

- Clasificacion en dispositivos edge con SoC Qualcomm: el contexto HTP compilado (11,36 MiB) permite ejecutar inferencia INT8 en el acelerador neural con latencias p95 por debajo de 3 ms por imagen en el entorno medido (JPEG a top-5), adecuado para camaras inteligentes y wearables.
- Filtrado rapido de imagenes en pipelines de datos: con 66,07% top-1 en ImageNetV2 MatchedFrequency, el modelo sirve para etiquetado preliminar o descarte de imagenes no relevantes antes de un modelo mayor.
- Aplicaciones moviles Android con LiteRT: el artefacto TFLite de 11,46 MiB se integra con el delegado QNN y ofrece la latencia mas baja medida (0,997 ms p95), util para clasificacion en tiempo real en camaras de movil.
- Servicios de moderacion o categorizacion de contenido visual: la ventana de inferencia inferior a 2 ms en ONNX QNN EP permite procesar lotes grandes de imagenes por segundo en servidores con aceleradores Qualcomm.
- Prototipado y validacion de cuantizacion: el paquete incluye recetas de calibracion, hashes de artefactos y resultados de evaluacion, lo que lo convierte en referencia reproducible para comparar tecnicas de PTQ en clasificadores convolucionales.
- Clasificacion en entornos Linux AArch64 sin GPU dedicada: los ejemplos Python con ONNX Runtime y TFLite funcionan en CPU, lo que permite desplegar en placas ARM de bajo coste.

## Benchmarks y rendimiento

Precision top-1 / top-5 sobre recortes RGB identicos, 1.000 clases:

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,07% / 86,49% | 66,00% / 85,52% | 66,07% / 85,56% | 66,00% / 85,52% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,30% / 92,85% | 74,45% / 92,13% | 74,24% / 92,00% | 74,45% / 92,13% |
| ImageNetV2 TopImages (confirmacion disjunta) | 3869 | 83,28% / 97,05% | 83,23% / 96,41% | 83,35% / 96,43% | 83,23% / 96,41% |

Latencia en Linux (JPEG a top-5, p95, mediana de cuatro mediciones, 500 imagenes por ejecucion):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 1,274 ms | 1,437 ms | 11,34% |
| TFLite QNN delegate | 0,997 ms | 1,084 ms | 8,10% |
| QNN nativo | 2,646 ms | 2,986 ms | 11,40% |

El autor advierte de que estas no son las cifras oficiales de validacion de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido. Las mediciones de potencia, temperatura y memoria no estan disponibles.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; los artefactos pesan 11,46 MiB (ONNX y TFLite) y 11,36 MiB (context.bin), por lo que la huella en memoria es reducida.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta orientado a aceleradores Qualcomm HTP (SoC ID 603, QAIRT 2.47.0) sobre Linux AArch64.
- Compatibilidad con GPU de consumo: no disponible; el paquete no documenta ejecucion en CUDA ni en GPUs de escritorio.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate, QNN nativo sobre HTP y ejecucion en CPU mediante los ejemplos Python.
- Latencia y throughput: p95 de 0,997 ms (TFLite QNN), 1,274 ms (ONNX QNN EP) y 2,646 ms (QNN nativo) por imagen en el entorno medido; throughput no reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Precision reportada |
|---|---|---|---|---|---|
| YOLO26m-cls-int8 (este) | no disponible | 224x224 RGB | AGPL-3.0 | ONNX, TFLite, QNN | 66,07% top-1 en ImageNetV2 MatchedFrequency |
| Ultralytics/YOLO26 (checkpoint base) | no disponible | 224x224 RGB | AGPL-3.0 | PyTorch (.pt) | no disponible en la informacion proporcionada |
| Otras variantes YOLO26 cls | no disponible | 224x224 RGB | AGPL-3.0 | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos propietarios requiere cumplir las obligaciones de la licencia o negociar una licencia con Ultralytics.
- Las cifras de precision corresponden a ImageNetV2 y subconjuntos disjuntos, no a la validacion oficial de ImageNet; el solapamiento con el entrenamiento es desconocido.
- Modelo exclusivamente de vision: no procesa texto, audio ni video, y no tiene capacidades linguisticas.
- La cuantizacion INT8 introduce perdidas de hasta aproximadamente un punto porcentual en top-5 respecto a FP32 segun las tablas del autor.
- El contexto nativo QNN esta compilado para un SoC y version de QAIRT concretos (SoC ID 603, QAIRT 2.47.0, Linux AArch64); no es portable a otros aceleradores sin recompilacion.
- No se han publicado mediciones de potencia, temperatura ni memoria.
- El repositorio figura con 0,0 GB y 0 likes; la adopcion y el soporte de la comunidad son minimos.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo26m-cls-int8
- Checkpoint base oficial: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Ejemplo de reconstruccion y receta de calibracion: examples/rebuild/README.md (incluido en el repositorio)
- Resultados de evaluacion detallados: evaluation/results.json (incluido en el repositorio)
