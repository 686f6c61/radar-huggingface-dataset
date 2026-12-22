# berkimren/murinecyto-det-leukocyte-yolo26s-640-v1

## Resumen

`murinecyto-det-leukocyte-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren, especializado en la deteccion de leucocitos en citologia de lavado broncoalveolar murino. Resuelve la tarea de localizar y clasificar cinco categorias celulares en imagenes de microscopia, un paso previo habitual en estudios de inflamacion pulmonar en modelos animales.

El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 epocas a 640 px sobre el dataset MurineCyto-Det (333 tiles de 1024x1024 px a 0,23 um/px, con 14.544 cajas anotadas). Se distribuye como un unico archivo `best.pt` para la libreria Ultralytics y alcanza un mAP@50 de 0,854 y un mAP@50-95 de 0,676 en validacion.

Es relevante porque ofrece un baseline reproducible y ligero (variante "s" de YOLO26) para pipelines de analisis citologico automatizado, con separacion por raton en los splits para evitar fuga de datos. Su uso comercial esta restringido por la licencia AGPL-3.0 derivada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) para Ultralytics |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en su variante "s" (small), de una sola etapa, que predice cajas delimitadoras y clases directamente sobre la imagen. El entrenamiento parte de pesos preentrenados en COCO y se realiza a una resolucion de entrada de 640 px durante un maximo de 100 epocas en una unica GPU. No se especifica en la informacion disponible si se aplicaron tecnicas adicionales como aumentado de datos, decodificacion especulativa o attention lineal.

Los datos provienen del dataset MurineCyto-Det v2.0 (DOI 10.5281/zenodo.23734073, CC BY 4.0), compuesto por 333 tiles de 1024x1024 px a 0,23 um/px con 14.544 cajas derivadas de mascaras de instancia v2.0. Se mantiene el split original por raton (242/47/44), de modo que todos los tiles de un mismo raton permanecen en un unico split, lo que reduce el riesgo de fuga de datos. Las clases son Macrophage_Monocyte, Neutrophil, Eosinophil, Lymphocyte (solo 51 cajas) y Unknown_cell_Debris (clase auxiliar). El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes de microscopia optica de citologia murina.
- Clasificacion en cinco categorias: macrofago/monocito, neutrofilo, eosinofilo, linfocito y celula desconocida/desecho.
- Localizacion mediante cajas delimitadoras a resolucion de entrada 640 px.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision multimodal general.
- No soporta idiomas ni procesamiento de lenguaje; la salida son cajas y etiquetas de clase.

## Casos de uso

- Analisis de inflamacion pulmonar en modelos murinos: el modelo permite contar y clasificar leucocitos en imagenes de lavado broncoalveolar para cuantificar el reclutamiento celular en estudios de asma, fibrosis o infeccion.
- Pipeline de cribado histologico de alto rendimiento: al procesar tiles de 1024x1024 px a 640 px, puede integrarse en flujos por lotes que analizan cientos de imagenes por experimento.
- Validacion de segmentaciones previas: las cajas predichas sirven como comprobacion cruzada de mascaras de instancia generadas por otros modelos o por anotadores humanos.
- Control de calidad en laboratorio: la clase auxiliar Unknown_cell_Debris permite filtrar imagenes con detritos o artefactos antes de analisis cuantitativos.
- Prototipado de herramientas de investigacion: al ser un baseline ligero y reproducible, es adecuado para comparar estrategias de entrenamiento (resolucion, epocas, aumentado) antes de escalar a modelos mayores.
- Integracion en cuadernos de analisis: la API de Ultralytics permite cargar `best.pt` desde Hugging Face Hub y ejecutar inferencia directamente en Python, lo que facilita su uso en scripts de analisis exploratorio.
- Docencia y formacion en vision por computador aplicada a biomedicina: sirve como ejemplo completo de ajuste de un detector YOLO sobre un dataset medico con split por sujeto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,85437 (85,4 %) |
| box mAP@50-95 | 0,67637 (67,6 %) |
| Precision | 87,5 % |
| Recall | 80,9 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Macrophage_Monocyte | 99,0 % | 94,5 % | 98,1 % |
| Neutrophil | 94,5 % | 88,1 % | 96,4 % |
| Eosinophil | 92,3 % | 93,9 % | 86,7 % |
| Lymphocyte | 75,2 % | 96,0 % | 55,6 % |
| Unknown_cell_Debris | 65,7 % | 64,9 % | 67,4 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante YOLO26S y la resolucion de 640 px, cabe previsiblemente en GPU de consumo, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `YOLO(...)` y `model.predict`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo pertenece a la familia Ultralytics YOLO26 en variante "s", pero no se dispone de metricas de otras variantes o alternativas sobre el mismo dataset para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La clase Lymphocyte tiene solo 51 cajas en el dataset, lo que explica su recall bajo (55,6 %) y su AP@50 de 75,2 %; no es fiable para conteos finos de linfocitos.
- La clase Unknown_cell_Debris es auxiliar y presenta el rendimiento mas bajo (AP@50 de 65,7 %); sus detecciones deben tratarse con cautela.
- El modelo esta entrenado exclusivamente en citologia de lavado broncoalveolar murino a 0,23 um/px; su generalizacion a otras especies, tejidos, tinciones o resoluciones no esta garantizada.
- Los resultados de validacion son declarados por el autor y figuran como no verificados en el model-index.
- La licencia AGPL-3.0 de los pesos implica obligaciones de copyleft; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que cualquier uso debe citar a los autores del dataset.
- Riesgo de alucinacion en el sentido de falsos positivos o detecciones espurias en imagenes fuera de dominio; no se documentan analisis de calibracion ni de incertidumbre.
- No se documentan sesgos por lote, sexo, cepa o condicion experimental de los ratones.
- No se especifican requisitos de preprocesado (normalizacion, espacio de color) mas alla del redimensionado a 640 px.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/murinecyto-det-leukocyte-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/murinecyto-det-leukocyte-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23734073
- Entrenamiento en plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/fare-bronkoalveoler-lavaj-sitolojisinde-lokos-yolo26s
