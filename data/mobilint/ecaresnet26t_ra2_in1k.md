# mobilint/ecaresnet26t_ra2_in1k

## Resumen

`mobilint/ecaresnet26t_ra2_in1k` es una conversión del modelo de clasificación de imágenes ECAResNet26t con entrenamiento `ra2_in1k` (Random Erasing augment RA2 sobre ImageNet-1k) del repositorio `pytorch-image-models` (timm) de Hugging Face, empaquetada por Mobilint en su formato propietario MXQv7 para su plataforma de inferencia ARIES-RB. No es un modelo de lenguaje, sino una red convolucional de visión que produce predicciones de clase sobre 1.000 categorías de ImageNet.

El modelo resuelve el problema de clasificación de imagen de alta eficiencia: una ResNet de ~28 millones de parámetros con bloques de atención de canal (ECA, Efficient Channel Attention) que alcanza un 78,556 % de top-1 accuracy en el conjunto de validación completo de ImageNet (50.000 muestras), según la release check 1.5.1 de Mobilint. Su relevancia radica en que ofrece un checkpoint ya compilado y verificado para despliegue en hardware de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`, lo que lo hace directamente utilizable en pipelines de visión embebida sin necesidad de recompilación.

La ficha describe el artefacto publicado en Hugging Face: un único fichero MXQ de 17,6 MB con SHA-256 documentado, licencia Apache-2.0 heredada del checkpoint original de timm y resultados de evaluación reproducibles sobre ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAResNet26t (ResNet con Efficient Channel Attention, variante `t` de timm) |
| Parametros totales | no disponible (el fichero MXQ ocupa 17.631.410 bytes; el recuento exacto de parámetros no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint; no se detalla el esquema de cuantización) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 (checkpoint original de timm; código timm Apache-2.0) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el checkpoint original de timm está en safetensors/PyTorch, no incluido en este repo |

## Arquitectura y entrenamiento

La arquitectura es una ECAResNet26t, es decir, una ResNet de 26 capas en la variante `t` (deep stem / configuración de timm) con módulos de Efficient Channel Attention (ECA) que aplican atención de canal ligera mediante convoluciones 1D sobre las activaciones globales. El entrenamiento original corresponde a la receta `ra2_in1k` de timm: Random Erasing con probabilidad 0,2 sobre ImageNet-1k, con aumentos estándar de la receta RA2 (Random Erasing + AutoAugment/RandAugment según la configuración de timm). No se documentan en la model card el número exacto de épocas, el tamaño del batch ni si hubo fases de destilación o fine-tuning adicional.

La innovación destacable de este artefacto no está en la arquitectura, sino en el empaquetado: Mobilint ha compilado el checkpoint a su formato MXQv7 con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y ha publicado una verificación de release reproducible (release 1.5.1, run `20261205T111608Z-7fc2937e`, toolchain `2ce0bc8a4676`). El resultado de retención de precisión top-1 respecto al modelo original es del 98,40 %, lo que indica una pérdida mínima por la compilación/cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 accuracy 0,78556 sobre 50.000 muestras de validación).
- Inferencia en cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o reparto de carga en la plataforma ARIES-RB.
- Ejecución sobre el runtime `mobilint` (librería declarada en la model card), pensado para el hardware ARIES-RB de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el modelo se carga como fichero MXQv7 y se ejecuta con el runtime `mobilint` en ARIES-RB, aprovechando los modos `single`/`multi`/`global4`/`global8` para ajustar el reparto de carga según el número de dispositivos disponibles.
- Etiquetado automático de catálogos de producto: con 1.000 clases de ImageNet y un 78,6 % de top-1, es adecuado para pre-etiquetar imágenes de inventario y reducir el trabajo manual de revisión, enviando a revisión humana solo las predicciones de baja confianza.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en un pipeline de subida para detectar categorías sensibles o no permitidas antes de un análisis más costoso.
- Preprocesamiento para búsqueda visual: usar las representaciones intermedias del backbone (si el runtime lo permite) o la propia etiqueta top-1 como índice para organizar grandes colecciones de imágenes.
- Clasificación en el borde (edge) con presupuesto de memoria reducido: el fichero MXQ ocupa 17,6 MB, lo que permite desplegarlo en dispositivos con memoria limitada donde un modelo mayor no cabría.
- Benchmark de referencia para validar el toolchain de Mobilint: el resultado top-1 de 0,78556 sobre las 50.000 muestras de ImageNet sirve como prueba de regresión al actualizar el compilador o el runtime.
- Prototipado de pipelines de visión en investigación: punto de partida reproducible con SHA-256 y hashes de anotaciones y lista de muestras documentados, útil para comparar técnicas de cuantización o compilación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,78556 | 50.000 muestras (val completo) | Release check 1.5.1, run `20261205T111608Z-7fc2937e`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retencion top-1 vs. original | 98,40 % | 50.000 muestras | `retention_percent.top1_accuracy = 98.40164345124762` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El fichero MXQ ocupa 17,6 MB, por lo que el peso en memoria es muy reducido; el consumo real depende del runtime `mobilint` y del modo de ejecución (`single`, `multi`, `global4`, `global8`).
- GPU recomendadas: el artefacto está orientado al hardware ARIES-RB de Mobilint; no se documentan GPU de propósito general (A100, H100, RTX 4090) compatibles con el formato MXQv7.
- Cabe en GPU de consumo: no disponible (el formato MXQv7 no es estándar; para GPU de consumo habría que usar el checkpoint original de timm en PyTorch/safetensors, no incluido en este repo).
- Opciones de despliegue: runtime `mobilint` (librería declarada) sobre ARIES-RB. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/ecaresnet26t_ra2_in1k | ECAResNet26t | no disponible | imagen (no aplica contexto) | 0,78556 (50k val) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/ecaresnet26t.ra2_in1k | ECAResNet26t | no disponible | imagen | no disponible en la informacion | Apache-2.0 | Hugging Face, PyTorch/safetensors |
| Otras ResNet de timm (p. ej. resnet50) | ResNet | no disponible en la informacion | imagen | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint original de timm del que deriva este artefacto; no se dispone en la información proporcionada de resultados de otros modelos para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Es un clasificador de imágenes de ImageNet-1k: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Riesgo de sesgo heredado de ImageNet-1k: las 1.000 clases y la distribución del dataset introducen sesgos de representación y errores sistemáticos en categorías poco frecuentes o visualmente ambiguas.
- Riesgo de alucinación en el sentido de falsos positivos: el modelo siempre asigna una de las 1.000 clases, incluso ante imágenes fuera de dominio; es necesario aplicar umbrales de confianza o detección de out-of-distribution.
- Restricción de formato: el artefacto publicado es MXQv7, propietario de Mobilint; no es directamente cargable en PyTorch, ONNX Runtime ni otros runtimes estándar sin el toolchain de Mobilint.
- La licencia Apache-2.0 del checkpoint original de timm se mantiene, pero la model card advierte de que la publicación no concede derechos adicionales y que no se registraron términos del dataset de entrenamiento (ImageNet-1k) en el onboarding; conviene revisar las condiciones de uso de ImageNet-1k para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se lista como 0.0 GB pese a que el fichero MXQ documentado ocupa 17,6 MB; conviene verificar la integridad con el SHA-256 publicado.
- No se documentan la cuantización exacta ni el impacto de cada modo de ejecución (`single`, `multi`, `global4`, `global8`) en latencia y precisión, más allá del dato global de retención del 98,40 %.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ecaresnet26t_ra2_in1k
- Checkpoint original de timm: https://huggingface.co/timm/ecaresnet26t.ra2_in1k/blob/ab90506b283999a8fe6f795c3150e32c7688d791/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ecaresnet26t_ra2_in1k
