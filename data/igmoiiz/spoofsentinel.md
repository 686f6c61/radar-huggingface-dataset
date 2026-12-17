# igmoiiz/SpoofSentinel

## Resumen

SpoofSentinel es un modelo de clasificacion de audio orientado a la deteccion de deepfakes de voz y ataques de suplantacion (anti-spoofing), desarrollado por el usuario igmoiiz en el marco de un proyecto academico de Deep Learning (CS455, otono de 2026). El checkpoint desplegado, identificado como `FINAL_s7_resnet18_logspec_20261206-0513`, emplea una arquitectura ResNet-18 aplicada sobre espectrogramas logaritmicos para clasificar clips de audio como genuinos o falsos.

El modelo se entrenó sobre ASVspoof 2019 LA y se evaluó tambien en el conjunto In-the-Wild. Los resultados publicados por el autor muestran un EER del 0,00 % en desarrollo, 14,80 % en evaluacion y 45,19 % en In-the-Wild, lo que evidencia una generalizacion pobre a audio del mundo real. Es relevante como referencia reproducible y como ejemplo de pipeline completo (entrenamiento, exportacion, API FastAPI y demo desplegada), mas que como solucion lista para produccion.

El repositorio de Hugging Face es un espejo del proyecto en GitHub e incluye el checkpoint desplegado en `api/model/`. El tamano del repo es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 sobre espectrogramas logaritmicos (logspec) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (clasificacion de audio, no generacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea independiente del idioma) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (repo de 0,1 GB); no se especifica safetensors ni GGUF |
| Tarea (pipeline) | audio-classification |
| Metrica principal | EER (equal error rate) |
| Entrada | clips de audio (endpoint `POST /predict` con multipart `file`) |
| Salida | `{"p_spoof": ..., "label": ...}` |

## Arquitectura y entrenamiento

SpoofSentinel utiliza una ResNet-18 como extractor y clasificador sobre representaciones de espectrograma logaritmico del audio de entrada. El pipeline del proyecto incluye scripts de construccion de manifiestos, analisis exploratorio (EDA), cacheado de formas de onda y entrenamiento configurable mediante ficheros YAML (`configs/experiments/E01.yaml` y sucesivos).

El entrenamiento se realizo sobre ASVspoof 2019 LA (Wang et al., 2020), con evaluacion adicional sobre el conjunto In-the-Wild (Müller et al., 2022). No se dispone en la informacion proporcionada de detalles sobre numero de tokens, horas de audio, composicion exacta del dataset, uso de RLHF/DPO ni tecnicas de aumento de datos. El autor reporta EER de 0,00 % en dev, 14,80 % en eval y 45,19 % en In-the-Wild, y advierte explicitamente de que el modelo generaliza mal a audio real.

## Capacidades

- Clasificacion binaria de audio: genuino frente a suplantado (spoof/deepfake).
- Deteccion de ataques de sintesis de voz en el marco de ASVspoof.
- Inferencia via API HTTP: endpoints `GET /health`, `GET /model-info`, `POST /predict` (con parametro opcional `?threshold=`) y pagina de demo en `GET /`.
- Ajuste de umbral de decision en tiempo de inferencia mediante el parametro `threshold`.
- Despliegue en contenedor Docker (imagen CPU) y ejecucion local con Uvicorn.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Verificacion anti-spoofing en sistemas de reconocimiento de hablante (ASV): el modelo puede actuar como modulo previo que descarte clips sinteticos antes de la verificacion de identidad, aprovechando su entrenamiento especifico sobre ASVspoof 2019 LA.
- Filtrado de audios en pipelines de moderacion: clasificar clips subidos por usuarios para marcar posibles voces sinteticas antes de su publicacion o procesamiento posterior.
- Prototipado academico y docencia: el repositorio incluye scripts de EDA, manifiestos, entrenamiento y evaluacion, lo que permite reproducir el flujo completo en un curso de Deep Learning.
- Base para experimentos de generalizacion: el desglose de resultados por run (`reports/results/summary.md`) sirve para estudiar la brecha entre ASVspoof y audio real (In-the-Wild) y disenar mejoras.
- Integracion en demos web: la API FastAPI con endpoint `/predict` y pagina de demo permite exponer la deteccion en una aplicacion ligera sin autenticacion.
- Servicio interno de analisis forense de audio: como primera senal de alerta en revisiones manuales, siempre con umbral ajustado y validacion humana dado el alto EER en In-the-Wild.

## Benchmarks y rendimiento

| Conjunto | EER |
|---|---|
| Dev (ASVspoof 2019 LA) | 0,00 % |
| Eval (ASVspoof 2019 LA) | 14,80 % |
| In-the-Wild | 45,19 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa aproximadamente 0,1 GB en disco y la arquitectura ResNet-18 es ligera, por lo que es probable que quepa en GPU consumer, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado; el proyecto incluye una imagen Docker CPU (`api/Dockerfile`), lo que sugiere que la inferencia en CPU es viable para el demo.
- Opciones de despliegue: Uvicorn (`uvicorn api.main:app --host 0.0.0.0 --port 8000`), Docker (`docker build -f api/Dockerfile -t spoofsentinel .`), demo publica en Render (https://spoofsentinel.onrender.com). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (parametros, contexto, rendimiento, licencia y disponibilidad) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Generalizacion pobre a audio real: el propio autor indica que el modelo generaliza mal y reporta un EER del 45,19 % en In-the-Wild, frente al 0,00 % en dev.
- Brecha entre dev y eval: el salto de 0,00 % a 14,80 % sugiere sobreajuste o diferencias de dominio entre particiones.
- Licencia no disponible: no se especifica licencia del modelo, lo que impide confirmar condiciones de uso comercial.
- API sin autenticacion: el autor indica explicitamente que es un demo de curso; no debe exponerse en produccion sin proteccion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica (modelo de clasificacion); el riesgo relevante son falsos positivos y falsos negativos en la deteccion.
- Limitaciones de idioma: no disponibles; la tarea es independiente del idioma, pero no se documenta cobertura.
- Caveat para produccion: no se recomienda su uso en produccion sin reentrenamiento y validacion adicional sobre datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/igmoiiz/SpoofSentinel
- GitHub: https://github.com/igmoiiz/SpoofSentinel
- Demo en vivo: https://spoofsentinel.onrender.com
- Dataset ASVspoof 2019 LA: https://datashare.ed.ac.uk/handle/10283/3336
- Dataset In-the-Wild: https://huggingface.co/datasets/mueller91/In-The-Wild
