# Lucasgitguy-co/audiocheck-transcode

## Resumen

audiocheck-transcode es un clasificador de audio de 3,4 millones de parámetros especializado en detectar si un archivo de audio etiquetado como sin pérdida (FLAC, WAV) es realmente lossless o si, por el contrario, procede de un códec con pérdida (MP3, AAC, Opus) o de un remuestreo ascendido desde una frecuencia de muestreo inferior. Lo desarrolla Lucasgitguy-co como componente del proyecto audiocheck, una herramienta web que analiza archivos musicales localmente sin subirlos a ningún servidor.

El modelo parte de la arquitectura timm `convnext_atto.d2_in1k` y opera sobre espectrogramas de 512 filas de frecuencia por 32 fotogramas, extraídos con FFT de 8192 puntos, ventana Hann y rango de −130 a −20 dB, en parches de 3 segundos. Dos cabezas de clasificación salen del tronco: una binaria (lossless o no) y otra de 8 clases que identifica la versión concreta del códec. El veredicto final de un archivo es la media de hasta 8 parches seleccionados por nivel sonoro.

Su relevancia radica en que supera el método clásico basado en detectar el corte de frecuencias altas (low-pass edge) que deja un codificador: al analizar toda la mitad superior del espectro, detecta también lo que el códec hace por debajo de su frecuencia de corte. Se distribuye en formato ONNX (13,6 MB) y está pensado para ejecutarse en el navegador mediante onnxruntime-web.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt Atto (timm/convnext_atto.d2_in1k) con dos cabezas de clasificación |
| Parámetros totales | 3.376.450 (3,4 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 512 filas de frecuencia x 32 fotogramas (parches de 3 s) |
| Tipos de cuantización | no disponible (se distribuye ONNX de 13,6 MB) |
| Idiomas soportados | no disponible (modelo de audio, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo es un ConvNeXt Atto adaptado a clasificación de audio: recibe el mismo espectrograma que dibuja audiocheck (FFT 8192, ventana Hann, rango −130 a −20 dB), recortado en parches de 3 segundos de 512 filas de frecuencia por 32 fotogramas. Del tronco de ConvNeXt salen dos cabezas: una binaria lossless/lossy y otra de 8 vías que predice la versión concreta (lossless, MP3 128, MP3 320, AAC 128, AAC 256, Opus 96, Opus 160 y upsampled). El veredicto por archivo se calcula como la media de hasta 8 parches seleccionados por nivel sonoro, con un umbral de 0,565 elegido sobre el conjunto de validación.

El conjunto de test consta de 64 pistas (49 grabaciones reales y 15 generadas), cada una convertida a las 8 versiones, lo que da 512 archivos. Ninguna pista ni subida de ese conjunto se usó para entrenamiento. Las pistas reales de test se filtraron con la regla de corte de frecuencias antes del entrenamiento, lo que reduce artificialmente los falsos positivos de esa regla sobre ellas. El entrenamiento se completó en unos 30 minutos con 12.000 pasos y un pico de 1,8 GB de memoria en un Apple M4 Air de 16 GB.

## Capacidades

- Clasificación binaria lossless frente a lossy sobre parches de 3 segundos de espectrograma.
- Clasificación de 8 vías para identificar la versión concreta del códec (MP3 128/320, AAC 128/256, Opus 96/160, upsampled, lossless).
- Detección de audio remuestreado ascendido (upsampled) desde 22,05, 24 o 32 kHz presentado como alta resolución.
- Funcionamiento en navegador mediante onnxruntime-web (backend WASM), sin subir el audio a un servidor.
- Inferencia por archivo agregando hasta 8 parches con umbral de decisión calibrado.
- Soporte de frecuencias de muestreo de 44,1 y 48 kHz; rechaza otras.
- Capacidades multilingües: no aplica (modelo de audio, sin texto).
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Verificación de bibliotecas musicales personales: el modelo permite comprobar en el navegador, sin subir archivos, si los FLAC de una colección son realmente lossless o provienen de conversiones con pérdida, gracias a su ejecución en onnxruntime-web.
- Control de calidad en tiendas de música digital: un pipeline puede analizar lotes de archivos etiquetados como FLAC antes de publicarlos y marcar los que en realidad son transcodes de MP3 o AAC.
- Detección de upsampling fraudulento: el modelo identifica audio remuestreado desde 22,05, 24 o 32 kHz presentado como alta resolución, un caso frecuente en catálogos vendidos como hi-res.
- Herramienta de escritorio o extensión de navegador: al pesar 13,6 MB en ONNX y ejecutarse en WASM, puede integrarse en aplicaciones ligeras que analicen archivos localmente sin infraestructura de servidor.
- Auditoría de archivos recibidos en plataformas de distribución musical: verificar que los masters entregados por artistas o sellos cumplen el formato declarado antes de aceptarlos.
- Filtrado previo en pipelines de transcodificación: identificar archivos que ya han sufrido pérdida para evitar reconversiones que degraden aún más la calidad.
- Investigación sobre forense de audio: servir como base o referencia para estudiar las huellas espectrales que dejan distintos codificadores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test (64 pistas x 8 versiones = 512 archivos; 15.600 parches, 1.950 por versión). El umbral de decisión es 0,565.

| Métrica | Modelo | Regla de corte (21 kHz) |
|---|---|---|
| Acierto lossless/lossy por parche | 92,8% | 80,2% |
| Acierto de versión exacta por parche | 87,0% | no disponible |
| Parches lossless marcados (todos) | 4,2% | 2,2% |
| Música real | 4,8% | 2,5% |
| Música acústica y ambiental real (909 parches) | 2,6% | 1,1% |
| Grabaciones de estudio Musopen y GuitarSet (136 parches) | 0,7% | 1,5% |
| Audio generado con rolloff natural suave (101 parches) | 2,0% | 0% |

Detección por archivo (veredicto con 8 parches):

| Versión del archivo | Marcados por el modelo (archivos) | Regla de corte (por parche) |
|---|---|---|
| Lossless real | 1 de 64 (0 de 28 acústicos o ambientales) | 2,2% |
| MP3 128 kbps | 64 de 64 | 91% |
| MP3 320 kbps | 64 de 64 | 91% |
| AAC 128 kbps | 60 de 64 | 81% |
| AAC 256 kbps | 32 de 64 | 2% |
| Opus 96 kbps | 64 de 64 | 94% |
| Opus 160 kbps | 64 de 64 | 93% |
| Upsampled desde 22,05, 24 o 32 kHz | 64 de 64 | 91% |

Por frecuencia de muestreo: 90,4% de acierto lossless/lossy a 44,1 kHz y 96,8% a 48 kHz.

Pruebas adicionales: ONNX frente a PyTorch con diferencia máxima de 3,8e-5; onnxruntime-web en Node coincide con PyTorch dentro de 1e-4. Codificadores no vistos en entrenamiento (8 pistas de test cada uno): MP3 192 CBR 8/8 marcados, Opus 128 8/8, FFmpeg AAC 192 6/8, Vorbis q6 5/8, LAME V0 4/8, Apple AAC 256 3/8, originales 0/8. Velocidad en M4: 75 ms para 8 parches y 130 ms para el modelo (WASM monohebra) sobre un archivo estéreo de 5 minutos.

## Requisitos de hardware

- VRAM estimada: mínima; el modelo ONNX pesa 13,6 MB y cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en navegador mediante WASM. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer y en hardware integrado; el entrenamiento se completó con 1,8 GB de pico en un Apple M4 Air de 16 GB.
- Opciones de despliegue: onnxruntime-web (WASM) en navegador, onnxruntime en Node o Python, y conversión a otros runtimes ONNX.
- Latencia y throughput: 75 ms para 8 parches y 130 ms para el modelo en un M4 con WASM monohebra sobre un archivo de 5 minutos; en GPU la latencia sería inferior.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Ejecución en navegador |
|---|---|---|---|---|
| audiocheck-transcode | 3,4 M | Espectrograma + ConvNeXt, clasificación de códec | Apache-2.0 | Sí (onnxruntime-web) |
| Regla de corte de frecuencias (audiocheck) | no aplica | Detección de low-pass edge | no aplica | Sí |
| Modelos genéricos de clasificación de audio (timm, PANNs) | variable | Clasificación de eventos sonoros, no de códec | variable | Depende del formato |

No se dispone de datos de benchmarks comparativos con otros modelos de detección de transcodes en la información proporcionada; la comparación directa disponible es con la regla de corte de frecuencias del propio proyecto audiocheck, reflejada en la sección de benchmarks.

## Limitaciones y advertencias

- Solo admite frecuencias de muestreo de 44,1 y 48 kHz; rechaza otras, por lo que el audio hi-res de 88,2 o 96 kHz queda fuera del alcance del modelo (audiocheck cubre ese caso con sus propias comprobaciones).
- No probado con FDK AAC, Nero AAC, versiones antiguas de LAME ni MP2; cada codificador deja marcas distintas y el rendimiento puede degradarse.
- No entrenado con cadenas de conversión (MP3 a AAC a FLAC) ni con archivos con pérdida remasterizados tras la decodificación.
- Solo se ha probado en Node y en el backend WASM de onnxruntime-web; no se ha validado en Firefox ni Safari.
- El conjunto de test contiene solo 49 grabaciones reales, por lo que la generalización a colecciones reales grandes no está demostrada.
- El conjunto de test real se filtró con la regla de corte antes del entrenamiento, lo que reduce artificialmente los falsos positivos de esa regla y puede sesgar la comparación.
- Riesgo de falsos positivos en música real (4,8% de parches) y en audio generado con rolloff natural suave (2,0%); la agregación de 8 parches reduce los falsos positivos a 1 de 64 archivos.
- Confusión notable entre AAC 256 y lossless: 332 parches lossless se clasifican como AAC 256 y 613 parches AAC 256 como lossless, lo que limita la detección de ese códec a alta tasa.
- Licencia Apache-2.0, que permite uso comercial sin restricciones adicionales conocidas.
- Al ser un clasificador de audio, no ofrece generación de texto ni razonamiento; su uso en producción debe limitarse a la tarea de detección de transcodes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/audiocheck-transcode
- Repositorio de código: https://github.com/Gitguy268/audiocheck-transcode
- Proyecto audiocheck: https://github.com/Gitguy268/audiocheck
- Integración en el navegador (transcode.ts): https://github.com/Gitguy268/audiocheck/blob/transcode-model/src/transcode.ts
- Métricas completas: https://huggingface.co/Lucasgitguy-co/audiocheck-transcode/blob/main/artifacts/metrics.json
- Modelo base: https://huggingface.co/timm/convnext_atto.d2_in1k
