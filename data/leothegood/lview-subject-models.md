# LeoTheGood/lview-subject-models

## Resumen

`LeoTheGood/lview-subject-models` es un repositorio de modelos ONNX orientados a la eliminacion de fondo y a la deteccion de objetos salientes (salient object detection) que se ejecutan directamente en el navegador mediante `onnxruntime-web`, con aceleracion por WebGPU o WebAssembly. El paquete incluye dos redes de segmentacion: una version lite de BiRefNet (199,7 MB) y una conversion de ISNet/DIS (178,6 MB), ambas con entrada fija de 1024x1024 y salida de tipo matte suave que respeta pelo y pelaje.

El problema que resuelve es la segmentacion de sujeto sin servidor: el modelo se descarga al cliente y procesa la imagen localmente, lo que evita enviar fotos a un backend y permite integraciones en herramientas web de edicion, retoque o generacion de recortes. Es relevante porque demuestra un flujo de exportacion ONNX depurado para WebGPU, corrigiendo las operaciones de convolucion deformable que el export estandar no puede ejecutar en navegador.

El repositorio no contiene pesos en formato PyTorch ni safetensors, sino dos ficheros ONNX en float32 con hashes SHA-256 publicados. La licencia es dual segun el componente: MIT para BiRefNet y su export, Apache-2.0 para ISNet/DIS y MIT para la conversion de rembg.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de segmentacion de imagen (BiRefNet lite e ISNet/DIS), exportadas a ONNX |
| Parametros totales | No disponible (el repositorio publica tamanos de fichero, no recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada fija de 1024x1024) |
| Tipos de cuantizacion | No disponible; los dos ficheros son float32 |
| Idiomas soportados | No disponible (modelo de imagen, sin componente linguistico) |
| Licencia | MIT (BiRefNet y export de CoderViking) y Apache-2.0 (ISNet/DIS); conversion de rembg bajo MIT |
| Formato de pesos | ONNX (float32) |
| Entrada | Tensor 1x3x1024x1024 RGB normalizado |
| Salida | Tensor 1x1x1024x1024 (logits en BiRefNet; mapa a estirar en ISNet) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

BiRefNet lite es una red de segmentacion binaria de alta resolucion disenada para salient object detection, con un backbone y modulos de decodificacion que producen un matte de alta fidelidad en bordes finos. La exportacion a ONNX se realizo con el script de `CoderViking/birefnet-lite-onnx`, que reconstruye las convoluciones deformables a partir de `GridSample` para evitar las operaciones que WebGPU no puede ejecutar y que desbordan la memoria de WebAssembly (issue 21968 de onnxruntime). El export se valido frente al modelo PyTorch original con una diferencia maxima de 1,2e-4 antes de la sigmoide.

ISNet procede del proyecto DIS ("Highly Accurate Dichotomous Image Segmentation") de Xuebin Qin y colaboradores, y se incluye sin modificaciones como `isnet-general-use.onnx` tomado de la release v0.0.0 de rembg. La normalizacion de entrada difiere entre ambos modelos: BiRefNet usa media y desviacion estandar de ImageNet, mientras que ISNet resta la media de ImageNet y divide por desviacion 1. No se dispone de datos sobre el numero de tokens, composicion del dataset ni si hubo ajuste por RLHF o DPO, ya que son modelos de vision y el repositorio no documenta el entrenamiento.

## Capacidades

- Segmentacion de sujeto principal en imagenes: personas, animales y objetos, con salida de matte suave.
- Eliminacion de fondo (background removal) a partir del matte generado.
- Deteccion de objetos salientes (salient object detection).
- Ejecucion en navegador con WebGPU o WebAssembly mediante `onnxruntime-web`, sin backend.
- Procesamiento local de la imagen, sin envio de datos a un servidor.
- Dos variantes con compromiso distinto: BiRefNet lite prioriza calidad en pelo y pelaje; ISNet es mas rapida y mas suave en bordes.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Editor de fotos en navegador: el modelo se ejecuta en el cliente con WebGPU y devuelve un matte que el usuario puede refinar o aplicar como mascara; evita subir la imagen a un servidor y reduce costes de infraestructura.
- Herramientas de recorte para e-commerce: generacion automatica de fondos transparentes de productos a partir de una foto, usando ISNet por su velocidad (aproximadamente 1 s en WebGPU en un equipo de 2017).
- Retoque de retratos: BiRefNet lite produce un matte que sigue el pelo, adecuado para cambiar fondos en fotos de personas sin halos en los bordes.
- Creacion de miniaturas y avatares: segmentacion del sujeto para componer sobre fondos solidos o degradados en aplicaciones web ligeras.
- Procesamiento por lotes en el cliente: una aplicacion web puede procesar varias imagenes en WebAssembly cuando WebGPU no esta disponible, con un coste aproximado de 12 s por imagen en BiRefNet lite.
- Integracion en pipelines de edicion de video o imagen en el navegador: el matte por fotograma permite aplicar efectos de fondo o sustitucion en herramientas de edicion web.
- Pruebas de concepto de segmentacion sin servidor: util para validar flujos de vision en el cliente antes de invertir en infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo reporta tiempos de inferencia aproximados: BiRefNet lite tarda unos 7 s en WebGPU y 12 s en WebAssembly en un equipo de 2017 (GTX 1080 Ti, i7-7800X); ISNet tarda aproximadamente 1 s en WebGPU en el mismo equipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los ficheros son float32 de 199,7 MB (BiRefNet lite) y 178,6 MB (ISNet), por lo que el peso en memoria ronda esas cifras mas las activaciones de la entrada 1024x1024.
- GPU recomendadas: el modelo esta pensado para WebGPU en navegador; en el equipo de referencia (GTX 1080 Ti) BiRefNet lite tarda unos 7 s e ISNet unos 1 s.
- Cabe en GPU de consumo: si, al estar disenado para WebGPU y WebAssembly en navegador; no se publican requisitos minimos de GPU.
- Opciones de despliegue: `onnxruntime-web` con WebGPU o WebAssembly; al ser ONNX estandar, tambien puede ejecutarse con otros runtimes ONNX fuera del navegador, aunque el repositorio no lo documenta.
- Latencia y throughput estimados: BiRefNet lite aproximadamente 7 s (WebGPU) y 12 s (WebAssembly); ISNet aproximadamente 1 s (WebGPU) en el equipo de referencia. No se publica throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet lite (este repo) | No disponible | 1024x1024 | Unos 7 s en WebGPU (GTX 1080 Ti) | MIT | ONNX en este repo |
| ISNet/DIS (este repo) | No disponible | 1024x1024 | Unos 1 s en WebGPU (GTX 1080 Ti) | Apache-2.0 | ONNX en este repo |
| BiRefNet_lite original (ZhengPeng7) | No disponible | 1024x1024 | No disponible en la informacion | MIT | Pesos PyTorch en Hugging Face |
| isnet-general-use (rembg) | No disponible | 1024x1024 | No disponible en la informacion | MIT (conversion) / Apache-2.0 (modelo) | ONNX en release de rembg |

La comparativa se limita a las variantes de origen de los mismos modelos; no se dispone de datos de benchmarks para comparar con alternativas de terceros.

## Limitaciones y advertencias

- Entrada fija de 1024x1024: las imagenes deben redimensionarse antes de la inferencia, lo que puede afectar a la precision en sujetos muy pequenos o muy grandes.
- BiRefNet lite es mas lento que ISNet (7 s frente a 1 s en WebGPU en el equipo de referencia); ISNet produce bordes mas suaves en pelo.
- La normalizacion de entrada es distinta entre los dos modelos; usar la normalizacion incorrecta degrada el resultado.
- Los ficheros son float32; no se ofrecen versiones cuantizadas, lo que limita el despliegue en dispositivos con poca memoria.
- El export de BiRefNet depende de una reconstruccion de convoluciones deformables con `GridSample`; cambios en el runtime o en el export pueden alterar la precision.
- La licencia es dual y depende del componente: MIT para BiRefNet y su export, Apache-2.0 para ISNet/DIS y MIT para la conversion de rembg. Debe revisarse cada fichero antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- Riesgo de alucinacion no aplica (modelo de segmentacion), pero si puede fallar en sujetos multiples, fondos complejos o imagenes con bajo contraste.
- No se documentan sesgos conocidos ni cobertura por tipo de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeoTheGood/lview-subject-models
- Licencia BiRefNet: https://huggingface.co/LeoTheGood/lview-subject-models/blob/main/LICENSE-BiRefNet.txt
- BiRefNet (codigo): https://github.com/ZhengPeng7/BiRefNet
- Pesos BiRefNet_lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Export ONNX de BiRefNet lite: https://huggingface.co/CoderViking/birefnet-lite-onnx
- Issue de onnxruntime sobre WebGPU y WebAssembly: https://github.com/microsoft/onnxruntime/issues/21968
- DIS (ISNet): https://github.com/xuebinqin/DIS
- rembg: https://github.com/danielgatis/rembg
