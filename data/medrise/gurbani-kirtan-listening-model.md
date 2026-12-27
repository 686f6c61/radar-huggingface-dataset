# MedRise/gurbani-kirtan-listening-model

## Resumen

El modelo `gurbani-kirtan-listening-model` es una copia de respaldo, sin modificaciones, de un modelo de reconocimiento automático del habla (ASR) para panyabí (`pa`) especializado en kirtan gurbani, es decir, la recitación cantada de escrituras sij. No lo ha entrenado el autor de esta ficha (`MedRise`): el modelo original es `Gurbani-AI-sevadaar/sttm-asr-conformer-v3`, publicado inicialmente como `surindersinghssj/indicconformer-pa-v3-kirtan`, y deriva de la base `ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large` de AI4Bharat.

El artefacto distribuido es un único fichero ONNX (`indicconformer-pa-ctc.onnx`) en su variante CTC cuantizada a int8, de 137.677.311 bytes (unos 131 MiB), con licencia Apache 2.0 y etiquetado para la tarea `automatic-speech-recognition`. Su relevancia es práctica: garantiza que una aplicación que dependa de este reconocedor siga funcionando aunque la página original se mueva o cambie, y ofrece un despliegue ligero en entornos ONNX Runtime sin necesidad de GPU.

La ficha se limita a lo que consta en la información disponible: es un reconocedor de voz en panyabí orientado a audio cantado, no un modelo de texto generativo ni multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer híbrido CTC/RNN-T (variante de AI4Bharat IndicConformer); el fichero distribuido es la salida CTC en ONNX |
| Parámetros totales | No disponible (la model card no indica el recuento; el tamaño de la base es `large` dentro de IndicConformer) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica la ventana de audio máxima) |
| Tipos de cuantización | int8 (variante CTC cuantizada incluida en el repo); no se documentan otras |
| Idiomas soportados | Panyabí (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`indicconformer-pa-ctc.onnx`, 137.677.311 bytes, SHA-256 `f02eb87b75e1e6495900184597c3922306840fb903f255b7b0915dfcfd6e35cb`) |

## Arquitectura y entrenamiento

La model card describe el modelo como una copia sin modificar de un reconocedor basado en la arquitectura Conformer de AI4Bharat, en su configuración híbrida CTC/RNN-T (`indicconformer_stt_pa_hybrid_ctc_rnnt_large`). El fichero servido corresponde a la cabeza CTC en formato ONNX y cuantizado a int8, lo que reduce el peso a unos 131 MiB frente a los pesos de precisión completa de la base. No se documenta en la información disponible la longitud de las capas, el número de cabezas de atención ni el tamaño exacto del vocabulario gurmukhi.

Tampoco se detallan las condiciones de entrenamiento del modelo original: número de horas de audio, composición del dataset, uso de aumento de datos o ajuste fino específico sobre kirtan gurbani. La única traza de linaje es la cadena de derivación: base IndicConformer en panyabí de AI4Bharat, ajuste publicado como `surindersinghssj/indicconformer-pa-v3-kirtan` y reempaquetado como `Gurbani-AI-sevadaar/sttm-asr-conformer-v3`. La copia de `MedRise` se realizó el 2026-12-17 con el propósito explícito de asegurar la disponibilidad del artefacto.

## Capacidades

- Reconocimiento automático del habla en panyabí (`pa`) con salida en escritura gurmukhi.
- Transcripción de audio cantado (kirtan gurbani) además de habla convencional, según el propósito declarado del modelo original.
- Inferencia mediante ONNX Runtime a partir de un único fichero int8, apta para CPU.
- No se documenta soporte de puntuación, diarización de hablantes, detección de actividad de voz ni marcas de tiempo por palabra.
- No dispone de tool calling, modo de razonamiento, capacidades de agente ni procesamiento multimodal (visión o audio generativo).
- El alcance lingüístico se limita al panyabí; no se declaran capacidades multilingües.

## Casos de uso

- Subtitulado de retransmisiones de kirtan: el modelo transcribe en gurmukhi el audio de sesiones grabadas o en directo, permitiendo generar subtítulos para vídeos de gurdwaras y canales de difusión.
- Archivado y búsqueda de grabaciones: convertir horas de kirtan en texto indexable para localizar composiciones, shabads o fragmentos concretos por búsqueda textual.
- Aplicaciones móviles de escucha devocional: el fichero ONNX int8 de unos 131 MiB se integra en apps que ejecutan ONNX Runtime en el dispositivo, sin depender de servicios en la nube.
- Generación de transcripciones para estudios y traducción posterior: obtener la transcripción panyabí como paso previo a pipelines de traducción o anotación académica.
- Accesibilidad para personas sordas o con dificultad auditiva en ceremonias retransmitidas, mediante subtítulos generados en tiempo casi real si la latencia del entorno lo permite.
- Continuidad de servicio en producción: al ser una copia de respaldo verificable por SHA-256, permite fijar el artefacto en un despliegue y evitar roturas si la página original cambia o desaparece.
- Evaluación comparativa de ASR en panyabí cantado: servir como referencia reproducible en experimentos con ONNX Runtime frente a otros reconocedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; el fichero int8 ocupa 137.677.311 bytes (unos 131 MiB), por lo que la huella en memoria es del orden de unos cientos de MiB incluyendo el runtime y los buffers de audio.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeño, cualquier GPU con soporte de ONNX Runtime (por ejemplo, GTX 1650 o superiores) puede ejecutarlo, aunque el caso natural es CPU.
- Cabe holgadamente en GPU de consumo e incluso en dispositivos móviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java, JavaScript y móvil). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un reconocedor ASR de este formato.
- Latencia y throughput: no disponibles; dependen del hardware, de la duración del audio y de la implementación de preprocesado.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MedRise/gurbani-kirtan-listening-model` | ASR Conformer CTC (copia) | Panyabí | int8, ONNX | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `Gurbani-AI-sevadaar/sttm-asr-conformer-v3` | ASR Conformer (original ajustado a kirtan) | Panyabí | No disponible | Apache 2.0 según el autor original | Hugging Face |
| `surindersinghssj/indicconformer-pa-v3-kirtan` | ASR Conformer (publicación inicial) | Panyabí | No disponible | No disponible | Hugging Face |
| `ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large` | ASR Conformer híbrido CTC/RNN-T | Panyabí y otros idiomas índicos | Pesos de precisión completa (no detallado) | No disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Es una copia de terceros sin modificar: los méritos y posibles defectos corresponden a los autores originales, y cualquier corrección debe buscarse en el repositorio de origen.
- Solo cubre panyabí; el audio en otros idiomas o con mezcla de idiomas no está soportado.
- Al ser un modelo CTC int8, la precisión puede ser inferior a la de la variante de precisión completa o a la cabeza RNN-T de la base híbrida; no se han publicado métricas que lo cuantifiquen.
- No se documentan sesgos, tasas de error (WER/CER) ni comportamiento con acentos, ruido de fondo o múltiples voces simultáneas.
- Riesgo de transcripciones erróneas en términos técnicos o nombres propios del gurbani; conviene revisión humana en usos editoriales o religiosos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar la atribución a los autores originales y citar el modelo base.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo día (2026-12-26), por lo que no existe validación comunitaria del artefacto; verificar el SHA-256 antes de desplegar.
- No se documenta el preprocesado de audio esperado (frecuencia de muestreo, normalización), lo que puede provocar errores de integración si se asume otra configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedRise/gurbani-kirtan-listening-model
- Modelo original: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v3
- Publicación inicial: https://huggingface.co/surindersinghssj/indicconformer-pa-v3-kirtan
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_pa_hybrid_ctc_rnnt_large
