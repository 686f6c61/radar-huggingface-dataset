# Nasochec/YOLO-1D_ECG_LUDB

## Resumen

YOLO-1D ECG LUDB es un checkpoint de deteccion de ondas electrocardiograficas basado en una arquitectura YOLO adaptada a senales unidimensionales. Lo desarrolla Nasochec y se distribuye bajo licencia Apache 2.0. El modelo resuelve la delineacion de ECG: recibe una unica derivacion de 10 segundos muestreada a 500 Hz y devuelve las ondas P, QRS y T como intervalos [onset, offset] con una puntuacion de confianza asociada.

Se trata de un detector anchor-free de tipo YOLO con backbone DarkNet 1-D (bloques CSP, SPP y atencion PSA), cuello FPN y cabeza de distribucion focal loss de 16 bins. El modelo es extremadamente compacto: 1,08 millones de parametros y 8,5 MB de pesos, lo que lo hace viable para inferencia en dispositivos con recursos limitados.

El checkpoint corresponde al pliegue 0 (semilla 2) de una validacion cruzada de 5 pliegues sobre la base de datos LUDB (Lobachevsky University Electrocardiography Database), con 200 registros de 12 derivaciones y anotaciones expertas de fronteras de ondas. La relevancia actual radica en que ofrece delineacion de ECG de alta precision con un coste computacional minimo, adecuado para integracion en pipelines de monitorizacion cardiaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-1D nano: backbone DarkNet 1-D (CSP, SPP, atencion PSA), cuello FPN, cabeza anchor-free con Distribution Focal Loss (16 bins) |
| Parametros totales | 1,08 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5000 muestras (10 s a 500 Hz), rellenado a 5120 en los transforms |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original) |
| Idiomas soportados | en (la model card declara ingles; el modelo procesa senales, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`, dict con claves `model`, `ema`, `epoch`) |

## Arquitectura y entrenamiento

El modelo es un detector 1-D inspirado en YOLO con backbone DarkNet de tipo nano compuesto por bloques CSP, SPP y atencion PSA. La cabeza es anchor-free y emplea Distribution Focal Loss con 16 bins para la regresion de las fronteras de las ondas. Los strides de la cabeza son 8, 16 y 32 (preset B). La entrada es un canal de 5000 muestras (10 s a 500 Hz), normalizado z-score por derivacion y rellenado a 5120 muestras dentro de los transforms. Las clases detectadas son P (0), QRS (1) y T (2).

El entrenamiento se realizo sobre el pliegue 0 de LUDB con division a nivel de paciente: 144 registros de entrenamiento (1713 ejemplos de derivacion), 16 de validacion (186) y 40 de test (477). Se uso SGD con momento 0,937, weight decay 5e-4, learning rate de 0,01 a 1e-4, 3 epocas de warm-up y batch 32, durante 250 epocas con paciencia de early stopping de 40; la mejor epoca fue la 176. Las ponderaciones de perdida fueron box 7,5, cls 0,5 y DFL 1,5 con task-aligned assigner. Se aplicaron 16 aumentos especificos de ECG (ruido blanco, EMG, powerline, baseline wander, ruido real de MIT-BIH NSTDB, escalado temporal, HRV warp, window warp, escalado de amplitud y por onda, inversion, step, time masking, mosaic, record splicing y filtro band-pass), ademas de enmascaramiento aleatorio de bordes no anotados. El EMA tiene decay 0,999 y tau 200; la inferencia usa los pesos EMA. El post-procesado aplica NMS 1-D con IoU 0,2 y umbrales por clase (P = 0,30, QRS = 0,20, T = 0,25).

## Capacidades

- Delineacion de ondas ECG: detecta P, QRS y T como intervalos [onset, offset] con puntuacion de confianza.
- Deteccion de puntos fiduciales: seis fronteras (P onset, P offset, QRS onset, QRS offset, T onset, T offset).
- Procesamiento de derivacion unica: entrada de 1 canal x 5000 muestras (10 s a 500 Hz), normalizada z-score.
- Robustez ante ruido: entrenado con aumentos de ruido EMG, powerline, baseline wander y ruido real de MIT-BIH NSTDB.
- Manejo de ritmos: el split estratifica por grupo de ritmo (sinus, af_flutter, paced), por lo que el modelo ha visto ejemplos de fibrilacion auricular, flutter y ritmo marcapasos.
- Inferencia ligera: 1,08 M de parametros y 8,5 MB, apto para CPU y dispositivos embebidos.
- No soporta tool calling, function calling, agentes, vision ni audio; es un detector de senales, no un modelo generativo.

## Casos de uso

- Monitorizacion cardiaca continua en wearables: el modelo puede ejecutarse en un microcontrolador o telefono para segmentar ondas P, QRS y T en tiempo real, dado su reducido tamano (8,5 MB) y bajo coste computacional.
- Analisis de Holter y ECG ambulatorio: procesa derivaciones individuales de 10 s a 500 Hz para extraer intervalos de ondas, util para calcular intervalos PR, QT y duracion del QRS en estudios de larga duracion.
- Preprocesado para algoritmos de clasificacion de arritmias: la delineacion precisa de fronteras permite derivar caracteristicas morfologicas y temporales que alimentan clasificadores posteriores de fibrilacion auricular o bloqueos.
- Investigacion clinica y validacion de biomarcadores: la salida de intervalos con error medio cercano a cero en QRS (0,2 ms) facilita la medicion de dispersion del QT y otros parametros en estudios poblacionales.
- Sistemas de alerta en unidades coronarias: integrado en un pipeline de adquisicion, el modelo puede detectar cambios en la morfologia del QRS o del segmento ST (a partir de las fronteras) para disparar alertas tempranas.
- Docencia y anotacion asistida: genera anotaciones preliminares de ondas sobre registros LUDB que un experto puede revisar, reduciendo el tiempo de etiquetado manual.
- Procesamiento en el borde (edge computing): al no requerir GPU, puede desplegarse en dispositivos de monitorizacion portatiles con recursos limitados.

## Benchmarks y rendimiento

Resultados en el split de test del pliegue 0 (40 registros, 477 derivaciones). Protocolo: cada frontera predicha se empareja uno a uno con la referencia mas cercana dentro de ±150 ms (ANSI/AAMI EC57). Se excluyen los puntos fiduciales adyacentes a bordes enmascarados.

| Fiducial | Se, % | PPV, % | F1, % | m ± σ, ms | FP/lead |
|---|---:|---:|---:|---:|---:|
| P onset | 98,55 | 97,20 | 97,87 | 1,3 ± 14,1 | 0,193 |
| P offset | 98,56 | 97,22 | 97,88 | 1,1 ± 11,9 | 0,193 |
| QRS onset | 100,00 | 99,89 | 99,95 | 0,2 ± 6,6 | 0,008 |
| QRS offset | 100,00 | 99,89 | 99,95 | −0,1 ± (dato truncado en la informacion disponible) | no disponible |

Los datos de T onset y T offset no estan disponibles en la informacion proporcionada (la model card fue truncada). No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 8,5 MB y el modelo tiene 1,08 M de parametros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GTX 1650 ofrecen latencias muy bajas, pero el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier modelo (incluso integradas).
- Opciones de despliegue: PyTorch nativo (carga de `best.pt` con `args.yaml` para construir la arquitectura); no se mencionan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de delineacion de ECG en la informacion proporcionada. Como referencia cualitativa, la categoria incluye delineadores clasicos basados en reglas y modelos de deep learning como U-Net 1-D o redes recurrentes, pero no se aportan metricas de comparacion. No disponible.

## Limitaciones y advertencias

- Entrenado unicamente con la base de datos LUDB (200 registros, poblacion limitada); la generalizacion a otras cohortes, sensores o frecuencias de muestreo no esta validada.
- El modelo espera exactamente una derivacion de 10 s a 500 Hz con normalizacion z-score; entradas con otra frecuencia, duracion o escala requieren remuestreo y normalizacion previos.
- No debe evaluarse en los registros de train o val del pliegue 0 (listados en la model card); hacerlo invalida las metricas.
- Riesgo de falsos positivos en derivaciones con ruido severo o artefactos no representados en el entrenamiento; el modelo reporta 0,193 FP/lead en P, superior al de QRS (0,008).
- Las metricas de T onset y T offset no estan disponibles en la informacion proporcionada, por lo que no puede evaluarse la calidad de la delineacion de la onda T.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion (`NOTICE.txt`).
- No es un dispositivo medico; su uso en decision clinica requiere validacion regulatoria y supervision profesional.
- La model card declara idioma ingles, pero al procesar senales el concepto de idioma no aplica; la documentacion esta en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Nasochec/YOLO-1D_ECG_LUDB
- Codigo fuente: https://github.com/BystrovGladkov/YOLO1D
- Dataset LUDB: https://physinet.org/content/ludb/1.0.1/ (referencia citada en la model card; el dominio correcto es physionet.org)
- Paper: no disponible (la model card referencia un paper pero el enlace no aparece en la informacion proporcionada)
