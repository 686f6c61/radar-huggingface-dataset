# berkimren/electronic-connectors-disassembly-yolo11s-640-v1

## Resumen

`electronic-connectors-disassembly-yolo11s-640-v1` es un detector de objetos basado en YOLO11S, desarrollado por el usuario `berkimren` y publicado en Hugging Face, orientado a la deteccion de conectores y bridas de cable en tareas de desmontaje automatizado de electronica. El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante un maximo de 100 epochs sobre una unica GPU.

El modelo se enmarca en un flujo de trabajo de robotica industrial y reciclaje electronico: identificar conectores y bridas permite planificar el desmontaje automatico de dispositivos. La arquitectura es la de YOLO11 en su variante small (`S`), una red de deteccion de una sola etapa con backbone y cabeza ultralytics, gestionada mediante la libreria `ultralytics`.

Es relevante principalmente como linea base reproducible: el propio autor advierte de que las puntuaciones son bajas y de que el modelo debe tratarse como un punto de partida, no como un detector terminado. El repositorio ocupa 0,0 GB y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (red de deteccion de una etapa, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible en la informacion (repo de 0,0 GB; la model card referencia `best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en variante `s` (small), una red de deteccion de objetos de una sola etapa propia de la familia Ultralytics. Se ha entrenado a partir de pesos preentrenados en COCO, con un tamano de entrada de 640 px y un maximo de 100 epochs sobre una sola GPU. La tarea concreta es deteccion de objetos en caja delimitadora (box), con dos clases anotadas en el dataset de entrenamiento: `plug` y `cable tie`.

Los datos de entrenamiento provienen del dataset `berkimren/electronic-connectors-disassembly-yolo` (CC BY 4.0, DOI 10.5281/zenodo.18267392). Consta de 263 imagenes y 3.578 cajas: 3.146 de `plug` y 432 de `cable tie`. Las etiquetas originales estaban en formato LabelMe y se convirtieron a YOLO; las imagenes PNG se convirtieron a JPEG con calidad 95. Veinte imagenes no contienen ningun objeto etiquetado. El dataset no traia una particion predefinida, por lo que se dividio en bloques contiguos por numero de fichero (185 / 39 / 39) para mantener juntas, en lo posible, tomas consecutivas de un mismo dispositivo. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en caja delimitadora sobre imagenes, con dos clases objetivo: `plug` y `cable tie`.
- Inferencia de una sola etapa a 640 px mediante la libreria `ultralytics`.
- Integracion directa con el ecosistema Ultralytics (`YOLO(...).predict(...)`).
- Orientado a vision por computador industrial, robotica y reciclaje electronico.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni procesamiento de audio.
- Soporte multilingue: no disponible (modelo de vision).

## Casos de uso

- **Deteccion de conectores en linea de desmontaje robotizado**: el modelo localizaria conectores (`plug`) en imagenes de camara cenital para que un brazo robotico planifique la retirada. Es adecuado como primer filtro en un pipeline, aunque las metricas actuales exigen un reentrenamiento antes de produccion.
- **Inventario y clasificacion de bridas de cable**: la clase `cable tie` permite contabilizar bridas en imagenes de despiezado, util en auditoria de componentes recuperados en plantas de reciclaje.
- **Preetiquetado asistido para nuevos datasets**: al tratarse de una linea base sobre un dataset pequeno, puede emplearse para generar propuestas iniciales de cajas que un anotador revise, acelerando la creacion de nuevos datos.
- **Prototipado de pipelines de vision industrial**: sirve para validar la integracion con Ultralytics, el formato de entrada 640 px y la salida de cajas en un entorno de robotica antes de invertir en datos de mayor calidad.
- **Investigacion reproducible de linea base**: el codigo de descarga y prediccion documentado en la model card facilita comparar futuras versiones (mas datos, mayor resolucion, otras variantes de YOLO11) contra este punto de referencia.
- **Integracion en sistemas de documentacion de desmontaje**: las detecciones pueden almacenarse como registro visual de que componentes aparecen en cada dispositivo, siempre que el modelo se reentrene para mejorar recall.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| box mAP@50 | 8,121 % (0.08121) |
| box mAP@50-95 | 4,051 % (0.04051) |
| Precision | 16,2 % |
| Recall | 8,7 % |

Desglose por clase segun la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| plug | 75,8 % | 65,6 % | 78,5 % |
| cable tie | 24,0 % | 36,1 % | 27,3 % |

El resto de clases listadas en la model card (Pil yuvası, Siyah kablo, Ön tekerlek, Barkod etiketi, Dahili kablolar, etc.) presentan 0,0 % en todas las metricas, salvo `Yesil devre karti 2` con precision 100 % y recall 0 %. El dataset declarado en la metadata tiene 2 clases, pero la tabla de la model card enumera muchas mas, lo cual refleja una discrepancia entre anotaciones y evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion; por ser un YOLO11S a 640 px, la huella es pequena, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo sobre 1 GPU, sin especificar modelo.
- Encaje en GPU de consumo: no disponible; no se detalla.
- Opciones de despliegue: la model card muestra uso con la libreria `ultralytics` y `huggingface_hub` (`YOLO(...).predict(..., imgsz=640)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| electronic-connectors-disassembly-yolo11s-640-v1 | no disponible | 640 px | mAP@50 8,1 %, mAP@50-95 4,1 % | AGPL-3.0 | Hugging Face (`berkimren`) |
| YOLO11S preentrenado COCO (Ultralytics) | no disponible | configurable (640 px habitual) | no disponible en esta informacion | AGPL-3.0 | Repositorio Ultralytics |
| Otros detectores de conectores electronics | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas cuantitativas con modelos equivalentes dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas son muy bajas: mAP@50 del 8,1 % y mAP@50-95 del 4,1 %, con precision 16,2 % y recall 8,7 %. El propio autor lo advierte: es una linea base, no un detector terminado.
- Existe una incoherencia entre el dataset (2 clases: `plug` y `cable tie`) y la tabla por clase de la model card, que enumera decenas de clases con nombres en turco, muchas a 0 %. Esto sugiere etiquetas residuales o no depuradas y complica la evaluacion.
- El dataset es muy pequeno (263 imagenes, 3.578 cajas) y la particion (185 / 39 / 39) es contigua por numero de fichero, no aleatoria, lo que puede introducir sesgo entre train, val y test.
- Riesgo elevado de falsos negativos dado el recall del 8,7 % global.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere licencia Enterprise de Ultralytics. Los datos son CC BY 4.0 y requieren cita a los autores del dataset.
- No se documentan sesgos especificos ni dominios de aplicacion mas alla de conectores y bridas, pero la escasa diversidad de datos limita la generalizacion a otras piezas o condiciones de iluminacion.
- No hay cuantizaciones ni formatos alternativos documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/electronic-connectors-disassembly-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/electronic-connectors-disassembly-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.18267392
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/elektronik-sokum-icin-konnektor-ve-kablo-bagi-yolo11s
