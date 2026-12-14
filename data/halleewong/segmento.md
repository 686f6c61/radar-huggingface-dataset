# halleewong/segmento

## Resumen

Segmento es un modelo de segmentación de imágenes biomédicas 3D desarrollado por Hallee E. Wong, Etienne Chollet, Neel Dey, Andrew Hoopes, John Guttag y Adrian V. Dalca (MIT CSAIL). Resuelve el problema de segmentar estructuras anatómicas en volúmenes 3D nuevos sin necesidad de reentrenamiento, utilizando aprendizaje en contexto (in-context learning): a partir de un conjunto de contexto formado por unos pocos volúmenes con sus mapas de etiquetas (máscaras densas o trazos tipo scribble), el modelo predice las mismas etiquetas en un volumen objetivo.

El modelo tiene 94,6 millones de parámetros en float32 (378 MB) y trabaja sobre volúmenes de 128³ vóxeles. Su relevancia radica en que elimina la necesidad de fine-tuning específico por tarea en segmentación biomédica, un ámbito donde los datasets anotados son escasos y costosos de producir. Se distribuye con licencia Apache 2.0, lo que facilita su adopción tanto en investigación como en entornos clínicos experimentales.

La publicación corresponde a la versión v0.1 (preprint de arXiv). El repositorio incluye los pesos en safetensors y dos grafos ONNX (encoder y cabeza de segmentación) que alimentan una demo ejecutable en navegador desde la página del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de extracción de características 3D + cabeza de segmentación con cross-attention (detalle exacto no disponible) |
| Parametros totales | 94,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el contexto es un conjunto de volúmenes 3D con etiquetas (tamaño de entrada 128³ vóxeles) |
| Tipos de cuantizacion | Pesos en float32 (safetensors); ONNX con pesos en float16 y cómputo en float32. No se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Segmento se compone de un extractor de características que procesa volúmenes de 128³ vóxeles y genera características por vóxel, y una cabeza de segmentación basada en cross-attention que compara el volumen objetivo con el conjunto de contexto para asignar etiquetas. El flujo de inferencia es: se introducen unos pocos volúmenes de contexto con sus mapas de etiquetas (máscaras densas o scribbles), y el modelo segmenta las mismas etiquetas en un volumen nuevo sobre la rejilla de vóxeles del objetivo, sin ajuste de parámetros.

El modelo tiene 94,6 M de parámetros y se distribuye en float32. La model card no detalla el número de tokens o volúmenes de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables directamente en este dominio, pero no se especifica el esquema de supervisión). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La información sobre el proceso de entrenamiento es, por tanto, limitada a lo descrito en el paper asociado (arXiv:2612.18696), cuyos detalles no se recogen en la información disponible.

## Capacidades

- Segmentación en contexto de volúmenes biomédicos 3D: predice etiquetas en un volumen objetivo a partir de unos pocos volúmenes de contexto anotados.
- Acepta como contexto tanto máscaras densas como anotaciones débiles tipo scribble.
- Funciona sin fine-tuning: no requiere reentrenamiento por tarea ni por dataset.
- Salida como mapa de etiquetas alineado con la rejilla de vóxeles del volumen objetivo, exportable a NIfTI.
- Soporte de lectura de formatos NIfTI, MGH y NRRD, además de objetos de vóxeles (vx.Volume).
- Exportación a ONNX para inferencia en navegador (encoder y cabeza como grafos separados).
- No se documentan capacidades de texto, código, matemáticas, visión 2D, audio, tool calling ni agentes; el modelo es específicamente de segmentación de imagen médica 3D.

## Casos de uso

- Segmentación de órganos en estudios de resonancia magnética: se aportan dos o tres volúmenes con máscaras de un órgano concreto y el modelo segmenta ese órgano en un volumen nuevo del mismo protocolo, sin entrenar un modelo específico.
- Anotación asistida con scribbles: un radiólogo traza trazos gruesos sobre unas pocas imágenes y Segmento propaga esas etiquetas al volumen completo, reduciendo el tiempo de anotación densa.
- Segmentación de estructuras en imágenes de microscopía 3D: el modelo puede transferir etiquetas entre volúmenes de un mismo experimento biológico usando un pequeño conjunto de contexto anotado.
- Investigación en datasets biomédicos heterogéneos: al no requerir fine-tuning, permite evaluar rápidamente la segmentación de nuevas modalidades o estructuras con solo aportar ejemplos de contexto.
- Demo interactiva en navegador: los grafos ONNX permiten probar la segmentación en la página del proyecto sin infraestructura GPU local, útil para validación preliminar.
- Preprocesado en pipelines de análisis de imagen médica: integración en flujos que necesitan máscaras preliminares antes de un análisis cuantitativo (volumetría, morfometría) sobre volúmenes de 128³ vóxeles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan 378 MB; el consumo real depende del tamaño de los volúmenes de contexto y del objetivo (entrada de 128³ vóxeles), no cuantificado en la información disponible.
- GPU recomendadas: no se especifican en la model card; el ejemplo de uso emplea `device="cuda"`. Por el tamaño del modelo (94,6 M de parámetros) es plausible su ejecución en GPU de consumo, aunque no se confirma con datos.
- Cabe en GPU de consumo: probable por el reducido número de parámetros, pero no confirmado explícitamente.
- Opciones de despliegue: PyTorch (librería `segmento` del repositorio GitHub), ONNX Runtime (grafos encoder y cabeza), y ejecución en navegador mediante los ONNX de la demo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación en contexto 3D biomédica con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo en versión preprint (v0.1): los pesos corresponden al primer preprint de arXiv y pueden cambiar en versiones posteriores.
- Entrada limitada a volúmenes de 128³ vóxeles según la descripción del encoder; no se documenta el comportamiento con volúmenes de mayor resolución sin remuestreo.
- Dependencia de la calidad del conjunto de contexto: la segmentación se apoya en las etiquetas aportadas; contextos pobres o inconsistentes pueden degradar el resultado.
- No se documentan sesgos conocidos ni tasas de alucinación; en segmentación médica, los errores se manifiestan como etiquetas incorrectas o incompletas, con riesgo clínico si se usa sin validación.
- Uso clínico: no se indica validación regulatoria ni clínica; la licencia Apache 2.0 permite uso comercial, pero no exime de la validación necesaria en entornos sanitarios.
- Idiomas: no aplica, al ser un modelo de imagen.
- Sin datos publicados de benchmarks en la información disponible, lo que impide comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/halleewong/segmento
- Repositorio de código: https://github.com/halleewong/Segmento
- Página del proyecto: https://segmento.csail.mit.edu
- Paper: https://arxiv.org/abs/2612.18696
