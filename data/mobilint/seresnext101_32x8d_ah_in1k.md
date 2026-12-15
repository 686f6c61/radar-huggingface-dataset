# mobilint/seresnext101_32x8d_ah_in1k

## Resumen

`mobilint/seresnext101_32x8d_ah_in1k` es una conversión y empaquetado del checkpoint `timm/seresnext101_32x8d.ah_in1k`, un clasificador de imágenes basado en SE-ResNeXt-101 (32x8d) preentrenado en ImageNet-1k. Lo publica Mobilint como parte de su colección de modelos compilados para su toolchain de aceleración NPU (formato MXQv7, librería `mobilint`), con el objetivo de ofrecer una variante lista para desplegar en hardware Aries-RB con modos de ejecución predefinidos.

El modelo no es una arquitectura nueva ni un modelo generativo: es un backbone convolucional de visión para clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia práctica radica en que incluye artefactos compilados y resultados de verificación reproducibles (release check 1.5.1) con una precisión top-1 de 0,84182 sobre las 50.000 imágenes de validación de ImageNet.

El repositorio ocupa aproximadamente 0,4 GB y contiene el artefacto MXQ (429.178.039 bytes) junto con los metadatos de compilación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt-101 (32x8d), red convolucional con bloques ResNeXt agrupados y módulos Squeeze-and-Excitation |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto compilado en formato MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes; sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); checkpoint original de timm en formato PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SE-ResNeXt-101 con ancho de grupo 32 y factor de expansion 8 (`32x8d`). Se trata de una red convolucional residual donde cada bloque aplica convoluciones agrupadas (ResNeXt) y un módulo Squeeze-and-Excitation que recalibra los canales mediante atención sobre el mapa de características. El checkpoint de origen es el publicado por `timm` bajo el nombre `seresnext101_32x8d.ah_in1k`, entrenado con el esquema de augmentación y receta de `timm` sobre ImageNet-1k.

La variante de Mobilint añade la compilación al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1) con el esquema de inferencia `all`. El artefacto soporta cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`. No se documentan detalles adicionales sobre el dataset de entrenamiento más allá de ImageNet-1k, ni sobre técnicas de regularización, destilación o ajuste fino posteriores.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales (el backbone puede reutilizarse para tareas downstream, aunque el artefacto publicado está orientado a clasificación).
- Inferencia compilada para el acelerador Aries-RB de Mobilint en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión generativo ni de salida en lenguaje natural: la salida es una distribución de probabilidad sobre clases.

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión por computador: el modelo devuelve la clase ImageNet más probable y puede integrarse como etapa de filtrado o etiquetado previo en sistemas de gestión de activos digitales.
- Moderación de contenido basada en categorías visuales: al cubrir 1.000 clases de ImageNet, permite descartar o marcar imágenes de categorías sensibles antes de un análisis más fino.
- Etiquetado asistido para conjuntos de datos: uso como preetiquetador para acelerar la anotación manual en proyectos de visión, con revisión humana posterior.
- Extracción de características para búsqueda visual: las representaciones intermedias del backbone pueden alimentar índices de similitud o recuperación de imágenes por contenido.
- Clasificación en el borde (edge) sobre hardware Aries-RB: los artefactos MXQv7 con modos `single`/`multi`/`global4`/`global8` están pensados para despliegue en NPU de Mobilint, reduciendo la dependencia de GPU en inferencia en dispositivo.
- Control de calidad industrial: clasificación de piezas o productos en líneas de inspección donde las categorías de interés se alinean con clases de ImageNet o se reentrenan a partir del backbone.
- Benchmarking y validación de toolchains: el repositorio incluye resultados de release check reproducibles (SHA-256, run ID, toolchain hash), útil para verificar la fidelidad de la compilación frente al checkpoint original.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,84182 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-f2769b64`, toolchain `2ce0bc8a4676` |
| Retencion top-1 | 99,9976 % | ImageNet val | Porcentaje de retencion respecto al checkpoint de referencia |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 429.178.039 bytes (~0,4 GB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no disponible. El artefacto está compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible. El checkpoint original de `timm` (PyTorch) puede ejecutarse en GPU de consumo, pero el artefacto MXQv7 publicado no declara soporte para CUDA.
- Opciones de despliegue: toolchain de Mobilint (librería `mobilint`, modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/seresnext101_32x8d_ah_in1k | no disponible | no aplica | top-1 0,84182 en ImageNet val | Apache-2.0 | Hugging Face (artefacto MXQv7) |
| timm/seresnext101_32x8d.ah_in1k | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (checkpoint PyTorch) |
| Otras variantes SE-ResNeXt de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint de origen de `timm`, del que deriva directamente. No se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto ni responde a instrucciones.
- El dominio de clases está fijado a las 1.000 categorías de ImageNet-1k; no cubre categorías fuera de ese conjunto sin reentrenamiento o ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase y sesgos de representación en las imágenes de entrenamiento).
- La precisión top-1 de 0,84182 corresponde a la evaluación del artefacto compilado; no se documenta la precisión del checkpoint original en la información proporcionada.
- El artefacto está compilado para el acelerador Aries-RB de Mobilint; su portabilidad a otras plataformas no está garantizada.
- La licencia Apache-2.0 del checkpoint de timm se mantiene; la publicación de Mobilint no concede derechos adicionales según la model card.
- No se registraron términos de dataset específicos en el onboarding; el uso debe atenerse a las condiciones de ImageNet-1k.
- No se documentan esquemas de cuantizacion ni precisión numérica del artefacto MXQv7, lo que limita la evaluación de posibles pérdidas de precisión en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/seresnext101_32x8d_ah_in1k
- Checkpoint de origen (timm): https://huggingface.co/timm/seresnext101_32x8d.ah_in1k/tree/5d5e51a01e4a4f848db9e6d67910f0d72cbbfb42
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnext101_32x8d_ah_in1k
