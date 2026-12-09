# aitf-ub-b2-2026/ub-sr-04-cctv-event-movinet-a0-fp32

## Resumen

UB-SR-04 CCTV Event Classifier es un modelo de clasificación de vídeo basado en MoViNet-A0, desarrollado por el equipo `ub-sr-04` en el marco del programa AITF Komdigi × Universitas Brawijaya Batch 2 (2026). Su función es detectar dos tipos de eventos en grabaciones de CCTV del sistema Sekolah Rakyat: violencia (kekerasan) y contenido de naturaleza sexual (asusila). El modelo no es un generador de texto ni un LLM: es un clasificador de vídeo ligero pensado para operar como componente on-demand dentro de un pipeline mayor de analítica de vigilancia.

La arquitectura emplea un backbone MoViNet-A0 congelado, preentrenado en Kinetics-600, sobre el que se montan dos cabezas logísticas independientes con activación sigmoide, una por cada clase. El checkpoint en FP32 ocupa 13,0 MB y contiene 3,11M parámetros, con un coste de 1,49 GFLOPs por ventana de 16 fotogramas. El modelo se invoca únicamente cuando un modelo de pose previo detecta dos personas próximas, lo que limita su consumo a aproximadamente el 2% de la carga total del sistema (unos 42,9 ms por llamada en CPU con 8 hilos y batch 1).

Es relevante por su enfoque de diseño pragmático: un backbone congelado que evita el sobreajuste en datasets pequeños, cabezas reentrenables en minutos sobre CPU y una integración explícita en un sistema de alertas por ventanas. El modelo está etiquetado con idioma indonesio y licencia "other", y no dispone de descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoViNet-A0 (backbone convolucional 3D congelado, preentrenado en Kinetics-600) + 2 cabezas logísticas independientes |
| Parametros totales | 3,11M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 16 fotogramas por inferencia |
| Tipos de cuantizacion | FP32 únicamente; el autor indica que no se ha cuantizado a INT8 |
| Idiomas soportados | indonesio (etiqueta `id`); el modelo procesa vídeo, no texto |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`), checkpoint FP32 de 13,0 MB |
| Entrada | tensor `(1, 3, 16, 172, 172)` RGB float32 normalizado a [0, 1] |
| Salida | 2 puntuaciones sigmoideas independientes (kekerasan, asusila) |
| Umbrales | kekerasan ≥ 0,5106; asusila ≥ 0,4119 |
| Coste computacional | 1,49 GFLOPs por ventana de 16 fotogramas |
| Latencia CPU | ~42,9 ms por llamada (8 hilos, batch 1) |

## Arquitectura y entrenamiento

El modelo parte de MoViNet-A0, una arquitectura convolucional 3D para vídeo propuesta por Kondratyuk et al. (2021), en su implementación PyTorch de Atze00/MoViNet-pytorch (commit `c2d1edf`, licencia MIT). El backbone se carga con `tf_like=True`, un parámetro obligatorio: sin él los pesos se cargan sin error pero las puntuaciones resultan incorrectas de forma silenciosa (el autor documenta una discrepancia de 0,756 frente a 0,696 en un fixture de prueba). El backbone está deliberadamente congelado, ya que el ajuste fino completo tiende a memorizar datasets pequeños; solo las dos cabezas logísticas se reentrenan, lo que permite iterar en minutos sobre CPU cuando llegan datos de campo.

El preprocesado recorta cada fotograma en un cuadrado centrado en la pareja de personas más próxima (lado de 1,5× el tamaño de la pareja, mínimo 120 px) y lo reescala con letterbox a 172×172. La evaluación se realizó con un pipeline de pose a 3 FPS con NMS de 0,5, sobre datos sintéticos por localización de cámara y sobre el conjunto real `akti2019fight`. No se documenta el volumen de tokens ni la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador). La innovación principal es de ingeniería de sistema: invocación on-demand condicionada por el modelo de pose, con umbrales calibrados por clase y cabezas desacopladas.

## Capacidades

- Clasificación binaria de violencia (kekerasan) en secuencias de vídeo de CCTV.
- Clasificación binaria de contenido de naturaleza sexual (asusila) en secuencias de vídeo de CCTV.
- Procesamiento de ventanas de 16 fotogramas RGB con resolución de entrada 172×172.
- Salida de dos puntuaciones sigmoideas independientes, lo que permite ajustar umbrales por separado.
- Integración como componente on-demand en pipelines de analítica de vigilancia, activado por detección de pose.
- Reentrenamiento rápido de las cabezas sobre CPU con datos de campo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step; no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni capacidades multilingües más allá de la etiqueta `id`.

## Casos de uso

- Vigilancia de violencia en entornos escolares: el modelo se activa cuando el detector de pose identifica dos personas próximas y clasifica la ventana de 16 fotogramas; con F1 de 0,88 sobre CCTV real (`akti2019fight`) es adecuado para generar alertas tempranas al personal de seguridad.
- Detección de contenido de naturaleza sexual en pasillos y zonas comunes: la cabeza `asusila` (F1 0,78 sobre datos sintéticos) permite filtrar ventanas sospechosas y derivarlas a revisión humana.
- Triaje automatizado de grabaciones: al procesar solo ventanas activadas por pose (máximo 0,5 ventanas por segundo y cámara), reduce drásticamente el volumen de vídeo a revisar manualmente.
- Despliegue en hardware modesto: con 42,9 ms por llamada en CPU de 8 hilos y 13 MB de checkpoint, puede ejecutarse en servidores sin GPU dedicada junto al resto del pipeline.
- Adaptación a nuevas sedes: las cabezas se reentrenan en minutos sobre CPU con datos locales, lo que facilita el despliegue en nuevas cámaras o escuelas sin reentrenar el backbone.
- Investigación en detección de eventos en vídeo: sirve como baseline ligero y reproducible para comparar estrategias de backbone congelado frente a ajuste fino completo en datasets pequeños.
- Filtrado previo en sistemas de alerta multi-etapa: combinado con reglas de agregación en backend (por ejemplo, "2 de 3 ventanas positivas"), permite construir alertas robustas a falsos positivos puntuales.

## Benchmarks y rendimiento

Evaluación out-of-fold por localización de cámara (datos sintéticos) y split de test sobre CCTV real (`akti2019fight`), 1 semilla, etiquetas en borrador, con pose a 3 FPS y NMS 0,5. Se compara el pipeline con Pose 26s INT8, Pose 26n INT8 y Pose 26s FP32.

| Tarea | Datos de prueba (Pos+Neg) | Pose 26s INT8 + NMS | Pose 26n INT8 + NMS | Pose 26s FP32 |
|---|---|---:|---:|---:|
| Kekerasan (CCTV real) | 22 + 18 | F1 0,88 (R 0,86, AP 0,92) | F1 0,78 / 0,80* (AP 0,91) | F1 0,91 (R 0,91, AP 0,91) |
| Kekerasan (sintético) | 17 + 155 | F1 0,79 (AP 0,93) | F1 0,77 (AP 0,85) | F1 0,85 (AP 0,86) |
| Asusila (sintético) | 31 + 138 | F1 0,78 (AP 0,89) | F1 0,68 (AP 0,87) | F1 0,73 (AP 0,86) |

\*0,80 si se usa la cabeza FP32 directamente sobre el recorte 26n INT8.

Latencia de inferencia en CPU: 42,9 ms por llamada (8 hilos, batch 1).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado; el modelo está pensado para ejecución en CPU. En GPU, el checkpoint FP32 de 13 MB y 3,11M parámetros ocupan una fracción mínima de memoria (por debajo de 1 GB incluyendo activaciones).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; no se documentan requisitos específicos.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: inferencia directa con PyTorch y la librería `movinets` (Atze00/MoViNet-pytorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vídeo).
- Latencia y throughput: ~42,9 ms por llamada en CPU de 8 hilos con batch 1; el autor estima un consumo del ~2% del total del sistema gracias a la invocación on-demand.
- Requisito crítico: cargar el backbone con `tf_like=True`; de lo contrario las puntuaciones son incorrectas sin error visible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos alternativos en la información proporcionada. Como referencia estructural, el propio autor cita MoViNet-A0 (Kondratyuk et al., 2021) como arquitectura base y la implementación Atze00/MoViNet-pytorch como dependencia, pero no se aportan métricas de otros clasificadores de violencia o contenido sensible frente a las que contrastar este modelo.

| Modelo | Parámetros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| UB-SR-04 (este modelo) | 3,11M | 16 fotogramas | other | Hugging Face |
| MoViNet-A0 base | 3,11M (backbone) | 16-24 fotogramas según variante | MIT (implementación) | Repositorio Atze00 |
| Alternativas de clasificación de violencia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El backbone está congelado por diseño; no se ha validado el ajuste fino completo, que según el autor tiende a memorizar datasets pequeños.
- La evaluación es offline por clip (16 fotogramas distribuidos uniformemente); la longitud de ventana en vivo (2-5 segundos) y la agregación de alertas (por ejemplo, "2 de 3 ventanas") se gestionan en el backend y no se han probado de extremo a extremo.
- El modelo no se ha cuantizado a INT8 porque las convoluciones 3D INT8 en CPU no están maduras y su peso en el sistema es mínimo; esto limita optimizaciones de despliegue.
- Los conjuntos de evaluación son pequeños (22+18, 17+155 y 31+138 muestras) y con etiquetas en borrador y una sola semilla, lo que reduce la robustez estadística de las métricas.
- Riesgo de sesgo: los datos sintéticos por localización de cámara y el conjunto real `akti2019fight` pueden no representar la diversidad de escuelas, iluminación, ángulos o demografía del despliegue final.
- Riesgo de falsos positivos y negativos en eventos ambiguos o parcialmente ocluidos; los umbrales (0,5106 y 0,4119) están calibrados sobre los datos de evaluación y pueden requerir reajuste en campo.
- La licencia "other" no especifica condiciones de uso comercial; es necesario contactar con el autor antes de un despliegue productivo.
- El modelo solo maneja la etiqueta de idioma `id` y está diseñado para el contexto del sistema Sekolah Rakyat; su generalización a otros entornos no está documentada.
- El uso está orientado a vigilancia y detección de contenido sensible, lo que exige cumplimiento normativo de protección de datos y supervisión humana en la toma de decisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-event-movinet-a0-fp32
- Implementación PyTorch de MoViNet: https://github.com/Atze00/MoViNet-pytorch
- Paper de MoViNet (Kondratyuk et al., 2021): no disponible en la información proporcionada
- Blog o demo del autor: no disponible
- Repositorio del programa AITF Komdigi × Universitas Brawijaya: no disponible
