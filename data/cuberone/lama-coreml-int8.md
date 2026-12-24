# cuberone/LaMa-CoreML-INT8

## Resumen

LaMa-CoreML-INT8 es una conversión cuantizada del modelo LaMa (Large Mask Inpainting) para Core ML, empaquetada como `LaMa-INT8.mlpackage` y pensada para ejecución local en macOS sobre Apple silicon. Lo publica el usuario cuberone como derivado de `mlboydaisuke/LaMa-CoreML`, que a su vez parte del LaMa original desarrollado por Roman Suvorov y colaboradores (Samsung AI). El modelo resuelve tareas de inpainting de imagen: dado un lienzo RGB de 800 × 800 píxeles y una máscara binaria de 800 × 800, reconstruye las zonas enmascaradas a partir del contexto circundante.

La aportación de esta variante es la cuantización selectiva de pesos a INT8 con signo por canal de salida (coremltools 9.0). Se comprimen 219 de los 225 kernels convolucionales, manteniendo en precisión completa las cinco primeras convoluciones, la proyección RGB final y las constantes de Fourier, mientras la computación sigue siendo en punto flotante. El repositorio ocupa unos 0,1 GB, lo que facilita el despliegue en aplicaciones de escritorio macOS sin depender de la nube. No se utilizó ningún dato de entrenamiento nuevo. El modelo se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de inpainting (LaMa / Fast Fourier Convolutions), convertida a Core ML |
| Parametros totales | no disponible (pesos cuantizados almacenados en `weight.bin`: 56.432.832 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 800 × 800 píxeles (imagen RGB y máscara en escala de grises) |
| Tipos de cuantizacion | INT8 con signo por canal de salida en 219 de 225 kernels convolucionales; punto flotante en el resto |
| Idiomas soportados | no disponible (el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquete Core ML (`.mlpackage`: `Manifest.json`, `model.mlmodel`, `weight.bin`) |

## Arquitectura y entrenamiento

LaMa es una arquitectura de inpainting basada en convoluciones incrementales y convoluciones de Fourier en frecuencia, diseñada para completar huecos grandes de forma coherente con la estructura global de la imagen. Esta versión mantiene la topología de la conversión original a Core ML de Daisuke Majima (john-rocky), pero introduce cuantización INT8 selectiva: se cuantizan los pesos de 219 kernels convolucionales con cuantización con signo por canal de salida, dejando sin cuantizar las cinco primeras capas, la proyección RGB de salida y las constantes de Fourier. La inferencia se ejecuta en punto flotante con pesos INT8, probado en Apple silicon con `MLComputeUnits.all`.

No se aportan datos sobre el proceso de entrenamiento original dentro de la información disponible: la model card no indica número de tokens, composición del dataset, ni etapas de RLHF o ajuste fino. Se especifica explícitamente que esta derivación no ha utilizado datos nuevos de entrenamiento. El paquete incluye una tabla de integridad con tamaños y hashes SHA-256 de `Manifest.json`, `model.mlmodel` y `weight.bin` para verificar la reproducción exacta de los pesos.

## Capacidades

- Inpainting de imagen guiado por máscara: rellena regiones marcadas con valor 255 usando los píxeles de contexto marcados con 0.
- Reconstrucción de estructuras y texturas locales coherentes con el contexto circundante.
- Procesamiento exclusivamente local y sin conexión, gracias a la compilación en Core ML.
- Entrada y salida fijas: imagen RGB de 800 × 800 píxeles; salida RGB de 800 × 800 que debe componerse con la máscara original para conservar el resto de píxeles.
- Ejecución en Apple silicon mediante `MLComputeUnits.all` (CPU, GPU y Neural Engine según disponibilidad).
- No soporta texto, tool calling, agentes, visión general ni razonamiento multi-paso: es un modelo puramente imagen-a-imagen.

## Casos de uso

- Eliminación de objetos en fotografías para aplicaciones de retoque en macOS: el usuario pinta una máscara y LaMa rellena el hueco con contexto circundante en local, sin subir imágenes a servidores.
- Restauración de zonas dañadas en escaneos y documentos: resultados coherentes en fondos lisos, útil para eliminar marcas, sellos o manchas antes de archivar.
- Limpieza de capturas de pantalla y renders: eliminar anotaciones, cursores o artefactos mediante máscaras seleccionadas por el usuario.
- Edición interactiva en herramientas de diseño: borrador de relleno rápido en lienzos de 800 × 800 o redimensionados, integrado como servicio Core ML dentro de una app macOS.
- Preparación de datos de entrenamiento: tapar artefactos u obstáculos en imágenes de un dataset antes de procesos posteriores de etiquetado o aumento.
- Procesos de privacidad local: difuminar o tapar selectivamente elementos sensibles en imágenes que no deben salir del dispositivo, ejecutando el modelo en Apple silicon on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (FID, PSNR, SSIM, LPIPS) ni comparaciones numéricas con LaMa original u otras variantes cuantizadas. Tampoco se reportan latencias ni throughput medidos.

## Requisitos de hardware

- Ejecución en Apple silicon (macOS), tal como se indica en la model card; probado con `MLComputeUnits.all`.
- Tamaño del paquete: 0,1 GB en el repositorio; `weight.bin` ocupa 56.432.832 bytes (unos 54 MiB). La huella en VRAM/unified memory es reducida y cabe en Mac con memoria unificada modesta (no se especifica el mínimo exacto).
- No está preparado para GPU NVIDIA ni para despliegue con vLLM, llama.cpp, Ollama o TGI: el formato `.mlpackage` es específico de Core ML.
- Requiere compilar `LaMa-INT8.mlpackage` mediante Core ML y conservar la estructura de directorios del paquete.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Entrada | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cuberone/LaMa-CoreML-INT8 | 800 × 800 RGB + máscara | INT8 selectivo (219/225 kernels) | Core ML (.mlpackage) | Apache 2.0 | Hugging Face |
| mlboydaisuke/LaMa-CoreML | 800 × 800 RGB + máscara | Punto flotante (sin cuantizar) | Core ML | no disponible en la ficha | Hugging Face |
| LaMa original (advimman/lama) | Resolución variable | Punto flotante | PyTorch | Apache 2.0 | Hugging Face y GitHub |

La comparativa es estructural, ya que no hay métricas de calidad publicadas para ninguna de las tres variantes en la información disponible. Frente a `mlboydaisuke/LaMa-CoreML`, esta versión reduce el peso de 219 kernels y mantiene en flotante las capas críticas; frente al LaMa original en PyTorch, gana portabilidad en Apple silicon a cambio de una resolución fija y del empaquetado propietario Core ML.

## Limitaciones y advertencias

- Riesgo de alucinación visual: la model card advierte de que el relleno puede inventar detalles, especialmente en superficies con patrones y en áreas faltantes extensas.
- Resolución fija de 800 × 800: las imágenes de mayor tamaño deben escalarse o procesarse por parches, lo que puede introducir artefactos en las uniones.
- Se debe componer la salida con la máscara original para preservar los píxeles no enmascarados; usar la salida completa alteraría zonas fuera del hueco.
- Requiere Apple silicon y compilar el `.mlpackage` con Core ML; no es directamente ejecutable en Linux, Windows ni GPU NVIDIA.
- No hay métricas objetivas publicadas que cuantifiquen la pérdida de calidad por la cuantización INT8 selectiva.
- Sesgos y comportamiento en dominios específicos (caras, texto impreso, escenas nocturnas) no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el crédito de LaMa (Roman Suvorov y colaboradores), la conversión de Daisuke Majima y esta cuantización de cuberone debe mantenerse.
- Repositorio con 0 descargas y 0 likes: es una publicación muy reciente (creada el 2026-12-23) y sin validación comunitaria, por lo que conviene verificar los hashes del paquete antes de integrarlo en producción.

## Enlaces

- Modelo: https://huggingface.co/cuberone/LaMa-CoreML-INT8
- Modelo base: https://huggingface.co/mlboydaisuke/LaMa-CoreML
- Revisión usada del modelo base: https://huggingface.co/mlboydaisuke/LaMa-CoreML/tree/5ed76e3799ab4cad31381750d29880c267477e18
- Repositorio original de LaMa: https://github.com/advimman/lama
