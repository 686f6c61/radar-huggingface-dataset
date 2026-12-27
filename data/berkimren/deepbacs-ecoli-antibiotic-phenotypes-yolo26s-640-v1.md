# berkimren/deepbacs-ecoli-antibiotic-phenotypes-yolo26s-640-v1

## Resumen

deepbacs-ecoli-antibiotic-phenotypes-yolo26s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren, entrenado para identificar fenotipos de resistencia a antibioticos en celulas de *Escherichia coli* a partir de imagenes de microscopia confocal de fluorescencia. El modelo clasifica y localiza celulas en ocho clases: control, cloramfenicol, mecillinam, MP265, nalidixato, rifampicina, oblique y vesicula.

El problema que resuelve es la anotacion automatizada de fenotipos bacterianos en experimentos de microbiologia, una tarea tradicionalmente manual y costosa. Su relevancia radica en que parte de un backbone preentrenado en COCO y se ajusta a 640 px durante hasta 100 epocas en una sola GPU, alcanzando un mAP@50 del 89,3 % en el conjunto de validacion. Se trata de un modelo especializado de vision, no de un modelo de lenguaje: no dispone de contexto textual ni de parametros en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (best.pt), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa que predice cajas delimitadoras y clases directamente sobre la imagen. Se inicializo con pesos preentrenados en COCO y se ajusto a una resolucion de entrada de 640 px durante hasta 100 epocas en una unica GPU, en la plataforma EVREN.

Los datos de entrenamiento proceden del dataset bertimren/deepbacs-ecoli-antibiotic-phenotypes-yolo (CC BY 4.0, DOI 10.5281/zenodo.5551057), derivado del proyecto DeepBacs: 203 imagenes de microscopia confocal de fluorescencia de 400x400 px con 2.954 cajas anotadas. El reparto es 129 / 24 / 50 (entrenamiento / validacion / test), manteniendo las 50 imagenes de test de tratamiento unico del conjunto original y excluyendo las 32 imagenes sinteticas de test. La validacion corresponde a la replica 3 del conjunto de entrenamiento. Las anotaciones originales en Pascal VOC se convirtieron al formato YOLO. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo generativo de texto.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de fluorescencia con cajas delimitadoras y clase asociada.
- Clasificacion en ocho clases fenotipicas: rifampicina, control, nalidixato, MP265, cloramfenicol, oblique, vesicula y mecillinam.
- Inferencia sobre imagenes de entrada a 640 px mediante la API de Ultralytics.
- Procesamiento de imagenes de baja resolucion original (400x400 px) reescaladas a la resolucion de entrenamiento.
- No dispone de generacion de texto, razonamiento simbolico, codigo, tool calling, agentes ni capacidades multilingues, por ser un modelo de vision especializado.

## Casos de uso

- Analisis de fenotipos de resistencia a antibioticos en placas de microscopia: el modelo localiza y clasifica celulas de *E. coli* por tratamiento, sustituyendo el recuento manual en experimentos de cribado.
- Cribado de alto rendimiento en laboratorios de microbiologia: permite procesar lotes de imagenes confocales y obtener conteos por clase fenotipica de forma automatica.
- Control de calidad en pipelines de adquisicion de imagenes: la deteccion de clases como "vesicula" u "oblique" puede senalar artefactos morfologicos o condiciones experimentales atipicas.
- Investigacion sobre morfologia bacteriana bajo estres antibiotico: cuantifica la proporcion de celulas con fenotipos especificos (p. ej., filamentacion asociada a mecillinam) entre condiciones.
- Integracion como preetiquetador en anotacion de nuevos datasets: las detecciones del modelo pueden servir como borradores para revisores humanos en proyectos de anotacion de imagenes de bacterias.
- Docencia y divulgacion en bioinformatica: el ejemplo de uso con `huggingface_hub` y Ultralytics permite demostrar pipelines de deteccion en imagenes biologicas en entornos academicos.
- Comparacion entre condiciones de tratamiento: al disponer de AP@50 por clase, permite monitorizar el rendimiento por fenotipo en validaciones cruzadas de nuevos experimentos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) sobre el conjunto de validacion del dataset DeepBacs (8 clases):

| Metrica | Global |
|---|---|
| box mAP@50 | 89,3 % (0,89345) |
| box mAP@50-95 | 68,0 % (0,67988) |
| Precision | 84,1 % |
| Recall | 76,7 % |

Por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| rifampicin | 99,0 % | 92,8 % | 100,0 % |
| control | 96,9 % | 94,9 % | 85,3 % |
| nalidixate | 93,7 % | 66,0 % | 85,7 % |
| MP265 | 92,1 % | 100,0 % | 30,7 % |
| chloramphenicol | 90,7 % | 100,0 % | 88,1 % |
| oblique | 82,8 % | 68,7 % | 92,9 % |
| vesicle | 78,0 % | 59,9 % | 100,0 % |
| mecillinam | 74,2 % | 35,2 % | 90,0 % |

No hay en la informacion disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un detector YOLO de la clase "s" a 640 px suele ejecutarse en GPUs consumer con pocos GB de VRAM, pero no se proporciona una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una sola GPU en la plataforma EVREN sin especificar modelo.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible, aunque la familia YOLO26S esta disenada para inferencia en tiempo real en hardware modesto.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) via `best.pt`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepbacs-ecoli-antibiotic-phenotypes-yolo26s-640-v1 | no disponible | 640 px | mAP@50 89,3 %, mAP@50-95 68,0 % | AGPL-3.0 | Hugging Face |
| YOLOv2 de DeepBacs (referencia del dataset original) | no disponible | no disponible | no disponible | no disponible | Zenodo (DOI 10.5281/zenodo.5551057) |
| Otros detectores YOLO26S preentrenados en COCO | no disponible | 640 px | sin datos especificos | AGPL-3.0 (Ultralytics) | Ultralytics |

Comparativa detallada frente a otros modelos: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente "Research use only" para el dataset; el uso en produccion requiere validacion adicional.
- Licencia AGPL-3.0 en los pesos: derivada del uso de Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los pesos deben citar el dataset original (CC BY 4.0): Spahn, C. y Heilemann, M. (2021), Zenodo, DOI 10.5281/zenodo.5551057.
- El recall es bajo en clases concretas: MP265 (30,7 %) y mecillinam presenta una precision muy baja (35,2 %), lo que sugiere confusiones entre clases o falsos positivos en esas categorias.
- Algunas celulas cortadas por el borde de la imagen o con poca intensidad no estan etiquetadas, lo que puede degradar el rendimiento real en imagenes con esas condiciones.
- El conjunto de entrenamiento es pequeno (203 imagenes, 2.954 cajas) y proviene de un unico dominio de microscopia confocal de fluorescencia; la generalizacion a otros microscopios, condiciones de iluminacion o especies bacterianas no esta demostrada.
- Las imagenes originales son de 400x400 px y se reescalan a 640 px para la inferencia; la resolucion efectiva de las celulas puede ser limitada.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados por terceros (`verified: false` en el model-index).
- No se proporcionan datos sobre sesgos, cuantizacion ni requisitos de VRAM especificos, por lo que las estimaciones de despliegue en produccion deben validarse localmente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/deepbacs-ecoli-antibiotic-phenotypes-yolo26s-640-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/deepbacs-ecoli-antibiotic-phenotypes-yolo
- Dataset original en Zenodo (DOI 10.5281/zenodo.5551057): https://doi.org/10.5281/zenodo.5551057
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/antibiyotik-etkisindeki-e-coli-hucrelerinin-t-yolo26s
