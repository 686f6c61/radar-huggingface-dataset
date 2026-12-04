# linty5/PERSIST

## Resumen

PERSIST (Persistent-State Discrimination) es un modelo de visión por computador especializado en detección de límites de plano (shot boundary detection, SBD) en vídeo. Lo desarrolla un equipo del Computer Vision Lab de la TU Wien, en colaboración con la St. Pölten University of Applied Sciences y el Ludwig Boltzmann Institute for Digital History, y se presenta en BMVC 2026. El modelo resuelve un problema clásico del análisis de vídeo: segmentar automáticamente un vídeo en planos, identificando tanto cortes abruptos como transiciones graduales (fundidos, encadenados, barridos).

A diferencia de los grandes modelos multimodales, PERSIST es un modelo compacto y discriminativo: 13.200.964 parámetros (aproximadamente 13,2 M), empaquetado en safetensors FP32 de unos 53 MB por checkpoint. Su enfoque, según el título, se basa en una discriminación de estado persistente sobre una representación temporal del vídeo, apoyándose en una arquitectura de backbone de doble tasa adaptada de TransNetV2 y en componentes derivados de MMAction2.

Es relevante ahora porque ofrece una alternativa ligera, con licencia Apache-2.0 y ejecutable en CPU, para pipelines de indexación, archivística y postproducción de vídeo, donde los enfoques basados en grandes modelos de vídeo resultan caros o sobredimensionados. La versión publicada es la v1.2.0, con tres checkpoints (semillas 11, 1 y 21) que pueden promediarse en modo ensemble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de doble tasa adaptado de TransNetV2 (componentes de MMAction2); discriminación de estado persistente para SBD |
| Parametros totales | 13.200.964 (aprox. 13,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; procesa fotogramas decodificados, no texto) |
| Tipos de cuantizacion | No disponible (checkpoints en FP32 safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32); ~53 MB por checkpoint |

## Arquitectura y entrenamiento

PERSIST se construye sobre un backbone de doble tasa (dual-rate) adaptado de TransNetV2, un diseño que procesa el vídeo a dos resoluciones temporales para capturar tanto cambios bruscos como transiciones graduales. Sobre esta base, el método propuesto, la «discriminación de estado persistente», modela la continuidad entre fotogramas y decide si el estado visual persiste o cambia, lo que le permite distinguir cortes reales de variaciones de contenido dentro de un mismo plano. La distribución incluye y modifica software de MMAction2 (Open-MMLab) y porciones del backbone de TransNetV2 (Tomáš Souček, licencia MIT).

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO (no aplicables a este tipo de modelo). La model card tampoco documenta innovaciones como decodificación especulativa o atención lineal. El modelo se distribuye con tres checkpoints entrenados con semillas distintas (11, 1 y 21); el modo ensemble promedia las probabilidades por fotograma de los tres, y el umbral por defecto es 0,5.

## Capacidades

- Detección de límites de plano en archivos de vídeo y en secuencias de fotogramas RGB `uint8` ya decodificados.
- Devolución de intervalos de plano como pares `(primer_fotograma, último_fotograma)` con índices inclusivos que empiezan en cero.
- Detección de cortes abruptos y de transiciones graduales.
- Puntuaciones opcionales por fotograma (`--per-frame` en CLI o `per_frame=True` en Python).
- Modo ensemble que promedia las probabilidades de los checkpoints de semillas 11, 1 y 21.
- Procesamiento por lotes de carpetas, con opción recursiva (`-r`), reanudación (`--skip-existing`) y salida en JSON y CSV.
- Ejecución en GPU CUDA cuando está disponible y en CPU en caso contrario; instalación CPU-only documentada.
- Uso offline mediante descarga previa (`--download`) y `--local-files-only`.
- No soporta tool calling, agentes ni capacidades multilingües: es un modelo puramente visual y discriminativo.

## Casos de uso

- Indexación y catalogación de archivos audiovisuales: PERSIST segmenta automáticamente fondos documentales y grabaciones largas en planos, generando metadatos estructurados (JSON/CSV) que alimentan un catálogo o un sistema de búsqueda. Su bajo coste computacional permite procesar lotes grandes en CPU.
- Postproducción y edición asistida: la detección de cortes y transiciones graduales permite generar una línea de tiempo preliminar o marcas de corte en un editor, reduciendo el trabajo manual de revisión.
- Generación de resúmenes y tráilers automáticos: los intervalos de plano sirven como unidad básica para seleccionar fragmentos representativos o construir resúmenes de vídeo.
- Detección de duplicados y análisis de reutilización de material: la segmentación en planos facilita comparar fragmentos entre vídeos para tareas de archivo y derechos.
- Preprocesado para pipelines de visión por vídeo: los límites de plano se usan como paso previo a tareas de reconocimiento de acciones, subtitulado o análisis de contenido, evitando mezclar fotogramas de planos distintos.
- Investigación en humanidades digitales y estudios fílmicos: el equipo incluye el Ludwig Boltzmann Institute for Digital History, y el modelo permite analizar estructura de montaje (ritmo de corte, duración media de plano) de forma cuantitativa y reproducible.
- Control de calidad de emisión y monitorización: detección de cortes inesperados o transiciones anómalas en flujos de vídeo pregrabados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas con métricas como F1, precisión o recall sobre datasets de SBD.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa ~53 MB en FP32 y el modelo tiene ~13,2 M de parámetros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA (RTX 3060, RTX 4090, A100, H100); el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas; también funciona en CPU.
- Opciones de despliegue: paquete Python `persist_sbd` (instalable desde GitHub, v1.2.0), CLI `persist_sbd` y API Python (`persist_sbd.load()`, `model.detect()`, `model.detect_frames()`). Decodificación con PyAV. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables).
- Latencia y throughput estimados: no disponibles; dependen del número de fotogramas y del hardware. El modo ensemble triplica el coste de inferencia al evaluar tres checkpoints.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| PERSIST | ~13,2 M | Shot boundary detection | Apache-2.0 | Hugging Face + GitHub |
| TransNetV2 | No disponible en la información | Shot boundary detection | MIT (componente reutilizado) | Repositorio público |
| Otros modelos SBD | No disponible | Shot boundary detection | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre PERSIST y TransNetV2 u otras alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en detección de límites de plano; no genera texto ni realiza otras tareas de visión.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de vídeo podría tener un rendimiento desigual según géneros, calidad de imagen, formatos o cinematografías poco representadas.
- Riesgo de falsos positivos y negativos en transiciones graduales o en planos con movimiento de cámara intenso; el umbral por defecto (0,5) puede requerir ajuste según el material.
- El modo ensemble mejora la robustez a costa de triplicar el coste computacional.
- No se documentan limitaciones de idioma (no aplica), pero sí posibles dependencias de la decodificación con PyAV y del formato del vídeo de entrada.
- Licencia Apache-2.0: permite uso comercial, pero la distribución incorpora software de terceros (MMAction2 bajo Apache-2.0 y porciones de TransNetV2 bajo MIT) cuyas condiciones deben respetarse; se recomienda revisar `THIRD_PARTY_LICENSES/`.
- El modelo es de 2026 y su adopción es todavía muy limitada (873 descargas, 1 like en el momento de la consulta); conviene validarlo en el dominio concreto antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/linty5/PERSIST
- Página del proyecto: https://linty5.github.io/projects/persist/
- Código: https://github.com/linty5/PERSIST
- Paper (arXiv): https://arxiv.org/abs/2608.29287
- Guía de uso: https://github.com/linty5/PERSIST/blob/v1.2.0/docs/USAGE.md
- TransNetV2 (componente reutilizado): https://github.com/soCzech/TransNetV2
- MMAction2 (componente reutilizado): https://github.com/open-mmlab/mmaction2
