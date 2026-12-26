# hf-index-slots/synth-sound-events-marlow-r6ed54f6b

## Resumen

Marlow kitchen sound-event classifier es un modelo de clasificación de eventos sonoros de cocina publicado en el repositorio `hf-index-slots/synth-sound-events-marlow-r6ed54f6b`. Se distribuye como `model.onnx` junto con el código de inferencia (`predict.py`), la extracción de características (`common.py`) y la lista de clases (`classes.json`, con 12 etiquetas). La tarea exacta es procesar directorios de ficheros WAV y emitir predicciones en JSONL con un identificador y una etiqueta por clip.

La arquitectura es una CNN 2-D de 4 bloques que opera sobre el espectrograma log-mel, con 64 bandas mel, FFT de 512 puntos, salto de 128 muestras y normalización por clip. El modelo se entrenó sobre los 840 clips etiquetados de 3 s del dataset demostrativo `fx-synth-sound-events-marlow`, con aumento de datos agresivo (cambios de velocidad/tono, reverberación, ruido de cocina, limitación de banda y distorsión de micrófono barato, ganancia aleatoria y solapamientos de otras clases).

Es relevante como ejemplo de pipeline reproducible de clasificación de audio orientado a CPU: el paquete incluye exportación desde PyTorch a ONNX, inferencia en un solo hilo por lote de 64 y todo el código de entrenamiento (`train.py`, `export.py`). El repositorio publica solo código y pesos sin el script de carga estándar de Hugging Face, y el tamaño de repo registrado es 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2-D de 4 bloques sobre espectrograma log-mel |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clips de audio de 3 s) |
| Tipos de cuantizacion | no disponible; se distribuye directamente en ONNX |
| Idiomas soportados | no disponible (tarea de clasificación de audio) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`); se exporta desde `model.pt` con `export.py` |

Preprocesamiento fijo: 64 mels, FFT de 512 puntos, salto (hop) de 128, normalización por clip, clips de 3 s. Clases: 12 etiquetas definidas en `classes.json`. Inferencia en ONNX Runtime CPU, un hilo por lote de 64.

## Arquitectura y entrenamiento

La red es una CNN 2-D de 4 bloques convolucionales que trabaja directamente sobre el espectrograma log-mel extraído con el módulo `common.py`. El pipeline de inferencia es lineal: lectura de WAV, extracción de log-mel, carga de `model.onnx` en ONNX Runtime CPU y salida como JSONL con `{"id": ..., "label": ...}` donde `label` es una de las 12 clases de `classes.json`.

El entrenamiento usó los 840 clips etiquetados de 3 s del dataset demostrativo `fx-synth-sound-events-marlow`. Se aplicó un esquema de aumento intensivo para reducir la brecha con cocinas reales: cambios de velocidad y tono y perturbación de tempo, colas de reverberación, adición de ruido de cocina (ruido rosa, zumbido de electrodomésticos, parloteo similar a voz, siseo), limitación de banda y distorsión de micrófono económico, ganancia aleatoria y mezcla de solapamientos de otras clases dentro del clip. Optimización con AdamW y OneCycle durante 30 épocas, con entropía cruzada y suavizado de etiquetas (`label smoothing`). El script de entrenamiento (`train.py`) se incluye en el repositorio pero no es necesario en inferencia.

## Capacidades

- Clasificación de eventos sonoros de cocina en 12 clases sobre clips de 3 s.
- Extracción de características log-mel integrada (64 mels, FFT 512, hop 128, normalización por clip).
- Inferencia en CPU con ONNX Runtime, un hilo por lote de 64.
- Procesado por lotes de directorios completos de WAV con salida JSONL (`id` y `label`).
- Exportación reproducible desde PyTorch a ONNX mediante `export.py`.
- Robusteza a condiciones de grabación degradadas gracias al aumento de datos de entrenamiento (microfono barato, reverberación, ruido de fondo, solapamientos).
- No soporta tool calling, función calling, agentes, multimodalidad ni generación de texto: es un clasificador discriminativo puro.
- Tamaño de etiqueta limitado a las 12 clases de `classes.json`.

## Casos de uso

- Etiquetado masivo de grabaciones de cocina: procesar un directorio de WAV y obtener un JSONL con la etiqueta de cada clip para construir conjuntos de entrenamiento o auditorías de datos.
- Monitorización acústica de cocinas industriales: desplegar el modelo en un proceso CPU que reciba clips de 3 s y detecte eventos relevantes en cocinas en servicio, aprovechando el entrenamiento con ruido de electrodomésticos, reverberación y microfonos de baja calidad.
- Alertas de seguridad alimentaria: detectar clases relacionadas con eventos anómalos y emitir notificaciones combinando las etiquetas del JSONL con reglas externas de negocio.
- Automatización de inventario de eventos para investigación: recuento y distribución de clases en datasets de audio sin etiquetar antes de entrenar modelos mayores.
- Prototipado rápido en entornos sin GPU: al ser una CNN pequeña en ONNX Runtime CPU, permite pruebas de concepto en portátiles o servidores sin acelerador.
- Filtrado previo en pipelines de datos de audio: descartar clips sin eventos de interés antes de pasarlos a modelos más costosos de transcripción o diarización.
- Validación de calidad de grabación: la distribución de etiquetas predichas sobre un lote de clips sirve como indicador indirecto de sesgos y cobertura del corpus.
- Integración en etapas de CI para el propio repositorio: ejecutar `predict.py` sobre un conjunto de WAV de regresión y comprobar que las etiquetas del JSONL no cambian tras una nueva exportación a ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la ruta por defecto (ONNX Runtime CPU). El tamaño exacto de `model.onnx` no se indica; el repositorio registra 0.0 GB, lo que sugiere pesos muy pequeños pero no permite estimar memoria de forma fiable.
- GPU recomendadas: no disponible. No se documenta ningún tipo de ejecución con GPU; el README solo describe ONNX Runtime CPU.
- Cabe en consumer GPU: presumiblemente sí por el tamaño reducido del modelo (CNN de 4 bloques sobre 64 bandas mel), aunque no hay datos publicados de memoria ni de latencia.
- Opciones de despliegue: ONNX Runtime CPU mediante `predict.py`, con salida JSONL. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje y no aplican a este clasificador).
- Latencia y throughput: no disponible. Lo unico documentado es el modo de ejecución, un hilo por lote de 64.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marlow kitchen sound-event classifier (`hf-index-slots/synth-sound-events-marlow-r6ed54f6b`) | CNN 2-D sobre log-mel, 12 clases | no disponible | clips de 3 s, 64 mels | no disponible | Hugging Face, ONNX |
| Alternativas de clasificación de eventos sonoros (p. ej. modelos tipo YAMNet, PANNs, AST) | CNN o transformer de audio | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se dispone de modelos comparables evaluados bajo las mismas condiciones en la informacion proporcionada; no hay datos de rendimiento ni de parametraje para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El entrenamiento se basa en solo 840 clips de 3 s de un dataset demostrativo; la generalización a cocinas reales es una incógnita pese al aumento de datos.
- No hay benchmarks, métricas de validación ni matriz de confusión publicadas, por lo que no se puede estimar la precisión esperada por clase.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor del repositorio.
- No se documentan sesgos, pero el corpus pequeño y sintético del dataset de origen puede introducir sesgos específicos de grabación, idioma del entorno o tipo de cocina.
- El modelo solo reconoce las 12 clases de `classes.json`; cualquier evento fuera de ese conjunto se forzará a una de esas etiquetas.
- Repositorio sin pipeline, sin idiomas declarados y con 0 descargas y 0 likes; no hay evidencia comunitaria de uso en producción.
- El tamaño del repo se reporta como 0.0 GB, lo que puede indicar que los pesos no están subidos o que el valor no se ha registrado; conviene verificar la integridad de `model.onnx` antes de desplegar.
- La inferencia es exclusivamente por CPU en el flujo documentado; si se necesita GPU habría que gestionar exportación y ejecución por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/synth-sound-events-marlow-r6ed54f6b
