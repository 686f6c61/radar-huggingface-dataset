# InfExplorer/Aispeechkit

## Resumen

InfExplorer/Aispeechkit es un repositorio de modelos cuantizados en formato GGUF orientado a un pipeline completo de voz en dispositivo (on-device): síntesis de voz (TTS), reconocimiento automático de habla (ASR) y detección de fin de turno en conversaciones. No se trata de un modelo único entrenado por el autor, sino de una recopilación de conversiones GGUF de modelos upstream (Qwen3-TTS 0.6B, Fun-ASR-Nano y xturnix) más una copia íntegra del diccionario de grafema-a-fonema japonés Open JTalk 1.11. Lo publica el usuario InfExplorer con el objetivo declarado de facilitar la descarga regional de todos los artefactos necesarios para un asistente de voz.

El repositorio agrupa cuatro componentes con licencias distintas (Apache-2.0 para los tres modelos y BSD-3-Clause para el diccionario), lo que se refleja en el metadato `license: other` y en la etiqueta `multi-license-apache2-and-bsd3`. La suma de parámetros de los pesos publicados asciende a 233.741.920, repartidos entre el backbone TTS, el proyector multimodal de audio, el codificador ASR y el clasificador de fin de turno. El tamaño total del repositorio es de 1,6 GB.

Es relevante ahora porque demuestra una ruta práctica para ejecutar TTS, ASR y detección de turno con llama.cpp/ggml en hardware modesto, incluyendo cuantizaciones no estándar (downq8-qkv, imatrix con embeddings Q8_0) y soporte de frontend G2P japonés. No incluye audio de voces de referencia, por lo que el TTS necesita voces externas para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo: TTS (backbone transformer + proyector de audio), ASR (codificador de audio + LLM auxiliar), clasificador de fin de turno (transformer de texto) |
| Parametros totales | 233.741.920 (suma de los pesos publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (backbone TTS y clasificador de turno), Q8_0 (proyector de audio, codificador ASR, embeddings del clasificador), downq8-qkv (cuantizacion por capa del proyector), F16 (codificador ASR upstream) |
| Idiomas soportados | no disponible (el diccionario Open JTalk es específico de japonés; el resto no se declara) |
| Licencia | multi-license-apache2-and-bsd3 (Apache-2.0 para los modelos, BSD-3-Clause para el diccionario) |
| Formato de pesos | GGUF (llama.cpp/ggml) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye conversiones y cuantizaciones de pesos upstream. El componente TTS parte de Qwen/Qwen3-TTS-12Hz-0.6B-Base, cuyo backbone se convierte a GGUF en Q4_K_M y cuyo proyector multimodal/de habla se convierte a Q8_0 con una cuantizacion personalizada por capa denominada downq8-qkv, diseñada para reducir el uso de VRAM. Requiere un runtime llama.cpp con soporte del proyector de audio Qwen3-TTS a 12 Hz y del layout downq8-qkv.

El componente ASR parte de FunAudioLLM/Fun-ASR-Nano-2512: el codificador de audio se cuantiza a Q8_0 y se ejecuta en un runtime de dos pasadas basado en ggml/llama.cpp, emparejado con el LLM auxiliar qwen3-0.6b-q4km.gguf (que no se duplica en este repositorio). El detector de fin de turno parte de xcczach/xturnix-pt, con vocabulario podado a 35.000 tokens, cuantizado a Q4_K_M con calibracion imatrix y embeddings Q8_0 (configuracion e8-imx), usando llama.cpp build b12844. El diccionario Open JTalk 1.11 se incluye sin modificaciones como espejo verbatim de los ficheros UTF-8 y los avisos COPYING originales. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Síntesis de voz (TTS) a partir de texto mediante el backbone Qwen3-TTS 0.6B y su proyector de audio a 12 Hz.
- Reconocimiento automático de habla (ASR) mediante el codificador Fun-ASR-Nano cuantizado, en modo de dos pasadas con LLM auxiliar.
- Detección de fin de turno (end-of-turn detection) en diálogo hablado mediante el clasificador xturnix.
- Frontend de grafema-a-fonema (G2P) japonés mediante el diccionario Open JTalk 1.11 (MeCab-compatible).
- Ejecución en dispositivo (on-device) sobre CPU o GPU con llama.cpp/ggml.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo el G2P es específicamente japonés).
- Capacidades especiales (modo thinking, visión, audio): audio de entrada y salida en los componentes ASR y TTS respectivamente; no se declaran otras.

## Casos de uso

- Asistente de voz en dispositivo: combinando el TTS, el ASR y el detector de fin de turno se puede construir un bucle de conversación completo que corra localmente en CPU o GPU modesta, sin depender de servicios en la nube.
- Detección de fin de turno en sistemas de diálogo: el clasificador xturnix permite decidir cuándo el usuario ha terminado de hablar, reduciendo latencia percibida y evitando interrupciones en asistentes telefónicos o de atención al cliente.
- Síntesis de voz para lectura de contenidos: el backbone Qwen3-TTS cuantizado a Q4_K_M permite generar audio a partir de texto en aplicaciones de accesibilidad, audiolibros o avisos, siempre que se aporten voces de referencia externas.
- Transcripción de audio en local: el codificador Fun-ASR-Nano Q8_0 con el LLM auxiliar qwen3-0.6b permite transcribir grabaciones sin enviar datos a terceros, útil en entornos con requisitos de privacidad.
- Procesamiento de voz en japonés: el diccionario Open JTalk 1.11 habilita la conversión grafema-a-fonema necesaria para TTS y ASR en japonés en pipelines que ya usen MeCab/Open JTalk.
- Prototipado e investigación en pipelines de voz: al estar todo en GGUF con checksums SHA-256 documentados, sirve como base reproducible para experimentar con cuantizaciones no estándar (downq8-qkv, imatrix) y medir su impacto en calidad y VRAM.
- Despliegue en entornos con recursos limitados: los tamaños de fichero (backbone TTS de ~361 MB, codificador ASR de ~254 MB, clasificador de ~303 MB) permiten empaquetar el pipeline en dispositivos con almacenamiento reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; los tamaños de fichero son backbone TTS Q4_K_M ~361 MB, proyector de audio Q8_0 ~563 MB, codificador ASR Q8_0 ~254 MB y clasificador de turno Q4_K_M ~303 MB.
- GPU recomendadas: no disponible (el autor no especifica modelos concretos).
- Compatibilidad con GPU de consumo: previsiblemente sí por los tamaños de pesos, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp/ggml (build >= b12844 para xturnix), con soporte específico del proyector Qwen3-TTS 12 Hz y del layout downq8-qkv; runtime Fun-ASR-Nano de dos pasadas; frontend Open JTalk/MeCab para el G2P.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfExplorer/Aispeechkit | 233.741.920 (suma) | no disponible | GGUF | Apache-2.0 + BSD-3-Clause | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B (backbone TTS) | no disponible | safetensors (upstream) | Apache-2.0 | Hugging Face, ModelScope |
| FunAudioLLM/Fun-ASR-Nano-2512 | no disponible | no disponible | GGUF oficial (encoder F16) | Apache-2.0 | Hugging Face, ModelScope |
| xcczach/xturnix-pt | no disponible | no disponible | safetensors (upstream) | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos upstream que componen el repositorio, ya que no se dispone de datos de rendimiento para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo único: es un repositorio multi-componente con licencias distintas; hay que revisar cada subdirectorio (`LICENSE` o `COPYING`) antes de redistribuir o usar comercialmente.
- El TTS no incluye audios de voces de referencia, por lo que no puede generar voz sin aportar voces externas.
- El LLM auxiliar del ASR (qwen3-0.6b-q4km.gguf) no está incluido y debe descargarse por separado desde FunAudioLLM/Fun-ASR-Nano-GGUF.
- Requiere runtimes no estándar: el proyector TTS necesita soporte de downq8-qkv y del proyector Qwen3-TTS 12 Hz; xturnix requiere llama.cpp >= b12844.
- El diccionario Open JTalk es específico de japonés; no se declaran idiomas soportados para el resto de componentes.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-14, por lo que no hay evidencia de uso en producción.
- La licencia agregada es `other` (multi-license-apache2-and-bsd3), lo que puede complicar la gestión automatizada de cumplimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InfExplorer/Aispeechkit
- Qwen3-TTS 0.6B Base (upstream): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Qwen3-TTS 0.6B Base en ModelScope: https://modelscope.cn/models/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Fun-ASR-Nano-2512 (upstream): https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Fun-ASR-Nano-2512 en ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- xturnix-pt (upstream): https://huggingface.co/xcczach/xturnix-pt
- Open JTalk: https://open-jsalk.sourceforge.net/
