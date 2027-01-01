# berkimren/dust-resident-space-objects-yolo26s-640-v1

## Resumen

`dust-resident-space-objects-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, publicado por el usuario `berkimren`, entrenado para localizar objetos espaciales residentes (satélites y escombros orbitales, clase única `resident_space_object`) en imágenes captadas por una cámara en órbita. El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante un máximo de 100 épocas en una única GPU sobre el conjunto DUST, procedente de la cámara Fast Auroral Imager de la nave CASSIOPE.

Se trata de una línea base experimental, no de un detector listo para producción: el propio autor advierte de que las métricas son bajas (mAP@50 de 12,1 % y mAP@50-95 de 4,2 %). Su interés radica en la dificultad extrema del dominio (objetos de mediana 4 px, confundibles con estrellas en un fotograma aislado, con luz parásita, destellos y desenfoque de movimiento), lo que lo convierte en un punto de partida reproducible para tareas de conciencia situacional espacial.

El repositorio no contiene pesos visibles en la información disponible (tamaño 0,0 GB), aunque la model card muestra un ejemplo de descarga de `best.pt` mediante `huggingface_hub`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO, detección de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión; etiqueta `region:us`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics; `best.pt`) |
| Resolución de entrenamiento | 640 px |
| Clases | 1 (`resident_space_object`) |
| Épocas de entrenamiento | hasta 100 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, una red de detección de una etapa con `pipeline_tag` `object-detection`, entrenada mediante ajuste fino desde pesos preentrenados en COCO a resolución de 640 px durante hasta 100 épocas en una sola GPU sobre la plataforma EVREN. No hay información disponible sobre funciones de pérdida, aumentos de datos o hiperparámetros concretos.

Los datos de entrenamiento provienen del conjunto `berkimren/dust-resident-space-objects-yolo` (CC BY 4.0; DOI 10.5281/zenodo.20255672), con 1.303 imágenes en el infrarrojo cercano de 256×256 px captadas por la cámara Fast Auroral Imager de CASSIOPE y 4.200 cajas de satélites y escombros. Las imágenes corresponden a 22 secuencias tomadas entre enero y agosto de 2023, con luz parásita, destellos y desenfoque de movimiento; se descartaron 75 fotogramas sin fichero de etiqueta. La partición mantiene las secuencias enteras (912 / 197 / 194) y el objeto mediano mide unos 4 px, por lo que el autor recomienda entrenar sobre imágenes reescaladas.

## Capacidades

- Detección de objetos espaciales residentes (satélites y escombros) en una única clase `resident_space_object`, en imágenes de cámara en órbita (infrarrojo cercano).
- Localización mediante cajas delimitadoras a 640 px mediante `model.predict(..., imgsz=640)`.
- Inferencia con la librería Ultralytics (`YOLO`) y visualización directa de resultados (`results[0].show()`).
- Carga de pesos desde Hugging Face con `hf_hub_download`.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multimodal, visión generalista, audio ni generación de texto.

## Casos de uso

- Monitoreo de conciencia situacional espacial: usar el modelo para señalar candidatos a objetos orbitales en fotogramas de una cámara de a bordo; la ventana y la resolución son las de la imagen, y el modelo está entrenado concretamente sobre esta distribución (cámara de órbita baja, infrarrojo cercano).
- Seguimiento de flotas y catálogo de escombros: servir como primer filtro en un pipeline de detección por secuencia (el dataset preserva secuencias enteras 912/197/194), útil para priorizar fotogramas que requieren inspección humana.
- Prototipado de investigación en visión espacial: línea base reproducible para comparar mejoras (reenescalado de imágenes, detección multi-fotograma, fusión con actitud de estrella) gracias a métricas publicadas.
- Seguimiento con star-tracker: integrar las detecciones con el estimador de actitud de la cámara para asociar cajas a objetos catalogados, tarea que el dataset de origen aborda (`star-tracker`).
- Evaluación de sensores y cámaras de a bordo: medir la detectabilidad de objetos de 4 px bajo luz parásita y desenfoque de movimiento en condiciones reales.
- Docencia y validación de pipelines Ultralytics: ejemplo funcional de ajuste de YOLO26S a un dominio de 1 clase con licencia AGPL y datos CC BY.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.12102 (12,1 %) |
| box mAP@50-95 | 0.04238 (4,2 %) |
| Precisión (box) | 14,1 % |
| Recall (box) | 42,6 % |

Por clase (1 clase, `resident_space_object`):

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| resident_space_object | 3,4 % | 4,9 % | 20,8 % |

No hay comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; YOLO26S a 640 px es un modelo pequeño, pero el autor no publica requisitos ni tamaño del fichero de pesos (repositorio de 0,0 GB en la información disponible).
- GPU recomendadas: no indicadas; el entrenamiento se realizó en una sola GPU, sin especificar el modelo.
- ¿Cabe en GPU de consumo? No hay datos explícitos; por tratarse de una YOLO de la gama "S" es esperable que sí, pero no está confirmado en la documentación.
- Despliegue: Ultralytics (`YOLO`), con carga vía `huggingface_hub`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables del dominio (detección de objetos espaciales residentes con YOLO) ni métricas de terceros sobre el mismo conjunto DUST.

## Limitaciones y advertencias

- Rendimiento muy bajo: mAP@50 de 12,1 %, mAP@50-95 de 4,2 % y precisión del 14,1 %; el autor indica explícitamente que debe tratarse como línea base y no como detector terminado.
- En la clase única, AP@50 es de 3,4 %, con precisión del 4,9 % y recall del 20,8 %: alta probabilidad de falsos positivos y de objetos no detectados.
- Objetos de mediana 4 px, indistinguibles de estrellas en un fotograma aislado; el dataset contiene luz parásita, destellos y desenfoque de movimiento.
- Entrenamiento a 640 px sobre imágenes nativas de 256×256 (el autor recomienda reescalar): posible degradación por la ampliación.
- Entrenado solo con imágenes de la cámara Fast Auroral Imager de CASSIOPE (enero-agosto de 2023): riesgo de sobreajuste a esa óptica, sensor y condiciones de iluminación.
- Licencia AGPL-3.0 en los pesos por haber sido producidos con Ultralytics YOLO; el uso comercial exige una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a sus autores (Suthakar, Kunalakantha, Lee & Sohn, 2026, Zenodo, DOI 10.5281/zenodo.20255672).
- Métricas declaradas por el autor y marcadas como no verificadas (`verified: false`).
- No hay información sobre sesgos, comportamiento multilingüe ni cuantización; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/dust-resident-space-objects-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/dust-resident-space-objects-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.20255672
- Página de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/uydu-uzerindeki-kamerayla-uzay-cismi-tespiti-yolo26s
- Cita: Suthakar, V., Kunalakantha, P., Lee, R. S., & Sohn, G. (2026). DUST: An On-Orbit Star-Tracker Benchmark for RSO Detection and Attitude Estimation. Zenodo. https://doi.org/10.5281/zenodo.20255672 (CC BY 4.0)
