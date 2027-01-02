# AndriiTretiakov/object-removal

## Resumen

`AndriiTretiakov/object-removal` es un paquete de modelos convertidos a Core ML (formato `.mlmodelc`, pesos en float16) que implementa una tuberia completa de eliminacion de objetos en video e imagen para iOS 17+ y macOS 14+. Combina dos redes de codigo abierto: EdgeTAM (encoder de imagen, atencion de memoria y decoder de mascaras con seguimiento entre fotogramas) y big-lama (generador de inpainting). El autor, AndriiTretiakov, publica una conversion no oficial con licencia Apache 2.0 e incluye las licencias originales y un fichero `NOTICE.txt` con los cambios realizados.

El modelo resuelve el problema de segmentar y seguir un objeto a lo largo de un video, generar su mascara y reconstruir el fondo en las zonas ocultas, todo ejecutandose localmente en dispositivo (edge). Es relevante porque permite integrar borrado de objetos en aplicaciones nativas de Apple sin depender de servicios en la nube ni de frameworks de terceros.

El repositorio pesa aproximadamente 0,1 GB e incluye cuatro redes compiladas: `encoder.mlmodelc`, `recall.mlmodelc`, `decoder.mlmodelc` y `painter.mlmodelc`. El pipeline declarado en Hugging Face es `mask-generation` y no se proporcionan datos de parametros totales, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: EdgeTAM (encoder de imagen + atencion de memoria + decoder de mascaras con prompts) y big-lama (generador de inpainting) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de memoria fija de 8 fotogramas y 16 punteros de objeto en `recall.mlmodelc` |
| Tipos de cuantizacion | Pesos en float16; formato compilado Core ML (`.mlmodelc`) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`), empaquetado en `object-removal-v1.zip` |

Entradas y salidas por red (segun la model card):

| Red | Entradas | Salidas |
|---|---|---|
| `encoder.mlmodelc` | `image` 1024x1024 RGB | `features` [1,256,64,64], `middle` [1,64,128,128], `fine` [1,32,256,256] |
| `recall.mlmodelc` | `features`, `memory` [8,512,64], `memory_open` [8], `pointers` [16,256], `pointers_open` [16] | `conditioned` [1,256,64,64] |
| `decoder.mlmodelc` | `conditioned`, `features`, `middle`, `fine`, `point` [1,2], `has_point` [1], `mask` [1,1,256,256], `has_mask` [1], `first` [1] | `chosen` [1,1,256,256], `score`, `pointer` [1,256], `memory_out` [1,512,64], `candidates` [1,3,256,256], `quality` [1,3] |
| `painter.mlmodelc` | `image` [1,3,512,512], `mask` [1,1,512,512] | `painted` [1,3,512,512] |

## Arquitectura y entrenamiento

La tuberia se compone de cuatro redes Core ML compiladas. EdgeTAM, procedente de facebookresearch, aporta un encoder de imagen a 1024x1024 con tres salidas multiescala (`features`, `middle`, `fine`), una atencion de memoria con capacidad fija de 8 fotogramas y 16 punteros de objeto (`memory_open` y `pointers_open` indican que ranuras estan ocupadas) y un decoder que recibe prompts de punto o mascara y devuelve la mascara elegida, tres candidatas con sus puntuaciones de calidad y el vector de memoria actualizado (`memory_out`, `pointer`) para el siguiente fotograma. big-lama actua como generador de inpainting: recibe la imagen y la mascara a 512x512 y devuelve la imagen reconstruida a 512x512.

La model card no detalla el entrenamiento de las redes originales, pero si documenta la conversion: pesos en float16 y trazabilidad de los pesos de origen mediante SHA-256 (`edgetam.pt` de EdgeTAM: `ed2d4850b8792c239689b043c47046ec239b6e808a3d9b6ae676c803fd8780df`; `best.ckpt` de big-lama: `fccb7adffd53ec0974ee5503c3731c2c2f1e7e07856fd9228cdcc0b46fd5d423`) y del archivo `object-removal-v1.zip` (`f92172e0d27f11f4bbb0974c09af3edd8f195b37326113ebeba8def7fe5e6548`). Se indica explicitamente que es una conversion no oficial y se adjuntan las licencias Apache 2.0 originales y un `NOTICE.txt` con los cambios. No se documentan datos de entrenamiento, numero de tokens, dataset ni tecnicas de alineacion como RLHF o DPO, ya que son modelos de vision y no de lenguaje.

## Capacidades

- Segmentacion de un objeto a partir de un punto o de una mascara de prompt (`point`, `has_point`, `mask`, `has_mask`).
- Seguimiento del objeto seleccionado entre fotogramas consecutivos mediante memoria de atencion con 8 fotogramas y 16 punteros de objeto.
- Generacion de mascaras binarias de 256x256 con tres candidatas y puntuacion de calidad (`candidates`, `quality`) para elegir la mejor.
- Marcado de fotogramas de referencia (`first` = 1 cuando el fotograma fue marcado).
- Inpainting de la zona enmascarada a 512x512 para reconstruir el fondo.
- Ejecucion local en dispositivo en iOS 17+, macOS 14+ y superiores, sin dependencia de red.
- Inferencia por fotograma con estado persistente entre llamadas (`memory`, `memory_open`, `pointers`, `pointers_open`).
- No es un modelo de texto: no soporta generacion de lenguaje, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Edicion de fotografias en aplicaciones de iOS y macOS: el usuario marca un objeto con un toque, `decoder.mlmodelc` genera tres mascaras candidatas con su calidad y `painter.mlmodelc` rellena el hueco a 512x512. Adecuado porque todo el proceso cabe en un archivo de 0,1 GB y se ejecuta en el dispositivo.
- Eliminacion de objetos en videos cortos de redes sociales: `recall.mlmodelc` mantiene la memoria de 8 fotogramas y 16 punteros para seguir al objeto mientras se mueve, propagando la mascara sin intervencion manual en cada fotograma.
- Borrado de marcas de agua o logotipos en material propio: se proporciona una mascara inicial y la tuberia la propaga y reconstruye el fondo con big-lama.
- Limpieza de fondos en herramientas de capturas de pantalla: segmentacion de un elemento de interfaz marcado con un punto y reconstruccion del fondo de la escena.
- Retoque de fotos de producto en comercio electronico: eliminar objetos no deseados de una imagen de catalogo manteniendo la coherencia del fondo gracias al inpainting a 512x512.
- Prototipado de aplicaciones de vision en Apple Silicon: exportar la logica de seleccion y borrado de objetos para una demo local sin backend, usando los cuatro `.mlmodelc` directamente con Core ML.
- Procesado por lotes en macOS para limpiar videos de camaras de vigilancia propias: conjugar el seguimiento entre fotogramas con el inpainting para eliminar elementos que aparecen brevemente en la escena.
- Herramientas internas de anotacion: las salidas `candidates` y `quality` permiten generar propuestas de mascara y puntuarlas para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo disenado para inferencia en dispositivo en Apple Silicon y A-series (iOS 17+, macOS 14+). No se especifican GPU de la nube.
- VRAM/tamano en memoria: el repositorio completo ocupa aproximadamente 0,1 GB con pesos en float16, por lo que es desplegable en iPhone y Mac modernos.
- Resolucion de entrada: 1024x1024 en `encoder.mlmodelc`, 512x512 en `painter.mlmodelc`; coste computacional proporcional.
- Despliegue: Core ML directamente (`.mlmodelc`); no se proporcionan pesos en GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- GPU recomendadas: no disponible; el autor no indica equipos especificos.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Despliegue | Contexto / ventana | Notas |
|---|---|---|---|---|---|
| `AndriiTretiakov/object-removal` | EdgeTAM + big-lama convertido a Core ML | Apache 2.0 | En dispositivo Apple (iOS 17+, macOS 14+) | Memoria fija de 8 fotogramas y 16 punteros | Conversion no oficial; pesos en float16 |
| EdgeTAM (facebookresearch, original) | Segmentacion y seguimiento de objetos | Apache 2.0 | PyTorch | Igual (memoria de atencion) | Modelo origen del encoder, recall y decoder; sin inpainting integrado |
| big-lama (advimman/LaMa, original) | Inpainting | Apache 2.0 | PyTorch | Resolucion segun implementacion | Modelo origen de `painter.mlmodelc`; sin seguimiento de objetos |
| SAM 2 (por su enfoque de segmentacion y seguimiento) | Segmentacion y seguimiento de objetos en video | Apache 2.0 (Referencia general; consultar terminos actuales) | PyTorch / ONNX | Ventana de memoria configurable | No incluye inpainting; no disponible su nivel de conversion Core ML en la informacion disponible |

## Limitaciones y advertencias

- Conversion no oficial: el autor no es el desarrollador original de EdgeTAM ni de LaMa; solo se garantiza la trazabilidad de los pesos mediante SHA-256.
- Requiere iOS 17+ o macOS 14+ para cargar las redes `.mlmodelc`; no hay pesos alternativos para otros runtimes.
- La memoria de atencion esta acotada a 8 fotogramas y 16 punteros de objeto; con videos largos o con muchos objetos el seguimiento puede perder al sujeto seleccionado en cuanto sale de esa ventana.
- Las resoluciones de trabajo estan fijas: 1024x1024 en el encoder y 512x512 en el inpainting, por lo que la salida final tiene esa resolucion y puede degradar el detalle en imagenes grandes.
- El inpainting puede producir artefactos o texturas poco verosimiles en fondos complejos, textos o patrones repetitivos; conviene revisar el resultado antes de publicarlo.
- No se documentan sesgos especificos ni idiomas soportados; el modelo es de vision y no procesa texto.
- Licencia Apache 2.0 de las redes origen; revisar `LICENSE-EdgeTAM.txt`, `LICENSE-LaMa.txt` y `NOTICE.txt` antes de distribuir una aplicacion que las integre.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad ni de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AndriiTretiakov/object-removal
- EdgeTAM (repositorio original): https://github.com/facebookresearch/EdgeTAM
- LaMa (repositorio original): https://github.com/advimman/lama
