# ghostwriter-app/Fun-ASR-Nano-2512-gguf

## Resumen

Fun-ASR-Nano-2512-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla Fun-ASR-Nano-2512, desarrollado originalmente por Tongyi Lab (Alibaba). Esta variante concreta la publica el usuario ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ pensada para inferencia local de modelos de transcripción. El modelo resuelve el problema de la transcripción de voz a texto offline en chino, inglés y japonés, además de 7 dialectos chinos y 26 acentos regionales del mandarín, sin necesidad de conexión a servicios en la nube.

Arquitectónicamente es un modelo híbrido audio-LLM: un codificador SenseVoiceEncoderSmall congelado (50 bloques SAN-M principales y 20 bloques transformer) alimenta un adaptador de audio de 2 capas (de 512 a 1024 dimensiones) que conecta con un LLM Qwen3-0.6B empaquetado (28 capas, GQA 16/8, BF16) que genera la transcripción de forma autorregresiva. El conjunto suma aproximadamente 830 millones de parámetros entrenables y acepta audio WAV mono a 16 kHz.

Su relevancia actual radica en que ofrece una alternativa de código abierto y ejecutable localmente para transcripción multilingüe con calidad cercana a la de modelos mucho mayores, en un paquete de menos de 1 GB en cuantización Q8_0. No es un modelo de streaming, no traduce y no genera marcas de tiempo, pero cubre el caso de uso de transcripción por lotes con buena precisión en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM híbrido: SenseVoiceEncoderSmall congelado + adaptador de audio (512→1024) + Qwen3-0.6B autorregresivo |
| Parametros totales | 829.791.840 (~830 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja); además 7 dialectos chinos (wu, cantonés, min, hakka, gan, xiang, jin) y 26 acentos regionales del mandarín |
| Licencia | FunASR Model Open Source License Agreement v1.1 |
| Formato de pesos | GGUF (para transcribe.cpp) |
| Entrada | Audio WAV mono a 16 kHz |
| Salida | Texto plano (transcripción) |
| Detección de idioma | Sí |
| Selección explícita de idioma | Sí |
| Streaming | No |
| Traducción | No |
| Marcas de tiempo | No |
| ITN (normalización inversa de texto) | Desactivado por defecto; activable con `--itn` |

## Arquitectura y entrenamiento

El modelo sigue un diseño de audio-LLM en dos etapas. La primera es un codificador de voz SenseVoiceEncoderSmall congelado durante el entrenamiento, compuesto por 50 bloques SAN-M principales y 20 bloques transformer, que extrae representaciones acústicas del audio de entrada. La segunda es un adaptador de 2 capas que proyecta esas representaciones de 512 a 1024 dimensiones para alinearlas con el espacio de embeddings del LLM. La generación final la realiza un Qwen3-0.6B (28 capas, atención GQA con 16 cabezas de consulta y 8 de clave/valor, precisión BF16) que produce la transcripción token a token de forma autorregresiva con decodificación greedy.

El modelo base fue entrenado por Tongyi Lab sobre decenas de millones de horas de audio real, según indica la model card original, con cobertura de 31 lenguas en la versión completa de Fun-ASR. Esta variante Nano conserva la capacidad multilingüe para chino, inglés y japonés, y añade cobertura de dialectos chinos y acentos regionales. No se dispone de información detallada sobre la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el uso de un codificador acústico congelado combinado con un LLM pequeño, lo que reduce drásticamente el coste computacional frente a modelos de extremo a extremo completamente entrenados.

## Capacidades

- Transcripción de voz a texto offline en chino, inglés y japonés.
- Reconocimiento de 7 dialectos chinos: wu, cantonés, min, hakka, gan, xiang y jin.
- Reconocimiento de 26 acentos regionales del mandarín.
- Detección automática del idioma del audio.
- Selección explícita del idioma de transcripción cuando se conoce de antemano.
- Normalización inversa de texto (ITN) opcional para convertir números y añadir puntuación, especialmente útil en chino.
- Generación autorregresiva de la transcripción mediante el cabezal Qwen3-0.6B.
- No soporta streaming, traducción ni marcas de tiempo.
- No incluye troceado automático de audio largo; el usuario debe segmentar manualmente.

## Casos de uso

- **Transcripción por lotes de reuniones y entrevistas**: el modelo procesa archivos WAV mono a 16 kHz de forma offline, lo que permite transcribir grandes volúmenes de audio sin enviar datos a servicios externos y sin coste por minuto. Es adecuado para entornos con requisitos de privacidad.
- **Subtitulado de contenido en chino, inglés y japonés**: aunque no genera marcas de tiempo, la transcripción resultante puede alinearse posteriormente con herramientas externas de forced alignment para producir subtítulos en plataformas de vídeo.
- **Atención al cliente en mercados asiáticos**: la cobertura de dialectos chinos y acentos regionales permite transcribir llamadas de soporte de hablantes con variedades no estándar del mandarín, un punto débil habitual en modelos entrenados solo con mandarín estándar.
- **Documentación clínica y legal en chino**: la capacidad de reconocer terminología profesional y expresiones de dominio, según la model card original, lo hace útil para dictado en entornos sanitarios y jurídicos donde la precisión terminológica es crítica.
- **Integración en aplicaciones de escritorio y móviles**: al ejecutarse con transcribe.cpp en CPU (RTF de 7,95 en Ryzen 4750U con Vulkan y 18,12 en CPU de M4), puede embeberse en aplicaciones locales de toma de notas sin depender de GPU.
- **Investigación en ASR multilingüe**: sirve como línea base reproducible para experimentos con dialectos chinos y acentos regionales, con pesos GGUF de distintos tamaños que permiten estudiar el impacto de la cuantización en la precisión.
- **Preprocesamiento de datasets de audio**: para pipelines de etiquetado automático de corpus de voz en chino e inglés, donde se necesita una transcripción rápida y suficientemente precisa antes de una revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card del repositorio GGUF:

| Benchmark | Metrica | BF16 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean | WER (%) | 1,78 | 1,79 | 1,79 | 1,78 | 1,82 | 1,92 |
| FLEURS en | WER (%) | — | — | 5,49 | — | — | — |
| FLEURS ja | CER (%) | — | — | 8,50 | — | — | — |
| FLEURS zh | CER (%) | — | — | 8,59 | — | — | — |

Rendimiento en tiempo real (RTF, menor es mejor):

| Plataforma | Backend | RTF | RTF maximo |
|---|---|---:|---:|
| Apple M4 | CPU | 18,12 | 28,06 |
| Apple M4 | Metal | 32,87 | 78,13 |
| AMD Ryzen 4750U | CPU | 7,95 | — |
| AMD Ryzen 4750U | Vulkan | 10,73 | — |

El editor del modelo base reporta un 1,76 % de WER en LibriSpeech test-clean, y la ejecución de referencia con FunASR 1.3.1 obtiene un 1,79 % (IC 95 % [1,63 %, 1,95 %]). La conversión BF16 de transcribe.cpp se mantiene dentro de -0,01 puntos porcentuales de esa línea base. Las cifras de LibriSpeech se midieron con ITN desactivado.

## Requisitos de hardware

- **VRAM estimada**: entre 557 MB (Q4_K_M) y 1,67 GB (BF16/F16) para los pesos; el consumo real en inferencia añade el estado del codificador y del LLM, por lo que conviene reservar al menos 2 GB en BF16.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de memoria; funciona en Apple Silicon vía Metal y en GPUs AMD/Intel vía Vulkan. No requiere A100 ni H100.
- **Consumer GPU**: cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060 en adelante, e incluso integradas con suficiente memoria compartida).
- **CPU**: funciona en CPU sin GPU; el RTF de 7,95 en un Ryzen 4750U indica que procesa audio más rápido que en tiempo real.
- **Opciones de despliegue**: transcribe.cpp (compilación desde fuente con CMake); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: RTF entre 7,95 y 32,87 según plataforma y backend; el backend Metal en M4 es más lento que la CPU en esta implementación concreta, lo que sugiere que la aceleración por GPU no está optimizada para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 (este) | ~830 M | zh, en, ja + dialectos | No disponible | FunASR v1.1 | GGUF |
| Whisper large-v3 | ~1.550 M | 99 idiomas | 30 s por ventana | MIT | Safetensors, GGUF, etc. |
| Whisper small | ~244 M | 99 idiomas | 30 s por ventana | MIT | Safetensors, GGUF, etc. |
| SenseVoice-Small | ~234 M | zh, en, ja, ko, yue | No disponible | FunASR v1.1 | Safetensors |

Frente a Whisper large-v3, este modelo es aproximadamente la mitad de grande y está especializado en chino, inglés y japonés con cobertura de dialectos, pero carece de la cobertura de 99 idiomas y de las marcas de tiempo de Whisper. Frente a SenseVoice-Small, comparte codificador y licencia, pero añade el cabezal LLM Qwen3-0.6B que mejora la generación autorregresiva del texto. No se dispone de comparativas directas de WER entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Sin streaming**: el modelo requiere el audio completo antes de transcribir; no sirve para aplicaciones de transcripción en vivo.
- **Sin traducción**: solo transcribe en el idioma original del audio; no traduce a otro idioma.
- **Sin marcas de tiempo**: no genera timestamps por palabra ni por segmento, lo que limita su uso directo en subtitulado.
- **Sin troceado de audio largo**: no incluye segmentación automática; el usuario debe dividir manualmente los audios que superen la ventana del modelo.
- **ITN desactivado por defecto**: con ITN activado, el inglés puede devolverse todo en mayúsculas; hay que valorar el equilibrio entre puntuación y legibilidad.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir texto que no corresponde al audio, especialmente en segmentos con ruido o silencios largos.
- **Sesgos**: no se documentan sesgos específicos, pero la cobertura se limita a chino, inglés y japonés, con posible degradación en otras lenguas o acentos no representados.
- **Licencia restrictiva**: la FunASR Model Open Source License Agreement v1.1 no es una licencia permisiva tipo MIT o Apache; conviene revisar los términos antes de un uso comercial.
- **Backend Metal ineficiente**: en Apple M4, el backend Metal es más lento que la CPU para este modelo, lo que desaconseja su uso en producción sobre esa plataforma.
- **Formato único**: solo está disponible en GGUF para transcribe.cpp; no hay pesos en safetensors ni integración con frameworks como PyTorch o Transformers en este repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/Fun-ASR-Nano-2512-gguf
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Commit del modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512/commit/a7088d6
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/f094d28
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/fun-asr-nano-2512.md
- Licencia FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Paper (arXiv): https://arxiv.org/abs/2509.12508
- Repositorio FunASR: https://github.com/modelscope/FunASR
