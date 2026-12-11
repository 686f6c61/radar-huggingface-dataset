# arabybrand/abremove-models

## Resumen

ABRemove models no es un modelo de lenguaje, sino un repositorio de artefactos ONNX destinados a ejecutar eliminación de fondo y segmentación de imagen completamente en el navegador mediante onnxruntime-web, con aceleración por WebGPU y retroceso a WASM. Lo mantiene el autor `arabybrand` y su función es servir como CDN de pesos para la aplicación ABRemove, de modo que cualquier integración de tienda pueda descargarlos directamente sin que ninguna imagen abandone el dispositivo del usuario.

El repositorio agrupa cuatro checkpoints de origen distinto, cada uno en su carpeta: BiRefNet_lite para segmentación en resolución completa (1024 px), una variante del mismo BiRefNet_lite a 512 px para el nivel ligero, ViTMatte small distinctions-646 para matting de borde y SAM 2.1 Hiera tiny para selección por clic y corrección manual. No se trata de pesos nuevos ni de un modelo entrenado por el autor: son reescrituras del grafo y conversiones de precisión (fp16, f16w, int8) de checkpoints abiertos ya existentes, con los pesos sin modificar.

Su relevancia práctica es doble. Por un lado, demuestra un patrón de despliegue de segmentación en cliente con un tamaño de repositorio de 0,9 GB repartido entre variantes. Por otro, expone con claridad un problema jurídico habitual en visión por computador: los pesos upstream son MIT y Apache-2.0, pero algunos de los conjuntos de entrenamiento (DIS5K, Distinctions-646, SA-1B) tienen términos de uso restringido o solo para investigación, y la extensión de esas condiciones a los pesos derivados no está resuelta legalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro checkpoints independientes: BiRefNet_lite (segmentación, 1024 px), BiRefNet_lite 512 (segmentación, 512 px), ViTMatte small distinctions-646 (matting de borde), SAM 2.1 Hiera tiny (segmentación promptable) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (WebGPU con shader-f16), f16w (WebGPU sin shader-f16), f16w slim e int8 (WASM/CPU); SAM en fp16 e int8 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Mixta: MIT (BiRefNet_lite y variante 512), Apache-2.0 (ViTMatte y SAM 2.1) |
| Formato de pesos | ONNX, con ficheros de datos externos `*_data` en el caso de SAM |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye conversiones ONNX de cuatro arquitecturas ya publicadas. BiRefNet_lite es una red de segmentación binaria de alta resolución pensada para separar primer plano y fondo con bordes finos; se ofrece en dos resoluciones de entrada (1024 y 512 px) para intercambiar calidad por coste computacional. ViTMatte small es un modelo de matting que refina el alfa en los bordes, útil cuando la segmentación binaria deja halos. SAM 2.1 Hiera tiny es la variante más pequeña de la familia Segment Anything 2.1, con arquitectura Hiera, y se usa aquí como segmentador promptable para selección por clic y corrección de errores.

La innovación del repositorio es de empaquetado, no de modelado. Cada carpeta incluye variantes del grafo adaptadas al hardware del navegador: `model_gpu_fp16.onnx` para WebGPU con soporte de shader-f16, `model_gpu_f16w.onnx` para WebGPU sin esa extensión, y `model_slim_f16w.onnx` o `model_quantized.onnx` para ejecución en CPU vía WASM. En SAM las variantes son `*_fp16.onnx` con ficheros `_data` asociados y `*_int8.onnx` con el mismo esquema. No se documentan en la información disponible el número de tokens, la composición del dataset ni procesos de RLHF o DPO, porque no aplican a este tipo de artefactos.

## Capacidades

- Segmentación de primer plano y eliminación de fondo en imágenes, con dos niveles de calidad (1024 px y 512 px).
- Matting de borde para alfa suavizado y recorte fino de pelo, tejidos o contornos complejos.
- Segmentación promptable con SAM 2.1 tiny: selección de objetos por clic y corrección iterativa de la máscara.
- Ejecución íntegra en el cliente: inferencia en navegador con onnxruntime-web, sin envío de imágenes a servidor.
- Aceleración por WebGPU con retroceso automático a WASM cuando no hay soporte de GPU o de shader-f16.
- Variantes cuantizadas a int8 para reducir requisitos de memoria en CPU.
- No soporta texto, tool calling, agentes ni capacidades multilingües: es un conjunto de modelos de visión.

## Casos de uso

- Eliminación de fondo en herramientas de edición fotográfica web: BiRefNet_lite a 1024 px genera la máscara en el navegador y ViTMatte refina el borde, sin subir la imagen a ningún servidor.
- Prueba virtual de ropa en comercio electrónico: SAM 2.1 tiny permite al usuario seleccionar la prenda con un clic y BiRefNet extrae el recorte con alfa limpio para superponerlo sobre el maniquí.
- Generación de fotos de producto para catálogo: el nivel ligero a 512 px procesa lotes en CPU vía WASM cuando el dispositivo no tiene WebGPU, con calidad suficiente para miniaturas.
- Edición colaborativa en aplicaciones de diseño: el matting de borde permite recortes con transparencia que se pueden recomponer sobre fondos nuevos sin halos.
- Herramientas de privacidad para usuarios: al no salir la imagen del dispositivo, encaja en flujos con datos sensibles (documentos, rostros) donde subir la imagen a la nube es inviable.
- Anotación asistida en investigación: SAM 2.1 tiny como generador de máscaras iniciales que el anotador corrige con clics adicionales, reduciendo el tiempo por imagen.
- Integración en extensiones de navegador o PWA: los ficheros se sirven desde este repositorio y se cargan bajo demanda según el hardware detectado, sin backend propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en cliente, no en servidor: el requisito principal es memoria del navegador y soporte de WebGPU.
- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,9 GB, pero cada variante se carga por separado y las versiones int8 y f16w reducen la huella frente a fp16.
- GPU recomendadas: cualquier GPU con WebGPU estable; la ruta fp16 requiere soporte de shader-f16, con retroceso a f16w o a WASM en caso contrario.
- Cabe en GPU de consumo: sí, está diseñado para ello; el nivel de 512 px y las variantes int8 están pensados para equipos sin GPU dedicada.
- Opciones de despliegue: onnxruntime-web (WebGPU o WASM) en navegador; los ficheros ONNX también pueden ejecutarse con onnxruntime nativo, pero el repositorio no documenta ese uso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia de pesos | Ejecución en navegador | Disponibilidad |
|---|---|---|---|---|---|
| ABRemove models (este repo) | Colección ONNX de 4 checkpoints | 1024 y 512 px | MIT y Apache-2.0 (mixta) | Sí, vía onnxruntime-web | Hugging Face |
| BiRefNet_lite original | Segmentación única | 1024 px | MIT | No empaquetado para web | Hugging Face |
| onnx-community/BiRefNet_lite-ONNX | Conversión ONNX de BiRefNet_lite | 1024 px | MIT | Posible, sin variantes WebGPU específicas documentadas | Hugging Face |
| SAM 2.1 Hiera tiny | Segmentación promptable | no disponible | Apache-2.0 | No de forma nativa | Hugging Face |

La diferencia frente a los checkpoints originales no está en calidad de segmentación, sino en el empaquetado: variantes por hardware, nombres de fichero estables para consumo desde una aplicación y separación por niveles de calidad.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier mérito o defecto de segmentación corresponde a los checkpoints upstream.
- Licencia mixta y con zonas grises: los pesos son MIT o Apache-2.0, pero DIS5K restringe el uso comercial del dataset, Distinctions-646 pide uso no comercial y SA-1B está catalogado por Meta como solo para investigación. La extensión de esos términos a los pesos entrenados no está resuelta legalmente y el propio autor remite a una evaluación propia del usuario.
- Riesgo de errores en bordes finos, transparencias y objetos poco contrastados, inherente a la segmentación; el matting de ViTMatte mitiga pero no elimina los halos.
- Dependencia del soporte del navegador: sin WebGPU o sin shader-f16 la calidad y la latencia caen a la ruta WASM o f16w.
- Sin documentación de sesgos, límites de resolución distintos de 512 y 1024 px, ni métricas de calidad publicadas.
- Repositorio con cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni garantía de mantenimiento a largo plazo.
- El tamaño de 0,9 GB implica una primera carga considerable para el usuario final si se descargan todas las variantes; conviene cargar solo la que corresponda al hardware detectado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arabybrand/abremove-models
- BiRefNet_lite (upstream): https://huggingface.co/ZhengPeng7/BiRefNet_lite
- BiRefNet_lite ONNX (onnx-community): https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- BiRefNet_lite 512 (studioludens): https://huggingface.co/studioludens/birefnet-lite-512
- ViTMatte small distinctions-646 (hustvl): https://huggingface.co/hustvl/vitmatte-small-distinctions-646
- ViTMatte small ONNX (Xenova): https://huggingface.co/Xenova/vitmatte-small-distinctions-646
- SAM 2.1 Hiera tiny (facebook): https://huggingface.co/facebook/sam2.1-hiera-tiny
- SAM 2.1 Hiera tiny ONNX (onnx-community): https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX
