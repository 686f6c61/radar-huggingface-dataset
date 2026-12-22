# berkimren/mina-micro-nanoplastics-sem-yolo26s-seg-640-v1

## Resumen

mina-micro-nanoplastics-sem-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado para detectar y segmentar particulas de micro y nanoplasticos en imagenes de microscopia electronica de barrido (SEM), clasificandolas en cuatro tipos de polimero: PET, PS, PE y PP. Lo desarrolla el usuario berkimren y se publica bajo licencia AGPL-3.0 en Hugging Face, con un tamano de repositorio de 0,0 GB (pesos en formato Ultralytics `.pt`).

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una sola GPU sobre el dataset MiNa (92 imagenes SEM de 1280x960 a 100X-10000X de aumento, con 22.933 poligonos anotados). Es relevante porque aborda una tarea de nicho con aplicaciones medioambientales directas: cuantificar y clasificar contaminacion por plasticos a escala micro y nano a partir de imagenologia electronica, un problema donde los modelos genericos de segmentacion no distinguen tipos de polimero.

Al ser un modelo especializado y de dimensiones reducidas (variante S de YOLO26), su interes practico esta en pipelines de analisis automatizado de muestras, no en tareas generales de vision o lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias, familia YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de Ultralytics; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | Ultralytics `.pt` (`best.pt`) |

## Arquitectura y entrenamiento

Se trata de una red de segmentacion de instancias de la familia YOLO26 en su variante S (small), implementada con la libreria Ultralytics. El modelo se inicializa desde pesos preentrenados en COCO y se reentrena a resolucion de 640 px durante hasta 100 epocas en una unica GPU. No se documenta en la informacion disponible si se emplearon tecnicas adicionales como aumentos de datos, decodificacion especulativa o atencion lineal; la arquitectura concreta de YOLO26 no se detalla en la model card.

El entrenamiento se realizo sobre el dataset MiNa (`berkimren/mina-micro-nanoplastics-sem-yoloseg`, CC BY 4.0, DOI 10.5281/zenodo.24760961), que contiene 92 imagenes SEM de 1280x960 con aumentos entre 100X y 10000X y 22.933 poligonos anotados distribuidos en cuatro clases: PE (624), PET (3.976), PP (7.997) y PS (10.336). Se eliminaron 10 imagenes de la carpeta PET cuyo nombre empezaba por "PS" por etiqueta ambigua y se descartaron 3 anotaciones sin imagen asociada. El split se hizo aleatoriamente 80/20 por polimero (74/18, semilla 42), sin separacion por muestra completa, por lo que distintas magnificaciones de una misma muestra pueden aparecer en ambos conjuntos. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de particulas de micro y nanoplasticos en imagenes SEM, con mascara por instancia y caja delimitadora.
- Clasificacion en cuatro clases de polimero: PET, PS, PE y PP.
- Deteccion a multiples aumentos (100X-10000X) dentro del rango cubierto por el dataset de entrenamiento.
- Inferencia via Ultralytics (`YOLO.predict`) a 640 px.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo puramente de vision.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Monitorizacion medioambiental automatizada: procesar lotes de imagenes SEM de muestras de agua, suelo o aire para contar y clasificar particulas plasticas por polimero, sustituyendo el conteo manual de poligonos.
- Control de calidad en laboratorios de analisis de plasticos: integrar el modelo en un pipeline que, tras la adquisicion SEM, genere automaticamente mascaras y conteos por clase para revision humana posterior.
- Estudio de contaminacion por polimeros especificos: al distinguir PET, PS, PE y PP, permite analizar la composicion relativa de plasticos en una muestra y priorizar fuentes de contaminacion.
- Investigacion academica reproducible: usar los pesos y el dataset MiNa (CC BY 4.0) como linea base para comparar nuevas arquitecturas de segmentacion en la misma tarea.
- Preetiquetado asistido: emplear el modelo para generar mascaras iniciales sobre nuevas imagenes SEM y reducir el coste de anotacion manual antes de reentrenar.
- Analisis de series temporales de muestras: ejecutar el modelo sobre imagenes capturadas en distintos momentos para estimar variaciones en la concentracion de particulas por polimero.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el dataset MiNa (4 clases). No verificados de forma independiente.

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 47,8% | 35,6% |
| mAP@50-95 | 27,8% | 15,2% |
| Precision | 54,3% | 51,5% |
| Recall | 43,6% | 30,7% |

Resultados por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| PET | 66,7% | 38,4% | 84,5% |
| PS | 43,5% | 71,4% | 24,6% |
| PE | 42,2% | 51,1% | 34,6% |
| PP | 31,9% | 68,7% | 20,2% |

En el model-index solo se declaran `box mAP@50` (0,47768) y `box mAP@50-95` (0,27814). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por ser una variante YOLO26S-SEG a 640 px, es un modelo pequeno que cabe holgadamente en GPU de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en 1 GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: previsiblemente si (variante S de YOLO), pero sin datos confirmados en la model card.
- Opciones de despliegue: Ultralytics (libreria `ultralytics`, carga de `best.pt` via `huggingface_hub.hf_hub_download`). No se documentan exportaciones a ONNX, TensorRT, TFLite ni despliegue con vLLM/llama.cpp/Ollama/TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables de segmentacion de microplasticos en imagenes SEM con clasificacion por polimero. Como referencia de categoria (segmentadores de instancias de proposito general), los modelos YOLO de Ultralytics comparten licencia AGPL-3.0, pero no se dispone de datos de rendimiento en esta tarea para establecer una comparacion numerica.

| Modelo | Tarea | Parametros | Contexto | Licencia | Datos en esta tarea |
|---|---|---|---|---|---|
| mina-micro-nanoplastics-sem-yolo26s-seg-640-v1 | Segmentacion de microplasticos en SEM (4 clases) | no disponible | no aplica | AGPL-3.0 | mAP@50 caja 47,8% |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: mAP@50-95 de mascara del 15,2% y recall de mascara del 30,7%, con clases especialmente debiles como PP (AP@50 31,9%, recall 20,2%) y PS (recall 24,6%).
- Split no separado por muestra: el reparto 80/20 aleatorio por polimero permite que distintas magnificaciones de una misma muestra aparezcan en entrenamiento y validacion, lo que puede inflar las metricas reportadas.
- Dataset pequeno: 92 imagenes SEM; la generalizacion a otros microscopios, condiciones de captura o distribuciones de particulas no esta garantizada.
- Etiquetas ambiguas eliminadas: se retiraron 10 imagenes PET con nombre de fichero "PS*" y 3 anotaciones sin imagen; posibles errores residuales de etiquetado no se han evaluado.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0: es obligatorio citar a los autores del dataset MiNa (Zarrabi et al., 2026, DOI 10.5281/zenodo.24760961).
- Riesgo de falsos positivos y negativos en imagenes fuera de dominio; no se documentan analisis de sesgo ni evaluaciones independientes.
- No apto para tareas fuera de la segmentacion de particulas en imagenes SEM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/mina-micro-nanoplastics-sem-yolo26s-seg-640-v1
- Dataset MiNa: https://huggingface.co/datasets/berkimren/mina-micro-nanoplastics-sem-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.24760961
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/sem-goruntulerinde-mikro-ve-nanoplastik-parca-yolo26s-seg
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
