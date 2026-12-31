# FrameHold/filler-3class-v3-onnx

## Resumen
FrameHold/filler-3class-v3-onnx es un detector de muletillas en ingles a nivel de trama, publicado por el desarrollador FrameHold (autor de la aplicacion FrameHold, un HUD de coaching de llamadas para Windows 11). El modelo marca cada 20 ms de audio como `none`, `uh` o `um`, a partir de audio PCM de 16 kHz, sin necesidad de un sistema ASR, transcripcion ni GPU. Está derivado de DistilHuBERT (ntu-spml/distilhubert) y distribuido en formato ONNX.

El modelo surge como pieza interna de FrameHold para contar y localizar muletillas en tiempo real; cuando la aplicacion migro a un stack ASR completo (NVIDIA Parakeet TDT 0.6B), este detector quedo redundante y el autor lo libero para quien solo necesite conteos o marcas temporales de `uh`/`um` sin ejecutar un modelo ASR de 600 millones de parametros. El repositorio ocupa 0,1 GB y ofrece dos variantes: FP16 (48,2 MB) y FP32 (96,1 MB).

Su relevancia practica es la eficiencia: con onnxruntime corre en CPU a unas 43x tiempo real (FP16) o 60x tiempo real (FP32), con una huella minima y una interfaz de contrato sencilla (`audio` -> `probs`), lo que lo hace apto para streaming en vivo, navegadores y entornos sin acelerador. El alcance es deliberadamente estrecho: solo ingles, solo `uh` y `um`, con etiquetas obtenidas por alineamiento forzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional derivado de DistilHuBERT (clasificacion a nivel de trama) |
| Parametros totales | No disponible (el modelo base DistilHuBERT tiene del orden de 23 M; no publicado para este checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No causal; ventana deslizante en streaming (longitud de ventana no especificada) |
| Tipos de cuantizacion | FP16 (pesos) y FP32; entrada/salida siempre FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (filler_3class_v3_fp16.onnx 48,2 MB; filler_3class_v3_fp32.onnx 96,1 MB) |

Otros datos del contrato: entrada `audio` de forma `(1, samples)` en `float32`, PCM mono a 16 kHz en rango `[-1.0, 1.0]` y longitud dinamica; salida `probs` de forma `(1, frames, 3)` con probabilidades softmax `[none, uh, um]`, con 320 muestras (20 ms) por trama. El apilado convolucional descarta una trama en el borde (10 s -> 499 tramas). Sobre silencio digital puro, la probabilidad maxima de muletilla (`P(uh) + P(um)`) es 0,0039.

## Arquitectura y entrenamiento
El modelo parte de DistilHuBERT, un transformer bidireccional destilado, y anade una cabeza de clasificacion por trama que emite tres clases (`none`, `uh`, `um`) cada 20 ms. Al ser no causal, la inferencia por streaming exige una ventana deslizante. La decodificacion de tramas a eventos de palabra se hace con umbral sobre `P(uh) + P(um)` y agrupacion de tramas consecutivas: valores por defecto de 0,35 de umbral, `min_frames` 4 (80 ms) y `merge_gap` 3 (60 ms); existe un preset de alta recall con `min_frames` 3 (60 ms). La etiqueta de la palabra se decide comparando la media de `P(uh)` y `P(um)` en el tramo detectado.

El entrenamiento se realizo sobre el dataset edinburghcstr/ami (ingles), con etiquetas pseudo-anotadas obtenidas mediante alineamiento forzado y no marcadas manualmente; las fronteras de las tramas, por tanto, no son anotaciones humanas. No se han publicado en la informacion disponible el numero de tokens, la composicion detallada del dataset, la duracion total de audio ni si se aplico RLHF/DPO u otras tecnicas de ajuste.

## Capacidades
- Deteccion a nivel de trama (20 ms) de las muletillas `uh` y `um` en ingles, con salida de probabilidades softmax de tres clases (`none`, `uh`, `um`).
- Exportacion de eventos de palabra con inicio, fin, duracion y probabilidad pico usando el decodificador incluido en la model card.
- Inferencia en CPU con onnxruntime, sin ASR, transcripcion ni GPU; el contrato ONNX es tambien compatible con sustitucion directa por el modelo V4 (WavLM-Base+).
- Procesamiento de audio de longitud dinamica (10 s producen 499 tramas); soporte de streaming mediante ventana deslizante, no nativo.
- Herramienta asociada `uhmark` (Space de Hugging Face y ejecucion local) para probar el modelo sobre audio/video y exportar marcas temporales a DaVinci Resolve (`.edl`), Audacity (`.txt`) y Reaper (`.csv`).
- No detecta otras disfluencias como "like", "you know", "so", repeticiones, tartamudeos ni "er"/"hmm"; no realiza transcripcion, traduccion ni analisis semantico.

## Casos de uso
- Coaching de llamadas y entrevistas: el modelo registra cada `uh`/`um` con marcas temporales y permite generar informes posteriores a la llamada con conteos y posiciones, sin necesidad de transcribir el audio.
- Edicion de video y podcasting: la salida de eventos (inicio, fin, duracion) sirve para exportar marcadores a DaVinci Resolve, Audacity o Reaper y revisar o cortar las muletillas en la linea de tiempo.
- Procesado por lotes de corpus de investigacion: al correr en CPU a 43-60x tiempo real, permite anotar horas de grabaciones en ingles (por ejemplo, reuniones AMI) en una maquina sin GPU y obtener estadisticas de disfluencia.
- Retroalimentacion en vivo en aplicaciones de escritorio: con 48 MB de peso y 43x tiempo real en CPU, puede integrarse en un HUD o barra de herramientas que avise al orador durante la conversacion, siempre que se use ventana deslizante.
- Demos y pruebas en navegador: el tamano reducido del ONNX facilita la carga de la pagina y la inferencia local sin servidor, como en el Space `uhmark`.
- Analisis de calidad de locuciones y evaluacion de formadores: extraer la tasa de muletillas por minuto (por ejemplo, comparando presets de FP/min) para medir progreso entre sesiones de habla.
- Filtro previo en pipelines de audio: descartar o marcar segmentos con alta densidad de `uh`/`um` antes de enviar el audio a un sistema ASR o de transcripcion, sin coste de GPU.

## Benchmarks y rendimiento
La model card menciona metricas de precision, recall y F1 como etiquetas del repositorio, y cifras de referencia para el modelo alternativo V4 (0,914-0,916 F1 en IHM y 0,803 F1 en SDM), pero no se publican resultados numericos de V3 en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

Si se conocen datos operativos: 43x tiempo real en CPU para la variante FP16 y 60x tiempo real para FP32; probabilidad maxima de muletilla de 0,0039 sobre silencio digital puro.

## Requisitos de hardware
- VRAM: 0 GB (inferencia en CPU); el modelo pesa 48,2 MB en FP16 y 96,1 MB en FP32.
- GPU recomendadas: no aplica; no requiere acelerador. Puede ejecutarse con `CPUExecutionProvider` de onnxruntime.
- Cabe en cualquier equipo convencional, incluidos portatiles sin GPU, y en navegador para una carga rapida.
- Opciones de despliegue: onnxruntime (CPU), con contrato ONNX estandar; la model card proporciona un script de prueba con microfono/WAV (`mic_test.py`, probado en Windows) y la herramienta `uhmark` (Space de Hugging Face o ejecucion local con `uvx`).
- Latencia y throughput: unas 43x tiempo real con FP16 y 60x tiempo real con FP32 en CPU (valores publicados; el hardware de referencia no se especifica). Al ser no causal, en streaming la latencia real dependera de la ventana deslizante elegida.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / trama | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrameHold/filler-3class-v3-onnx | 48,2 MB FP16 / 96,1 MB FP32 | 20 ms por trama; no causal | No disponible | Apache-2.0 | Hugging Face (ONNX) |
| FrameHold/filler-3class-v4-wavlm-onnx | 192 MB FP16 | Mismo contrato ONNX; 20 ms por trama | F1 0,914-0,916 (IHM) y 0,803 (SDM); +9-10% recall a 0,22 FP/min | No disponible en la informacion | Hugging Face (ONNX) |
| Stack ASR completo (NVIDIA Parakeet TDT 0.6B) | ~600 M | Transcripcion completa | No disponible | No disponible en la informacion | Uso como referencia del autor |

V3 se posiciona frente a V4 por tamano y velocidad (48 MB y 43-60x tiempo real frente a 192 MB y 22-28x tiempo real), a costa de menor recall. No se dispone de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Alcance estricto: solo detecta `uh` y `um` en ingles; no cubre "like", "you know", "so", repeticiones, tartamudeos ni "er"/"hmm".
- Etiquetas pseudo-anotadas por alineamiento forzado, no marcadas a mano; las fronteras temporales de las tramas pueden ser imprecisas.
- El modelo no es causal (DistilHuBERT bidireccional); en streaming es obligatorio usar ventana deslizante, con la latencia y los errores de borde que ello implica.
- Comparte un unico umbral para `uh` y `um` (`P(uh) + P(um)`); la distincion entre ambas depende de la media de probabilidades en el tramo detectado.
- Riesgo de falsos positivos en audio con ruido o pronunciacion atipica: el preset por defecto prioriza baja tasa de falsas alarmas y el preset de alta recall las incrementa.
- No se han publicado cifras de precision, recall o F1 especificas de V3 ni detalles de sesgos o composicion del dataset de entrenamiento mas alla del corpus AMI.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; conviene verificar los terminos del modelo base DistilHuBERT en su propio repositorio.
- El autor indica que el modelo no se usa ya en FrameHold, por lo que no hay garantia de mantenimiento continuo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FrameHold/filler-3class-v3-onnx
- Modelo alternativo V4: https://huggingface.co/FrameHold/filler-3class-v4-wavlm-onnx
- Aplicacion web `uhmark`: https://huggingface.co/spaces/FrameHold/uhmark
- Repositorio del Space para ejecucion local: https://huggingface.co/spaces/FrameHold/uhmark (comando `uvx --from git+https://huggingface.co/spaces/FrameHold/uhmark uhmark --ui`)
- Aplicacion FrameHold: https://framehold.app
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset: https://huggingface.co/datasets/edinburghcstr/ami
