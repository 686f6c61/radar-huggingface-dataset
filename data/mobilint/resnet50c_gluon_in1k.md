# mobilint/resnet50c_gluon_in1k

## Resumen

`mobilint/resnet50c_gluon_in1k` es una conversión y validación del checkpoint `resnet50c.gluon_in1k` de la librería timm (Hugging Face pytorch-image-models), publicada por Mobilint dentro de su catálogo de modelos compilados para su toolchain propietaria. Se trata de una red neuronal convolucional ResNet-50 de la familia "c" (variante con mejoras de bloques residuales de timm), entrenada sobre ImageNet-1k y destinada a clasificación de imágenes en 1.000 clases.

El artefacto publicado no contiene los pesos originales en safetensors, sino un fichero en formato propietario MXQv7 (26.677.662 bytes) que Mobilint genera tras compilar el grafo para su runtime. El modelo soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), lo que sugiere despliegue sobre aceleradores NPU de Mobilint con distintos niveles de paralelismo o agregación de cores.

Su relevancia es acotada: no es un modelo nuevo ni un avance de investigación, sino un artefacto de despliegue verificado con una métrica reproducible (top-1 accuracy de 0,77882 sobre las 50.000 imágenes de validación de ImageNet) y una retención del 99,84 % respecto al modelo de referencia. Resulta útil para quien necesite ejecutar una ResNet-50 estándar en hardware Mobilint con una precisión auditada, pero no para quien busque pesos portables en ONNX, PyTorch o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 variante "c" (CNN con bloques residuales, familia timm `resnet50c`) |
| Parametros totales | no disponible (la model card no declara el recuento; una ResNet-50 estándar ronda los 25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (el artefacto es un MXQv7 precompilado; no se documentan variantes de precisión) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo original de timm se distribuye en PyTorch/safetensors |
| Entrada | Imagen RGB, clasificación en 1.000 clases de ImageNet-1k |
| Tamaño del artefacto | 26.677.662 bytes (MXQv7) |
| SHA-256 | `8438301fe3b66b9d818a1465212521c8427b79fb30d98acc65c58126248b9747` |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| Toolchain de compilación | hash `2ce0bc8a4676`, release check 1.5.1 |
| Esquema de inferencia | `all` |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-50 de la colección timm, concretamente la variante `resnet50c`, que introduce mejoras en los bloques residuales respecto a la ResNet-50 original (deep stem y configuraciones de canales/estrides propias de la familia "c" de ResNet-v2 de timm). Es una CNN pura, sin mecanismos de atención, sin componentes MoE ni híbridos SSM; la salida es una distribución softmax sobre 1.000 clases.

El entrenamiento corresponde al checkpoint `resnet50c.gluon_in1k` de timm, cuyo dataset declarado en la model card es ImageNet-1k. No se documentan en la información disponible el número de épocas, el esquema de aumentos de datos, la función de pérdida, ni si hubo fases de ajuste fino o destilación. Tampoco se describe ningún proceso de RLHF o DPO, que no aplican a un clasificador de imágenes.

La innovación técnica del artefacto no está en la arquitectura sino en el pipeline de compilación de Mobilint: el grafo se traduce a MXQv7 con un esquema de inferencia `all` y se valida mediante un release check reproducible (run `20261205T111608Z-ec04d675`, toolchain `2ce0bc8a4676`). La retención de precisión declarada es del 99,838 % en top-1 respecto al modelo de referencia, lo que indica una pérdida mínima por la compilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,77882 sobre el conjunto de validación completo).
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), orientados a distintos niveles de paralelismo en el runtime de Mobilint.
- Ejecución compilada para el toolchain de Mobilint (release 1.5.1), con artefacto autocontenido en MXQv7.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa ni produce lenguaje natural.
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado y validado para el runtime de Mobilint, por lo que puede desplegarse directamente en aceleradores NPU de la compañía sin pasar por una conversión adicional, con una precisión auditada de 0,77882 top-1.
- Etiquetado automático de catálogos de producto: con 1.000 clases de ImageNet-1k, el modelo cubre categorías de objetos, animales, vehículos y escenas habituales; sirve como primer filtro de etiquetado masivo antes de una revisión humana.
- Moderación y filtrado de contenido visual en pipelines de subida: la inferencia de una CNN de ~25 M de parámetros es de baja latencia y coste computacional, adecuada para prefiltrar imágenes antes de modelos más caros.
- Detección de clases prohibidas o no conformes en cámaras industriales: el modo `multi` y los modos `global4`/`global8` permiten repartir el trabajo entre varios cores o dispositivos cuando el caudal de frames lo exige.
- Benchmark de referencia para validar el toolchain de Mobilint: al incluir run_id, hash de toolchain, SHA-256 del artefacto y conjunto de evaluación con hashes de anotaciones y lista de muestras, el modelo funciona como caso de prueba reproducible para comprobar que una versión del compilador no degrada la precisión.
- Clasificación previa en sistemas de búsqueda visual: las representaciones de la penúltima capa de una ResNet-50 se usan habitualmente como embedding para recuperación; aunque la model card no expone la extracción de features, el modelo base de timm sí la permite.
- Prototipado de pipelines de visión en entornos con NPU: útil para equipos que quieran medir el coste real de portar un modelo de timm a MXQv7 antes de abordar arquitecturas más grandes.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,77882 | ImageNet-1k (val) | 50.000 |
| Retención top-1 | 99,838 % | ImageNet-1k (val) | 50.000 |

Protocolo declarado: `imagenet/imagenet-top1@1`, sobre `imagenet/val/all-50000`, con `annotation_sha256` `f80f13d594e35ebdd744f5102c447f8d01099c8ef7ae802be868935c3fb80673` y `sample_list_sha256` `3d4b3ee17da81102ed92f797cefcba6379ac9507419ca8048dab3c0dd8c990c6`. Release check 1.5.1, run `20261205T111608Z-ec04d675`, toolchain `2ce0bc8a4676`.

No se han publicado en la información disponible resultados de top-5, latencia, throughput ni comparativas frente a otros modelos. No se han publicado resultados de benchmarks de tareas distintas de la clasificación de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, una ResNet-50 en FP32 ocupa del orden de 100 MB de pesos; el artefacto MXQv7 pesa 26,7 MB, lo que sugiere una representación compacta (probablemente cuantizada en 8 bits), aunque el tipo de cuantización no se documenta.
- GPU recomendadas: no disponible. El artefacto está compilado para el runtime de Mobilint (modos `single`, `multi`, `global4`, `global8`), no para CUDA genérica.
- Compatibilidad con GPU de consumo: no disponible. Al ser un formato MXQv7 propietario, no se puede cargar directamente en llama.cpp, Ollama ni en runtimes estándar de PyTorch/ONNX sin el toolchain de Mobilint.
- Opciones de despliegue: runtime de Mobilint con el toolchain release 1.5.1. Para el checkpoint original de timm, es posible usar PyTorch, ONNX Runtime o TensorRT, pero esos artefactos no forman parte de esta publicación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet50c_gluon_in1k | no disponible (~25,6 M en la ResNet-50 estándar) | Imagen RGB, 1.000 clases | 0,77882 (medido en esta publicación) | Apache-2.0 | MXQv7 para runtime Mobilint |
| timm/resnet50c.gluon_in1k | ~25,6 M (no declarado en la información disponible) | Imagen RGB, 1.000 clases | no disponible en la información proporcionada | Apache-2.0 | PyTorch/safetensors en Hugging Face |
| ResNet-50 estándar (torchvision) | ~25,6 M | Imagen RGB, 1.000 clases | no disponible en la información proporcionada | BSD-3-Clause | PyTorch en torchvision |
| ConvNeXt-Tiny | ~28 M | Imagen RGB, 1.000 clases | no disponible en la información proporcionada | Apache-2.0 | PyTorch/safetensors en timm |

La comparativa se limita a arquitecturas de la misma categoría (CNN de clasificación de ImageNet-1k con ~25-30 M de parámetros). No se dispone de cifras de los modelos alternativos en la información proporcionada, por lo que no se establece una comparación numérica de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de ImageNet-1k, un dataset con desequilibrios de representación por clase y sesgos geográficos y culturales en las categorías de objetos y escenas. No se documenta ningún análisis de sesgo en la model card.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de distribución o en clases poco representadas.
- Limitaciones de contexto o idioma: no procesa texto; las etiquetas de salida son las 1.000 clases de ImageNet-1k en inglés. No es un modelo multilingüe ni multimodal.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial. La model card advierte de que la licencia Apache-2.0 del código de timm sigue siendo aplicable y que la publicación no concede derechos adicionales; no se registró una comprobación de términos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene revisar si el uso comercial es sensible.
- Formato propietario: el artefacto es MXQv7 y solo se ejecuta con el toolchain/runtime de Mobilint. No es portable a vLLM, llama.cpp, Ollama, TGI ni a GPUs convencionales sin reconversión.
- Ausencia de datos de cuantización: no se especifica la precisión numérica del artefacto compilado, lo que dificulta estimar el impacto en dominios distintos de ImageNet.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 0,0 GB según la ficha de Hugging Face (el fichero MXQv7 declarado pesa 26,7 MB); conviene verificar la integridad del artefacto antes de integrarlo.
- Fecha de creación declarada: 2026-12-15, con actualización el mismo día; no hay historial de versiones que permita evaluar la estabilidad de la publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/resnet50c_gluon_in1k
- Checkpoint original de timm: https://huggingface.co/timm/resnet50c.gluon_in1k/blob/7faf81817979eb5149ce3ece8eabe15ced808821/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet50c_gluon_in1k
