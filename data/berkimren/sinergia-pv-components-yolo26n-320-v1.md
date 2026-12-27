# berkimren/sinergia-pv-components-yolo26n-320-v1

## Resumen

sinergia-pv-components-yolo26n-320-v1 es un modelo de detección de objetos basado en Ultralytics YOLO26N, entrenado por el usuario berkimren para localizar componentes de instalaciones fotovoltaicas en imágenes. Se apoya en el conjunto de datos SINERG-IA PV Components, compuesto por 100 fotografías y 3.210 polígonos repartidos en 11 clases (módulos frontales y traseros, cajas de conexión, cables, abrazaderas, tornillos, vallas, etc.). El modelo parte de pesos preentrenados en COCO y se ha entrenado a resolución de 320 px.

Es relevante principalmente como registro de transparencia: se trata de un entrenamiento de una sola época sobre un conjunto de datos muy pequeño (100 imágenes), y sus propias métricas indican que no ha aprendido un detector utilizable. La model card advierte explícitamente de que no debe usarse para predicciones. Como referencia técnica resulta útil para ilustrar qué ocurre con un baseline insuficiente en un problema real de inspección solar.

El modelo no ofrece ventana de contexto, idiomas ni parámetros lingüísticos, ya que no es un modelo de lenguaje, sino un detector visual de arquitectura de red convolucional (familia YOLO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26N (Ultralytics), entrenado desde pesos preentrenados en COCO |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo visual) |
| Licencia | AGPL-3.0 (requiere licencia Enterprise de Ultralytics para uso comercial) |
| Formato de pesos | best.pt (formato PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26N de Ultralytics, una red de detección de objetos en una sola etapa. Se entrenó a partir de pesos preentrenados en COCO, con resolución de entrada de 320 px, durante un máximo de 1 época y sobre 1 GPU. No se dispone de información sobre hiperparámetros adicionales, función de pérdida, técnicas de aumento de datos ni esquema de decodificación.

Los datos de entrenamiento proceden del conjunto berkimren/sinergia-pv-components-yoloseg (licencia CC BY 4.0), con DOI 10.5281/zenodo.25087376. Contiene 100 fotografías y 3.210 polígonos. De las 14 clases originales, tres no tienen instancias y se eliminaron, renumerándose las 11 restantes entre 0 y 10. El conjunto se dividió de forma aleatoria en 80% de entrenamiento y 20% de validación (semilla 42). El entrenamiento se realizó en la plataforma EVREN. No se menciona RLHF, DPO ni ninguna otra fase de ajuste adicional.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras para 11 clases de componentes fotovoltaicos: module_front, module_front_truncated, module_rear_b_truncated, jb, qc, cable, clamp, fence, screw, combiner_box y module_rear_b.
- Aplicación sobre imágenes de instalaciones solares en resolución de inferencia de 320 px.
- Compatible con el ecosistema Ultralytics (carga mediante `YOLO` y `hf_hub_download`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de soporte para audio, vídeo en tiempo real o texto.
- La model card menciona etiquetas de segmentación en los metadatos, pero el pipeline declarado es object-detection y las métricas reportadas son exclusivamente de cajas (box).

## Casos de uso

- Documentación de baselines fallidos en experimentos de detección solar: el propio autor lo publica para transparencia, de modo que sirve como referencia negativa en estudios sobre el efecto del tamaño del conjunto de datos y el número de épocas.
- Reproducción de experimentos controlados: permite comprobar el comportamiento de un YOLO26N a 320 px con 1 época sobre 100 imágenes y comparar con entrenamientos más largos.
- Aprendizaje sobre pipelines de Ultralytics: ilustra la carga de pesos desde Hugging Face y la ejecución de inferencia a 320 px con el patrón de código publicado.
- Evaluación de protocolos de validación: el reparto 80/20 con semilla 42 y la renumeración de clases sirven como ejemplo reproducible de preparación de metadatos.
- Auditoría de conjuntos de datos pequeños: las métricas por clase permiten estudiar por qué ciertas clases (jb, qc, cable, clamp, fence, screw, combiner_box, module_rear_b) obtienen 0.0% de AP@50 en un conjunto tan reducido.
- Integración de referencia en herramientas de inspección fotovoltaica: como plantilla para conectar un detector Ultralytics con los flujos de descarga de Hugging Face, antes de sustituirlo por un modelo entrenado adecuadamente.

Advertencia: la model card indica que este modelo no debe usarse para predicciones reales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.0027 (0.3%) |
| box mAP@50-95 | 0.00083 (0.1%) |
| Precision | 0.2% |
| Recall | 1.9% |

Resultados por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| module_front | 0.9% | 1.2% | 2.1% |
| module_front_truncated | 0.9% | 0.6% | 2.7% |
| module_rear_b_truncated | 0.2% | 0.3% | 12.5% |
| jb | 0.0% | 0.0% | 0.0% |
| qc | 0.0% | 0.0% | 0.0% |
| cable | 0.0% | 0.0% | 0.0% |
| clamp | 0.0% | 0.0% | 0.0% |
| fence | 0.0% | 0.0% | 0.0% |
| screw | 0.0% | 0.0% | 0.0% |
| combiner_box | 0.0% | 0.0% | 0.0% |
| module_rear_b | 0.0% | 0.0% | 0.0% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Al tratarse de una variante YOLO26N a 320 px, se espera un consumo bajo, pero no se confirman cifras.
- GPU recomendadas: no disponible. El entrenamiento se hizo en 1 GPU, sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño de la entrada (320 px) y la variante "n" sugieren que cabe en GPU de consumo, pero no hay datos en la información aportada.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt` con `YOLO`), descarga vía `huggingface_hub`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay en la información proporcionada datos de otros modelos de detección de componentes fotovoltaicos, ni resultados de referencia de otras variantes (YOLO26S/M/L, versiones a mayor resolución o más épocas) con los que comparar métricas. El propio autor indica que este modelo es un baseline fallido, por lo que cualquier alternativa entrenada correctamente sería más adecuada para uso real.

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sinergia-pv-components-yolo26n-320-v1 | no disponible | no aplica | 0.0027 | AGPL-3.0 | Hugging Face |
| Alternativas de detección de componentes PV | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Advertencia explícita del autor: este entrenamiento no ha aprendido un detector utilizable; se publica solo por transparencia y no debe emplearse para predicciones.
- Rendimiento casi nulo: mAP@50 de 0.3% y AP@50 de 0.0% en 8 de las 11 clases.
- Sesgos conocidos: no documentados, pero el conjunto de entrenamiento tiene solo 100 imágenes, lo que limita la representatividad de condiciones de iluminación, ángulos y tipos de instalación.
- Riesgo elevado de detecciones falsas y omisiones; la precisión del 0.2% y el recall del 1.9% lo confirman.
- Limitación de licencia para uso comercial: los pesos son AGPL-3.0 y, por haberse producido con Ultralytics YOLO, requieren licencia Enterprise de Ultralytics para uso comercial.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del conjunto: Haider, Zandonella Callegher y Koester (2026), DOI 10.5281/zenodo.25087376.
- Se eliminaron tres clases originales sin instancias y se renumeraron las 11 restantes; cualquier reutilización debe respetar ese mapeo.
- No hay información sobre cuantización, latencia ni consumo de memoria; las integraciones en producción requieren mediciones propias.
- No es un modelo multimodal ni lingüístico: no procesa texto ni admite instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sinergia-pv-components-yolo26n-320-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/sinergia-pv-components-yoloseg
- DOI del conjunto de datos: https://doi.org/10.5281/zenodo.25087376
- Página del entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/gunes-paneli-sistemi-bilesenleri-bolutleme-sinerg-ia-pv-11-sinif-cc-by-40-yolo26n
