# larsrefs/prism-lama

## Resumen

`larsrefs/prism-lama` es una copia sin modificar de `lama_fp32.onnx` procedente de `Carve/LaMa-ONNX` (revisión `c3c0c9e4`), que a su vez es un port a ONNX del modelo big-lama original de `advimman/lama`. Se trata de un modelo de inpainting de imágenes (eliminación de objetos) que el autor rehospeda para fijar un único fichero por commit y SHA-256 en su aplicación Prism. No aporta pesos nuevos ni cambios de arquitectura: es un mirror de conveniencia.

El modelo resuelve el problema de rellenar regiones enmascaradas de una imagen de forma realista, con una entrada fija de 512x512 píxeles RGB y una máscara binaria que indica el hueco a rellenar. La salida es el recorte completo con el hueco rellenado. Al estar en formato ONNX con opset 17, es directamente desplegable en runtimes de inferencia (onnxruntime, etc.) sin necesidad de PyTorch.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes, y el tamaño total es de 0,2 GB. Es útil para quien necesite un fichero ONNX de LaMa con hash verificado y licencia Apache-2.0, pero no representa una versión mejorada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LaMa (Large Mask Inpainting con convoluciones de Fourier), portado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 512x512) |
| Tipos de cuantizacion | no disponible (el fichero referenciado es `lama_fp32.onnx`, fp32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), fichero `lama_fp32.onnx` |

## Arquitectura y entrenamiento

LaMa (Resolution-robust Large Mask Inpainting with Fourier Convolutions) es una red de inpainting presentada en WACV 2022 por Suvorov, Logacheva, Mashikhin, Remizova, Ashukha, Silvestrov, Kong, Goka, Park y Lempitsky. Su innovación principal son las convoluciones de Fourier, que permiten un campo receptivo global y hacen al modelo robusto a máscaras grandes y a resoluciones variables. Los pesos originales fueron entrenados sobre Places2.

El fichero aquí alojado es un port a ONNX realizado por Carve, con opset 17 y entrada fija de 512x512. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de Places2, ni sobre si se aplicó RLHF/DPO (no aplica en un modelo de inpainting). El repositorio no documenta cambios respecto al original: es una copia literal con SHA-256 `1faef5301d78db7dda502fe59966957ec4b79dd64e16f03ed96913c7a4eb68d6`.

## Capacidades

- Inpainting de imágenes: rellena regiones enmascaradas (mask = 1 indica hueco) en recortes de 512x512 RGB.
- Eliminación de objetos: dado un recorte y una máscara, devuelve el recorte completo con el objeto eliminado y el fondo reconstruido.
- Entrada/salida bien definidas: `image` [1,3,512,512] float32 en rango 0..1; `mask` [1,1,512,512] float32; salida [1,3,512,512] float32 en rango 0..255.
- Ejecución en ONNX Runtime: no requiere PyTorch ni dependencias de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).
- No dispone de modo thinking, visión más allá del propio inpainting, audio ni otras modalidades.

## Casos de uso

- Eliminación de objetos en fotos de usuario: en una app de edición fotográfica como Prism, el usuario pinta una máscara sobre un objeto y el modelo rellena el hueco con el fondo circundante; la entrada fija de 512x512 obliga a recortar y reescalar la región de interés.
- Limpieza de marcas de agua o logotipos: se enmascara la zona y se reconstruye el fondo; adecuado para imágenes donde el parche cabe en 512x512.
- Restauración de fotografías antiguas: relleno de rasguños, manchas o zonas dañadas enmascaradas manualmente.
- Pipeline de preprocesado en visión por computador: eliminar objetos no deseados antes de pasar la imagen a un detector o clasificador, reduciendo falsos positivos.
- Generación de fondos sintéticos para data augmentation: borrar objetos de una escena para obtener versiones limpias del fondo y entrenar modelos de segmentación o detección.
- Edición interactiva en navegador o móvil: al ser ONNX con opset 17, puede ejecutarse con onnxruntime-web o onnxruntime-mobile sin servidor GPU, integrando la eliminación de objetos en el cliente.
- Verificación de integridad en producción: al estar fijado por commit y SHA-256, se usa como artefacto reproducible en pipelines de despliegue que requieren hash verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB y el fichero es fp32; la inferencia a 512x512 con un solo batch requiere aproximadamente 1-2 GB de VRAM, aunque no se dispone de medición oficial.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para producción con alto throughput, GPU de datacenter como A100 o H100, aunque el modelo es pequeño y no las aprovecha especialmente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con soporte ONNX.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML, Web, Mobile); también puede convertirse a otros formatos, pero el repositorio solo publica ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `larsrefs/prism-lama` | no disponible | 512x512 fijo | sin benchmarks publicados | Apache-2.0 | ONNX, 0 descargas |
| `Carve/LaMa-ONNX` (base) | no disponible | 512x512 fijo | sin benchmarks en la información | Apache-2.0 | ONNX, modelo base |
| `advimman/lama` (original) | no disponible | resolución variable | resultados en paper WACV 2022 | Apache-2.0 | PyTorch, código y pesos |
| big-lama (checkpoint oficial) | no disponible | resolución variable | resultados en paper WACV 2022 | Apache-2.0 | PyTorch |

La diferencia entre `prism-lama` y `Carve/LaMa-ONNX` es únicamente el rehospedaje del fichero; frente a `advimman/lama`, la versión ONNX pierde la flexibilidad de resolución variable al fijar la entrada en 512x512.

## Limitaciones y advertencias

- Es una copia sin modificar: no incorpora mejoras, fine-tuning ni correcciones respecto a `Carve/LaMa-ONNX`.
- Entrada fija de 512x512: imágenes mayores requieren recorte y reescalado, lo que puede degradar la calidad en regiones pequeñas o muy grandes.
- Riesgo de artefactos y alucinación visual en huecos grandes o con texturas complejas; LaMa reconstruye de forma plausible, no fiel al contenido original.
- Sesgos heredados del entrenamiento en Places2: mejor rendimiento en escenas naturales y urbanas que en dominios muy específicos (texto, rostros, documentos).
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar el aviso de licencia y la atribución a los autores originales y al port.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso en producción ni mantenimiento activo por parte del autor.
- No se documenta cuantización ni versiones reducidas; solo se referencia el fichero fp32.
- El SHA-256 publicado debe verificarse antes de desplegar, ya que el propósito declarado del rehospedaje es precisamente fijar integridad.

## Enlaces

- Hugging Face: https://huggingface.co/larsrefs/prism-lama
- Modelo base ONNX: https://huggingface.co/Carve/LaMa-ONNX
- Repositorio original LaMa: https://github.com/advimman/lama
- Paper (WACV 2022): "Resolution-robust Large Mask Inpainting with Fourier Convolutions", Suvorov et al.
