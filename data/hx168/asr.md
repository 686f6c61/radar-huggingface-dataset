# hx168/asr

## Resumen

El repositorio `hx168/asr` no es un modelo único, sino un almacén de espejo (mirror) de modelos de reconocimiento automático del habla (ASR) para la herramienta de extracción de subtítulos SrtGUI. Su fuente principal es ModelScope y Hugging Face actúa como réplica secundaria. El autor, hx168, organiza el contenido en subdirectorios, cada uno correspondiente a un modelo activo, con los ficheros y sumas SHA256 listados en el catálogo de descargas de la propia aplicación.

El repositorio agrupa pesos de terceros en formatos heterogéneos (ONNX, safetensors y GGUF) bajo una licencia declarada Apache 2.0, aunque la model card aclara que los derechos de cada modelo pertenecen a su publicador original y el repositorio solo actúa como distribuidor. Entre los conjuntos incluidos figuran variantes de Faster-Whisper large-v3, Qwen3-ASR en 0.6B y 1.7B, Parakeet TDT, Granite-Speech en versiones 4.1 y 5.0 de 2B, FireRedASR2-AED, MOSS-Transcribe y modelos auxiliares de detección de eventos acústicos y diarización de hablantes.

El dato de parámetros reportado por safetensors (3.750.380.048) corresponde agregadamente a los pesos en ese formato presentes en el repositorio, no a un modelo individual. El tamaño total del repositorio es de 110,7 GB, coherente con la acumulación de múltiples checkpoints en distintas precisiones. Es relevante para desarrolladores que necesiten aprovisionar modelos ASR de forma reproducible para pipelines de subtitulado, aunque no debe tratarse como un modelo entrenado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregado; incluye Faster-Whisper, Qwen3-ASR, Parakeet TDT, Granite-Speech, FireRedASR2-AED, MOSS-Transcribe y modelos ONNX auxiliares) |
| Parametros totales | 3.750.380.048 (agregado de pesos safetensors del repositorio, no de un modelo individual) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0, f16, bf16 (según subdirectorio); safetensors y ONNX sin cuantizar declarada |
| Idiomas soportados | no disponible (la model card menciona variantes por idioma: chino simplificado, chino tradicional, japones, arabe, entre otras) |
| Licencia | apache-2.0 (declarada para el repositorio; los pesos de terceros conservan su licencia original) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor, por lo que no existe una arquitectura ni un proceso de entrenamiento unificado que describir. El repositorio es un contenedor de artefactos de inferencia de distintos sistemas ASR: Faster-Whisper (variante optimizada de Whisper con decodificación C2), Qwen3-ASR en tamaños 0.6B y 1.7B con decodificador cuantizado q8_0 y proyector multimodal mmproj, Parakeet TDT y TDT-CTC en GGUF Q8_0, Granite-Speech 4.1 y 5.0 de 2B en bf16 con mmproj, FireRedASR2-AED en q8_0, MOSS-Transcribe con diarización en f16/q8_0, y modelos auxiliares ONNX para detección de actividad de voz, detección de eventos acústicos (SED/EAT, PANNs) y segmentación de hablantes (Sortformer).

La innovación técnica no reside en el entrenamiento sino en la integración: el repositorio empaqueta modelos de distintas familias en formatos listos para consumo por SrtGUI, con verificación por SHA256 y una estructura de directorios que separa modelos activos de un archivo `backup/` con activos retirados. No se dispone de información sobre datasets, número de tokens de entrenamiento ni técnicas de alineación (RLHF/DPO) de los modelos subyacentes en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (transcripción) mediante múltiples familias de modelos: Faster-Whisper large-v3, Qwen3-ASR, Parakeet TDT, Granite-Speech, FireRedASR2-AED, MOSS-Transcribe, Canary, GigaAM e Indic-Transcribe.
- Generación de subtítulos (formato SRT) como caso de uso principal, dado el propósito declarado de la herramienta SrtGUI.
- Variantes lingüísticas específicas: chino simplificado, chino tradicional, japonés y árabe en Faster-Whisper; japonés para anime en Qwen3-ASR; árabe en la variante lemura; multidiálecto chino en la variante cn-multidialect.
- Diarización de hablantes mediante MOSS-Transcribe y el modelo ONNX Sortformer.
- Detección de actividad de voz (VAD) y detección de eventos acústicos (SED) mediante modelos ONNX auxiliares.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio más allá de ASR: no disponible.

## Casos de uso

- Generación automática de subtítulos para vídeo: SrtGUI puede invocar los modelos Faster-Whisper o Qwen3-ASR del repositorio para transcribir pistas de audio y exportar SRT, aprovechando las variantes por idioma para mejorar la precisión en chino, japonés o árabe.
- Subtitulado de contenido japonés de animación: la variante `qwen3-asr-1.7b-ja-anime` está específicamente orientada a este dominio, lo que la hace adecuada para catálogos de anime donde el vocabulario y la entonación difieren del japonés estándar.
- Transcripción con diarización para reuniones o entrevistas: el modelo MOSS-Transcribe con diarización y el segmentador Sortformer permiten separar interlocutores y atribuir cada fragmento de texto a un hablante.
- Preprocesado de audio en pipelines de datos: los modelos VAD y SED ONNX permiten filtrar silencios y detectar eventos acústicos antes de la transcripción, reduciendo coste computacional en lotes grandes.
- Despliegue en entornos con recursos limitados: las variantes GGUF q8_0 de Parakeet TDT (0.6B) y Qwen3-ASR (0.6B) permiten inferencia en CPU o GPU de gama media sin renunciar a calidad razonable.
- Archivado y reproducción de entornos: la estructura de directorios con SHA256 y la carpeta `backup/` facilitan la auditoría de versiones de modelos usadas en producciones anteriores, útil en flujos de postproducción que requieren trazabilidad.
- Integración en herramientas de escritorio: al ser un espejo de ModelScope con ficheros organizados por modelo, SrtGUI puede descargar selectivamente solo el modelo necesario en lugar del repositorio completo de 110,7 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Como referencia orientativa por submodelo: Qwen3-ASR 0.6B en q8_0 requiere del orden de 1 GB; Qwen3-ASR 1.7B en q8_0, del orden de 2-3 GB; Parakeet TDT 0.6B en Q8_0, del orden de 1 GB; Granite-Speech 2B en bf16, del orden de 4-5 GB; Faster-Whisper large-v3, del orden de 3-6 GB según precisión. Estas cifras son estimaciones genéricas y no están confirmadas en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí para las variantes q8_0 de 0.6B y 1.7B; no confirmado para los modelos de 2B en bf16 ni para Faster-Whisper large-v3 en precisión completa.
- Opciones de despliegue: los formatos GGUF son compatibles con llama.cpp y Ollama; los ONNX con ONNX Runtime; los safetensors con frameworks de inferencia estándar. La herramienta SrtGUI actúa como orquestador propio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hx168/asr (repositorio agregado) | 3.750.380.048 agregados en safetensors | no disponible | múltiples (variantes por idioma) | apache-2.0 declarada, pesos de terceros con licencia original | Hugging Face y ModelScope |
| openai/whisper-large-v3 | 1.550 millones | 30 s por ventana | ~99 idiomas | MIT | Hugging Face |
| Qwen/Qwen3-ASR | 0.6B y 1.7B | no disponible | multilingüe | Apache 2.0 (según publicación original) | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 600 millones | no disponible | inglés principalmente | CC-BY-4.0 (según publicación original) | Hugging Face |

La comparativa es aproximada: el repositorio `hx168/asr` no es un modelo entrenado, sino un contenedor, por lo que la comparación directa con modelos individuales no es homogénea. Los datos de los modelos de referencia provienen de conocimiento general y no de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor: no debe citarse como modelo propio en publicaciones ni evaluaciones.
- La licencia Apache 2.0 declarada en el repositorio no sustituye a las licencias originales de cada peso; es responsabilidad del usuario verificar la licencia de cada subdirectorio antes de uso comercial.
- El tamaño de 110,7 GB hace inviable la descarga completa en muchos entornos; conviene descargar selectivamente por subdirectorio.
- La fecha de creación del repositorio (2026-11-21) y la de actualización (2026-12-08) son posteriores a la fecha actual de referencia, lo que sugiere un posible error de metadatos o una fecha futura; conviene verificar antes de confiar en la vigencia.
- No hay información sobre sesgos, tasas de alucinación ni limitaciones idiomáticas específicas de los modelos subyacentes en la información proporcionada.
- Los modelos ASR pueden producir transcripciones incorrectas en audio con ruido, acentos marcados o solapamiento de hablantes; la diarización mitiga pero no elimina este problema.
- La carpeta `backup/` contiene activos retirados que no se actualizan; no deben usarse en producción nueva.
- No se dispone de información sobre tool calling, agentes ni capacidades multimodales más allá de ASR, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hx168/asr
- ModelScope (fuente principal declarada en la model card): no disponible como URL concreta en la información proporcionada
- Herramienta SrtGUI: no disponible como URL concreta en la información proporcionada
- Modelos de referencia citados: no disponible como URL concreta en la información proporcionada
