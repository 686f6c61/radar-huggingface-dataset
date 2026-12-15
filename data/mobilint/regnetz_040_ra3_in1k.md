# mobilint/regnetz_040_ra3_in1k

## Resumen

`mobilint/regnetz_040_ra3_in1k` es una exportación cuantizada a formato MXQv7 del modelo de clasificación de imágenes RegNetZ-040 con augmentación RandAugment3, originalmente publicado en la librería timm (PyTorch Image Models) de Hugging Face. El repositorio lo mantiene Mobilint y su propósito es ofrecer una versión compilada y validada del checkpoint para su despliegue en el hardware de aceleración Aries-RB de Mobilint, con modos de inferencia `single`, `multi`, `global4` y `global8`.

El modelo resuelve la tarea de clasificación de imágenes sobre las 1000 clases de ImageNet-1k. La ficha incluye resultados de verificación de release (toolchain `2ce0bc8a4676`, release 1.5.1) con una precisión top-1 de 0,83992 sobre las 50 000 muestras de validación de ImageNet, lo que supone una retención del 99,71 % respecto al checkpoint de referencia. El artefacto pesa 400 578 483 bytes (aproximadamente 0,4 GB) y se distribuye bajo licencia Apache-2.0.

Es relevante para desarrolladores que necesiten desplegar un clasificador de imágenes de precisión alta en el acelerador Aries-RB de Mobilint sin tener que compilar ellos mismos el modelo desde el checkpoint original de timm. No es un modelo generativo: es un backbone convolucional puro de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetZ (familia RegNet, red convolucional con diseño de espacio de búsqueda regularizado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan esquemas de bits en la información disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de 400 578 483 bytes, SHA-256 `2882ed9c67f5079461ad5f8732a2213e5b19714c07669d8f0da2bd2772c6c2b1`) |

## Arquitectura y entrenamiento

RegNetZ es una variante de la familia RegNet de redes convolucionales, en la que el espacio de diseño de la red (ancho, profundidad, grupos de convolución) se parametriza de forma regular y se explora mediante un proceso de búsqueda. El sufijo `ra3` indica que el entrenamiento original de timm aplicó RandAugment con 3 operaciones, y `in1k` indica que el preentrenamiento y el ajuste se realizaron sobre ImageNet-1k. La información disponible no detalla el número exacto de parámetros, la composición del dataset ni si hubo fases de destilación o ajuste fino adicional.

El artefacto publicado por Mobilint es una compilación del checkpoint de timm al formato MXQv7, generada con la toolchain `2ce0bc8a4676` en la release 1.5.1 (run `20261205T111608Z-38b1669f`). El esquema de inferencia compilado es `all` y se soportan cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`. No se describe en la información disponible ninguna innovación técnica adicional más allá de la cuantización y compilación para el hardware Aries-RB.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) orientados al acelerador Aries-RB.
- Precisión top-1 de 0,83992 sobre el conjunto de validación completo de ImageNet (50 000 muestras).
- Retención del 99,71 % de la precisión top-1 respecto al checkpoint de referencia de timm.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre Aries-RB: el artefacto MXQv7 está compilado y validado para el acelerador de Mobilint, por lo que puede desplegarse directamente sin pasar por el checkpoint de PyTorch, reduciendo el trabajo de integración.
- Moderación de contenido visual: el modelo clasifica imágenes en 1000 categorías de ImageNet, lo que permite filtrar o etiquetar automáticamente lotes de imágenes en pipelines de moderación con una precisión top-1 del 83,99 %.
- Etiquetado automático de catálogos de producto: para imágenes de producto que caigan en categorías de ImageNet (animales, vehículos, objetos cotidianos), el modelo puede preasignar etiquetas para revisión humana posterior.
- Búsqueda y organización de bibliotecas de imágenes: la clasificación top-1 permite indexar grandes volúmenes de imágenes por categoría y construir filtros de búsqueda aproximada.
- Control de calidad en líneas de inspección visual: en escenarios donde las clases de interés coinciden con las categorías de ImageNet, el modelo sirve como primera etapa de cribado antes de un clasificador específico.
- Benchmark de referencia para el acelerador Aries-RB: al incluir resultados reproducibles de release check (run `20261205T111608Z-38b1669f`, toolchain `2ce0bc8a4676`), el modelo sirve para validar el rendimiento y la corrección de la toolchain de compilación de Mobilint.
- Investigación en cuantización: el formato MXQv7 y los cuatro modos de ejecución permiten estudiar el impacto de distintas configuraciones de compilación sobre la precisión top-1 (retención del 99,71 %).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,83992 | val, 50 000 muestras | Release check 1.5.1, run `20261205T111608Z-38b1669f`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retencion top-1 | 99,7127 % | val, 50 000 muestras | Respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 400 578 483 bytes (aproximadamente 0,4 GB) en disco, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; la información no confirma ejecución sobre GPU de consumo.
- Opciones de despliegue: librería `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnetz_040_ra3_in1k | no disponible | no aplica | top-1 0,83992 en ImageNet-1k | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/regnetz_040.ra3_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 (checkpoint) | Hugging Face (checkpoint original) |
| Otras variantes RegNetZ de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

La única alternativa directamente comparable en la información disponible es el checkpoint original `timm/regnetz_040.ra3_in1k`, del que deriva esta exportación. No se dispone de datos de rendimiento de otras variantes para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1000 clases de ImageNet; no genera texto ni responde a instrucciones.
- La precisión top-1 del 83,99 % implica un 16 % de errores top-1; no es adecuado para decisiones críticas sin revisión humana.
- El formato MXQv7 es propietario de Mobilint y está orientado al acelerador Aries-RB; la portabilidad a otros runtimes no está garantizada por la información disponible.
- No se detallan sesgos del dataset de entrenamiento (ImageNet-1k) ni el comportamiento del modelo ante clases poco representadas o imágenes fuera de dominio.
- La licencia Apache-2.0 permite uso comercial, pero la información advierte de que la publicación no otorga derechos adicionales sobre el código de timm ni sobre los términos del dataset de entrenamiento, que no se registraron en el onboarding.
- No se especifican los esquemas de cuantización en bits ni las pérdidas de precisión por modo de ejecución (`single`, `multi`, `global4`, `global8`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetz_040_ra3_in1k
- Checkpoint original en timm: https://huggingface.co/timm/regnetz_040.ra3_in1k
- Repositorio de timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetz_040_ra3_in1k
