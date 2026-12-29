# berkimren/ccrcc-cell-nuclei-yolo11s-640-v1

## Resumen

ccrcc-cell-nuclei-yolo11s-640-v1 es un modelo de deteccion de objetos basado en YOLO11S (Ultralytics) ajustado para detectar nucleos celulares en imagenes de histopatologia de carcinoma renal de celulas claras (ccRCC). Lo publica el usuario berkimren en Hugging Face como baseline reproducible entrenado a partir de pesos preentrenados en COCO, a 640 px y durante hasta 100 epocas en una unica GPU.

El modelo resuelve una tarea de un solo tipo: localizar con cajas delimitadoras los nucleos celulares en recortes H&E procedentes de TCGA. Es relevante porque ofrece un punto de partida ligero (variante S de YOLO11) con metricas declaradas altas en validacion (mAP@50 de 0,9438 y mAP@50-95 de 0,7193) sobre un dataset pequeno y publico, lo que facilita reproducir y comparar pipelines de analisis celular en patologia digital.

La informacion disponible no incluye el numero de parametros, la longitud de contexto (no aplica en un detector) ni los idiomas soportados; se trata de un modelo de vision puro sin capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S (detector de objetos de una etapa, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrenado a 640 px de resolucion de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | no disponible (el ejemplo de uso descarga `best.pt`, formato nativo de Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S de Ultralytics, un detector de una etapa con backbone y cabeza de deteccion integrados, en su variante small. Se inicializo desde pesos preentrenados en COCO y se ajusto a 640 px de resolucion de entrada durante hasta 100 epocas en una sola GPU, segun declara el autor.

Los datos provienen del dataset berkimren/ccrcc-cell-nuclei-yolo, derivado de Brummer & Bruck (2022, Zenodo, DOI 10.5281/zenodo.6104336) y compuesto por 423 recortes H&E con 26.462 cajas. La fuente original separa linfocitos de otras celulas, pero las etiquetas no cuadraban con las imagenes y no pudieron verificarse, por lo que el autor fusiono ambas en una unica clase denominada cell nucleus. El dataset no trae particion oficial: se dividio agrupando por identificador de paciente o lamina, resultando en 312/75/36 imagenes para entrenamiento, validacion y test. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos de una sola clase: nucleos celulares en recortes histopatologicos teñidos con H&E de carcinoma renal de celulas claras.
- Devuelve cajas delimitadoras con puntuacion de confianza por instancia, en el formato estandar de Ultralytics.
- Inferencia sobre imagenes a 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales fuera de la vision por deteccion.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- Capacidad especial: no disponible; es un detector especializado sin modo de pensamiento ni procesamiento de audio.

## Casos de uso

- Cuantificacion de densidad nuclear en biopsias de ccRCC: aplicar el modelo sobre recortes H&E para contar nucleos por area y obtener un indicador morfometrico reproducible en estudios de investigacion.
- Analisis de cohortes TCGA a escala: procesar lotes de laminas digitalizadas con un detector ligero de 640 px que se ejecuta en GPU de consumo, facilitando experimentos reproducibles sobre datos publicos.
- Preetiquetado asistido para nuevos datasets: usar las cajas predichas como anotaciones iniciales en herramientas de revision, reduciendo el coste manual de etiquetado de nucleos en histopatologia.
- Baseline de comparacion metodologica: servir de referencia YOLO11S frente a otros detectores o segmentadores en tareas de deteccion nuclear, gracias a metricas declaradas y configuracion de entrenamiento conocida.
- Integracion en pipelines de investigacion via Ultralytics: el ejemplo oficial permite descargar `best.pt` desde Hugging Face y ejecutar inferencia en Python, encajando en scripts de analisis de imagenes microscopio.
- Deteccion de regiones de interes para revision humana: como primera pasada para senalar zonas con alta densidad nuclear en recortes de investigacion, orientando la inspeccion posterior por un patologo (uso de investigacion, no diagnostico).
- Docencia y benchmarking de vision medica: caso practico reproducible para ensenar ajuste de detectores YOLO en imagenes H&E con una particion agrupada por paciente y metricas transparentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente). Metrica de cajas (box) sobre el dataset de deteccion de nucleos en ccRCC (TCGA, 1 clase).

| Metrica | Valor |
|---|---|
| mAP@50 | 0,9438 (94,4 %) |
| mAP@50-95 | 0,71933 (71,9 %) |
| Precision | 89,6 % |
| Recall | 87,1 % |
| AP@50 de la clase cell nucleus | 94,4 % |

No se han publicado en la informacion disponible comparativas con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de YOLO11S a 640 px, el consumo es moderado, pero no se publica cifra concreta.
- GPU recomendadas: no disponible. El autor senala entrenamiento en 1 GPU sin especificar modelo.
- Cabe en GPU de consumo: no disponible de forma explicita; la variante S de YOLO11 y una resolucion de 640 px son compatibles habitualmente con GPUs de consumo, aunque no se aporta cifra de VRAM.
- Opciones de despliegue: Ultralytics en Python (`YOLO(hf_hub_download(...))`), segun el ejemplo oficial. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican o no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clase(s) | Contexto / resolucion | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ccrcc-cell-nuclei-yolo11s-640-v1 | YOLO11S, deteccion | 1 (cell nucleus) | 640 px | mAP@50 0,9438; mAP@50-95 0,7193 | AGPL-3.0 (pesos), CC BY 4.0 (datos) | Hugging Face |
| Otras variantes YOLO11 (n/s/m/l/x de Ultralytics) | Deteccion | segun ajuste | 640 px por defecto | no disponible para esta tarea | AGPL-3.0 / licencia Enterprise | Ultralytics |
| Detectores alternativos para nucleos (p. ej. modelos de segmentacion celular) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye resultados de comparativas frente a otros modelos en el mismo dataset.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente "Research use only, not for diagnosis"; no debe emplearse en diagnostico clinico.
- Clase unica: la fuente original diferenciaba linfocitos de otras celulas, pero las etiquetas no se pudieron verificar y se fusionaron; el modelo no distingue tipos celulares.
- Sesgos y generalizacion: entrenado solo con 423 recortes H&E de ccRCC (TCGA) con particion 312/75/36; el rendimiento fuera de esa distribucion (otras tinciones, escaneres, tejidos) no esta medido.
- Discrepancias en los datos de origen: el texto de la fuente reporta 426 imagenes frente a las 423 del archivo, lo que puede afectar a la reproducibilidad exacta de las cifras.
- Riesgo de falsos positivos y negativos en imagenes con artefactos, solapamientos nucleares o baja calidad; las metricas declaradas son de validacion y no verificadas de forma independiente.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0; cualquier uso o publicacion debe citar a Brummer & Bruck (2022).
- No se documentan cuantizaciones, formatos alternativos ni requisitos de hardware concretos, lo que limita planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/ccrcc-cell-nuclei-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/ccrcc-cell-nuclei-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.6104336
- Pagina del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bobrek-kanseri-dokusunda-hucre-cekirdegi-tesp-yolo11s
