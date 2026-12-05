# masahiroid/clap-htsat-fused-coreml

## Resumen

clap-htsat-fused-coreml es una conversión de formato del checkpoint CLAP (Contrastive Language-Audio Pretraining) original de LAION, empaquetada como programa Core ML para su ejecución en el ecosistema Apple (macOS, iOS). No se trata de un modelo nuevo ni de un reentrenamiento: el autor, masahiroid, ha exportado los pesos del checkpoint `laion/clap-htsat-fused` (revisión `365dea6ef167def6676140ed93bbc43f84dabb28`) a un formato `.mlpackage` con cálculo en F32, manteniendo intactas las dos torres (texto y audio), las cabezas de proyección y los logit scales entrenados.

CLAP es un modelo de representación multimodal audio-texto: proyecta descripciones textuales y señales de audio a un espacio compartido de embeddings de 512 dimensiones, lo que permite tareas de recuperación y clasificación zero-shot (por ejemplo, identificar "ladrido de perro" en un clip sin entrenamiento específico). El interés de esta conversión es poder desplegar esa capacidad de forma nativa y offline en dispositivos Apple sin depender de PyTorch en tiempo de inferencia.

La relevancia es práctica: el repositorio ocupa 0,7 GB, valida paridad numérica con el original (diferencia absoluta máxima de 1,09e-06 y similitud coseno mínima de 0,999999999982) y ofrece formas fijas con batch 1, lo que simplifica la integración en apps. No hay métricas de calidad de recuperación ni de velocidad en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP HTSAT-fused (torre de audio HTSAT + torre de texto transformer, proyección a espacio compartido) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (texto truncado/rellenado a 77 tokens; audio en ventanas de 10 s) |
| Tipos de cuantizacion | F32 (línea base); no es cuantización de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos originales); código de conversión MIT |
| Formato de pesos | Core ML ML Program (`.mlpackage`); también existen variantes MLX y Core AI |

## Arquitectura y entrenamiento

El modelo subyacente es CLAP con backbone HTSAT para la rama de audio y un transformer para la rama de texto, ambos con cabezas de proyección que llevan las representaciones a un espacio compartido de 512 dimensiones con embeddings L2-normalizados. La variante "fused" incluye dos rutas de audio: corta/sin fusión (`audio_short`) y larga/con fusión (`audio_long`), además de los logit scales exponenciales entrenados que se aplican a la matriz de similitud coseno en `clap_logits`.

La conversión no introduce fine-tuning ni sustituye pesos: se exporta el checkpoint original a Core ML ML Program con cálculo F32 y formas fijas (batch 1). Para hacer viable la exportación estática se precomputan la selección de ruta de fusión y las máscaras de ventana desplazada, y la interpolación temporal bicúbica se reexpresa con el mismo kernel (a=-0,75, align_corners=True) mediante gathers, evitando el operador bicúbico no soportado. Las adaptaciones están documentadas en `common.py`. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineación del modelo original en la documentación proporcionada.

## Capacidades

- Generación de embeddings de audio y de texto en un espacio compartido de 512 dimensiones.
- Recuperación audio-texto y texto-audio mediante similitud coseno.
- Clasificación zero-shot de audio a partir de etiquetas en lenguaje natural.
- Cálculo de logits CLAP con los logit scales entrenados del checkpoint original (`clap_logits`).
- Procesamiento de clips cortos y largos (ventana de 10 s con fusión para clips largos).
- Ejecución nativa en Apple Silicon vía Core ML, con helpers incluidos para tokenización y conversión de formas.
- No soporta tool calling, agentes, visión ni modo de razonamiento; es un modelo de representación, no generativo.

## Casos de uso

- Búsqueda semántica en bibliotecas de audio: indexar un archivo de efectos de sonido o podcasts calculando embeddings de audio y consultarlos con descripciones textuales, usando la similitud coseno del espacio compartido.
- Etiquetado automático de archivos musicales o de field recordings: clasificación zero-shot contra un vocabulario de etiquetas definido por el equipo, sin entrenar un clasificador específico.
- Moderación y detección de contenido sonoro en apps móviles: ejecutar el modelo en el dispositivo (iOS 17/macOS 14) para marcar clips sospechosos sin enviar audio a un servidor.
- Accesibilidad: describir eventos sonoros de un entorno grabado por el micrófono y generar avisos textuales, aprovechando la inferencia local y offline.
- Análisis de llamadas o reuniones: segmentar en ventanas de 10 s y recuperar fragmentos por consulta textual ("risas", "aplausos", "voz superpuesta") para revisión posterior.
- Filtrado previo en pipelines de datos de entrenamiento: descartar o seleccionar clips por similitud con prompts de texto antes de anotación humana, reduciendo coste de etiquetado.
- Prototipado de interfaces de búsqueda por voz: emparejar una consulta hablada transcrita con un catálogo de sonidos en una app de escritorio para macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (recuperación, clasificación) en la información disponible. La única validación reportada es de paridad numérica frente al checkpoint PyTorch original:

| Metrica | Valor |
|---|---|
| Diferencia absoluta maxima de salida | 1,0915101e-06 |
| Similitud coseno minima | 0,999999999982 |
| Casos de validacion | 6 entradas de texto y 3 señales de audio por ruta (fusion y no fusion) |

El autor indica explícitamente que la validación usa señales sinusoidales y de ruido sintéticas, y que no constituye un benchmark de calidad de recuperación con audio natural. Tampoco se han medido velocidades en iPhone.

## Requisitos de hardware

- VRAM/RAM: no se especifica; el repositorio completo ocupa 0,7 GB y los pesos se ejecutan en F32.
- Plataforma objetivo: Apple Silicon; exportación dirigida a macOS 14 e iOS 17. Inferencia validada en macOS 27.2.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato Core ML está pensado para el hardware Apple (CPU, GPU y Neural Engine).
- Cabe en dispositivos consumer Apple (iPhone, iPad, Mac con chip M); no se ha medido rendimiento en iPhone.
- Despliegue: Core ML mediante `coremltools==9.0`; existen variantes MLX y Core AI del mismo autor para otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| masahiroid/clap-htsat-fused-coreml | Core ML F32 | no disponible | texto 77 tokens; audio 10 s | Apache-2.0 / MIT (código) | Conversión validada numéricamente, batch 1 fijo |
| laion/clap-htsat-fused | PyTorch (safetensors) | no disponible | texto 77 tokens; audio 10 s | Apache-2.0 | Checkpoint de referencia, requiere PyTorch |
| masahiroid/clap-htsat-fused-mlx | MLX | no disponible | texto 77 tokens; audio 10 s | Apache-2.0 / MIT | Misma conversión para runtime MLX |
| masahiroid/clap-htsat-fused-coreai | Core AI | no disponible | texto 77 tokens; audio 10 s | Apache-2.0 / MIT | Conversión para Core AI (Python 3.14) |

No se dispone de datos de benchmarks que permitan comparar calidad frente a otros modelos audio-texto.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo embeddings y logits de similitud.
- Formas fijas y batch 1: el texto se rellena o trunca a 77 tokens y el audio debe ser mono, float y remuestreado a 48 kHz; no admite batching dinámico sin reexportar.
- La ruta de audio debe elegirse por el flag `is_longer` devuelto por el procesador, no por la duración del clip; el procesador original puede marcar un clip corto como `is_longer=True` si el lote no contiene clips largos.
- Las ventanas de fusión se aleatorizan en el procesador original; para reproducibilidad hay que fijar la semilla de NumPy.
- La validación se hizo con señales sintéticas; no hay evidencia publicada de calidad de recuperación con audio real.
- No se ha medido rendimiento en iPhone ni latencia en ningún dispositivo.
- Riesgo de sesgo y de alucinación: no evaluado en la documentación; al ser un modelo de similitud, los errores se manifiestan como falsos positivos en recuperación o clasificación.
- Idiomas soportados: no documentados; el comportamiento multilingüe de la torre de texto no está verificado en esta conversión.
- Licencia: pesos Apache-2.0 y código de conversión MIT; revisar los términos del checkpoint original antes de uso comercial.
- El repositorio incluye scripts Python de reproducción; el autor advierte de revisarlos antes de ejecutarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/clap-htsat-fused-coreml
- Checkpoint original: https://huggingface.co/laion/clap-htsat-fused
- Revisión del checkpoint fuente: https://huggingface.co/laion/clap-htsat-fused/tree/365dea6ef167def6676140ed93bbc43f84dabb28
- Variante MLX: https://huggingface.co/masahiroid/clap-htsat-fused-mlx
- Variante Core AI: https://huggingface.co/masahiroid/clap-htsat-fused-coreai
