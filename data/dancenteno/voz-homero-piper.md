# Dancenteno/voz-homero-piper

## Resumen

Voz Homero es un modelo de síntesis de voz (text-to-speech) en español de España, distribuido en formato Piper y publicado por el usuario Dancenteno en Hugging Face. Se trata de un modelo `medium` de Piper con salida a 22 050 Hz y una única voz masculina de timbre profundo y tono solemne, diseñada específicamente para narrar ficción épica o histórica dentro de la aplicación DriveRead. No es un modelo de lenguaje general, sino un checkpoint acústico de TTS que convierte texto en audio.

El modelo se construyó mediante un pipeline sintético: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, licencia Apache 2.0) a partir de una descripción textual del estilo del narrador; después se generaron clips leyendo frases en español de Common Voice (CC0); esos clips se filtraron con Whisper large-v3 para descartar muestras defectuosas; y finalmente se afinó un checkpoint Piper `medium` en español (el de `davefx` en `rhasspy/piper-checkpoints`) con esos datos. El resultado es una voz 100 % sintética que, según el autor, no imita a ninguna persona real.

Su relevancia es acotada pero práctica: ofrece una voz narrativa en español lista para usar con la librería `piper-tts`, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB, lo que permite integrarla en aplicaciones de lectura o narración sin depender de servicios en la nube. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper `medium` (TTS acústico neuronal, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; no disponible la longitud máxima de entrada) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | es (español de España) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json` de configuración) |

## Arquitectura y entrenamiento

El modelo es un checkpoint Piper de tamaño `medium`, la familia de TTS neuronal de OHF-voice/piper1-gpl que exporta los pesos a ONNX para inferencia ligera en CPU o GPU. La salida está fijada a 22 050 Hz y el modelo contiene una sola voz. No se documentan en la model card el número de parámetros, la arquitectura interna exacta (codificador, decodificador, tipo de vocoder) ni la composición detallada del dataset de afinado más allá de las frases de Common Voice en español.

El entrenamiento siguió un esquema de destilación sintética: la voz se definió con Qwen3-TTS VoiceDesign a partir de una descripción de estilo, se generaron clips leyendo frases de Common Voice (CC0), se filtraron con Whisper large-v3 y se afinó el checkpoint en español `davefx` de `rhasspy/piper-checkpoints` durante 800 épocas. El repositorio incluye dos puntos de control: `es_ES-homero-mejor_mos-medium.onnx`, correspondiente al mejor valor de calidad automática (MOS) durante el entrenamiento, y `es_ES-homero-ultimo-medium.onnx`, el estado final tras las 800 épocas. No se mencionan RLHF, DPO ni innovaciones de decodificación especulativa, algo esperable en un modelo de TTS.

## Capacidades

- Síntesis de voz en español de España a partir de texto plano, con salida WAV a 22 050 Hz.
- Voz masculina única, de timbre profundo y registro solemne, orientada a narración de novela épica o histórica.
- Ejecución local mediante `piper-tts` (Python) o el binario de Piper, sin dependencia de API externa.
- Inferencia ligera: el repositorio ocupa 0,1 GB, lo que permite despliegue en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo exclusivamente acústico.
- No soporta visión, audio de entrada ni modo de razonamiento (thinking); solo texto a voz.
- No es multilingüe: únicamente español (`es`).

## Casos de uso

- Narración de audiolibros y ficción: el modelo está afinado para un registro épico e histórico, por lo que encaja en la lectura de novelas, relatos y textos narrativos largos convertidos frase a frase con `piper-tts`.
- Lectura por voz en aplicaciones de accesibilidad: integrado en un lector de pantalla o app de lectura, permite convertir artículos o documentos en audio con una voz estable y sin coste por petición.
- Integración en la app DriveRead: es su caso de origen; el checkpoint se puede cargar directamente en el pipeline de narración de la aplicación con el comando documentado en la model card.
- Generación de audio para podcasts o vídeos narrativos: la salida WAV a 22 050 Hz es suficiente para locuciones de fondo o narraciones en contenido editorial.
- Prototipado de asistentes de voz en español: sirve como voz de referencia en pruebas de diálogo por turnos, combinada con un ASR y un LLM en un pipeline local.
- Síntesis offline en dispositivos con pocos recursos: al ser ONNX de 0,1 GB, puede ejecutarse en CPU en entornos sin GPU, útil para demos y entornos embebidos.
- Generación de datasets de audio sintético en español: el propio autor usó un esquema similar (Qwen3-TTS) para crear datos de entrenamiento; este modelo puede emplearse para aumentar corpus de voz con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un criterio interno de selección del checkpoint (`mejor_mos`), sin cifras de MOS, WER ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y el formato ONNX de Piper `medium`, la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no es necesario GPU; funciona en CPU. En GPU, cualquier tarjeta con unos pocos GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales; el cuello de botella no es la memoria sino la velocidad de síntesis.
- Opciones de despliegue: `piper-tts` (Python) y el binario de Piper; el repositorio incluye los archivos `.onnx` y `.onnx.json` necesarios. No se documenta soporte para vLLM, TGI ni Ollama, que no aplican a TTS.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud de la frase.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Homero (Piper medium) | TTS Piper `medium`, ONNX, 22 050 Hz | es | repo 0,1 GB; parametros no disponibles | Apache 2.0 | Hugging Face, 0 descargas |
| Piper `davefx` (checkpoint base en español) | TTS Piper | es | no disponible | no disponible en la informacion | `rhasspy/piper-checkpoints` |
| Qwen3-TTS (VoiceDesign) | TTS generativo por descripcion | multilingue | no disponible | Apache 2.0 | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: no hay datos de MOS, WER ni parámetros para este modelo ni para los checkpoints de referencia citados en la model card.

## Limitaciones y advertencias

- Voz única y monolingüe: solo español de España; no cubre otros idiomas ni variantes dialectales.
- Voz sintética: el autor declara que no imita a ninguna persona real, pero al derivarse de un diseño con Qwen3-TTS y de frases de Common Voice conviene verificar que el timbre no se aproxime a locutores reales antes de un uso comercial.
- Sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia externa de calidad ni de estabilidad en producción.
- Riesgo de artefactos acústicos y de pronunciación incorrecta en nombres propios, siglas y números, habitual en modelos Piper afinados con datos sintéticos.
- Posible sesgo de estilo: el timbre profundo y solemne puede resultar inadecuado para contenido informal, publicitario o conversacional.
- El filtrado con Whisper large-v3 puede haber dejado pasar errores de transcripción que afecten a la prosodia en frases concretas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y citar la procedencia de los datos (Common Voice CC0) en la documentación del producto.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones; cualquier expectativa en ese sentido es un error de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-homero-piper
- Repositorio Piper (OHF-voice/piper1-gpl): https://github.com/OHF-voice/piper1-gpl
- Checkpoints Piper en español (`rhasspy/piper-checkpoints`): https://huggingface.co/rhasspy/piper-checkpoints
- Common Voice (Mozilla, CC0): https://commonvoice.mozilla.org/
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Qwen3-TTS: no disponible enlace verificado en la informacion proporcionada
