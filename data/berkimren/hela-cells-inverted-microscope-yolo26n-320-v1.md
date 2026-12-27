# berkimren/hela-cells-inverted-microscope-yolo26n-320-v1

## Resumen

`hela-cells-inverted-microscope-yolo26n-320-v1` es un detector de objetos YOLO26N publicado por el usuario de Hugging Face berkimren para la deteccion de celulas HeLa en imagenes de microscopia invertida. Se trata de un baseline entrenado desde pesos preentrenados en COCO, a resolucion de 320 px y durante un maximo de 1 epoca sobre una unica GPU, con una sola clase (`hela_cell`).

El propio autor advierte de forma explicita de que el entrenamiento no llego a producir un detector utilizable: las metricas de validacion son practicamente nulas (mAP@50 del 0,1 %, precision del 0,2 % y recall del 3,6 %). El modelo se publica unicamente por transparencia, como referencia del punto de partida de la pipeline de entrenamiento, y no debe emplearse para inferencia real.

Su relevancia es, por tanto, metodologica y de trazabilidad: documenta el dataset `berkimren/hela-cells-inverted-microscope-yoloseg` (104 imagenes de 1344x1024 px con 1757 poligonos anotados a mano, repartidas en 72 de entrenamiento y 32 de validacion) y el flujo de entrenamiento sobre la plataforma EVREN, sirviendo como linea base para futuras iteraciones con mas epocas y mayor resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics, familia YOLO26, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de Ultralytics; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica: modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26N de Ultralytics, un detector de una etapa con backbone, neck y cabeza de deteccion, en su variante nano (la mas pequena de la familia). Se inicializo desde pesos preentrenados en COCO y se ajusto a una tarea de deteccion de una sola clase (`hela_cell`) sobre imagenes de microscopia invertida.

El entrenamiento se realizo a una resolucion de entrada de 320 px, durante un maximo de 1 epoca y en una unica GPU, sobre la plataforma EVREN. El dataset de origen contiene 104 imagenes en bruto de 1344x1024 px con 1.757 poligonos dibujados a mano, convertidos de formato COCO a YOLO, manteniendo el split original de 72 imagenes de entrenamiento y 32 de validacion. El autor senala un desajuste de dominio importante: las imagenes de validacion provienen de otra fecha y son mucho mas dispersas (unas 4 celulas por imagen frente a unas 22 en entrenamiento). No se documenta uso de RLHF, DPO ni tecnicas de aumento o decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes de microscopia invertida, limitada a una unica clase: `hela_cell`.
- Inferencia con la libreria `ultralytics` mediante `YOLO(...).predict(imgsz=320)`.
- Etiquetado `instance-segmentation` en los tags del repositorio, aunque la model card solo reporta metricas de caja (`box mAP`) y el pipeline declarado es `object-detection`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni de modalidad texto.
- Capacidades especiales: ninguna documentada. El propio autor indica que el modelo no aprendio un detector utilizable.

## Casos de uso

- Linea base de referencia en experimentos de entrenamiento: sirve para comparar el rendimiento de configuraciones posteriores (mas epocas, mayor resolucion, aumento de datos) frente al punto de partida documentado.
- Reproducibilidad de pipelines: permite verificar el flujo completo de carga del dataset `hela-cells-inverted-microscope-yoloseg`, conversion COCO a YOLO y entrenamiento en EVREN sin necesidad de reentrenar desde cero.
- Validacion de infraestructura de entrenamiento: util para comprobar que el entorno (GPU unica, version de Ultralytics, resolucion 320) ejecuta correctamente un ciclo de entrenamiento y evaluacion.
- Auditoria de datasets de microscopia: al estar vinculado a un DOI de Zenodo y a una licencia CC BY 4.0, facilita trazar el origen y las condiciones de uso de las anotaciones.
- Pruebas de integracion de la API de Ultralytics: el snippet de ejemplo (`hf_hub_download` + `YOLO` + `predict`) permite validar el cableado entre Hugging Face Hub y la libreria de inferencia.
- Docencia y formacion: ilustra de forma cuantitativa por que un entrenamiento de 1 epoca con desajuste entre train y val no produce un detector funcional (mAP@50 del 0,1 %).

No se recomienda su uso en ningun escenario de produccion ni para predicciones reales sobre imagenes de celulas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| box mAP@50 | 0,00107 (0,1 %) | HeLa cell segmentation in inverted microscopy (1 clase) |
| box mAP@50-95 | 0,00036 (0,0 %) | HeLa cell segmentation in inverted microscopy (1 clase) |
| Precision (caja) | 0,2 % | Validacion, clase `hela_cell` |
| Recall (caja) | 3,6 % | Validacion, clase `hela_cell` |
| AP@50 por clase (`hela_cell`) | 0,1 % | Validacion |

No hay comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante nano de YOLO a 320 px, el consumo es bajo y cabe con holgura en GPUs de consumo, aunque no se publican cifras.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU sin especificar modelo.
- GPU de consumo: previsiblemente compatible con tarjetas consumer (RTX serie 30/40 y similares) por el tamano nano y la resolucion de 320 px, si bien el dato no esta documentado.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) y exportacion a formatos soportados por Ultralytics (no documentados en la ficha). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hela-cells-inverted-microscope-yolo26n-320-v1 | no disponible (YOLO26N) | no aplica | box mAP@50 0,00107 | AGPL-3.0 | Hugging Face |
| Alternativas de deteccion de celulas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no aprendio un detector utilizable y que se publica solo por transparencia; no debe usarse para predicciones.
- Metricas de validacion practicamente nulas: mAP@50 del 0,1 %, precision del 0,2 % y recall del 3,6 %.
- Entrenamiento de solo 1 epoca como maximo, lo que explica el fallo de convergencia.
- Desajuste de dominio entre entrenamiento y validacion: imagenes de fechas distintas y densidad celular muy diferente (unas 22 celulas por imagen en train frente a unas 4 en val).
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset (Krisciunas, Kraujalis y Kersys, 2025, Zenodo, DOI 10.5281/zenodo.17719468).
- Ambiguedad entre los tags (`instance-segmentation`) y las metricas reportadas (solo cajas); no se documentan metricas de mascara.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma por no tratarse de un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/hela-cells-inverted-microscope-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/hela-cells-inverted-microscope-yoloseg
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.17719468
- Plataforma EVREN (pagina del modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/ters-mikroskopta-hela-hucresi-bolutleme-1-sinif-cc-by-40-yolo26n
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
