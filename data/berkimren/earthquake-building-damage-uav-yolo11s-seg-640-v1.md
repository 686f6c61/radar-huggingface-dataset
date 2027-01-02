# berkimren/earthquake-building-damage-uav-yolo11s-seg-640-v1

## Resumen

`earthquake-building-damage-uav-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, publicado por el usuario `berkimren`, entrenado para detectar y segmentar daños en edificaciones a partir de imágenes aéreas de UAV tras el terremoto de Al Haouz (Marruecos, 2023, Mw 6.8). El modelo clasifica cada polígono en cuatro categorías: `undamaged`, `damaged`, `destroyed` y `minor_damage`.

Se trata de una línea base (baseline) entrenada desde pesos preentrenados en COCO a resolución de 640 px durante hasta 100 épocas sobre una única GPU. El propio autor advierte de que las métricas son bajas y que el modelo debe tratarse como punto de partida, no como detector finalizado: el mAP@50 en caja es de 0,381 y en máscara de 0,386.

Su relevancia es metodológica más que operativa: proporciona un pipeline reproducible y una referencia pública (pesos `.pt`, dataset y métricas por clase) para tareas de respuesta a desastres con imágenes de dron, un dominio donde escasean los modelos abiertos con licencia y datos documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S-SEG (CNN de detección y segmentación de instancias, single-stage) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión sin componente de texto; las etiquetas de clase están en inglés) |
| Licencia | AGPL-3.0 (pesos); dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics), archivo `best.pt` |

## Arquitectura y entrenamiento

El modelo emplea el backbone y la cabeza de segmentación de Ultralytics YOLO11S-SEG, una arquitectura de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras de instancia por objeto. Se inicializó desde pesos preentrenados en COCO y se ajustó a resolución de 640 px durante hasta 100 épocas en una sola GPU sobre la plataforma EVREN (ssyz.org.tr). El autor no documenta hiperparámetros detallados (tasa de aprendizaje, aumentos, función de pérdida) ni el número total de iteraciones efectivas.

Los datos de entrenamiento proceden del dataset `berkimren/earthquake-building-damage-uav-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.23323617), compuesto por 963 teselas de baja altitud de tres aldeas rurales y 2.917 polígonos anotados: 1.068 `destroyed`, 819 `damaged`, 510 `minor_damage` y 520 `undamaged`. Las máscaras originales se convirtieron a polígonos con una IoU mediana de 0,998, descartando 38 fragmentos por debajo de 40 px. El particionado (675 / 144 / 144) mantiene juntas todas las teselas de una misma captura para evitar fugas entre entrenamiento y validación, y las tres aldeas están presentes en cada split. Es importante señalar que los edificios adyacentes con el mismo grado de daño se fusionan en una única región, por lo que los polígonos no equivalen a recuentos de edificios.

## Capacidades

- Segmentación de instancias sobre imágenes aéreas de UAV a 640 px, con salida de cajas y máscaras por región.
- Clasificación en cuatro clases de daño: `undamaged`, `damaged`, `destroyed` y `minor_damage`.
- Inferencia por lotes mediante la API de Ultralytics (`model.predict`), con visualización integrada (`results[0].show()`).
- Integración directa con el ecosistema Ultralytics (entrenamiento, validación, exportación a otros formatos). Las exportaciones concretas no están documentadas en la ficha.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No se documentan capacidades multimodales adicionales (audio, vídeo, texto).

## Casos de uso

- Evaluación rápida de daño tras un terremoto: el modelo permite obtener de forma automática un mapa preliminar de edificaciones dañadas y destruidas a partir de ortofotos de dron, acelerando la priorización de zonas para inspección manual.
- Investigación en visión por computador para desastres: sirve como línea base reproducible para comparar arquitecturas (YOLO11S-SEG y variantes mayores) bajo un particionado que evita fugas por fotograma.
- Filtrado previo en pipelines de anotación humana: las detecciones de baja confianza pueden dirigir la revisión humana hacia las regiones dudosas, reduciendo el volumen de imagen que hay que revisar manualmente.
- Planificación de rutas de inspección con UAV: la salida de máscaras por clase permite agregar superficie afectada por zona y orientar vuelos posteriores de mayor resolución.
- Demostración y formación: el modelo es útil en talleres y cursos sobre respuesta a desastres con imágenes de dron, al disponer de pesos, dataset y métricas públicas y citables.
- Prototipado en plataformas de emergencia: integrable en aplicaciones que reciban imágenes de UAV y devuelvan capas geoespaciales preliminares, siempre con validación humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validación (dataset `berkimren/earthquake-building-damage-uav-yoloseg`, 4 clases):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 0,381 (38,1 %) | 0,386 (38,6 %) |
| mAP@50-95 | 0,250 (25,0 %) | 0,240 (24,0 %) |
| Precision | 36,5 % | 38,6 % |
| Recall | 48,1 % | 47,5 % |

Rendimiento por clase (AP@50 en caja):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| undamaged | 57,2 % | 48,7 % | 61,5 % |
| damaged | 36,2 % | 30,6 % | 52,1 % |
| destroyed | 32,9 % | 42,3 % | 36,2 % |
| minor_damage | 26,0 % | 25,2 % | 46,2 % |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los del model-index anterior. No hay comparación oficial con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño de la variante S y la resolución de 640 px, se espera un consumo bajo (del orden de pocos GB), pero el autor no publica mediciones.
- GPU recomendadas: no documentadas. El entrenamiento se realizó en una sola GPU, cuyo modelo no se especifica.
- Encaje en GPU de consumo: no confirmado por el autor; la variante S a 640 px es compatible en principio con GPU de consumo modernas (por ejemplo, RTX 3060 o superiores), pero sin datos publicados.
- Opciones de despliegue: Ultralytics (Python, `model.predict`), y exportaciones estándar de Ultralytics (ONNX, TensorRT, CoreML, TFLite) no documentadas en la ficha. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia cualitativa, se puede situar frente a otras variantes de la familia Ultralytics YOLO11-SEG, pero no hay métricas de terceros disponibles.

| Modelo | Tarea | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|
| earthquake-building-damage-uav-yolo11s-seg-640-v1 | Segmentación de instancias (4 clases) | AGPL-3.0 | Hugging Face (Ultralytics) | mAP@50 caja 0,381 |
| Otras variantes YOLO11-SEG (n/s/m/l/x) | Segmentación de instancias | AGPL-3.0 (Ultralytics) | Hugging Face (Ultralytics) | no disponible para este dataset |
| Modelos de segmentación de edificaciones en imágenes aéreas | Segmentación de edificaciones | variable | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: el autor indica explícitamente que las métricas son bajas y que el modelo debe usarse como línea base, no como detector final. El mAP@50 en caja es inferior al 40 % y la clase `minor_damage` apenas alcanza 26,0 % de AP@50.
- Sesgo por dominio: entrenado con 963 teselas de tres aldeas rurales de Al Haouz, Marruecos. La generalización a otras zonas, tipos constructivos, altitudes de vuelo, condiciones de iluminación o sensores no está validada.
- Sesgo por partición: aunque el split mantiene unidas las teselas de una misma captura, la concentración geográfica limita la extrapolación a otras regiones.
- Polígonos no equivalentes a edificios: los edificios adyacentes con el mismo grado de daño se fusionan en una región, por lo que no deben interpretarse como recuentos de edificaciones.
- Riesgo de omisión y falsos positivos: con recalls entre el 36 % y el 62 % y precisiones entre el 25 % y el 49 % por clase, es esperable un número significativo de errores; no debe usarse sin validación humana en decisiones operativas de emergencia.
- Licencia restrictiva para uso comercial: los pesos están bajo AGPL-3.0 (derivada del uso de Ultralytics YOLO). El uso comercial requiere una licencia Enterprise de Ultralytics.
- Dataset CC BY 4.0: si se usa el modelo o los datos derivados, es obligatorio citar a los autores del dataset (Zair et al., 2026, Zenodo DOI 10.5281/zenodo.23323617).
- Idiomas y etiquetas: las clases están en inglés; cualquier salida en castellano requiere mapeo externo.
- No disponible información sobre cuantizaciones, latencia, throughput ni requisitos de hardware publicados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/earthquake-building-damage-uav-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/earthquake-building-damage-uav-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23323617
- Plataforma EVREN (registro del entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-deprem-sonrasi-bina-hasari-yolo11s-seg
