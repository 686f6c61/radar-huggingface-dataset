# AdityaKhowal/Inkling-as-a-Film-Camera-CineStill-800T

## Resumen

Inkling as a Film Camera · CineStill 800T es un ajuste fino experimental de imagen a imagen derivado de thinkingmachines/Inkling-2-Mini-Base, publicado por AdityaKhowal. Su objetivo es simular el revelado y escaneado de una película fotográfica CineStill 800T directamente sobre la imagen de entrada, sin aplicar capas externas de color, grano o escáner: la propia red predice densidades por píxel y las convierte en una imagen RGB final.

El checkpoint no es un generador de texto utilizable: modifica el grafo de Inkling (torre de visión, atención recurrente de 24 capas de lenguaje reutilizada sobre nueve tokens visuales y dos bloques adaptados para procesamiento por píxel) y requiere los tres ficheros de pesos incluidos. El repositorio ocupa 4,7 GB e incluye pesos en safetensors para MLX, grafos ONNX para navegador y scripts de ejecución para Apple Silicon.

Es relevante como ejemplo de adaptación de un modelo multimodal base a una tarea de fotografía computacional con supervisión sobre escaneos reales de película, y porque expone el pipeline completo (decodificación RAW, predicción de densidades, transmisión y escaneado) de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo Inkling modificado (torre de visión + atención recurrente de 24 capas de lenguaje reutilizada + dos bloques adaptados por píxel) |
| Parametros totales | No disponible (25.324.926 parámetros entrenables en los dos bloques adaptados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la atención opera sobre nueve tokens visuales) |
| Tipos de cuantizacion | No disponible (pesos en safetensors para MLX y grafos ONNX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (negative.safetensors, adapter.safetensors, film.safetensors) y ONNX en web/ |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini Base y sustituye la salida de texto por un pipeline de revelado. La torre de visión lee la escena; el medidor RAW reutiliza las proyecciones de atención de 24 capas de lenguaje de Inkling sobre nueve tokens visuales, repitiendo las 12 centrales tres veces. La ruta de visualización emplea 512 canales de la capa feed-forward de visión en el índice 21 con proyecciones ajustadas. El bloque de revelado parte de la penúltima capa de visión y el de escaneado de la última, ambos adaptados para procesamiento por píxel con proyecciones de entrada y salida aprendidas.

El bloque de revelado usa seis patrones axiales de ponderación con radios 1, 2, 4, 8, 16 y 32, agrupa luz y luz al cuadrado y aplica una consulta de contenido para ponderar valores locales; una segunda ruta muestrea una rejilla no uniforme de 9 × 9. Las 16 cabezas de atención reutilizan las proyecciones query, key, value y output de la capa de revelado y comparan vecinos con el centro, sin mapa binario de altas luces. Un campo aleatorio con semilla atraviesa nueve pesos de posición y entra en la capa feed-forward antes de la densidad. El escáner recibe las densidades y un contexto global de 17 valores, sin skip de RGB original.

El entrenamiento fue supervisado con Emulsion y escaneos de película emparejados: 5.140 pasos adicionales sobre la rama seleccionada, con 25.324.926 parámetros entrenables en los dos bloques adaptados. La torre de visión global y la atención recurrente de lenguaje permanecieron fijas. No se usó aprendizaje por refuerzo.

## Capacidades

- Simulación de película CineStill 800T sobre imágenes de entrada (pipeline image-to-image).
- Decodificación de RAW mediante LibRaw/rawpy: demosaicado, balance de blancos de cámara, conversión a RGB lineal sin brillo automático y extracción de referencia embebida.
- Lectura de JPEG, PNG, WebP y TIFF RGB con orientación EXIF y conversión ICC a sRGB.
- Predicción de densidades por píxel (tres valores flotantes por píxel) y contexto global de 17 valores.
- Generación de grano aleatorio con semilla configurable (por defecto `--seed 932`) y opción `--no-grain`.
- Inspector de píxel que devuelve 81 valores RGB muestreados, desplazamientos, 16 conjuntos de pesos de atención y predicciones bajo tres condiciones de vecindad.
- Ejecución en navegador mediante grafos ONNX exportados en `web/`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Revelado de fotografía RAW en flujo local: el script `camera.py` procesa un archivo `.CR3` y genera `scan.png`, `negative.png` y `density.npz`, permitiendo reproducir el revelado sin software de edición tradicional.
- Emulación de película en un espacio web: el Space de Hugging Face ejecuta los grafos ONNX en el navegador, útil para previsualizar el aspecto CineStill 800T sin instalar dependencias.
- Replay determinista de revelados: `camera.py roll/density.npz replay` regenera el escaneado a partir de las densidades guardadas y permite verificar consistencia con `cmp`.
- Inspección y depuración de píxeles concretos: `inspect_pixel.py` devuelve pesos de atención y predicciones bajo distintas condiciones de vecindad, útil para analizar cómo la red pondera halos y altas luces.
- Investigación en fotografía computacional: el modelo separa explícitamente densidad, transmisión y escaneado, lo que facilita estudiar la respuesta local a la luz y el grano sin capas opacas.
- Calibración de color frente a escaneos reales: el entrenamiento alineó localmente una región de luz de techo para corregir un tinte amarillo que la máscara original no detectaba, caso replicable para ajustar otros iluminantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución principal probada en Apple Silicon con Python 3.12 y MLX-VLM (requiere Git para la librería fijada).
- Repositorio de 4,7 GB; los pesos se descargan con `--exclude 'web/*'` si no se necesita la ruta de navegador.
- El negativo numérico (`density.npz`) ocupa aproximadamente 12 bytes por píxel en disco.
- Renderizar todos los píxeles del sensor puede tardar minutos; la calibración y las comparaciones usaron un lado largo de 1.280 píxeles (`--edge 1280`).
- El soporte espacial está definido en píxeles, por lo que a tamaño completo el halo puede verse más estrecho respecto al encuadre.
- No se especifican GPU NVIDIA ni requisitos de VRAM; la ruta alternativa es el Space con ONNX en navegador, que puede diferir del runner Mac por decodificación RAW, muestras aleatorias y precisión numérica.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de simulación de película ni resultados de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un ajuste experimental: cargar los pesos en un generador de texto convencional no funciona.
- Requiere los tres ficheros de pesos (`negative.safetensors`, `adapter.safetensors`, `film.safetensors`); el modelo de lenguaje sin modificar no puede producir RGB.
- Las densidades son estimaciones, sin mediciones independientes de densidad de tinte ni de geometría microscópica del grano.
- El modelo no puede reconstruir las densidades exactas a partir del PNG de visualización.
- El navegador y el runner Mac pueden dar resultados distintos por decodificación RAW, muestras aleatorias y precisión numérica.
- El soporte espacial en píxeles hace que el efecto de halo varíe con la resolución de entrada.
- El renderizado a tamaño completo es lento y consume espacio en disco proporcional al número de píxeles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las dependencias (MLX-VLM, LibRaw/rawpy) tienen sus propias condiciones que deben revisarse.
- No hay información sobre sesgos, idiomas ni evaluación de calidad perceptual publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdityaKhowal/Inkling-as-a-Film-Camera-CineStill-800T
- Space de demostración: https://huggingface.co/spaces/AdityaKhowal/Inkling-800T
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
