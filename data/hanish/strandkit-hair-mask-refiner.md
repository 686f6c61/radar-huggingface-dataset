# Hanish/strandkit-hair-mask-refiner

## Resumen

StrandKit Hair Mask Refiner es un modelo de vision por computador muy pequeno (20.237 parametros entrenables) desarrollado por Hanish Keloth que refina una mascara previa de segmentacion de cabello en imagenes. No opera sobre fotos en bruto: requiere como entrada la salida del MediaPipe Hair Segmenter y dos puntos de referencia oculares, y produce una mascara de probabilidad refinada de 96x96 que se reconstruye a 512x512. Su tarea concreta es recuperar la region de cabello cuando un objeto opaco la tapa parcialmente.

La relevancia del modelo esta en su tamano y su despliegue: cada checkpoint LiteRT ocupa 83.760 bytes y se ejecuta en CPU, lo que permite inferencia on-device en navegador (WebAssembly) o dispositivos con recursos limitados. El autor publica cuatro variantes de pesos (`historical`, `refit-6217`, `covers-6217` y `mixed-6217`) entrenadas con distintas recetas de oclusion sintetica, ademas de un preprint tecnico sin revision por pares, un explorador de 8.240 mascaras y un repositorio con el codigo de entrenamiento.

El modelo forma parte de StrandKit Research (v0.1.0), un proyecto de investigacion centrado en la robustez de mascaras de cabello bajo oclusion. Su licencia Apache 2.0 y su formato LiteRT lo hacen facil de integrar en pipelines de imagen ya existentes que usen MediaPipe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta sobre tensor de entrada 96x96x8 (arquitectura exacta no disponible) |
| Parametros totales | 20.237 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentacion de imagen) |
| Tipos de cuantizacion | No disponible (los checkpoints LiteRT ocupan 83.760 bytes cada uno) |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 (pesos); paper y mediciones bajo CC BY 4.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El modelo es una red compacta de 20.237 parametros entrenables que consume un tensor `float32` de forma `[1, 96, 96, 8]`. Los ocho canales de entrada son RGB normalizado, luminancia relativa, rango de luminancia local, coordenadas horizontales absolutas y verticales con signo relativas a la cara, y una probabilidad previa (la mascara del MediaPipe Hair Segmenter). La salida es un mapa de probabilidad `float32` de forma `[1, 96, 96, 1]` que se reconstruye a una mascara de 512x512 siguiendo el codigo de `src/correction.js`. La arquitectura interna de la red no se detalla en la informacion disponible.

El entrenamiento se realizo sobre datos sinteticos de oclusion: retangulos solidos, rayados y horizontales oscuros superpuestos sobre retratos sinteticos (103 retratos y tres semillas de entrenamiento por receta). Se publican cuatro checkpoints: `historical.tflite` (modelo original congelado), `refit-6217.tflite` (reentrenamiento estandar con los tensores publicos), `covers-6217.tflite` (anade cubiertas solidas durante el entrenamiento) y `mixed-6217.tflite` (anade textura a algunas cubiertas). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, dado que no es un modelo generativo de texto.

## Capacidades

- Refinamiento de mascaras de segmentacion de cabello a partir de una mascara previa de MediaPipe.
- Recuperacion de regiones de cabello ocluidas por objetos opacos (rectangulos solidos, rayados o oscuros).
- Inferencia en CPU con modelos LiteRT de 83.760 bytes, apta para despliegue on-device y WebAssembly.
- Procesamiento de imagenes mediante reconstruccion de mascaras de 96x96 a 512x512.
- Integracion en pipelines existentes de MediaPipe que ya dispongan de la mascara base y de dos landmarks oculares.
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes, sintesis de cabello ni identificacion de personas.

## Casos de uso

- Efectos de realidad aumentada en navegador: el modelo cabe en un runtime WebAssembly y refina la mascara de cabello en CPU cuando un objeto tapa parte del pelo, algo habitual en filtros de videollamada o probadores virtuales.
- Filtros de coloracion de cabello en apps moviles: se ejecuta on-device sin GPU dedicada y mejora la mascara base cuando el usuario lleva sombrero, gafas de sol o la mano cerca de la cabeza.
- Segmentacion para fondos virtuales: proporciona una mascara de cabello mas precisa que la de MediaPipe sola cuando hay oclusiones parciales, reduciendo artefactos en el borde del pelo.
- Preprocesado en pipelines de edicion fotografica: se puede encadenar tras MediaPipe para ajustar la mascara antes de operaciones de retoque o reiluminacion.
- Investigacion en robustez de segmentacion: los cuatro checkpoints con recetas distintas y los logs publicados permiten reproducir y comparar el efecto de entrenar con cubiertas solidas, rayadas o mixtas.
- Evaluacion de calidad de mascaras en entornos controlados: el runtime de ejemplo con retratos sinteticos y pruebas de oclusion sirve para validar el comportamiento del modelo antes de integrarlo en produccion.
- Prototipado rapido en dispositivos de baja potencia: dado el tamaño de 83.760 bytes por checkpoint, es viable desplegarlo en hardware embebido con CPU sin acelerador.

## Benchmarks y rendimiento

Tabla de fraccion media del interior del objeto mal etiquetado como cabello (menor es mejor), sobre 103 retratos sinteticos y tres semillas por receta:

| Objeto de oclusion | Base | Standard | Flat | Mixed |
|---|---:|---:|---:|---:|
| Rectangulo solido inclinado | 11.38% | 72.35% | 1.78% | 20.80% |
| Rectangulo rayado | 27.79% | 80.97% | 60.26% | 45.77% |
| Rectangulo horizontal oscuro | 51.86% | 86.42% | 12.15% | 63.19% |

El modelo original mejoro la solapamiento medio limpio frente a recortes estimados de 0.8555 a 0.9005 en la extension de 103 retratos. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU y cada checkpoint pesa 83.760 bytes.
- GPU recomendadas: no disponible; el diseno apunta a ejecucion en CPU, por lo que no requiere GPU.
- Cabe en cualquier CPU consumer: el runtime de referencia es WebAssembly y se ejecuta en navegador; las pruebas requieren Node.js 22.12 o superior en el servidor local de demo.
- Opciones de despliegue: runtime LiteRT/TFLite, MediaPipe (libreria declarada en la model card) y el runtime WebAssembly incluido en la release v0.1.0 del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| StrandKit Hair Mask Refiner | 20.237 | Refinamiento de mascara de cabello bajo oclusion | Apache 2.0 | Hugging Face, GitHub (v0.1.0) |
| MediaPipe Hair Segmenter | No disponible | Segmentacion base de cabello | No disponible en la informacion | Uso como dependencia previa en el pipeline |
| Alternativas de segmentacion de cabello comparables | No disponible | No disponible | No disponible | No disponible |

La informacion disponible solo identifica a MediaPipe Hair Segmenter como componente obligatorio del pipeline; no se han publicado comparativas con otros modelos de refinamiento de mascaras.

## Limitaciones y advertencias

- El modelo no acepta fotos en bruto: exige la salida del MediaPipe Hair Segmenter y dos landmarks oculares como entrada.
- La evaluacion se realizo unicamente con retratos sinteticos y oclusiones artificiales; no se ha demostrado precision en camaras reales, en ninguna poblacion concreta, ni calidad de generacion de peinados.
- No es apto para aplicaciones sanitarias segun el propio autor.
- No sintetiza cabello ni identifica personas.
- Las mascaras de referencia de la extension de 103 retratos dependen parcialmente de MediaPipe, lo que introduce sesgo en las metricas.
- La variante "Standard" empeora notablemente el etiquetado del interior de la oclusion frente a la Base (por ejemplo, 72.35% frente a 11.38% en rectangulo solido inclinado); la eleccion de checkpoint afecta de forma critica al resultado.
- El preprint que documenta el trabajo es asistido por IA y no ha pasado revision por pares.
- La licencia Apache 2.0 aplica a los pesos originales de StrandKit; los modelos de terceros de soporte se distribuyen bajo sus propios terminos (ver `THIRD_PARTY.md`).
- No se han publicado sesgos conocidos, riesgos de alucinacion (no aplica a un modelo de segmentacion) ni datos de idioma; el modelo no tiene componente linguistico.
- El repositorio tiene tamano 0.0 GB y 69 descargas en el momento de la consulta; el soporte de la comunidad es minimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanish/strandkit-hair-mask-refiner
- Explorador de mascaras: https://huggingface.co/spaces/Hanish/strandkit-mask-explorer
- Experimento en navegador: https://hanishkeloth.github.io/strandkit-research/#stripes
- Preprint: https://hanishkeloth.github.io/strandkit-research/paper/
- Datos por retrato y definicion de metricas: https://hanishkeloth.github.io/strandkit-research/data/
- Codigo y entrenamiento (v0.1.0): https://github.com/hanishkeloth/strandkit-research/tree/v0.1.0
- Pares exportados y logs: https://github.com/hanishkeloth/strandkit-research/tree/v0.1.0/research/pairs
- Codigo de construccion de caracteristicas y reconstruccion: https://github.com/hanishkeloth/strandkit-research/blob/v0.1.0/src/correction.js
- Terminos de terceros: https://github.com/hanishkeloth/strandkit-research/blob/v0.1.0/THIRD_PARTY.md
- Release standalone: https://github.com/hanishkeloth/strandkit-research/releases/tag/v0.1.0
- DOI del preprint: https://doi.org/10.5281/zenodo.25569109
- BibTeX: https://hanishkeloth.github.io/strandkit-research/paper/citation.bib
