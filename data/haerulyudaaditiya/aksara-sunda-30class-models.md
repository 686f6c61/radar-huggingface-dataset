# haerulyudaaditiya/aksara-sunda-30class-models

## Resumen

`aksara-sunda-30class-models` es un paquete de checkpoints de clasificación de imágenes para el reconocimiento de escritura manuscrita en alfabeto sundanés (aksara Sunda), publicado por el usuario haerulyudaaditiya. El repositorio agrupa seis modelos entrenados y evaluados mediante validación cruzada estratificada de 5 pliegues sobre el dataset Mendeley *Indonesian Local Script Characters* v3 (16.749 imágenes, 30 clases: 7 Swara y 23 Ngalagena).

Cada checkpoint corresponde a una combinación de arquitectura (MobileNetV3-Large, ConvNeXt-Tiny o Swin-Tiny) y preprocesado de entrada (Raw u Otsu Crop), con métricas detalladas por pliegue en ficheros JSON. El objetivo es servir como referencia reproducible de clasificación de caracteres sundaneses con precisión superior al 98 % en todas las configuraciones y soporte de explicabilidad mediante Grad-CAM según las etiquetas declaradas.

El modelo es relevante para proyectos de preservación digital de escrituras regionales de Indonesia y para investigación en reconocimiento óptico de caracteres (OCR) de baja recursos, donde la comparación controlada entre familias de backbone y pipelines de preprocesado resulta útil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV3-Large, ConvNeXt-Tiny) y transformer híbrido (Swin-Tiny); clasificador de imágenes |
| Parametros totales | no disponible (no se indica el número de parámetros de cada checkpoint) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se publican checkpoints PyTorch en precisión original) |
| Idiomas soportados | no disponible (clases del alfabeto sundanés: 7 Swara y 23 Ngalagena; sin metadatos de idioma) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch); tamaño total del repositorio 0,5 GB |

## Arquitectura y entrenamiento

El repositorio contiene seis variantes: tres backbones de clasificación de imágenes (MobileNetV3-Large, ConvNeXt-Tiny y Swin-Tiny) entrenados bajo dos pipelines de entrada, `raw` y `canonical` (denominado «Otsu Crop» en la model card). El pipeline `raw` trabaja sobre la imagen tal cual y el `Otsu Crop` aplica segmentación por umbral de Otsu para recortar la región de interés antes de la clasificación.

El entrenamiento se evaluó con validación cruzada estratificada de 5 pliegues sobre el dataset Mendeley *Indonesian Local Script Characters* v3 (DOI 10.17632/vfj32bpjsf.3), compuesto por 16.749 imágenes repartidas en 30 clases. No se detallan hiperparámetros, número de épocas, aumentos de datos ni si hubo ajuste fino de modelos preentrenados en ImageNet; tampoco se especifica el proceso de selección de checkpoints por pliegue.

## Capacidades

- Clasificación de imágenes de escritura manuscrita sundanés en 30 categorías (7 Swara y 23 Ngalagena).
- Predicción top-1 y top-k con salidas de logits por clase (etiquetas en `label_map.json`).
- Explicabilidad mediante Grad-CAM (etiqueta declarada en la model card).
- Robustez a dos condiciones de entrada: imagen completa (`raw`) y recorte Otsu (`canonical`).
- Ejecución en CPU con latencias medidas por muestra (aproximadamente 21,6 ms para MobileNetV3-Large).
- No soporta tool calling, agentes, generación de texto, visión compleja (captions, VQA) ni razonamiento multi-paso.

## Casos de uso

- Digitalización de manuscritos históricos: uso del checkpoint ConvNeXt-Tiny en modo `canonical` para transcribir colecciones de documentos sundaneses con umbral Otsu, alcanzando 99,09 ± 0,19 % de accuracy en validación cruzada y ofreciendo mapas Grad-CAM con los que revisar errores en casos dudosos.
- OCR móvil offline: integración de MobileNetV3-Large en modo `canonical` (21,6 ms por inferencia en CPU) en aplicaciones Android/iOS de reconocimiento en tiempo real sin conexión.
- Herramienta educativa de aprendizaje de aksara Sunda: clasificador para ejercicios interactivos que valida trazos manuscritos y devuelve la clase predicha más probable con una explicación visual Grad-CAM.
- Anotación asistida de datasets: uso de Swin-Tiny `canonical` (99,15 ± 0,11 % de accuracy) como preetiquetador en pipelines humanos de curación de imagen de escritura sudanesa, reduciendo trabajo manual sobre el 30 % de casos no triviales.
- Investigación comparativa de backbones: base reproducible para estudios sobre la influencia del preprocesado Otsu frente a imagen cruda en tareas de clasificación de alfabetos de baja disponibilidad.
- Clasificación de formularios manuscritos con caracteres regionales: filtrado de campos en expedientes administrativos donde no se permite el uso de OCR comercial externo (la licencia MIT facilita su integración en producción interna).

## Benchmarks y rendimiento

| Condición | Arquitectura | Accuracy (media ± SD) | Macro-F1 (media ± SD) | Latencia CPU |
|---|---|---|---|---|
| Raw | MobileNetV3-Large | 98,74 ± 0,29 % | 98,73 ± 0,29 % | 23,6 ± 0,8 ms |
| Raw | ConvNeXt-Tiny | 99,18 ± 0,17 % | 99,18 ± 0,17 % | 76,7 ± 1,3 ms |
| Raw | Swin-Tiny | 99,12 ± 0,14 % | 99,12 ± 0,14 % | 107,0 ± 5,1 ms |
| Otsu Crop | MobileNetV3-Large | 98,88 ± 0,20 % | 98,87 ± 0,20 % | 21,6 ± 1,2 ms |
| Otsu Crop | ConvNeXt-Tiny | 99,09 ± 0,19 % | 99,09 ± 0,19 % | 71,0 ± 6,9 ms |
| Otsu Crop | Swin-Tiny | 99,15 ± 0,11 % | 99,15 ± 0,11 % | 91,0 ± 2,2 ms |

Resultados sobre validación cruzada estratificada de 5 pliegues con 16.749 imágenes y 30 clases. No se han publicado resultados de benchmarks en la información disponible fuera de los datos del autor (no hay comparación con MMLU, HumanEval, GSM8K ni otros estándares de la literatura, al tratarse de un modelo de visión).

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para pesos en FP32, MobileNetV3-Large y ConvNeXt-Tiny deberían caber en menos de 2 GB de VRAM, y Swin-Tiny en aproximadamente 2–3 GB, cifras que dependen del tamaño real de cada checkpoint (no especificado).
- GPU recomendadas: cualquier GPU con al menos 2–3 GB de VRAM (GTX 1050 Ti, RTX 3060 o superiores) para inferencia por lotes; no se requieren A100, H100 ni GPUs de datacenter.
- Cabe en GPU de consumo: sí, en todas las arquitecturas incluidas Swin-Tiny, según las estimaciones anteriores y el tamaño del repositorio (0,5 GB).
- Opciones de despliegue: inferencia nativa en PyTorch (`.pth`); exportación a TorchScript/ONNX no está documentada en la model card; no hay checkpoints GGUF, no se proporcionan ficheros para vLLM ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 21,6 ms–107,0 ms por muestra en CPU según el checkpoint; throughput masivo en GPU no reportado.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Accuracy reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aksara-sunda-30class-models (este) | Clasificación aksara Sunda 30 clases | no disponible | no aplica | 98,74 – 99,18 % | MIT | Hugging Face (0 descargas, 0 likes) |
| Alternativa de la misma categoría (clasificador aksara regional) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información en la documentación proporcionada sobre modelos comparables específicos para aksara Sunda; se recomienda consultar la literatura sobre OCR de escrituras regionales de Indonesia para establecer referencias fuera de este repositorio.

## Limitaciones y advertencias

- El repositorio es un «backup de checkpoints» de evaluación, sin model card detallada sobre datos de entrenamiento, hiperparámetros o aumentos aplicados; la reproducibilidad depende de consultar los ficheros JSON de métricas.
- Las métricas reportadas provienen exclusivamente del autor y de un único dataset (Mendeley *Indonesian Local Script Characters* v3); el rendimiento fuera de esa distribución no está verificado.
- No se informa sobre sesgos ni sobre desempeño en dominios distintos (manuscritos históricos, diferentes estilos de escritura o distintos escáneres).
- Riesgo de sobreajuste al dataset fuente, dada la accuracy superior al 99 %; conviene validar con muestras propias antes de producción.
- Limitada al alfabeto sundanés en 30 clases; no cubre otras escrituras indonesias ni texto impreso o en líneas múltiples.
- Licencia MIT: permite uso comercial y modificación siempre que se conserve el aviso de derechos de autor y la atribución correspondiente.
- El tamaño real de los checkpoints no está desglosado; las estimaciones de VRAM son orientativas y deben confirmarse cargando los ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/haerulyudaaditiya/aksara-sunda-30class-models
- Dataset Mendeley *Indonesian Local Script Characters* v3 (DOI): https://doi.org/10.17632/vfj32bpjsf.3
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
