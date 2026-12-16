# darkem0/whisperturbo-fp-android

## Resumen

WhisperTurbo-FP V48-MB es un paquete de exportación ONNX Runtime orientado a Android del modelo de reconocimiento automático de voz WhisperTurbo-FP, desarrollado por el usuario darkem0. No se trata de un modelo entrenado desde cero, sino de una variante de formato del checkpoint principal `darkem0/whisperturbo-fp`, pensada para ejecución en dispositivo (on-device) en plataformas móviles.

El modelo realiza transcripción de voz a texto en turco (`tr`) y se distribuye bajo licencia Apache 2.0. La página actúa como punto de entrada para los grafos ONNX móviles del repositorio canónico, que aloja los pesos reales y los ficheros de tokenizer y configuración; esta ficha evita duplicar los binarios grandes.

Es relevante para desarrolladores que necesitan ASR en turco sin depender de la nube, ejecutando inferencia local en Android mediante ONNX Runtime. El autor indica que la ruta publicada y probada es el Execution Provider de CPU; la aceleración por hardware del dispositivo requiere pruebas específicas por parte del integrador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) exportado a ONNX Runtime; decoder con KV-cache fusionada |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el paquete incluye grafos ONNX móviles; no se detalla cuantización) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `onnx-mobile`), más assets de tokenizer, metadatos de exportación y checksums |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper, un transformer encoder-decoder para reconocimiento automático de voz. Esta variante concreta es una exportación a ONNX Runtime para móvil: el paquete contiene el encoder, un decoder con KV-cache fusionada, los assets del tokenizer, metadatos de exportación y checksums. El modelo base es `darkem0/whisperturbo-fp`, del que esta página hereda pesos y configuración.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste con RLHF o DPO. Tampoco se documentan innovaciones técnicas más allá de la propia exportación ONNX y la fusión de la KV-cache en el decoder para reducir el coste de decodificación en móvil. El autor señala que la ruta de ejecución publicada es el Execution Provider de CPU de ONNX Runtime Android, y que la aceleración por hardware del dispositivo no está validada.

## Capacidades

- Reconocimiento automático de voz (ASR) en turco, con salida de texto.
- Ejecución on-device en Android mediante ONNX Runtime, sin conexión a red.
- Paquete autocontenido con encoder, decoder con KV-cache, tokenizer y checksums para verificación de integridad.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el modelo está etiquetado únicamente para turco.
- No se documentan modos especiales (thinking, visión, audio de entrada adicional) más allá de la transcripción de audio.

## Casos de uso

- Transcripción de notas de voz en apps Android: el paquete ONNX se integra con ONNX Runtime Android y ejecuta el encoder-decoder en CPU local, permitiendo dictado offline en turco sin enviar audio a servidores.
- Subtitulado en tiempo casi real de grabaciones en turco: el decoder con KV-cache fusionada reduce el coste por paso de decodificación, adecuado para procesar clips cortos en dispositivo.
- Asistentes de voz embebidos en aplicaciones móviles: la inferencia local evita latencia de red y problemas de privacidad al no salir el audio del terminal.
- Indexación y búsqueda de audio archivado en turco: transcripción por lotes de grabaciones almacenadas en el dispositivo para generar texto buscable.
- Accesibilidad: conversión de voz a texto para usuarios con discapacidad auditiva en apps Android, con la ventaja de funcionar sin conectividad.
- Verificación de integridad en pipelines de distribución: los checksums incluidos en el paquete permiten validar los grafos ONNX antes de desplegarlos en producción móvil.
- Evaluación comparativa de ASR en turco: el paquete sirve como punto de partida para medir WER en dispositivo, aunque el autor advierte que el smoke test publicado sobre una sola muestra no constituye una medida de WER ni un benchmark de teléfono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el smoke test de muestra publicada corresponde a un único clip y no es un resultado de WER ni un benchmark de teléfono. Para evidencia de benchmarks hay que consultar el repositorio principal `darkem0/whisperturbo-fp`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el paquete está orientado a CPU móvil, no a GPU de servidor).
- GPU recomendadas: no aplica; la ruta publicada es el Execution Provider de CPU de ONNX Runtime Android.
- Cabe en dispositivo móvil Android con ONNX Runtime; el tamaño exacto del modelo no está documentado en esta página.
- Opciones de despliegue: ONNX Runtime Android (CPU EP como ruta publicada); la aceleración por hardware del dispositivo requiere pruebas del integrador.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de rendimiento en dispositivo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de ASR en turco.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para turco; no se documenta soporte de otros idiomas.
- La ruta de ejecución validada es CPU; la aceleración por hardware del dispositivo no está probada y puede requerir ajustes.
- No hay resultados de WER ni benchmarks de rendimiento publicados en esta página; el smoke test de un solo clip no es una medida de calidad.
- No se documentan sesgos conocidos, pero al ser un modelo de ASR en un único idioma, el rendimiento fuera de turco o con acentos y ruido no está garantizado.
- Riesgo de alucinación en transcripciones con audio ambiguo o ruidoso, inherente a los modelos Whisper; no se documenta mitigación específica.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- Los binarios grandes no están en esta página; hay que descargarlos del repositorio principal `darkem0/whisperturbo-fp` y verificar los checksums.
- El modelo base es `darkem0/whisperturbo-fp`; cualquier limitación de ese checkpoint se hereda aquí.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/darkem0/whisperturbo-fp-android
- Repositorio principal (checkpoint y benchmarks): https://huggingface.co/darkem0/whisperturbo-fp
- Ficheros ONNX móviles: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/onnx-mobile
