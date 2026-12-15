# mobilint/tf_efficientdet_d6

## Resumen

`tf_efficientdet_d6` es un modelo de deteccion de objetos de la familia EfficientDet-D6, publicado por Mobilint en su formato propietario MXQv7 para su plataforma de aceleracion ARIES-RB. El modelo original deriva de la implementacion de Ross Wightman (`rwightman/efficientdet-pytorch`), que a su vez reproduce la arquitectura EfficientDet-D6 de Google Brain con backbone EfficientNet-B6 y un modulo de fusion bidireccional de caracteristicas (BiFPN).

El repositorio no contiene pesos en safetensors ni GGUF, sino un artefacto compilado de 90.336.047 bytes (aproximadamente 86 MiB) empaquetado como MXQv7, pensado para ejecutarse sobre el hardware de Mobilint. Se evalua sobre COCO val2017 completo (5000 imagenes) con un mAP@[0.5:0.95] de 0,51262, lo que supone una retencion del 98,60 % respecto al modelo de referencia tras la compilacion.

Su relevancia es acotada: no es un modelo de proposito general ni un LLM, sino un artefacto de despliegue para inferencia de deteccion de objetos en un acelerador concreto. Resulta util para desarrolladores que ya trabajan con el toolchain de Mobilint y necesitan un detector con precision COCO alta y modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-D6 (backbone EfficientNet-B6 + BiFPN, detector de cajas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no textual) |
| Tipos de cuantizacion | no disponible (artefacto compilado MXQv7; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado, 90.336.047 bytes) |

## Arquitectura y entrenamiento

EfficientDet-D6 combina un backbone EfficientNet-B6 con una red de fusion de caracteristicas bidireccional (BiFPN) y cabezas de prediccion de clase y caja compartidas entre niveles de la piramide. El modelo original se entrena sobre COCO con augmentacion de datos y, en la version de referencia de `efficientdet-pytorch`, emplea pesos preentrenados de EfficientNet con ajuste fino end-to-end.

La model card no detalla el proceso de entrenamiento propio de Mobilint: no se indica numero de tokens, composicion del dataset, ni si hubo tecnicas de ajuste adicionales. Lo que si se documenta es el proceso de compilacion y verificacion: el modelo se convierte a MXQv7 mediante un toolchain con hash `2ce0bc8a4676` y se evalua en la release check 1.5.1 (run `20261205T091501Z-19c10ef0`). El artefacto soporta cuatro esquemas de inferencia (`single`, `multi`, `global4`, `global8`), que presumiblemente controlan el paralelismo o el reparto de trabajo entre los nucleos del acelerador ARIES-RB, aunque la model card no describe su semantica.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y etiquetas de clase (formato COCO).
- Inferencia compilada para el acelerador ARIES-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Evaluacion verificada sobre COCO val2017 con protocolo `coco/coco-bbox-map@1`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes.
- No tiene capacidades multilingues ni de vision-lenguaje: es un detector puro.
- No dispone de thinking mode, audio ni otras modalidades.

## Casos de uso

- Deteccion de objetos en pipelines de vision industrial sobre hardware ARIES-RB: el modelo se integra en el toolchain de Mobilint y ejecuta inferencia con los modos `single` o `multi` segun el reparto de carga entre nucleos.
- Vigilancia y analitica de video: con un mAP de 0,51262 en COCO, es adecuado para contar personas o vehiculos en streams donde la precision importa mas que la latencia minima.
- Sistemas de control de calidad en linea de produccion: deteccion de defectos o piezas fuera de posicion en imagenes capturadas por camaras industriales, aprovechando la licencia Apache-2.0 para uso comercial.
- Preprocesado para pipelines de reconocimiento: el detector localiza regiones de interes que alimentan etapas posteriores de clasificacion o lectura.
- Investigacion en eficiencia de compilacion: el repositorio publica el SHA-256, el toolchain y la retencion de precision (98,60 %), lo que permite reproducir y auditar el proceso de cuantizacion/compilacion.
- Benchmarking interno de aceleradores: sirve como referencia de precision COCO para comparar el rendimiento de ARIES-RB frente a otras plataformas con el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP@[0.5:0.95] | 0,51262 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T091501Z-19c10ef0` |
| Retencion de mAP@[0.5:0.95] | 98,60 % | COCO val2017 | Respecto al modelo de referencia antes de compilar |
| SHA-256 del artefacto | `caedc14094572e2122c00d282c0419a08843900b0609146d597b6c02b6858f02` | — | 90.336.047 bytes |

No se han publicado resultados de benchmarks adicionales (mAP@0.5, mAP@0.75, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto compilado MXQv7 esta pensado para ejecutarse en el acelerador ARIES-RB de Mobilint, no en GPU generica.
- GPU recomendadas: no aplica; el formato MXQv7 no es compatible con CUDA ni con runtime estandar de PyTorch/ONNX.
- Cabe en consumer GPU: no disponible; no hay indicacion de soporte para GPU de consumo.
- Opciones de despliegue: exclusivamente el toolchain y runtime de Mobilint (libreria `mobilint`), con los modos `single`, `multi`, `global4` y `global8`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tf_efficientdet_d6 (Mobilint) | no disponible | no aplica | 0,51262 (val2017) | Apache-2.0 | MXQv7 en HF, runtime ARIES-RB |
| EfficientDet-D6 (original, rwightman) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | PyTorch en GitHub |
| EfficientDet-D7 (original) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | PyTorch en GitHub |

La comparativa se limita a variantes de la misma familia porque la model card no aporta datos de modelos alternativos. No se dispone de cifras de parametros ni de mAP para las variantes originales en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto solo es ejecutable en el runtime de Mobilint para ARIES-RB; no es portable a GPU, CPU ni a frameworks estandar como ONNX Runtime o TensorRT.
- La model card no documenta sesgos del detector, clases soportadas ni umbrales de confianza recomendados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos propio de cualquier detector entrenado en COCO.
- El modelo esta entrenado sobre las 80 clases de COCO; no detecta categorias fuera de ese conjunto.
- La licencia Apache-2.0 permite uso comercial, pero el uso practico queda condicionado por la disponibilidad del hardware ARIES-RB y del toolchain propietario de Mobilint.
- No se especifica el proceso de cuantizacion ni el impacto por clase de la compilacion a MXQv7; solo se publica la retencion agregada de mAP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_d6
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_d6
- Implementacion de referencia de EfficientDet en PyTorch: https://github.com/rwightman/efficientdet-pytorch.git
