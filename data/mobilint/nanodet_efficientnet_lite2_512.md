# mobilint/NanoDet_EfficientNet_Lite2_512

## Resumen

NanoDet_EfficientNet_Lite2_512 es una variante del detector de objetos NanoDet publicada por Mobilint, que combina el cabezal de deteccion ligero de NanoDet con la red troncal EfficientNet-Lite2 a una resolucion de entrada de 512 pixeles. El modelo se distribuye como un artefacto compilado en formato MXQv7 dentro del directorio `aries-rb/`, orientado a su despliegue en el runtime propietario de Mobilint (biblioteca `mobilint`, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`), y no como pesos estandar de PyTorch ni ONNX, pese a estar etiquetado con `onnx`.

El modelo resuelve el problema de deteccion de objetos con restricciones de recursos: es un detector de una sola etapa, ancla-libre y de tamano reducido (el artefacto MXQv7 ocupa 8.134.084 bytes, unos 8,1 MB), pensado para inferencia en dispositivos de borde y aceleradores de bajo consumo. Su relevancia actual reside en que Mobilint lo publica con un informe de verificacion reproducible (release check 1.5.1, ejecucion `20261205T091500Z-43c2f6af`) que documenta un mAP50-95 de 0,32309 sobre las 5000 imagenes de COCO val2017, con una retencion del 98,91 % respecto al modelo de referencia tras la compilacion.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa NanoDet con backbone EfficientNet-Lite2, entrada de 512 px |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint, 8.134.084 bytes, SHA-256 `59968a909ab85c1d8c944cd3c77bc5f4162e6bf1d2f69bc20bd3dc59f342a286`); etiquetado tambien como `onnx` en los tags |

## Arquitectura y entrenamiento

NanoDet es un detector de objetos de una sola etapa y sin anclas (anchor-free), que utiliza un cabezal de prediccion ligero con asignacion de objetivos basada en la distancia al centro y una funcion de perdida de calidad de caja (GIoU). En esta variante, el backbone es EfficientNet-Lite2, una red convolucional disenada para eficiencia computacional en dispositivos moviles, y la entrada se fija a 512x512 pixeles. El modelo original procede del repositorio `RangiLyu/nanodet`, con licencia Apache-2.0 declarada por el autor upstream.

Mobilint no publica detalles del entrenamiento (numero de tokens o imagenes, composicion del dataset, tecnicas de aumento de datos ni si hubo destilacion o ajuste fino). Lo que si documenta es el proceso de compilacion y verificacion: el artefacto MXQv7 se genera con la toolchain `2ce0bc8a4676` bajo el esquema de inferencia `all`, y se evalua con el protocolo `coco/coco-bbox-map@1` sobre `coco/val2017/all` (5000 muestras), obteniendo un mAP50-95 de 0,32309 y una retencion del 98,907 % respecto al modelo de referencia. El modelo soporta cuatro modos de ejecucion en el runtime de Mobilint (`single`, `multi`, `global4`, `global8`), que probablemente corresponden a distintas estrategias de reparto de la inferencia entre nucleos o memorias del acelerador, aunque la model card no detalla su semantica.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras (bounding boxes) y clases del conjunto COCO (80 categorias).
- Inferencia de una sola etapa, adecuada para escenarios de baja latencia.
- Entrada de imagen fija de 512x512 pixeles.
- Ejecucion en el runtime de Mobilint (`mobilint`) con cuatro modos de core: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos.
- No dispone de modo de pensamiento (thinking) ni de etiquetas think.

## Casos de uso

- Deteccion de objetos en dispositivos de borde: el artefacto de 8,1 MB y el backbone EfficientNet-Lite2 permiten ejecutar deteccion en tiempo real en aceleradores de bajo consumo o SoCs, con los modos `single`/`multi`/`global4`/`global8` ajustando el reparto de computo segun el hardware disponible.
- Vigilancia y analitica de video: al ser un detector de una etapa con entrada de 512 px, puede procesar fotogramas de camaras IP en un pipeline de conteo de personas o vehiculos, siempre que el runtime de Mobilint este integrado en el dispositivo.
- Automatizacion industrial y control de calidad: deteccion de defectos o piezas en lineas de produccion donde el modelo se despliega en un acelerador local y se compara la salida con reglas de negocio.
- Robotica movil y drones: la combinacion de tamano reducido y deteccion anchor-free facilita la localizacion de obstaculos o marcadores en plataformas con presupuesto de computo y energia limitado.
- Sistemas de inventario y retail: conteo y localizacion de productos en estanterias a partir de imagenes de camara, usando las 80 clases COCO como base o como punto de partida para ajuste fino (si el flujo de reentrenamiento lo permite).
- Prototipado de aplicaciones de vision con el runtime de Mobilint: el informe de release check reproducible (SHA-256, run_id, toolchain) permite validar la integracion del artefacto MXQv7 antes de pasar a produccion.

## Benchmarks y rendimiento

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de objetos | COCO val2017 (5000 muestras) | mAP50-95 | 0,32309 |
| Retencion tras compilacion | COCO val2017 | Retencion mAP50-95 | 98,907 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (mAP50, mAP75, latencia, throughput) ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 8.134.084 bytes (unos 8,1 MB), por lo que el modelo cabe holgadamente en memoria de cualquier acelerador o GPU moderna; el consumo real depende del runtime de Mobilint y del modo de ejecucion elegido.
- GPU recomendadas: no disponible. El modelo esta compilado para el runtime `mobilint` y los modos `aries-rb`, por lo que su despliegue previsto es en aceleradores compatibles con Mobilint, no en GPU genericas.
- Compatibilidad con GPU de consumo: no disponible. No hay informacion sobre ejecucion en RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: biblioteca `mobilint` (runtime propietario) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, pese a la etiqueta `onnx`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDet_EfficientNet_Lite2_512 (este modelo) | no disponible | 512x512 px | mAP50-95 0,32309 en COCO val2017 | Apache-2.0 | Hugging Face (mobilint), formato MXQv7 |
| NanoDet original (RangiLyu/nanodet) | no disponible en la informacion | variable | no disponible en la informacion | Apache-2.0 | GitHub RangiLyu/nanodet |
| Otros detectores ligeros (p. ej. variantes de YOLO o SSD) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con el modelo de referencia upstream de NanoDet, frente al cual la retencion de mAP50-95 tras la compilacion es del 98,907 %. No se dispone de datos para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo detecta las 80 clases de COCO; no cubre categorias personalizadas sin reentrenamiento o ajuste fino.
- La entrada esta fijada a 512x512 pixeles; objetos muy pequenos o imagenes de resolucion muy superior pueden degradar la precision.
- El artefacto se distribuye en formato MXQv7 para el runtime propietario `mobilint`; no hay pesos en safetensors, GGUF ni ONNX estandar, por lo que la portabilidad a otros frameworks no esta garantizada.
- La etiqueta `onnx` aparece en los metadatos, pero la model card solo describe el artefacto MXQv7; conviene verificar el contenido real del repositorio antes de asumir compatibilidad con ONNX Runtime.
- El mAP50-95 de 0,32309 es moderado; para aplicaciones con requisitos de precision altos puede ser insuficiente.
- No se documentan sesgos, riesgos de alucinacion (no aplica a un detector) ni limitaciones de idioma (no aplica).
- La licencia Apache-2.0 permite uso comercial, pero el runtime de Mobilint puede tener condiciones propias no detalladas en la model card.
- El modelo se publico con fecha de creacion 2026-12-15 y 0 descargas y 0 likes en el momento de la consulta; el ecosistema y la documentacion de soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_EfficientNet_Lite2_512
- Repositorio upstream de NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_EfficientNet_Lite2_512
