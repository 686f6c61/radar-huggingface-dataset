# MHkhan50/fracatlas-convnext-tiny

## Resumen

`MHkhan50/fracatlas-convnext-tiny` es un paquete de modelos de visión por computador para la detección de fracturas en radiografías musculoesqueléticas (mano, pierna, cadera y hombro), publicado por Muzammal Hussain (Glasgow, Reino Unido). Incluye un clasificador de imagen ConvNeXt-Tiny ajustado desde el checkpoint `convnext_tiny.fb_in22k_ft_in1k` de ImageNet-22k y un detector de cajas YOLO11s entrenado sobre la misma partición de FracAtlas; ambos exportados a ONNX.

El modelo resuelve una tarea binaria de imagen: dada una radiografía, devuelve un logit que se convierte en probabilidad mediante una sigmoide con temperatura calibrada (T = 1,751). El repositorio aporta también la configuración completa de preprocesado, el umbral de decisión (0,370 por el índice de Youden en validación) y una regla de abstención: si la confianza máxima es inferior a 0,8, la imagen debe derivarse a un clínico.

Es relevante porque ofrece un flujo reproducible y ligero (repositorio de 0,3 GB, inferencia en ONNX Runtime y espacio de demostración en navegador) con métricas reportadas sobre una partición de test de 614 imágenes y un análisis explícito de sus limitaciones, incluida la ausencia de validación externa y el posible solapamiento de pacientes entre entrenamiento y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (clasificador) y YOLO11s (detector de cajas), exportados a ONNX |
| Parametros totales | no disponible (ConvNeXt-Tiny, del orden de 28 M; cifra exacta no publicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada del clasificador 384 x 384 px y del detector 640 x 640 px |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; etiquetas en inglés: fractura / no fractura) |
| Licencia | MIT (pesos); FracAtlas, CC BY 4.0 |
| Formato de pesos | ONNX (`convnext_tiny_fracatlas.onnx`, `yolo11s_fracatlas.onnx`) y PyTorch `state_dict` (`convnext_tiny_fracatlas.pt`) |

## Arquitectura y entrenamiento

El clasificador es un ConvNeXt-Tiny inicializado con `convnext_tiny.fb_in22k_ft_in1k` (preentrenamiento en ImageNet-22k con ajuste en ImageNet-1k) y ajustado en FracAtlas como clasificador binario de una sola salida (`logit` de forma [N, 1]). El preprocesado convierte a escala de grises, redimensiona manteniendo proporción hasta 384 px en el lado mayor, rellena con negro centrado hasta 384 x 384, escala a [0, 1], replica el canal a tres canales y normaliza con media y desviación de ImageNet. El detector es un YOLO11s entrenado sobre la misma partición y exportado con salida [1, 5, N] = (cx, cy, w, h, score), sin NMS incorporado.

De tres semillas de entrenamiento se liberó la semilla 1, seleccionada por AUROC en validación (0,941), sin utilizar el conjunto de test para ninguna decisión. El export a ONNX coincide con PyTorch hasta 3,0e-06 de diferencia absoluta máxima en entradas aleatorias. La calibración se hace con escalado de temperatura (T = 1,751) y la abstención con el umbral de confianza 0,8. En la model card se reportan también resultados de un ensamblado de tres semillas promediando logits. No se documenta el número de tokens ni la composición del dataset más allá de las 614 imágenes de test (109 con fractura) de FracAtlas, procedente de tres hospitales de Bangladés.

## Capacidades

- Clasificación binaria de imagen de fractura en radiografías musculoesqueléticas (mano, pierna, cadera, hombro).
- Detección de cajas delimitadoras de fractura con YOLO11s (capacidad de localización, con fiabilidad inferior a la del clasificador).
- Salida de probabilidad calibrada con temperatura y umbral de decisión reproducibles.
- Regla de abstención integrada: deriva la imagen si `max(p, 1-p) < 0,8` (en test, el 14 % de las imágenes).
- Inferencia en ONNX Runtime sin GPU y sin dependencias de PyTorch.
- No soporta texto, tool calling, agentes ni razonamiento multimodal. No es un modelo de lenguaje.

## Casos de uso

- **Priorización en urgencias de radiología**: el clasificador permite elevar las imágenes con probabilidad de fractura por encima de 0,370 para revisión temprana, reduciendo el tiempo de espera de los casos críticos. Adecuado por su baja huella de recursos y su regla de abstención, que evita forzar una respuesta en casos dudosos.
- **Triage en centros con radiología limitada**: en entornos con acceso intermitente a un radiólogo, el modelo funciona como filtro previo sobre radiografías de mano y pierna; el 14 % de derivaciones automáticas acota el volumen efectivo de revisión.
- **Segunda lectura automática en flujos PACS**: integrado mediante ONNX Runtime en un pipeline que consume estudios DICOM convertidos a PNG, calcula la probabilidad y marca los estudios en el sistema de información radiológica.
- **Evaluación y docencia**: el espacio de demostración en navegador y el código de preprocesado permiten usar el modelo en talleres para explicar calibración, umbrales y deriva de confianza con datos reales de FracAtlas.
- **Investigación en metodologías de benchmark**: el repositorio compara el mismo problema entre un CNN pequeño, ConvNeXt-Tiny, DINOv2-S con sonda congelada y DINOv2-S ajustado, sirviendo de plantilla para evaluar transferencia de backbones en imagen médica.
- **Prototipado de localización asistida**: el detector YOLO11s puede usarse para señalar la región candidata a fractura en interfaces de revisión, siempre que se cuente con los 0,321 de mAP@IoU0,5 y se trate solo como ayuda visual.
- **Generación de alertas en estaciones de rayos X**: con una latencia baja al ejecutar en CPU, el clasificador puede configurarse para emitir una señal al técnico al terminar la toma y solicitar una proyección adicional.

## Benchmarks y rendimiento

Resultados del modelo liberado (semilla 1) sobre el test de FracAtlas (614 imágenes, 109 con fractura):

| Metrica | Valor |
|---|---|
| AUROC (test) | 0,917 |
| AUROC (validacion, criterio de seleccion) | 0,941 |
| Sensibilidad en umbral 0,370 | 0,75 |
| Especificidad en umbral 0,370 | 0,93 |
| Sensibilidad a 90 % de especificidad | 0,77 |
| ECE tras escalado de temperatura | 0,050 |
| Imagenes derivadas (confianza < 0,8) | 14 % |
| Detector, mAP de cajas a IoU 0,5 | 0,321 |

Comparativa de ensamblados de tres semillas (promedio de logits) con intervalos bootstrap del 95 %:

| Modelo | AUROC [IC 95 %] |
|---|---|
| CNN pequeno | 0,809 [0,763; 0,852] |
| ConvNeXt-Tiny | 0,928 [0,891; 0,957] |
| DINOv2-S con sonda congelada | 0,873 [0,833; 0,909] |
| DINOv2-S ajustado | 0,902 [0,865; 0,934] |

## Requisitos de hardware

- Inferencia del clasificador en CPU: el repositorio pesa 0,3 GB y el modelo operado con ONNX Runtime no requiere GPU; el tiempo por imagen no está documentado.
- VRAM para el clasificador en GPU: inferior a 1 GB en FP32 con lotes pequeños; no se publican cifras medidas.
- VRAM para el detector YOLO11s a 640 x 640: aproximadamente 1-2 GB en FP32; no se publica medición concreta.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria sirve para ambos modelos; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPUs de consumo (GTX 1650, RTX 3050, RTX 4090) con margen amplio, según los tamaños de entrada.
- Opciones de despliegue: ONNX Runtime (documentado), `timm` con PyTorch para el clasificador; Ultralytics o conversión equivalente para el detector ONNX con NMS externo. No se documentan soportes en vLLM, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FracAtlas ConvNeXt-Tiny (este) | no disponible (~28 M) | 384 x 384 px | AUROC test 0,917 (semilla 1); 0,928 en ensamblado | MIT | ONNX y `.pt` |
| FracAtlas DINOv2-S ajustado | no disponible | no disponible | AUROC test 0,902 [0,865; 0,934] | no disponible en este repo | incluido en la comparativa del repositorio |
| FracAtlas CNN pequeno | no disponible | no disponible | AUROC test 0,809 [0,763; 0,852] | no disponible en este repo | incluido en la comparativa del repositorio |
| Modelos generales de clasificacion medica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador. La model card declara explícitamente que los pesos no son un producto sanitario y que las salidas no constituyen diagnóstico ni deben emplearse en atención al paciente.
- FracAtlas no incluye identificadores de paciente, así que la partición se hizo por imagen. Imágenes de un mismo paciente pueden aparecer en train y test, lo que puede inflar las métricas.
- Un solo dataset procedente de tres hospitales de Bangladés y sin validación externa. Se espera rendimiento inferior en otros hospitales, equipos, pacientes pediátricos o regiones anatómicas no presentes en FracAtlas.
- Cadera y hombro tienen pocas fracturas en test; las métricas por región son inciertas.
- El detector de cajas es sustancialmente menos fiable (mAP@0,5 de 0,321) que la puntuación del clasificador.
- Riesgo de falsos negativos del 25 % en el umbral elegido (sensibilidad 0,75), inaceptable en un contexto clínico real; la regla de deriva solo cubre imágenes con baja confianza.
- No se documenta el comportamiento del modelo ante artefactos, implantes, fracturas sutiles ni imágenes fuera de las cuatro regiones entrenadas.
- No hay datos de sesgo por edad, sexo o etnia más allá de la advertencia sobre la procedencia del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/fracatlas-convnext-tiny
- Repositorio código, partición y comparativa: https://github.com/MHKhan50/fracatlas-fracture-benchmark
- Demo en navegador: https://huggingface.co/spaces/MHkhan50/fracture-xray-check
- Articulo de FracAtlas (Abedeen et al., 2023), Scientific Data 10:521: https://doi.org/10.1038/s41597-023-02432-4
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
