# InfExplorer/Aispeechkit

## Resumen

Aispeechkit es un repositorio de modelos de voz cuantizados en formato GGUF, publicado por InfExplorer, que agrupa cuatro componentes para procesamiento de habla en local: dos modelos de síntesis de voz (Qwen3-TTS-0.6B y ZONOS3-Mini), un codificador de reconocimiento automático del habla (Fun-ASR-Nano) y un clasificador de fin de turno (xturnix), junto con el diccionario japonés de grafema a fonema de Open JTalk 1.11. El repositorio suma 233.741.920 parámetros en pesos completos según los metadatos del Hub y ocupa 3,0 GB.

Su relevancia radica en que ofrece una cadena completa de voz (ASR, detección de fin de turno y TTS) ejecutable con llama.cpp/ggml, sin depender de servicios en la nube, lo que facilita asistentes de voz y agentes conversacionales en dispositivos con recursos limitados. Todos los modelos provienen de proyectos upstream con licencia Apache-2.0, mientras que el diccionario Open JTalk se redistribuye bajo BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio multimodelo: backbones transformer para TTS y ASR, clasificador de texto para fin de turno y diccionario G2P (Open JTalk) |
| Parametros totales | 233.741.920 (suma de pesos completos según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F32 (tensores selectivos), F16 (upstream), downq8-qkv y gen-q8_0-codef32 (layouts personalizados) |
| Idiomas soportados | no disponible (el diccionario G2P es de japonés) |
| Licencia | multi-license-apache2-and-bsd3 (Apache-2.0 para los modelos; BSD-3-Clause para el diccionario) |
| Formato de pesos | GGUF (backbones, proyectores y codificador); binarios de diccionario Open JTalk (sys.dic, matrix.bin, char.bin, unk.dic) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye conversiones cuantizadas de modelos upstream. Qwen3-TTS-0.6B se convierte a GGUF con el backbone en Q4_K_M y el proyector multimodal de voz en Q8_0 con un layout personalizado `downq8-qkv` por capa para reducir VRAM. ZONOS3-Mini se convierte con el backbone en Q8_0 y un proyector de audio que mantiene los tensores de generación en F32 mientras cuantiza el vocoder/decoder a Q8_0 (`gen-q8_0-codef32`). Fun-ASR-Nano se distribuye solo con el codificador de audio cuantizado a Q8_0, y requiere emparejarse con el LLM `qwen3-0.6b-q4km.gguf` descargado por separado desde el repositorio upstream. xturnix se convierte con vocabulario podado a 35.000 tokens, cuantización Q4_K_M con calibración por matriz de importancia (imatrix) y embeddings en Q8_0.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el repositorio solo documenta el proceso de conversión y cuantización con llama.cpp/ggml.

## Capacidades

- Síntesis de voz (TTS) mediante Qwen3-TTS-0.6B y ZONOS3-Mini, con proyectores de audio específicos para cada modelo.
- Reconocimiento automático del habla (ASR) en dos pasadas mediante Fun-ASR-Nano emparejado con Qwen3-0.6B.
- Detección de fin de turno (end-of-turn detection) en texto con xturnix, útil para sistemas de diálogo por voz.
- Conversión de grafema a fonema para japonés mediante el diccionario Open JTalk 1.11.
- Ejecución en local con llama.cpp/ggml en CPU o GPU.
- No se documentan capacidades de tool calling, agentes, visión, matemáticas ni razonamiento general.

## Casos de uso

- Asistentes de voz en local: combinar Fun-ASR-Nano para transcribir, xturnix para decidir cuándo el usuario ha terminado de hablar y un modelo TTS para responder, todo con llama.cpp en el mismo dispositivo.
- Sistemas de atención al cliente por teléfono: la detección de fin de turno reduce latencia percibida y evita cortes prematuros en conversaciones multi-turno.
- Síntesis de voz en japonés: usar el diccionario Open JTalk 1.11 junto con un modelo TTS para obtener una pronunciación correcta de kanji y kana.
- Aplicaciones de accesibilidad: lectura en voz alta de texto en dispositivos de gama baja gracias a las cuantizaciones Q4_K_M y Q8_0.
- Prototipado de pipelines de voz en investigación: los GGUF permiten probar ASR, TTS y turn detection sin infraestructura de GPU dedicada.
- Integración en dispositivos embebidos o edge: el tamaño reducido de los modelos (cientos de MB por componente) facilita su despliegue en hardware con poca memoria.
- Evaluación comparativa de cuantizaciones: el repositorio incluye checksums SHA-256 por archivo, lo que facilita reproducibilidad en experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño de archivo, Qwen3-TTS-0.6B ronda los 0,9 GB en disco (backbone más proyector), ZONOS3-Mini unos 1,4 GB, Fun-ASR-Nano unos 0,25 GB y xturnix unos 0,3 GB.
- GPU recomendadas: no disponible en la documentación; al ejecutarse con llama.cpp/ggml, es compatible con GPU consumer (RTX 3060, RTX 4090) y con ejecución en CPU.
- Cabe en GPU consumer: sí, cada componente por separado cabe en GPUs con 4-8 GB de VRAM; la cadena completa requiere más memoria si se carga simultáneamente.
- Opciones de despliegue: llama.cpp/ggml con soporte de los layouts personalizados (`downq8-qkv`, `gen-q8_0-codef32`), runtime mtmd para Qwen3-TTS, runtime ZONOS3-Mini GGUF y frontend Open JTalk/MeCab para el diccionario japonés.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aispeechkit (repositorio) | 233.741.920 (total) | no disponible | Apache-2.0 + BSD-3-Clause | Hugging Face (GGUF) |
| Qwen3-TTS-0.6B (upstream) | ~0,6B | no disponible | Apache-2.0 | Hugging Face / ModelScope |
| ZONOS3-Mini (upstream) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Fun-ASR-Nano (upstream) | no disponible | no disponible | Apache-2.0 | Hugging Face / ModelScope |

El valor diferencial de Aispeechkit frente a los upstream es la disponibilidad de conversiones GGUF listas para llama.cpp y la inclusión del diccionario Open JTalk; no se documentan comparativas de rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- Repositorio multimodelo con dos licencias distintas: Apache-2.0 para los modelos y BSD-3-Clause para el diccionario Open JTalk; hay que revisar cada subdirectorio antes de redistribuir o usar comercialmente.
- No incluye archivos de audio de referencia de voces, por lo que la clonación o el condicionamiento por voz no están cubiertos.
- Requiere runtimes específicos con soporte para layouts de cuantización personalizados (`downq8-qkv`, `gen-q8_0-codef32`); versiones estándar de llama.cpp pueden no cargar esos archivos.
- Fun-ASR-Nano necesita descargar aparte el LLM `qwen3-0.6b-q4km.gguf`; el repositorio no lo incluye.
- El diccionario G2P solo cubre japonés; no se documentan idiomas soportados por los modelos de voz.
- No se publican benchmarks, métricas de calidad ni evaluaciones de sesgo; el riesgo de alucinación en ASR/TTS no está cuantificado.
- Fecha de creación y actualización en 2026: verificar la vigencia de los upstream antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/InfExplorer/Aispeechkit
- Qwen3-TTS-0.6B upstream: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Qwen3-TTS-0.6B en ModelScope: https://modelscope.cn/models/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- ZONOS3-Mini upstream: https://huggingface.co/Zyphra/ZONOS3-Mini
- Fun-ASR-Nano upstream: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Fun-ASR-Nano en ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- Fun-ASR-Nano GGUF (LLM complementario): https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- xturnix upstream: https://huggingface.co/xcczach/xturnix-pt
- Open JTalk: https://open-jtalk.sourceforge.net/
