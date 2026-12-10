# maelic/relsgg-vitb16

## Resumen

relsgg-vitb16 es un modelo de generación de grafos de escena (scene graph generation) desarrollado por el autor independiente maelic, publicado en Hugging Face bajo el paraguas del proyecto RelateAnything. Resuelve un problema concreto: predecir relaciones visuales entre regiones de una imagen sin depender de las etiquetas de clase de los objetos. El modelo recibe una imagen y una serie de cajas o máscaras (provenientes de cualquier detector, segmentador o anotación manual) y devuelve relaciones ordenadas por puntuación sobre un vocabulario de predicados que se suministra en tiempo de inferencia.

La innovación principal es su carácter open-vocabulary: el vocabulario de predicados es una entrada del modelo, no un conjunto cerrado aprendido durante el entrenamiento. Cualquier cadena de texto puede usarse como predicado sin reentrenar, gracias a un estudiante de texto que codifica el vocabulario una sola vez y reparametriza la cabeza de salida. Además, en una sola pasada hacia delante puede producir dos grafos descompuestos: uno espacial y otro semántico.

El modelo se basa en el backbone DINOv3 ViT-B/16 (facebook/dinov3-vitb16-pretrain-lvd1689m) y se entrenó sobre el dataset RA-4M. Con 0,6 GB de tamaño de repositorio, es un modelo compacto orientado a investigación en visión por computador y a pipelines de comprensión visual estructurada, no a generación de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv3 ViT-B/16) con cabeza de predicción de relaciones reparametrizable sobre vocabulario textual |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre imagen + conjunto de regiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | dinov3-license (derivada de pesos DINOv3 de Meta) |
| Formato de pesos | model.pth (PyTorch, pesos EMA), text_student.pt, predicate_embeddings.npz, predicate_bank.npz |

## Arquitectura y entrenamiento

El modelo emplea un backbone DINOv3 ViT-B/16 preentrenado (variante lvd1689m) sobre el que se añade una cabeza de predicción de relaciones. La entrada son regiones definidas por cajas en formato xyxy o máscaras binarias [N, H, W]; las etiquetas de clase de objeto nunca se usan como entrada. Un estudiante de texto codifica el vocabulario de predicados una vez y la cabeza se reparametriza sobre él, de modo que la puntuación posterior es puramente visual. El vocabulario de entrenamiento contiene 19.103 cadenas de predicado, y los sinónimos no se colapsan deliberadamente: la diversidad de formas superficiales forma parte del espacio de etiquetas.

El entrenamiento se realizó sobre una mezcla de megasg_clean, vg_raw y hicodet con proporciones por imagen de 0,727 / 0,063 / 0,210, con negativos conscientes de la fuente para hicodet. Las anotaciones de RA-4M fueron generadas por gemma-4-26B y llevan el aviso de términos de uso de Gemma; las imágenes se referencian solo por identificador (Objects365/COCO/OpenImages) y el subconjunto vg_raw deriva de Visual Genome (CC BY 4.0). El checkpoint incluye pesos EMA y una exportación ONNX con opset 17 y paridad máxima |Δ| de 2,96e-05.

## Capacidades

- Predicción de relaciones visuales open-vocabulary: acepta cualquier conjunto de cadenas de predicado en inferencia sin reentrenamiento.
- Generación de grafos de escena a partir de cajas o máscaras de cualquier detector, segmentador o anotación ground truth.
- Descomposición en dos grafos (espacial y semántico) en una sola pasada hacia delante mediante `decompose=True`.
- Razonamiento espacial adversarial (evaluado en SpatialSense con AUC macro de 0,6860 sobre 0,5 de azar).
- Uso del vocabulario completo de entrenamiento (19.103 predicados) leyendo `predicate_embeddings.npz` en lugar de codificar en CPU.
- Umbrales de despliegue calibrados por predicado, medidos sobre este checkpoint concreto.
- No soporta tool calling, agentes, generación de texto libre ni capacidades multilingües: es un modelo especializado en estructura visual.

## Casos de uso

- Anotación automática de grafos de escena para investigación en visión: dado un conjunto de cajas de un detector como Faster R-CNN o un segmentador como SAM, el modelo devuelve tripletas (sujeto, predicado, objeto) ordenadas por puntuación, útiles para construir datasets estructurados sin etiquetas de clase.
- Búsqueda visual basada en relaciones: definir predicados personalizados como "reflected in" o "about to collide with" en tiempo de inferencia permite consultar imágenes por relaciones que no aparecen en vocabularios cerrados, sin reentrenar.
- Sistemas de seguridad y análisis de escenas: la descomposición en grafo espacial y semántico permite distinguir relaciones de posición (encima, debajo, detrás) de relaciones semánticas (llevar, sostener), útil en monitorización de entornos industriales.
- Robótica y manipulación: el modelo puede alimentar un módulo de razonamiento relacional que reciba máscaras de un segmentador en tiempo real y determine relaciones entre objetos manipulables, con umbrales calibrados por predicado para controlar falsos positivos.
- Evaluación de detectores y segmentadores: al aceptar regiones de cualquier fuente, sirve como componente de benchmarking para medir cuánto contribuye la calidad de las cajas a la predicción de relaciones, comparando regímenes de cajas GT frente a cajas predichas.
- Enriquecimiento de pipelines de captioning o VQA: las tripletas generadas pueden concatenarse a descripciones textuales para aportar estructura relacional explícita que los modelos de lenguaje pueden consumir.
- Investigación en open-vocabulary SGG: el protocolo OV-SGG-Bench y el vocabulario reparametrizable permiten estudiar transferencia a conjuntos de etiquetas nunca vistos, con métricas SoftR@50 y SoftF1@50 reportadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), no verificados de forma independiente.

Transferencia closed-vocabulary (reparametrizada, TEST, graph-constrained):

| Fuente | R@50 | mR@50 | F1@50 |
|---|---|---|---|
| vg150 | 0,531 | 0,289 | 0,375 |
| psg | 0,412 | 0,302 | 0,349 |
| indoorvg | 0,538 | 0,302 | 0,387 |
| hicodet | 0,468 | 0,313 | 0,375 |

Open-vocabulary sin reparametrización (19.103 predicados desplegados, emparejamiento por sinónimos en tau calibrado):

| Fuente | SoftR@50 | SoftmR@50 | SoftF1@50 |
|---|---|---|---|
| vg150 | 0,566 | 0,345 | 0,429 |
| psg | 0,324 | 0,299 | 0,311 |
| indoorvg | 0,545 | 0,357 | 0,432 |

Razonamiento espacial (SpatialSense, verdadero/falso adversarial, azar = 0,5): AUC macro sobre predicados de 0,6860.

Descomposición en dos grafos (protocolo estratificado por tipo):

| Fuente | spatial R@50 / mR@50 | semantic R@50 / mR@50 |
|---|---|---|
| vg150 | 0,636 / 0,314 | 0,494 / 0,312 |
| psg | 0,608 / 0,541 | 0,420 / 0,327 |
| indoorvg | 0,617 / 0,359 | 0,429 / 0,312 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 0,6 GB y el backbone es ViT-B/16, por lo que la inferencia en fp32 debería caber holgadamente en GPUs consumer de 8 GB o más, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el ejemplo de la model card usa `device="cuda"` sin especificar modelo; por tamaño, una RTX 3090, RTX 4090, A100 o H100 son adecuadas. Cabe en GPUs consumer de gama media-alta.
- Despliegue: la librería propia `relsgg` instalada desde el repositorio GitHub de RelateAnything; el checkpoint incluye exportación ONNX (opset 17) con paridad verificada, lo que permite despliegue con runtime ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card menciona que codificar el vocabulario completo en CPU tarda aproximadamente un minuto y medio, evitable usando `full_vocabulary=True` con `predicate_embeddings.npz`.
- El checkpoint `model.pth` embebe la configuración del backbone, por lo que no requiere login gated de DINOv3 para ejecutar los pesos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, el modelo se sitúa en la línea de trabajos de scene graph generation open-vocabulary (p. ej., variantes de SGG sobre Visual Genome), pero no se dispone de cifras de parámetros, contexto ni rendimiento de alternativas concretas en la información suministrada.

| Modelo | Parametros | Contexto | F1@50 vg150 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| relsgg-vitb16 | no disponible | no aplica | 0,375 (graph-constrained) | dinov3-license | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia dinov3-license: los pesos son derivados de DINOv3 de Meta y están sujetos a los términos de dicha licencia; es necesario revisar las restricciones de uso comercial antes de desplegar en producción.
- Las anotaciones de entrenamiento (RA-4M) fueron generadas por gemma-4-26B y llevan el aviso de términos de uso de Gemma, lo que puede imponer condiciones adicionales sobre los datos derivados.
- Los umbrales de despliegue son específicos de este checkpoint (la cabeza está entrenada por ranking), por lo que no son transferibles a otros modelos ni versiones.
- Riesgo de sesgo heredado de los datasets de origen (Visual Genome, PSG, HICODET, Objects365/COCO/OpenImages) en cuanto a distribución de objetos, escenas y relaciones.
- El rendimiento en open-vocabulary sin reparametrización cae de forma notable en psg (SoftF1@50 de 0,311 frente a 0,349 con reparametrización), lo que indica sensibilidad al conjunto de etiquetas desplegado.
- Algunos predicados tienen F1 muy bajo incluso con umbral calibrado (p. ej., beside 0,194, supporting 0,194, next to 0,231), por lo que no son fiables en producción sin filtrado adicional.
- No es un modelo generativo de texto ni multilingüe: no debe usarse para tareas de lenguaje, tool calling o agentes.
- Riesgo de alucinación de relaciones: al puntuar pares de regiones sobre un vocabulario arbitrario, puede asignar predicados plausibles pero incorrectos, especialmente con cajas de baja calidad.
- El modelo no recibe etiquetas de clase de objeto, de modo que relaciones que dependen del tipo de objeto pueden resolverse solo a partir de la apariencia visual de las regiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maelic/relsgg-vitb16
- Repositorio de código RelateAnything: https://github.com/Maelic/RelateAnything
- Paper (arXiv 2609.12552): https://arxiv.org/abs/2609.12552
- Dataset RA-4M: https://huggingface.co/datasets/maelic/RA-4M
- Especificación del benchmark OV-SGG-Bench: https://github.com/Maelic/RelateAnything/blob/main/benchmark/SPEC.md
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
