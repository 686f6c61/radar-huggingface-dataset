# Hanish/strandkit-hair-mask-refiner

## Resumen

StrandKit hair mask refiner es un refinador de máscaras de segmentación de pelo desarrollado por Hanish Keloth dentro del proyecto StrandKit Research. No es un modelo generativo ni un segmentador completo: es una red convolucional pequeña (20.237 parámetros entrenables, exportada a LiteRT de 83.760 bytes) que toma como entrada la máscara previa producida por el MediaPipe Hair Segmenter junto con dos puntos de referencia oculares y la imagen original, y devuelve una máscara refinada de 96 × 96 que se reconstruye a 512 × 512.

Su relevancia radica en abordar un fallo concreto de los segmentadores de pelo en producción: objetos opacos que tapan el pelo (rectángulos, gafas, accesorios) son etiquetados erróneamente como pelo. El autor publica cuatro checkpoints con distintas recetas de entrenamiento (original, refit estándar, covers planos y covers mixtos) y evalúa cuantitativamente cuánto reduce cada uno la fracción del interior del objeto mal etiquetada como pelo, pasando en el mejor caso de un 1,78 % a un 60,26 % en el escenario de rectángulo rayado.

El modelo está pensado para ejecución en CPU on-device mediante LiteRT/TFLite y WebAssembly, con licencia Apache 2.0. Es un componente de investigación con preprint técnico sin revisión por pares, y sus propios autores advierten de que no demuestra precisión en cámaras reales ni aptitud para usos sanitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional pequeña (20.237 parámetros entrenables); entrada `[1,96,96,8]`, salida `[1,96,96,1]` |
| Parametros totales | 20.237 entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados en LiteRT/TFLite; el tamaño del fichero es de 83.760 bytes) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (pesos); el paper y las mediciones de investigación usan CC BY 4.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de muy baja capacidad (20.237 parámetros entrenables) que opera sobre un tensor de entrada de forma `[1,96,96,8]`. Los ocho canales de entrada son: RGB normalizado, luminancia relativa, rango de luminancia local, coordenada horizontal absoluta, coordenada vertical con signo relativa a la cara y la probabilidad de la máscara previa. La salida es un mapa de probabilidad float32 de forma `[1,96,96,1]` que, siguiendo el código de reconstrucción del repositorio (`src/correction.js`), se reescala a una máscara de 512 × 512.

El entrenamiento parte de la salida del MediaPipe Hair Segmenter y de dos landmarks oculares; no se puede pasar una foto en bruto directamente al modelo. Se publican cuatro checkpoints: `historical.tflite` (modelo original previo al congelado del snapshot de entrenamiento), `refit-6217.tflite` (reentrenamiento estándar con los tensores públicos de entrenamiento), `covers-6217.tflite` (añade coberturas sólidas durante el entrenamiento) y `mixed-6217.tflite` (añade textura a algunas coberturas de entrenamiento). Los tres últimos comparten semilla con la demo interactiva, y el repositorio incluye nueve exportaciones emparejadas y logs con dos semillas adicionales.

La innovación técnica destacable es el uso de datos sintéticos con oclusiones controladas (rectángulos sólidos, rayados, horizontales oscuros, etc.) para enseñar al refinador a no propagar la etiqueta de pelo dentro de objetos que tapan el cabello, manteniendo fijas posición, forma y ángulo del objeto durante la evaluación.

## Capacidades

- Refinamiento de máscaras de segmentación de pelo a partir de una máscara previa de MediaPipe Hair Segmenter y dos landmarks oculares.
- Detección de oclusiones opacas sobre el pelo (rectángulos sólidos, rayados, horizontales oscuros y otros objetos sintéticos) para evitar que se etiqueten como pelo.
- Ejecución en CPU on-device mediante LiteRT/TFLite y runtime WebAssembly en navegador.
- Entrada multimodal de bajo nivel: imagen RGB, luminancia, coordenadas relativas a la cara y probabilidad previa.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No sintetiza pelo ni identifica personas; solo corrige la máscara.

## Casos de uso

- Filtros y efectos de pelo en apps móviles: el refinador se ejecuta en CPU entre el MediaPipe Hair Segmenter y el compositor de efectos, evitando que gafas, sombreros o accesorios opacos se pinten como pelo en el render final.
- Pruebas de realidad aumentada con oclusiones: al mantener fija la geometría del objeto y corregir solo la etiqueta de pelo, se pueden superponer accesorios virtuales sobre el cabello sin artefactos en las zonas tapadas.
- Procesado por lotes de retratos en servidor sin GPU: el modelo ocupa 83.760 bytes y corre en CPU, por lo que se puede encadenar tras MediaPipe en pipelines de edición fotográfica masiva.
- Demo interactiva en navegador: el repositorio incluye un runtime WebAssembly y ejemplos sintéticos que permiten reproducir el experimento de occlusión (B070 · Fringe, Occlusion test, Flat, Striped rectangle) sin instalar dependencias nativas.
- Investigación sobre robustez a oclusiones: los cuatro checkpoints y los logs con tres semillas permiten comparar recetas de aumento de datos (covers planos frente a mixtos) en un caso controlado.
- Validación de pipelines de segmentación capilar: sirve como etapa de post-proceso para medir y reducir la tasa de falsos positivos de pelo en regiones ocluidas antes de integrar un segmentador en producción.

## Benchmarks y rendimiento

Fracción media del interior del objeto mal etiquetada como pelo (medias sobre 103 retratos sintéticos y tres semillas de entrenamiento por receta):

| Objeto | Base | Standard | Flat | Mixed |
|---|---:|---:|---:|---:|
| Rectángulo sólido inclinado | 11,38 % | 72,35 % | 1,78 % | 20,80 % |
| Rectángulo rayado | 27,79 % | 80,97 % | 60,26 % | 45,77 % |
| Rectángulo horizontal oscuro | 51,86 % | 86,42 % | 12,15 % | 63,19 % |

El modelo original elevó el solapamiento medio limpio con recortes estimados de 0,8555 a 0,9005 sobre la extensión de 103 retratos. El autor advierte de que esas máscaras de referencia dependen en parte de MediaPipe y que la prueba sintética no establece precisión en cámaras reales.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para CPU y su fichero LiteRT pesa 83.760 bytes.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU de móvil, escritorio o navegador vía WebAssembly.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU, al ser un modelo de 20.237 parámetros.
- Opciones de despliegue: LiteRT/TFLite, runtime WebAssembly incluido en el release v0.1.0 del repositorio, y ejecución con Node.js 22.12 o superior mediante `npm start` en `http://127.0.0.1:8044/`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StrandKit hair mask refiner | 20.237 entrenables | no aplica | Refinamiento de máscara de pelo bajo oclusión | Apache 2.0 | Hugging Face y GitHub (release v0.1.0) |
| MediaPipe Hair Segmenter | no disponible | no aplica | Segmentación de pelo (etapa previa) | Términos upstream de MediaPipe | Distribuido por Google; se usa como entrada del refinador |
| Otros refinadores de máscara de pelo | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos públicos de benchmarks de modelos comparables en la información proporcionada; la comparación relevante es con el propio MediaPipe Hair Segmenter, cuya salida alimenta al refinador.

## Limitaciones y advertencias

- El modelo no puede recibir una foto en bruto: requiere la máscara previa del MediaPipe Hair Segmenter y dos landmarks oculares.
- La evaluación se realiza sobre 103 retratos sintéticos; no demuestra precisión en cámaras reales ni en ninguna población concreta.
- No se ha evaluado la calidad de generación de peinados ni la aptitud para usos sanitarios.
- Los pesos no sintetizan pelo ni identifican personas.
- El preprint técnico es asistido por IA y no ha pasado revisión por pares.
- Los modelos de terceros necesarios para el pipeline completo se distribuyen aparte bajo sus propios términos upstream.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero el refinador puede propagar errores de la máscara previa de MediaPipe.
- Uso comercial permitido por la licencia Apache 2.0 de los pesos; el paper y las mediciones usan CC BY 4.0.

## Enlaces

- Hugging Face: https://huggingface.co/Hanish/strandkit-hair-mask-refiner
- Experimento en navegador: https://hanishkeloth.github.io/strandkit-research/#stripes
- Preprint: https://hanishkeloth.github.io/strandkit-research/paper/
- Código y entrenamiento: https://github.com/hanishkeloth/strandkit-research/tree/v0.1.0
- Release standalone v0.1.0: https://github.com/hanishkeloth/strandkit-research/releases/tag/v0.1.0
- Código de construcción de features y reconstrucción: https://github.com/hanishkeloth/strandkit-research/blob/v0.1.0/src/correction.js
- Datos por retrato y definiciones de métricas: https://hanishkeloth.github.io/strandkit-research/data/
- Exportaciones y logs emparejados: https://github.com/hanishkeloth/strandkit-research/tree/v0.1.0/research/pairs
- Términos de terceros: https://github.com/hanishkeloth/strandkit-research/blob/v0.1.0/THIRD_PARTY.md
- BibTeX: https://hanishkeloth.github.io/strandkit-research/paper/citation.bib
