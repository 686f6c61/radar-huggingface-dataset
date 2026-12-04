# justindal/sharp-depthpro2-photo-coreml

## Resumen

Depth Pro 2 es un modelo de estimacion de profundidad monocular desarrollado por Apple Machine Learning Research, capaz de predecir mapas de profundidad metricos a partir de una sola imagen sin depender de metadatos de camara. Esta ficha documenta una conversion concreta a Core ML publicada por el usuario justindal bajo el identificador `sharp-depthpro2-photo-coreml`, pensada para su integracion en la aplicacion Sharp en iOS y macOS.

El repositorio contiene cuatro variantes del modelo (s, b, l, h) empaquetadas como `.mlpackage` con una ventana de un solo fotograma y dos funciones de resolucion (768x1024 y 1024x768) para fotos en formato 3:4 vertical y horizontal. Los pesos son identicos a los originales de Apple; la unica modificacion es la exportacion mediante coremltools 9.0 con el exportador oficial del repositorio `ml-depth-pro-2`.

Es relevante porque demuestra un flujo de despliegue en produccion de un modelo de profundidad de investigacion en el ecosistema Apple, con pesos en float16 y salida de profundidad inversa normalizada por distancia focal, lo que permite obtener metros reales a partir de la longitud focal en pixeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Depth Pro 2 de Apple; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (cuatro variantes: s, b, l, h; no se especifican recuentos) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float16 (entrada y pesos en los paquetes Core ML) |
| Idiomas soportados | no disponible (no aplica; tarea de vision) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), solo uso no comercial en investigacion |
| Formato de pesos | Core ML `.mlpackage` (coremltools 9.0) |
| Entrada | `frame`: float16 `(1, 3, H, W)`, RGB en [0, 1] |
| Salida | `inverse_depth`: `(1, H, W)`, profundidad inversa normalizada por focal |
| Resoluciones | 768x1024 y 1024x768 |
| Ventana temporal | 1 fotograma |
| Tamano del repo | 2,7 GB |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura interna del modelo base Depth Pro 2; se limita a indicar que los pesos son los originales de Apple y que la unica modificacion es la conversion a Core ML. No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino, ya que se trata de un modelo de vision y no de lenguaje.

La innovacion tecnica documentada en este repositorio es el proceso de exportacion: paquetes Core ML generados con el exportador oficial (`demo/export`, coremltools 9.0) en el commit `aa389cbb0b74341664ed663a0966c859905cd6c0` de `ml-depth-pro-2`, con ventana de un fotograma (`-w 1`) y dos funciones (`res_768x1024` y `res_1024x768`). A diferencia de los paquetes Core ML oficiales de Apple, que son 16:9 con ventana de 4 fotogramas para video, estos estan adaptados a fotos 3:4. La salida de profundidad inversa se normaliza por la distancia focal, de modo que la profundidad en metros se calcula como `f_px / (W * inverse_depth)`.

## Capacidades

- Estimacion de profundidad monocular a partir de una sola imagen (single-frame).
- Prediccion de profundidad metrica: la salida permite obtener metros reales si se conoce la focal en pixeles.
- Soporte de orientacion vertical y horizontal mediante dos funciones de resolucion (768x1024 y 1024x768).
- Ejecucion nativa en el ecosistema Apple a traves de Core ML (integracion en apps iOS y macOS).
- Entrada RGB normalizada en [0, 1] en float16, adecuada para pipelines de vision en dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje, por tratarse de un modelo de vision.
- No se documentan capacidades multilingues (no aplica).

## Casos de uso

- Medicion de profundidad en fotos dentro de la app Sharp: el paquete se descarga en la aplicacion y se usa para calcular mapas de profundidad metricos de fotos 3:4, aprovechando la salida normalizada por focal para convertir a metros.
- Efectos de desenfoque de fondo (bokeh) en apps de fotografia: el mapa de profundidad permite separar primer plano y fondo y aplicar desenfoque selectivo con control de apertura simulada.
- Segmentacion por profundidad en edicion de imagen: usar el mapa para aislar sujetos y aplicar ajustes locales (exposicion, color) solo en regiones cercanas o lejanas.
- Realidad aumentada basica en iOS: estimar la geometria de la escena a partir de una foto para colocar objetos virtuales con oclusion aproximada, dado que el modelo funciona con una sola imagen.
- Reconstruccion 3D aproximada a partir de fotos: generar nubes de puntos o mallas a partir del mapa de profundidad para visualizacion o modelado ligero.
- Preprocesado para pipelines de vision en dispositivo: usar la profundidad como caracteristica adicional en tareas de deteccion, seguimiento o clasificacion dentro de apps que ya corren sobre Core ML.
- Prototipado de investigacion en movil: evaluar el modelo de Apple en dispositivos sin necesidad de infraestructura GPU, gracias al empaquetado Core ML en float16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser paquetes Core ML en float16, el consumo depende de la variante (s, b, l, h) y del dispositivo; no se aportan cifras.
- GPU recomendadas: no disponible. El formato Core ML esta orientado a hardware Apple (Apple Silicon, Neural Engine, GPU integrada); no se documentan requisitos para A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible. La ejecucion esta pensada para dispositivos Apple, no para GPUs NVIDIA.
- Opciones de despliegue: Core ML (coremltools 9.0); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 2,7 GB, que incluye las cuatro variantes empaquetadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| sharp-depthpro2-photo-coreml (esta ficha) | no disponible (4 variantes) | no aplica | Depth estimation | apple-amlr (no comercial) | Core ML |
| Depth Pro 2 (Apple, original) | no disponible | no aplica | Depth estimation | apple-amlr | Pesos originales (no especificado) |
| Paquetes Core ML oficiales de Apple | no disponible | no aplica | Depth estimation (video 16:9, ventana 4) | apple-amlr | Core ML |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia apple-amlr: uso exclusivamente no comercial en investigacion. No se permite uso comercial sin autorizacion expresa de Apple.
- Los paquetes son derivados del modelo y no estan fabricados, soportados ni respaldados por Apple.
- Solo se soportan fotos 3:4 en dos resoluciones fijas (768x1024 y 1024x768); no hay soporte para video ni para otras relaciones de aspecto en esta conversion.
- La salida es profundidad inversa normalizada por focal; obtener metros requiere conocer `f_px` y aplicar la formula `f_px / (W * inverse_depth)`.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de vision, el riesgo principal es la imprecision en bordes, superficies reflectantes o escenas sin textura.
- No se aportan datos de robustez, evaluacion cuantitativa ni comparativas con otros metodos de profundidad.
- El repositorio tiene muy poca traccion (12 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- La licencia y el uso previsto deben verificarse contra el texto completo en `LICENSE_MODEL` antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/justindal/sharp-depthpro2-photo-coreml
- Licencia del modelo: https://github.com/apple-aiml-research/ml-depth-pro-2/blob/main/LICENSE_MODEL
- Repositorio oficial de Depth Pro 2: https://github.com/apple-aiml-research/ml-depth-pro-2
