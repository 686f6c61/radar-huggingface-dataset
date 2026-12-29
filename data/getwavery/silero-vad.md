# getwavery/silero-vad

## Resumen
`getwavery/silero-vad` es un repositorio de conversión de los modelos Silero VAD (Voice Activity Detection) a formato GGUF y GGML, utilizados por Wavery Studio para la detección de actividad de voz en pipelines de transcripción. Los pesos originales pertenecen al proyecto [snakers4/silero-vad](https://github.com/snakers4/silero-vad) y no han sido reentrenados; únicamente se han convertido los ficheros ONNX oficiales a formatos compatibles con motores de inferencia en C++ como transcribe.cpp, parakeet.cpp y whisper.cpp.

El modelo resuelve el problema de segmentar audio en fragmentos con/sin habla antes de tareas de ASR, reduciendo el consumo de cómputo y mejorando la precisión de la transcripción. Su relevancia actual radica en que permite ejecutar VAD completamente en local y en dispositivos con recursos muy limitados (unos 0,55 millones de parámetros, 885 KB–1,2 MB por fichero), integrándose con los motores GGML/whisper.cpp más extendidos en el ecosistema de inferencia en local.

El repositorio publica tres artefactos versionados: dos ficheros GGUF v6.3 (F32 y F16) y una copia sin modificar del binario GGML v6.2.0 de `ggml-org/whisper-vad`. Cada fichero se taguea en Git para garantizar trazabilidad por versión y hash SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de detección de voz (Silero VAD); arquitectura interna no detallada en la información disponible |
| Parametros totales | 545.282 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32 (1.241.056 bytes), F16 (1.264.928 bytes), formato GGML binario v6.2.0 (885.098 bytes) |
| Idiomas soportados | No disponibles (el VAD es independiente del idioma del habla) |
| Licencia | MIT |
| Formato de pesos | GGUF (transcribe.cpp y parakeet.cpp), GGML binario (whisper.cpp) |

## Arquitectura y entrenamiento
El modelo original Silero VAD es una red neuronal compacta entrenada por el Silero Team para clasificar segmentos de audio como voz o silencio. Este repositorio no reentrena ningún peso: los ficheros GGUF v6.3 se obtienen convirtiendo el paquete ONNX oficial de silero-vad 6.3 mediante los conversores de transcribe.cpp v0.6.0 y parakeet.cpp v0.6.1 (este último con la búsqueda de pesos adaptada al fichero ONNX 6.3 y almacenamiento en F16). El binario v6.2.0 es una copia sin modificaciones de `ggml-org/whisper-vad`.

No se dispone de información sobre datos de entrenamiento, composición del dataset, técnicas de ajuste (RLHF/DPO) o innovaciones de arquitectura destacables más allá de la propia arquitectura del Silero VAD original. Los metadatos del Hub indican 545.282 parámetros, lo que sitúa el modelo en el orden de unos ~0,5 M de pesos, coherente con el tamaño de los ficheros publicados (sub-2 MB).

## Capacidades
- Detección de actividad de voz (clasificación habla/silencio) sobre flujos de audio.
- Segmentación de audio de entrada para pipelines de transcripción (ASR).
- Ejecución en local mediante motores C++/GGML (whisper.cpp, transcribe.cpp, parakeet.cpp).
- Integración con Whisper y otros motores que consumen VAD GGML/GGUF.
- Modelo independiente del idioma (VAD no depende del idioma hablado).
- Procesado de audio en streaming o por bloques, según el motor host.
- No se mencionan capacidades de tool calling, agentes, razonamiento ni multimodalidad, que no aplican a un VAD.

## Casos de uso
- Preprocesado en pipelines de transcripción: usar el VAD para eliminar silencios y segmentar audio antes de pasarlo a Whisper o parakeet.cpp, reduciendo el cómputo del ASR y evitando alucinaciones en tramos sin voz.
- Transcripción en tiempo real: integrar el fichero `ggml-silero-v6.2.0.bin` con whisper.cpp para detectar el inicio y fin de cada turno de habla en aplicaciones de dictado o subtitulado en directo.
- Ahorro de recursos en dispositivos empotrados: desplegar el VAD (885 KB–1,2 MB) en Raspberry Pi o portátiles sin GPU para activar el ASR solo cuando hay voz, reduciendo el consumo energético.
- Atención al cliente y centros de contacto: monitorizar grabaciones y filtrar silencios o música antes de analizar llamadas, mejorando la eficiencia de los posteriores modelos de reconocimiento y resumen.
- Herramientas de reuniones y notas automáticas: detectar turnos de habla en reuniones grabadas para cronometrar intervenciones por participante y alimentar un pipeline de diarización/transcripción.
- Segmentación de corpus de audio para entrenamiento: procesar grandes colecciones de audio y separar segmentos con habla para etiquetado o entrenamiento de modelos ASR propios.
- Verificación y pruebas de integración: al publicar cada versión con hash SHA-256 y tag Git, permite auditar y reproducir en CI/CD la versión exacta del VAD usada en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: despreciable; los ficheros pesan entre 885 KB y ~1,26 MB, por lo que caben en cualquier GPU, CPU o dispositivo empotrado.
- GPU recomendadas: no es necesario GPU específica; funciona en CPU moderna y en cualquier GPU (RTX 4090, A100, H100, integradas) sin cuello de botella por memoria.
- Cabe en cualquier GPU de consumo y en CPU sin aceleración; también en Raspberry Pi y dispositivos ARM.
- Opciones de despliegue: whisper.cpp (fichero GGML v6.2.0), transcribe.cpp (GGUF F32 v6.3), parakeet.cpp (GGUF F16 v6.3); no se indica soporte nativo en vLLM, TGI, Ollama ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo (sub-megabyte) se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Uso principal |
|---|---|---|---|---|
| getwavery/silero-vad (este repo) | 545.282 | GGUF / GGML | MIT | Conversión de Silero VAD para motores C++ |
| snakers4/silero-vad | ~0,5 M (original) | ONNX / PyTorch | MIT | VAD de referencia, sin conversión a GGML |
| ggml-org/whisper-vad | No disponible | GGML binario | MIT | VAD v6.2.0 para whisper.cpp (origen del fichero v6.2.0 copiado) |
| Otros VAD ligeros (p. ej. WebRTC VAD) | No disponible | No disponible | No disponible | Detección tradicional basada en energía/espectral, no neuronal |

La principal diferencia frente al repositorio original `snakers4/silero-vad` es el formato: este publica GGUF/GGML listos para transcribe.cpp, parakeet.cpp y whisper.cpp, mientras que el original distribuye ONNX. Frente a `ggml-org/whisper-vad`, este repo añade los ficheros v6.3 (F32 y F16) en GGUF, además de la copia sin modificar del v6.2.0.

## Limitaciones y advertencias
- No es un modelo nuevo: los pesos no se han reentrenado y proceden íntegramente de Silero VAD, por lo que hereda sus sesgos y errores de detección de voz (por ejemplo, confusión con música o ruido de fondo).
- No hay benchmarks ni métricas publicadas por parte del autor del repo; no se puede verificar el rendimiento de la conversión frente a la ONNX original sin pruebas propias.
- No se especifican idiomas soportados ni condiciones de audio (frecuencia de muestreo, duración de ventana), datos que dependen del Silero VAD original y no están documentados en la model card.
- Los ficheros v6.3 se han convertido con versiones concretas de transcribe.cpp (v0.6.0) y parakeet.cpp (v0.6.1); la compatibilidad con versiones futuras de esos motores no está garantizada.
- La licencia MIT permite uso comercial y modificación; no obstante, debe conservarse el aviso de copyright de Silero Team (2020-present) en todas las copias.
- El repo tiene 0,0 GB de tamaño en el Hub y 0 likes, con 83 descargas en la fecha de actualización; conviene verificar los hashes SHA-256 publicados al descargar para garantizar integridad.

## Enlaces
- Hugging Face: https://huggingface.co/getwavery/silero-vad
- Repositorio original Silero VAD: https://github.com/snakers4/silero-vad
- Conversor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp (v0.6.0)
- Conversor parakeet.cpp: https://github.com/mudler/parakeet.cpp (v0.6.1)
- VAD GGML v6.2.0 original: https://huggingface.co/ggml-org/whisper-vad
- whisper.cpp (motor compatible): https://github.com/ggerganov/whisper.cpp
