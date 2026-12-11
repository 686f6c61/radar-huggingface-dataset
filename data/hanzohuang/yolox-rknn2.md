# HanzoHuang/YOLOX-RKNN2

## Resumen

YOLOX-RKNN2 es un repositorio de artefactos compilados que contiene conversiones del detector de objetos YOLOX Nano al formato RKNN2, el formato propietario de Rockchip para sus NPU integradas. Lo publica el usuario HanzoHuang en Hugging Face y no es un modelo entrenado desde cero, sino un paquete de despliegue: incluye el checkpoint original de YOLOX Nano, su exportación a ONNX y la compilación posterior con RKNN Toolkit2 para las plataformas Rockchip RK3576 y RK3588, en variantes FP16 e INT8.

El problema que resuelve es concreto: llevar un detector ligero de la familia YOLOX a las NPU de Rockchip sin que el desarrollador tenga que reproducir la cadena de conversión (PyTorch a ONNX a RKNN). El repositorio organiza los binarios por versión de toolkit y por chip, e incluye ficheros de metadatos y recibos de conversión que identifican el grafo ONNX de origen y el compilador empleado, además de un manifiesto con los hashes de cada modelo.

Por su naturaleza no es un modelo de lenguaje: no tiene parámetros en el sentido de un LLM, ni ventana de contexto, ni capacidades generativas. Es un detector de objetos de una sola etapa pensado para inferencia en el borde (edge), con una licencia heredada de los términos de los artefactos upstream, lo que obliga a revisar las condiciones de YOLOX y de los componentes de Rockchip antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX Nano (detector de objetos de una etapa, anchor-free, con cabecera decoupled) compilado a RKNN2 |
| Parametros totales | no disponible (YOLOX Nano es el modelo mas pequeno de la familia YOLOX; el repositorio no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 e INT8 (la variante INT8 se cuantiza durante la conversion) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other, con nombre upstream-terms-by-artifact; terminos en LICENSES.md |
| Formato de pesos | RKNN (model.rknn) y metadata.yaml; se incluye el checkpoint original .pth y el ONNX de origen en source/ |

## Arquitectura y entrenamiento

YOLOX es un detector de objetos de una etapa que introdujo en su momento la cabecera decoupled (separando las ramas de clasificacion y de regresion), la asignacion dinamica de etiquetas tipo SimOTA y la eliminacion de anchors. La variante Nano es la de menor coste computacional de la familia y esta pensada para dispositivos con recursos limitados. En este repositorio no se reentrena nada: se parte del checkpoint oficial `yolox_nano.pth` publicado por Megvii-BaseDetection, se exporta a ONNX con el exportador de Rockchip y se compila con el convertidor de YOLOX del rknn_model_zoo usando RKNN Toolkit2 2.5.0.

Los artefactos se distribuyen en dos conjuntos: compilaciones con Toolkit 2.5.0 (organizadas en `models/v2.5.0/detect/yolox_nano/<chip>/<precision>/`) y compilaciones con Toolkit 2.3.2, probadas en placa. Cada recibo de conversión identifica el modelo ONNX de origen y el compilador, y el manifiesto `manifest.json` registra los hashes. La cuantización INT8 se realiza durante la propia conversión, no como un paso posterior.

## Capacidades

- Deteccion de objetos en imagenes: salida de cajas delimitadoras con clase y puntuacion de confianza, en el espacio de categorias del dataset de entrenamiento original de YOLOX.
- Inferencia acelerada en NPU Rockchip RK3576 y RK3588 mediante el runtime RKNN2.
- Dos precisiones seleccionables (FP16 e INT8) para ajustar el compromiso entre exactitud y velocidad.
- Integracion con el ecosistema rknn_model_zoo: los ejemplos de YOLOX del zoo permiten cargar el modelo y ejecutar el postprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso, vision-lenguaje, audio ni generacion de texto: es exclusivamente un detector visual.
- Capacidades multilingues: no aplica.

## Casos de uso

- Vigilancia perimetral en dispositivos empotrados: desplegar el modelo INT8 en una placa RK3588 para detectar personas o vehiculos en tiempo real dentro de una camara IP, sin depender de un servidor central.
- Conteo de aforo en comercios: usar la salida de cajas para contar personas que cruzan una linea virtual, aprovechando la NPU del RK3576 en un equipo de bajo consumo.
- Inspeccion industrial en linea de produccion: detectar piezas defectuosas o fuera de posicion en una cinta transportadora, con la variante FP16 cuando la precision prima sobre la latencia.
- Robotica de bajo coste: dotar a un robot movil basado en Rockchip de deteccion de obstaculos y objetos cercanos, integrando el modelo en el pipeline de percepcion local.
- Domotica y camaras inteligentes: ejecutar deteccion en el propio dispositivo para activar grabaciones o notificaciones solo cuando aparece un objeto relevante, reduciendo el ancho de banda enviado a la nube.
- Prototipado rapido en placas Rockchip: emplear los binarios ya compilados y los recibos de conversion para validar una placa o un pipeline antes de invertir en un entrenamiento propio.
- Punto de partida para fine-tuning: reutilizar el checkpoint `.pth` incluido en `source/` como base para entrenar un detector con categorias propias y recompilarlo despues a RKNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de mAP, latencia ni throughput para ninguna de las variantes (FP16 o INT8) ni para ninguno de los chips (RK3576 o RK3588).

## Requisitos de hardware

- Hardware objetivo: NPU integrada de Rockchip RK3576 y RK3588. No esta pensado para GPU de escritorio ni para CPU generica.
- VRAM: no aplica; el modelo se ejecuta sobre la memoria compartida del SoC. El repositorio ocupa 0,6 GB, pero el binario `model.rknn` individual es mucho menor.
- GPU recomendadas: no aplica. Para el flujo de conversion se requiere un entorno x86 con RKNN Toolkit2 2.5.0 (o 2.3.2 para el conjunto antiguo).
- Cabe en GPU de consumo: no aplica; el despliegue es en placa Rockchip.
- Opciones de despliegue: runtime RKNN2 en la placa, con los ejemplos del rknn_model_zoo; la conversion se hace con RKNN Toolkit2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-RKNN2 (este) | no disponible (Nano) | no aplica | RKNN, ONNX, .pth | other (upstream-terms-by-artifact) | Hugging Face, 0 descargas |
| YOLOX Nano original (Megvii) | no disponible | no aplica | .pth | Apache 2.0 (segun el proyecto YOLOX) | GitHub de Megvii-BaseDetection |
| Exportaciones Ultralytics RKNN | no disponible | no aplica | RKNN | sujeta a Ultralytics | Coleccion del mismo autor en Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: su calidad depende integramente del checkpoint YOLOX Nano original y del proceso de cuantizacion.
- La variante INT8 puede degradar la precision respecto a FP16; el repositorio no publica metricas que permitan cuantificar esa perdida.
- Solo es compatible con las NPU de RK3576 y RK3588; no se puede ejecutar en otras plataformas sin reconvertir.
- No hay informacion sobre sesgos del detector; al provenir de un dataset generico de deteccion, hereda los sesgos de clases y de representacion de ese dataset.
- Riesgo de falsos positivos y negativos propio de un detector Nano de baja capacidad; no es adecuado para aplicaciones de seguridad critica sin validacion adicional.
- La licencia es "other" con terminos upstream por artefacto: es imprescindible revisar `LICENSES.md`, la licencia de YOLOX y las condiciones de los componentes de Rockchip antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y no consta validacion por parte de la comunidad; conviene verificar los hashes del manifiesto antes de desplegar.
- No incluye soporte de idiomas, texto ni tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/YOLOX-RKNN2
- Manifiesto de modelos: https://huggingface.co/HanzoHuang/YOLOX-RKNN2/blob/main/manifest.json
- Avisos de licencia: https://huggingface.co/HanzoHuang/YOLOX-RKNN2/blob/main/LICENSES.md
- Checkpoint original YOLOX Nano: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_nano.pth
- Repositorio YOLOX de Megvii-BaseDetection: https://github.com/Megvii-BaseDetection/YOLOX
- Exportador YOLOX de Rockchip: https://github.com/airockchip/YOLOX/tree/fc69c1e2ccb30fce7e18250bddc13a68090dca09
- Convertidor YOLOX del rknn_model_zoo: https://github.com/airockchip/rknn_model_zoo/tree/837db8e992815ff8647eadb709f07067f4bc3a71/examples/yolox
- Coleccion de exportaciones Ultralytics RKNN del autor: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2
