# mrjoker17/LeanTTS

## Resumen

RillTTS (publicado inicialmente como LeanTTS) es un sistema de síntesis de voz (text-to-speech) con clonación de voz desarrollado por el usuario mrjoker17, distribuido en Hugging Face bajo el identificador `mrjoker17/LeanTTS`. Genera audio en inglés y mandarín a partir de una grabación corta de referencia, su transcripción exacta y un texto nuevo, combinando un generador de flujo (*flow matching*) de 58 millones de parámetros con un códec de audio denominado RedAE que decodifica por bloques a 24 kHz mono.

Su relevancia práctica reside en el diseño orientado a streaming y a ejecución en CPU: el modelo se entrega como bundles ONNX completos (con vocabulario, tabla de rotación, sumas de verificación y grafos del códec) y no requiere GPU para funcionar. El repositorio ocupa 4,3 GB e incluye dos variantes: `rilltts-base` (8 pasos con *classifier-free guidance*, orientada a calidad) y `rilltts-dmd4` (4 pasos, destilada, orientada a latencia baja en CPU).

La ficha se basa en la información pública disponible en Hugging Face y en la model card; los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de flujo (*flow matching*) de 58 M de parámetros con decodificación por bloques en streaming; códec neuronal RedAE (24 kHz mono); bundles exportados a ONNX con convolución dinámica y RoPE intercalado fusionado |
| Parametros totales | 58 M en el generador de flujo (parámetros del códec RedAE no disponibles) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (síntesis por bloques: primer bloque de hasta 8 frames latentes / 320 ms, bloques posteriores de hasta 32 frames) |
| Tipos de cuantizacion | No disponible (distribución en formato ONNX; no se detallan niveles de cuantización) |
| Idiomas soportados | Inglés (en) y mandarín (zh) |
| Licencia | Apache 2.0 para los pesos originales de RillTTS; licencias y avisos de terceros (RedAE y otros componentes) incluidos en el repositorio |
| Formato de pesos | ONNX (schema 2, compatible con ONNX Runtime 1.23.2 o superior) |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas principales: un generador de flujo de 58 millones de parámetros que produce latentes de audio en trozos (*chunks*), y el códec RedAE, que decodifica cada nuevo trozo a audio PCM mono a 24 kHz mientras la generación continúa. Este esquema de producción incremental por bloques es lo que habilita la reproducción en streaming con baja latencia de primer audio. Los bundles CSV/ONNX de la versión actual (schema 2) emplean ventanas de convolución dinámicas y RoPE intercalado fusionado; requieren el runtime RillTTS actual y ONNX Runtime 1.23.2 o superior.

Existen dos variantes: `rilltts-base`, que emplea 8 pasos de muestreo con *classifier-free guidance* y está orientada a calidad, y `rilltts-dmd4`, destilada mediante *distribution matching distillation* (DMD) para reducir a 4 pasos y bajar la latencia en CPU. No se dispone de información pública sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles de la fase de destilación.

## Capacidades

- Síntesis de voz en inglés y mandarín a partir de texto nuevo.
- Clonación de voz *zero-shot* con tan solo una grabación corta de referencia y su transcripción exacta.
- Generación en streaming por bloques, con emisión del primer audio en decenas/cientos de milisegundos en CPU.
- Ejecución sobre CPU mediante ONNX Runtime (sin GPU obligatoria).
- Dos modos de calidad/latencia: 8 pasos con CFG (base) y 4 pasos destilados (dmd4).
- Inferencia reproducible mediante script `infer_onnx.py` con verificación de checksums incluida.
- No se documentan en la información disponible capacidades de *tool calling*, agentes, visión, audio de entrada distinto a la voz de referencia ni control explícito de emociones o estilo.

## Casos de uso

- **Generación de audiolibros y narración en streaming**: el modelo emite audio por bloques (el primer bloque en 320 ms de audio) con un RTF de 0,19-0,40 en CPU, lo que permite empezar a reproducir antes de completar la síntesis y mantener una voz constante gracias a la clonación con referencia.
- **Asistentes de voz y agentes conversacionales en servidores sin GPU**: con un RTF de 0,1912 y latencia de primer audio de 172,4 ms (P50) en la variante dmd4, es viable desplegarlo en CPU para atención al cliente o interfaces de voz donde no hay acelerador dedicado.
- **Accesibilidad y lectura de contenido dinámico**: convertir respuestas de texto de una aplicación (notificaciones, correos, informes) en voz con la propia voz del usuario registrada previamente como referencia, con procesado local en CPU.
- **Localización de contenido a mandarín e inglés**: el soporte bilingüe permite doblar o narrar vídeos y material formativo en los dos idiomas a partir de una única grabación de referencia por idioma o voz.
- **Prototipado de aplicaciones TTS en el borde (edge)**: los bundles ONNX completos (vocabulario, tabla de rotación, checksums y grafos del códec) se pueden empaquetar y verificar con `infer_onnx.py verify`, facilitando despliegues controlados en entornos sin red.
- **Generación de voz para prototipos de juegos o avatares**: la clonación con una muestra corta permite asignar voces a varios personajes sin entrenar modelos específicos, con la advertencia de usar únicamente voces con permiso.
- **Evaluación comparativa de TTS en CPU**: el benchmark publicado sobre 109 peticiones en inglés y mandarín con 4 hilos y una petición a la vez sirve como referencia reproducible para comparar latencias y RTF con otros motores.

## Benchmarks y rendimiento

Rendimiento en streaming sobre CPU publicado en la model card (ONNX Runtime, 109 peticiones en inglés y mandarín, 4 hilos, 5 peticiones de calentamiento, una petición a la vez; el cronómetro arranca tras registrar el audio de referencia y el primer audio excluye latencia de red y reproducción):

| Modelo | RTF | Primer audio P50 | Primer audio P95 |
|---|---|---|---|
| 8 pasos (base) | 0,3955 | 333,9 ms | 413,0 ms |
| 4 pasos DMD (dmd4) | 0,1912 | 172,4 ms | 216,3 ms |

No se han publicado resultados de benchmarks de calidad (por ejemplo MOS, WER, SIM sobre conjuntos estándar) en la información disponible.

## Requisitos de hardware

- Ejecución en CPU mediante ONNX Runtime, con un rendimiento documentado de RTF 0,1912 (4 pasos) y RTF 0,3955 (8 pasos) usando 4 hilos.
- No se requiere GPU para el uso estándar; los requisitos de VRAM para ejecución en GPU no están disponibles en la información pública.
- Tamaño del repositorio: 4,3 GB; cada bundle (vocabulario, tabla de rotación, checksums y grafos del códec) se descarga como una carpeta completa.
- Memoria RAM y latencia en throughput para lotes concurrentes: no disponibles (la medición publicada es de una petición a la vez).
- Opciones de despliegue documentadas: ONNX Runtime 1.23.2 o superior con el runtime RillTTS, Python 3.10 o superior y el script `infer_onnx.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se han publicado tablas comparativas con modelos alternativos de TTS en la información disponible. Como referencia mínima, las alternativas de la misma categoría (síntesis de voz con clonación) mantienen modelos propios y comparaciones propias; los datos de parámetros, contexto y disponibilidad de este modelo figuran en la tabla de especificaciones, pero no hay datos de benchmark de calidad para contrastar.

| Modelo | Parámetros | Idiomas | Formato | Licencia | Comparativa directa |
|---|---|---|---|---|---|
| RillTTS / LeanTTS | Generador de flujo de 58 M | en, zh | ONNX (streaming) | Apache 2.0 | No disponible |
| Alternativas de TTS con clonación | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés y mandarín; no hay datos de calidad en otros idiomas.
- No se publican métricas de calidad (MOS, semejanza con la voz de referencia, WER) que permitan estimar riesgo de artefactos o alucinación fonética.
- No se documenta el tamaño y composición del corpus de entrenamiento, por lo que no se pueden evaluar sesgos conocidos de habla, acento o género; se recomienda probar los sesgos de acento directamente.
- En el resultado de búsqueda web aparece un enlace al repositorio de GitHub `11Jo17e/RillTTS` mientras que la model card cita `11jo17e`; conviene verificar la ortografía exacta antes de clonar.
- El repositorio y el paquete son de terceros y de reciente creación (diciembre de 2026); no hay ecosistema de verificación comunitario (0 descargas, 0 likes en Hugging Face).
- La licencia Apache 2.0 cubre los pesos originales, pero es obligatorio retener y redistribuir los avisos de licencia de RedAE y demás componentes de terceros (`MODEL_LICENSE.md`, `THIRD_PARTY_NOTICES.md`).
- Las versiones schema 1 (bundle v1) y schema 2 no son intercambiables: cada versión debe mantenerse en una carpeta separada y usarse con el runtime correspondiente.
- Las restricciones legales sobre clonación de voz no están cubiertas por la licencia técnica: la model card exige tener permiso sobre las voces reproducidas y divulgar audio sintético cuando pueda confundirse con grabaciones reales.
- La latencia P95 (216-413 ms) y el throughput solo están medidos con una petición concurrente; no hay datos para despliegues con múltiples usuarios simultáneos.

## Enlaces

- Hugging Face: https://huggingface.co/mrjoker17/LeanTTS
- Carpeta de la variante base: https://huggingface.co/mrjoker17/RillTTS/tree/main/rilltts-base
- Carpeta de la variante destilada (dmd4): https://huggingface.co/mrjoker17/RillTTS/tree/main/rilltts-dmd4
- Snapshot de la versión v1 (schema 1): https://huggingface.co/mrjoker17/RillTTS/tree/v1
- Paper: https://arxiv.org/abs/2612.38755
- Código fuente: https://github.com/11Jo17e/RillTTS
- Demos de audio: https://11jo17e.github.io/RillTTS-demo-page/
