# mdba/libras-temporal-sign-activity-detector

## Resumen
El Libras Temporal Sign Activity Detector (v2 experimental) es un paquete publicado por el usuario mdba en Hugging Face para el análisis de vídeos de Lengua de Signos Brasileña (Libras). No es una red neuronal profunda de gran tamaño, sino una pipeline en Python que combina dos cabezales serializados con `joblib`: un detector temporal de actividad de señalización y un clasificador de contenido entrenado con ejemplos preliminares de señas aisladas. El objetivo es emitir evidencias (`LIBRAS_EVIDENCE`, `NO_LIBRAS_EVIDENCE` o `INSUFFICIENT_EVIDENCE`) y ventanas candidatas a lo largo de un vídeo.

El modelo se distribuye con un SDK propio (`libras-translation`) que exige Python 3.12 o superior y versiones fijadas de NumPy, pandas, scikit-learn, joblib y MediaPipe (0.10.31) para pose y manos. El repositorio ocupa 0.0 GB según Hugging Face, con 0 descargas y 0 likes en el momento de la ficha, y no declara licencia ni idiomas. Es relevante porque aborda un nicho poco cubierto (detección de actividad en Libras) pero su propia model card lo marca como experimental y no validado científicamente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de extracción de pose/manos con MediaPipe + cabezales serializados con scikit-learn/joblib (no se especifica el tipo exacto de clasificador) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos joblib, no cuantizables en el sentido habitual) |
| Idiomas soportados | no disponibles (orientado a Libras; sin declaración explícita) |
| Licencia | no disponible (la model card indica que no se declara licencia de reutilización de los pesos) |
| Formato de pesos | joblib (`model/activity-model.joblib`, `model/content-head.joblib`) más tareas MediaPipe de pose y manos en JSON |

## Arquitectura y entrenamiento
El paquete integra dos evidencias: la actividad de señalización a lo largo del vídeo y la semejanza temporal con ejemplos preliminares de señas aisladas en Libras. La extracción de características se apoya en MediaPipe (tareas de pose y manos versionadas en 0.10.31) y la clasificación se apoya en scikit-learn serializado con joblib. El SDK (`EvolvedTemporalLibrasHubModel`) descarga los pesos y los ficheros de pose y manos al caché de Hugging Face y expone `predict_video` y `predict_folder`.

La v2 se entrenó con ejemplos positivos preliminares de señas aisladas y candidatos negativos débiles de acciones y gestos. No se documenta número de tokens, composición del dataset ni procesos de RLHF o DPO, y la pertenencia de los datos originales no está en el repositorio. En el test agrupado por vídeos se reporta una balanced accuracy de 0,916 frente a esos rótulos de origen, valor condicionado a la fiabilidad de las etiquetas y que, según el autor, no mide la precisión científica para identificar Libras.

## Capacidades
- Clasificación de vídeo orientada a la detección de actividad relacionada con Libras.
- Emisión de estados `LIBRAS_EVIDENCE`, `NO_LIBRAS_EVIDENCE` e `INSUFFICIENT_EVIDENCE`.
- Producción de `class_scores` brutos (no son porcentajes de certeza) y de intervalos candidatos (ventanas, no límites semánticos de señas).
- Procesamiento individual de vídeos (`predict_video`) y por lotes de una carpeta (`predict_folder`).
- Extracción de pose y manos mediante MediaPipe como paso previo.
- No incluye traducción textual, glosado ni generación de texto.
- Soporte de tool calling, agentes, razonamiento multi-paso o multimodalidad generativa: no disponible.

## Casos de uso
- Investigación preliminar sobre detección de actividad en Libras: sirve para obtener señales de evidencia y ventanas candidatas en corpus propios antes de pasar a un etiquetado experto, siempre presentando los resultados como indicios y no como verdad.
- Filtrado exploratorio de vídeos: `predict_folder` permite separar automáticamente vídeos con posible actividad de señalización frente a fondo estático o vídeos sin movimiento, reduciendo el material a revisar manualmente.
- Herramienta didáctica en cursos de procesado de vídeo: el paquete incluye SDK, dependencias fijadas y script de ejemplo listo para Colab, útil para enseñar pipelines con MediaPipe y clasificadores joblib en contexto de lengua de signos.
- Segmentación previa de clips: las ventanas candidatas pueden usarse como heurística para recortar fragmentos que después un anotador revisa, aunque el autor advierte de que no son límites semánticos de señas.
- Detección de falsos positivos en flujos HCI: aunque el propio benchmark IPN Hand muestra confusión con gestos comunes, puede usarse como test de estrés o como comparador frente a otros detectores propios.
- Integración en prototipos de evaluación de traducción de Libras: como paso previo para marcar si un vídeo contiene evidencia de señalización antes de alimentar otros modelos de reconocimiento.
- Reproducibilidad de experimentos: los ficheros JSON de metadatos, proveniencia y hashes permiten fijar versiones de pesos y dependencias para reproducir pruebas en entornos de laboratorio.

## Benchmarks y rendimiento
Los únicos datos publicados en la model card se refieren a pruebas internas:

| Prueba | Resultado | Observaciones |
|---|---|---|
| Balanced accuracy agrupada por vídeos (v2) | 0,916 | Contra rótulos de origen (positivos preliminares y negativos débiles); condicional a la fiabilidad de las etiquetas |
| IPN Hand, 52 vídeos candidatos débiles (gesto HCI / background) | 50 de 52 obtuvieron `LIBRAS_EVIDENCE` | Indica que gestos comunes se confunden con ejemplos de señas |

No se han publicado resultados sobre MMLU, HumanEval, GSM8K ni benchmarks estándar de clasificación de vídeo en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 0.0 GB y los pesos son ficheros joblib; no se publican requisitos de VRAM.
- Al basarse en MediaPipe (pose y manos) y scikit-learn, es viable en CPU; no se documenta uso de GPU ni VRAM requerida.
- Dependencias declaradas: Python 3.12+, `huggingface_hub`, `imageio-ffmpeg==0.6.0`, `mediapipe==0.10.31`, `numpy==2.5.3`, `pandas==3.0.6`, `scikit-learn==1.9.1`, `joblib==1.6.0`; `imageio-ffmpeg` proporciona el FFmpeg usado por el lector de vídeo.
- No se documentan servidores de despliegue tipo vLLM, TGI, llama.cpp u Ollama; el uso previsto es el SDK Python incluido en `sdk/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado / disponibilidad |
|---|---|---|---|---|---|
| mdba/libras-temporal-sign-activity-detector (v2) | Pipeline MediaPipe + cabezales joblib | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, experimental |
| Alternativas de clasificación de vídeo genéricas | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros detectores de Libras dedicados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables en la misma categoría (detección de actividad en Libras con MediaPipe y joblib).

## Limitaciones y advertencias
- Estado experimental: no validado científicamente; no ha sido evaluado con referencias humanas especializadas.
- `LIBRAS_EVIDENCE` solo indica semejanza con los ejemplos de entrenamiento; no certifica que el vídeo esté en Libras ni constituye una certificación de idioma.
- Los `class_scores` son valores brutos y no deben interpretarse como probabilidades ni porcentajes de certeza.
- Ventanas candidatas no equivalen a límites semánticos de señas.
- Confusión documentada con gestos comunes: 50 de 52 vídeos candidatos débiles del conjunto IPN Hand recibieron `LIBRAS_EVIDENCE`.
- No evalúa traducción textual ni idoneidad para entrenamiento de traducción sin glosas.
- Sin licencia de reutilización declarada para los pesos; la disponibilidad en el Hub no otorga derechos implícitos sobre datos de origen ni pesos.
- Los vídeos originales no están en el repositorio; hay que reproducir los datos de entrenamiento externamente.
- Idiomas y sesgos no documentados; sin evidencia publicada sobre calibración, falsos positivos y negativos generalizables.

## Enlaces
- Hugging Face: https://huggingface.co/mdba/libras-temporal-sign-activity-detector
- Referencia de MBDA (resultado de búsqueda, sin relación técnica demostrada con el modelo): https://en.wikipedia.org/wiki/MBDA
- Repositorio de código, paper o demo adicionales: no disponible.
