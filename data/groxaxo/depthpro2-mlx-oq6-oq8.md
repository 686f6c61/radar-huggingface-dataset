# groxaxo/DepthPro2-MLX-oQ6-oQ8

## Resumen

DepthPro2-MLX-oQ6-oQ8 es una colección no oficial de derivados cuantizados del modelo Depth Pro 2 de Apple, orientada a la estimación de profundidad monocular métrica sobre Apple Silicon mediante la librería MLX. El autor, groxaxo, publica tres variantes de precisión (BF16, oQ6-style y oQ8-style) para dos tamanos del modelo base (L y H+), empaquetadas como safetensors y distribuidas en subdirectorios dentro de un único repositorio de 5,1 GB.

El modelo resuelve la predicción de profundidad en metros a partir de una sola imagen RGB, manteniendo la resolución original y devolviendo tanto el mapa de profundidad como la longitud focal en píxeles. La innovación del autor no está en el modelo base, sino en el método de cuantización: adapta la técnica oQ (originalmente pensada para modelos de lenguaje) a un codificador de visión, cuantizando solo las capas lineales del encoder y preservando convoluciones, embeddings, normas, decodificador DPT y estimador focal en su precisión original.

Es relevante para desarrolladores que quieran ejecutar estimación de profundidad métrica en Macs con Apple Silicon sin renunciar a la fidelidad del modelo original: los resultados publicados muestran que oQ6-style reduce el tamano de pesos un 49% (L) y un 54% (H+) respecto a BF16, con un error de profundidad métrica mediano de 1,10% frente al 3,70% de la cuantización 4-bit original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión con decodificador DPT y cabeza de profundidad inversa y estimador focal (Depth Pro 2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | BF16 (FP32 en cabezas de profundidad inversa y focal), oQ6-style (cuantización afín por grupos de 64, tope de 6,7 bits por peso lineal del encoder), oQ8-style (MXFP8 weight-only por grupos de 32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apple-amlr |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Depth Pro 2 de Apple, un estimador de profundidad monocular métrica que combina un encoder de visión con un decodificador DPT y cabezas específicas para profundidad inversa y longitud focal. Los derivados de este repositorio no reentrenan el modelo: parten de los pesos originales de apple/DepthPro2-L, apple/DepthPro2-H y apple/DepthPro2-focal y aplican cuantización post-entrenamiento.

La innovación técnica reside en el método oQ adaptado a depth estimation. La cuantización estándar de oMLX preserva los encoders de visión a precisión completa, por lo que el autor la modifica para cuantizar solo las capas lineales del encoder. En oQ6-style se usan grupos de 64 con tres imágenes de calibración (hasta 48 tokens de entrada por capa lineal por imagen); las capas compiten por promoción a 8 bits según la reducción del error cuadrático relativo de salida por bit adicional, con un tope de 6,7 bits por peso lineal incluyendo escala y offset. En oQ8-style se aplica cuantización MXFP8 weight-only en grupos de 32 a las mismas capas. Ambos builds mantienen convoluciones, embeddings, normas, decodificador DPT y estimador focal en precisión base, con verificación de integridad byte a byte de los tensores preservados. No se dispone de información sobre el dataset de entrenamiento original ni sobre el número de tokens.

## Capacidades

- Estimación de profundidad monocular métrica: devuelve profundidad en metros a lo largo del eje óptico de la cámara.
- Predicción de longitud focal en píxeles; admite un argumento `f_px` cuando se dispone de focal calibrada.
- Salida a resolución original de la imagen de entrada, sin reescalado.
- Generación conjunta de mapa de profundidad y mapa de profundidad inversa.
- Ejecución nativa en Apple Silicon mediante MLX y MLX-VLM.
- Tres niveles de precisión seleccionables por bundle (BF16, oQ6-style, oQ8-style) para ajustar memoria y fidelidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D en dispositivos Apple: usar el mapa de profundidad métrica para generar nubes de puntos o mallas en apps de fotogrametría ejecutadas localmente en un Mac con Apple Silicon, aprovechando que la salida conserva la resolución original.
- Realidad aumentada en macOS/iOS: estimar la profundidad de una escena capturada por cámara para colocar objetos virtuales con escala métrica correcta, usando la focal estimada cuando no hay calibración.
- Edición fotográfica con desenfoque selectivo: generar máscaras de profundidad para aplicar bokeh sintético o separar primer plano y fondo en pipelines de postproducción, con el bundle oQ6-style como compromiso entre tamano (351 MiB en L) y fidelidad (1,10% de error mediano).
- Automoción y robótica de bajo coste: estimación de distancia a obstáculos a partir de una sola cámara RGB en prototipos, usando la variante H+ oQ8-style cuando se prioriza la menor precisión de error (0,43% mediano) sobre el consumo de memoria.
- Procesamiento por lotes en portátiles: análisis de grandes volúmenes de imágenes en un MacBook Air M5, donde el build L oQ6 cabe en 2.800 MiB de pico MLX a 720p y permite procesar sin GPU dedicada.
- Escaneo de documentos y digitalización: estimar la curvatura de páginas o la distancia de captura para corrección de perspectiva, aprovechando la salida métrica en metros.
- Investigación en visión por computador: comparar fidelidad de distintos esquemas de cuantización sobre un encoder de profundidad, usando los bundles publicados como referencia reproducible.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un MacBook Air M5 de 24 GB, con MLX 0.32.4 y MLX-VLM 0.8.1, imagen de Apple a 1280×720:

| Modelo | Precision | Pesos (MiB) | Mediana (ms) | Pico MLX (MiB) | Pearson profundidad inversa | Error mediano profundidad métrica |
|---|---|---:|---:|---:|---:|---:|
| L | BF16 | 686,1 | 626,4 | 3.135,0 | Referencia | Referencia |
| L | 4-bit original | 272,1 | 676,1 | 2.721,0 | 0,998817 | 3,70% |
| L | oQ6-style | 351,1 | 677,4 | 2.800,0 | 0,999911 | 1,10% |
| L | oQ8-style | 407,1 | 686,5 | 2.856,0 | 0,999781 | 1,33% |
| H+ | BF16 | 1.712,6 | 1.156,9 | 4.161,4 | Referencia | Referencia |
| H+ | 4-bit original | 562,6 | 1.213,1 | 3.014,4 | 0,999684 | 4,14% |
| H+ | oQ6-style | 782,5 | 1.248,3 | 3.234,4 | 0,999981 | 1,59% |
| H+ | oQ8-style | 937,6 | 1.292,6 | 3.387,9 | 0,999963 | 0,43% |

Latencia en otras entradas retenidas (modelo L): imagen nativa Apple 2.372,9 ms (BF16) frente a 2.532,6 ms (oQ6-style); motocicleta 252,1 ms frente a 270,2 ms; cohete 180,0 ms frente a 194,8 ms. El Pearson mínimo de profundidad inversa en cuatro condiciones fue 0,990357 para 4-bit original y 0,998852 para oQ6-style.

## Requisitos de hardware

- VRAM/pico de memoria unificada estimado a 720p: L BF16 3.135 MiB, L oQ6 2.800 MiB, L oQ8 2.856 MiB, L 4-bit 2.721 MiB; H+ BF16 4.161 MiB, H+ oQ6 3.234 MiB, H+ oQ8 3.388 MiB, H+ 4-bit 3.014 MiB.
- Hardware validado: MacBook Air M5 de 24 GB con alimentación de red y modo de bajo consumo desactivado.
- Cabe en Macs consumer con Apple Silicon; no se han publicado pruebas en GPUs NVIDIA ni en otros aceleradores.
- Despliegue: MLX 0.32.4 y MLX-VLM 0.8.1, con el predictor `DepthPro2Predictor`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 626–687 ms para L y 1.157–1.293 ms para H+ a 720p; en imágenes menores, 180–270 ms para L.
- BF16 resultó el más rápido en las pruebas de imagen fija; los builds oQ no ofrecieron ventaja de velocidad ni de pico de memoria frente al 4-bit original, solo mayor fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepthPro2-MLX-oQ6-oQ8 (este) | no disponible | no aplica | BF16, oQ6, oQ8 | apple-amlr | Hugging Face, MLX |
| Depth Pro 2 original (apple/DepthPro2-L, -H, -focal) | no disponible | no aplica | BF16/FP32 | apple-amlr | Hugging Face |
| Depth-Pro-2-MLX-4bit (pratikgx) | no disponible | no aplica | 4-bit | apple-amlr | Hugging Face, MLX |

No se dispone de datos de benchmarks comparativos con otros estimadores de profundidad monocular (MiDaS, Depth Anything, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no está respaldado por Apple y su licencia apple-amlr impone restricciones que deben revisarse antes de cualquier uso comercial.
- Solo funciona en Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- Es un modelo de visión: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La cuantización oQ6/oQ8 no mejora la velocidad ni el pico de memoria frente al 4-bit original; su única ventaja es la fidelidad respecto a BF16.
- Los benchmarks se limitan a un MacBook Air M5 de 24 GB y a un conjunto reducido de imágenes; la generalización a otras escenas no está validada.
- Riesgo de error en profundidad métrica en escenas con superficies reflectantes, transparentes o sin textura, inherente a la estimación monocular.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La fecha de creación indicada (2026-11-30) es futura respecto a la información habitual de Hugging Face y debe tratarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/groxaxo/DepthPro2-MLX-oQ6-oQ8
- Modelo base L: https://huggingface.co/apple/DepthPro2-L
- Modelo base H: https://huggingface.co/apple/DepthPro2-H
- Modelo base focal: https://huggingface.co/apple/DepthPro2-focal
- Bundles 4-bit de referencia: https://huggingface.co/pratikgx/Depth-Pro-2-MLX-4bit/tree/d6dd50a485b7ba1def00d6c74e087ead1672bf72
- Gráfico de comparación 720p: https://huggingface.co/groxaxo/DepthPro2-MLX-oQ6-oQ8/resolve/main/results/comparison-4bit/comparison-720p.png
