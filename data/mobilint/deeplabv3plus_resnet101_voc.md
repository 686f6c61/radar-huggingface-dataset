# mobilint/deeplabv3plus_resnet101_voc

## Resumen

`mobilint/deeplabv3plus_resnet101_voc` es un modelo de segmentacion semantica de imagenes basado en la arquitectura DeepLabV3+ con backbone ResNet-101, publicado por Mobilint. El modelo original procede del repositorio `VainF/DeepLabV3Plus-Pytorch` y ha sido convertido y empaquetado en formato ONNX/MXQ para su despliegue sobre el acelerador ARIES-RB de Mobilint. Resuelve la tarea de segmentacion semantica densa sobre las 21 clases del dataset Pascal VOC 2012.

El paquete incluye el artefacto compilado `aries-rb/` en formato MXQv7 (80.634.910 bytes) y una verificacion de release (version 1.5.1, run `20261205T091501Z-cf95a032`) que reporta un mIoU de 0,78179 sobre 1449 muestras de validacion de Pascal VOC 2012, con una retencion del 99,86 % respecto al modelo de referencia. Su relevancia radica en que proporciona un artefacto listo para inferencia en hardware dedicado con metricas reproducibles y hashes verificables.

Se distribuye bajo licencia MIT. El repositorio ocupa aproximadamente 0,1 GB y no declara idiomas soportados (no aplica, al ser un modelo de vision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con backbone ResNet-101 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen con crop 513 en evaluacion) |
| Tipos de cuantizacion | no disponible (artefacto compilado en formato MXQv7) |
| Idiomas soportados | no disponible (modelo de segmentacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | ONNX y MXQv7 (artefacto compilado para ARIES-RB) |

## Arquitectura y entrenamiento

DeepLabV3+ es una red de segmentacion semantica que combina un codificador (backbone ResNet-101) con un modulo ASPP (Atrous Spatial Pyramid Pooling) para capturar contexto multi-escala, y un decodificador ligero que fusiona caracteristicas de bajo y alto nivel para refinar los bordes de la segmentacion. El modelo esta entrenado sobre Pascal VOC 2012 con 21 clases.

La informacion disponible no detalla el numero de tokens ni el proceso de entrenamiento del modelo original (se remite al repositorio fuente `VainF/DeepLabV3Plus-Pytorch`). Lo que si se documenta es el proceso de compilacion y verificacion de Mobilint: el artefacto MXQv7 admite los modos de ejecucion `single`, `multi`, `global4` y `global8` sobre el core ARIES-RB, y la evaluacion se realizo con el protocolo `pascal-voc2012/voc2012-crop513-miou@1` sobre el conjunto de validacion completo (1449 muestras).

## Capacidades

- Segmentacion semantica densa de imagenes con 21 clases de Pascal VOC 2012.
- Inferencia sobre el acelerador ARIES-RB de Mobilint en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- Exportacion en ONNX y compilacion a MXQv7 para despliegue en hardware dedicado.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion de escenas en sistemas de vision embebida: el modelo clasifica cada pixel en una de las 21 clases VOC, adecuado para pipelines de percepcion en dispositivos con acelerador ARIES-RB.
- Preprocesado para analisis de imagenes en produccion: separar objetos (personas, vehiculos, mobiliario, etc.) antes de etapas posteriores de deteccion o seguimiento.
- Vehiculos autonomos y robotica: segmentacion de carretera, peatones y vehiculos como modulo de percepcion, con mIoU de 0,78179 sobre VOC 2012.
- Edicion y retoque de imagen asistido: generacion de mascaras por clase para recorte o reemplazo de fondo.
- Control de calidad industrial: segmentacion de regiones de interes en inspeccion visual, aprovechando la inferencia compilada en MXQv7.
- Investigacion en vision por computador: linea base reproducible (hash SHA-256 y run de release documentados) para comparar tecnicas de segmentacion o de compilacion en hardware dedicado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| mIoU | 0,78179 | Pascal VOC 2012 (val) | 1449 |
| Retencion de mIoU | 99,86 % | Pascal VOC 2012 (val) | 1449 |

Datos de la verificacion de release 1.5.1 (run `20261205T091501Z-cf95a032`, toolchain `2ce0bc8a4676`). No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador ARIES-RB de Mobilint (artefacto compilado MXQv7).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el artefacto esta orientado a ARIES-RB, no a GPU generica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime de Mobilint (`library_name: mobilint`) con los modos `single`, `multi`, `global4` y `global8`; el modelo tambien se distribuye en ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/deeplabv3plus_resnet101_voc | DeepLabV3+ / ResNet-101 | no disponible | no aplica | mIoU 0,78179 (VOC 2012) | MIT | Hugging Face, ONNX/MXQv7 |
| DeepLabV3+ ResNet-101 (VainF/DeepLabV3Plus-Pytorch) | DeepLabV3+ / ResNet-101 | no disponible | no aplica | no disponible en la informacion | MIT (segun repo fuente) | GitHub |
| Otras variantes DeepLabV3+ | DeepLabV3+ | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en segmentacion semantica; no sirve para tareas de texto, razonamiento o generacion.
- Entrenado sobre Pascal VOC 2012 (21 clases); su rendimiento fuera de ese dominio de clases no esta documentado.
- El artefacto MXQv7 esta compilado para el acelerador ARIES-RB; su portabilidad a otro hardware no esta garantizada.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de segmentaciones erroneas en imagenes fuera de distribucion.
- No se documentan sesgos especificos ni limitaciones de idioma (no aplica).
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del repositorio fuente y del runtime de Mobilint.
- El modelo no declara parametros totales ni detalles de cuantizacion, lo que dificulta estimar requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3plus_resnet101_voc
- Repositorio fuente: https://github.com/VainF/DeepLabV3Plus-Pytorch
- Carpeta de archivo del modelo: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3plus_resnet101_voc
