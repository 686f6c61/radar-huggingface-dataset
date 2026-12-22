# ddalcu/FLiTo-MLX-Serve-fp16

## Resumen

FLiTo-MLX-Serve-fp16 es una conversión a MLX en precisión float16 del generador `flito_1step` de apple/FLiTo, un modelo de imagen a 3D que produce un Gaussian splat o una malla con colores por vértice a partir de una única fotografía en un solo paso. Lo publica el usuario ddalcu como adaptación para mlx-serve, un servidor de inferencia para Apple Silicon, de modo que el modelo pueda servirse mediante una API HTTP local compatible con el endpoint `/v1/3d/generations`.

El modelo hereda la arquitectura y los pesos de apple/FLiTo e incorpora pesos auxiliares de DINOv2, TRELLIS y BiRefNet (según el archivo `NOTICE` del repositorio), lo que permite extraer características de la imagen, generar la representación 3D y recortar el fondo cuando la foto no tiene transparencia. Su relevancia práctica radica en que permite reconstrucción 3D a partir de una sola imagen directamente en hardware Apple Silicon, sin depender de GPU NVIDIA ni de servicios en la nube.

El repositorio ocupa 3,8 GB y se distribuye bajo licencia apple-amlr, restringida a investigación no comercial. No se dispone de información sobre número de parámetros, longitud de contexto ni idiomas soportados, ya que no es un modelo de lenguaje sino un pipeline de imagen a 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de imagen a 3D de un solo paso; componentes DINOv2, TRELLIS y BiRefNet según NOTICE) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: una imagen) |
| Tipos de cuantizacion | float16 (fp16); no se documentan otras |
| Idiomas soportados | No disponible (modelo no textual) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License, solo investigación no comercial) |
| Formato de pesos | MLX (repositorio de 3,8 GB, librería mlx) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna detallada del generador `flito_1step` de apple/FLiTo. La model card indica que se trata de un generador de un solo paso que transforma una fotografía en una representación 3D, con dos salidas posibles: Gaussian splats o mallas con color por vértice. El pipeline integra pesos de DINOv2 (extracción de características visuales), TRELLIS (generación 3D) y BiRefNet (segmentación de primer plano para recortar el fondo cuando la imagen de entrada no tiene transparencia).

Esta conversión concreta aplica cuantización float16 y empaqueta los pesos en formato MLX para su ejecución en Apple Silicon mediante mlx-serve. No se dispone de datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, que además no son habituales en modelos de generación 3D.

## Capacidades

- Generación de representaciones 3D a partir de una única imagen (image-to-3D) en un solo paso.
- Tres modos de geometría de salida seleccionables mediante el parámetro `geometry`: `discs` (por defecto), `splat` (Gaussian splatting) y `mesh` (malla con colores por vértice).
- Recorte automático del fondo: si la fotografía de entrada no tiene fondo transparente, el pipeline segmenta el objeto antes de generar el 3D.
- Servicio mediante API HTTP local con mlx-serve, en el endpoint `/v1/3d/generations`, aceptando la imagen en base64.
- Ejecución en Apple Silicon aprovechando el backend MLX.
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado rápido de assets 3D para videojuegos o realidad aumentada: a partir de una foto de un objeto se obtiene un Gaussian splat o una malla coloreada que puede importarse en visores o motores compatibles, acelerando la creación de borradores sin modelado manual.
- Catálogo de productos en 3D para comercio electrónico: convertir fotografías de producto en representaciones 3D navegables para vistas interactivas, aprovechando el recorte automático de fondo cuando las fotos no son transparentes.
- Investigación en visión por computador y generación 3D: el modelo sirve como referencia reproducible en Apple Silicon para experimentos de reconstrucción monocular, comparando salidas `splat` frente a `mesh`.
- Digitalización de objetos físicos para documentación o patrimonio: fotografiar una pieza y generar una malla coloreada como registro preliminar, útil en flujos donde no hay acceso a escáneres 3D.
- Integración en pipelines locales de diseño: mediante mlx-serve, un script puede enviar imágenes por HTTP al endpoint `/v1/3d/generations` y encadenar la salida con herramientas de renderizado o conversión de formato.
- Educación y demostraciones técnicas: servir el modelo en un Mac para mostrar en directo el flujo completo de imagen a 3D en un solo paso, sin infraestructura en la nube.
- Generación de contenido para visores Gaussian splatting: el modo `splat` produce directamente representaciones compatibles con visores de splatting, útil para pruebas de renderizado en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 3,8 GB en float16, por lo que se requiere al menos esa cantidad de memoria unificada más el espacio de trabajo para la inferencia; no se documenta un mínimo oficial.
- GPU recomendadas: hardware Apple Silicon (serie M), al ser un modelo MLX; no se especifican modelos concretos en la información disponible.
- Compatibilidad con GPU consumer: no aplica a GPU NVIDIA/AMD, ya que el formato es MLX y está orientado a Apple Silicon.
- Opciones de despliegue: mlx-serve (servidor HTTP con endpoint `/v1/3d/generations`); no se documentan otras opciones como vLLM, llama.cpp u Ollama, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables (parámetros, contexto, rendimiento o licencia de alternativas de imagen a 3D). La única referencia directa es el modelo base apple/FLiTo, del que esta ficha es una conversión a MLX float16 para mlx-serve; la comparativa cuantitativa con otras alternativas queda como no disponible.

## Limitaciones y advertencias

- Licencia apple-amlr: uso exclusivamente de investigación no comercial; cualquier uso comercial requiere autorización expresa de Apple.
- El repositorio incluye pesos de terceros (DINOv2, TRELLIS y BiRefNet) con sus propias licencias, detalladas en el archivo `NOTICE`; es necesario revisarlas antes de cualquier uso.
- La entrada se limita a una única imagen; no se documenta soporte para múltiples vistas ni para texto como condición.
- No hay información publicada sobre sesgos, tasas de error o calidad de reconstrucción; el riesgo de geometrías incorrectas o incompletas en objetos complejos, oclusivos o con materiales especulares no puede descartarse y debe validarse por caso de uso.
- El modelo está restringido a Apple Silicon por su formato MLX; no es portable directamente a otros backends sin reconversión.
- Repositorio con muy poca adopción (13 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados; conviene tratarlo como experimental.
- No se documentan requisitos mínimos de memoria ni límites de tamaño de imagen de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ddalcu/FLiTo-MLX-Serve-fp16
- Modelo base apple/FLiTo: https://huggingface.co/apple/FLiTo
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
