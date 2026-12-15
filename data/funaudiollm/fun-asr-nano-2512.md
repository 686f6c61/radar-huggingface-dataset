# FunAudioLLM/Fun-ASR-Nano-2512

## Resumen

Fun-ASR-Nano-2512 es un modelo de reconocimiento automatico del habla (ASR) end-to-end desarrollado por Tongyi Lab (grupo FunAudioLLM, Alibaba) y publicado bajo el ecosistema FunASR. Con 800 millones de parametros, esta disenado para transcripcion de baja latencia en tiempo real y cubre 31 idiomas en su variante multilingue (Fun-ASR-MLT-Nano), aunque la version Nano-2512 se centra en chino, ingles y japones, incluyendo 7 dialectos chinos (wu, cantonés, min, hakka, gan, xiang, jin) y 26 acentos regionales.

El modelo se entrena sobre decenas de millones de horas de habla real y aborda problemas tipicos de los sistemas ASR en produccion: alucinaciones en segmentos silenciosos, confusion de idioma en hablantes bilingues y reconocimiento de terminologia profesional en dominios verticales como educacion y finanzas. Incluye funcionalidades avanzadas como streaming, diarizacion de hablantes, marcas temporales, soporte de hotwords (listas de palabras clave) y reconocimiento de letras de canciones y rap.

Su relevancia actual radica en que ofrece una alternativa open source (licencia Apache 2.0) a Whisper con mejor soporte para chino y dialectos, despliegue en CPU mediante llama.cpp/GGUF y compatibilidad con vLLM para inferencia en GPU, lo que facilita su integracion tanto en entornos edge como en servidores de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR end-to-end (detalles internos no disponibles) |
| Parametros totales | 800M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (via llama.cpp); otras no disponibles |
| Idiomas soportados | Chino (con 7 dialectos y 26 acentos), ingles, japones; variante MLT cubre 31 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos FunASR (libreria funasr); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

Fun-ASR-Nano-2512 es un modelo de reconocimiento automatico del habla end-to-end de 800 millones de parametros. La model card no detalla la arquitectura interna concreta (transformer, encoder-decoder, etc.), pero si indica que se entrena sobre decenas de millones de horas de datos de habla real, con un dataset personalizado. La variante MLT (multilingue) se entrena sobre cientos de miles de horas para cubrir 31 idiomas.

El modelo incorpora mecanismos para reducir alucinaciones y confusion de idiomas, y esta optimizado para reconocimiento de terminologia profesional en dominios verticales. Soporta funcionalidades de streaming de baja latencia, diarizacion de hablantes, marcas temporales y hotwords. No se especifican en la informacion disponible detalles sobre RLHF, DPO ni innovaciones tecnicas concretas de atencion o decodificacion.

## Capacidades

- Reconocimiento automatico del habla end-to-end con baja latencia y modo streaming en tiempo real.
- Soporte de chino (7 dialectos: wu, cantonés, min, hakka, gan, xiang, jin; 26 acentos regionales), ingles y japones con acentos regionales.
- Variante MLT con cobertura de 31 idiomas (incluye coreano, vietnamita, indonesio, tailandes, malayo, filipino, arabe, hindi y varios idiomas europeos).
- Diarizacion de hablantes (identificacion de quien habla en cada segmento).
- Marcas temporales a nivel de segmento o palabra.
- Soporte de hotwords para sesgar el reconocimiento hacia terminologia especifica.
- Reconocimiento de letras de canciones y habla rap.
- Integracion con vLLM para inferencia en GPU.
- Despliegue en CPU/edge mediante llama.cpp y GGUF, con VAD integrado.
- No se menciona soporte explicito de tool calling ni de agentes multi-paso (no es un modelo de lenguaje generativo general).

## Casos de uso

- Transcripcion de reuniones y conferencias: el modelo puede procesar audio multi-hablante con diarizacion y marcas temporales, generando actas con identificacion de interlocutores gracias a su soporte nativo de speaker diarization.
- Subtitulado en tiempo real: su modo streaming de baja latencia permite generar subtitulos para retransmisiones en directo en chino, ingles o japones, con marcas temporales para sincronizacion.
- Atencion al cliente con grabaciones: transcripcion de llamadas en centros de contacto con hotwords para nombres de productos y terminologia financiera, reduciendo errores en terminos especializados.
- Reconocimiento de terminologia en educacion y finanzas: el entrenamiento en dominios verticales y el soporte de hotwords permiten transcribir clases magistrales o informes financieros con jerga tecnica.
- Aplicaciones edge sin GPU: mediante el binario GGUF/llama.cpp con VAD integrado, se puede desplegar en dispositivos sin GPU ni Python, como grabadoras o sistemas embebidos, para transcripcion offline.
- Analisis de contenido audiovisual: transcripcion de videos con letras de canciones y rap, util para catalogacion musical, busqueda por texto en archivos de audio o moderacion de contenido.
- Sistemas de dictado multilingue: soporte de chino con dialectos, ingles y japones con acentos regionales para aplicaciones de dictado en entornos con hablantes diversos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada para Fun-ASR-Nano-2512 con la lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 800M de parametros, la inferencia en precision completa rondaria los 3-4 GB, y en cuantizacion GGUF podria reducirse a menos de 1-2 GB.
- GPU recomendadas: no se especifican modelos concretos; el modelo es compatible con vLLM para despliegue en GPU.
- Cabe en GPU consumer: si, por su tamano de 800M parametros es viable en GPUs consumer, aunque no se detallan modelos concretos.
- Opciones de despliegue: libreria FunASR, vLLM (GPU), llama.cpp con GGUF (CPU/edge), con VAD integrado.
- Latencia y throughput estimados: no disponibles; la model card menciona soporte de transcripcion en tiempo real de baja latencia, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 | 800M | no disponible | zh (7 dialectos, 26 acentos), en, ja | Apache 2.0 | Hugging Face, ModelScope |
| Fun-ASR-MLT-Nano | 800M | no disponible | 31 idiomas | Apache 2.0 | Hugging Face, ModelScope |
| Whisper (referencia citada) | no disponible | no disponible | multilingue | MIT (segun version) | Hugging Face |

La model card posiciona a Fun-ASR como alternativa a Whisper ("whisper-alternative", "whisper-cpp-alternative"), destacando mejor soporte para chino, dialectos y despliegue en CPU via llama.cpp. No se proporcionan datos de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion en segmentos sin habla o ruido, aunque la model card indica que el modelo aborda este problema; no se cuantifica el grado de mitigacion.
- Confusion de idioma en hablantes bilingues: la model card menciona que el modelo lo aborda, pero no se aportan metricas.
- La cobertura de 31 idiomas corresponde a la variante MLT; la version Nano-2512 se limita a chino (con dialectos), ingles y japones.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos ni requisitos exactos de hardware.
- Para uso comercial, la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos del ecosistema FunASR y las dependencias.
- No es un modelo de lenguaje generativo: no soporta tool calling, agentes ni razonamiento multi-paso, por lo que no debe usarse para tareas fuera de ASR.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- ModelScope: https://www.modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Repositorio SenseVoice: https://github.com/FunAudioLLM/SenseVoice
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Repositorio FunClip: https://github.com/modelscope/FunClip
- Version GGUF: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- Runtime llama.cpp: https://github.com/modelscope/FunASR/tree/main/runtime/llama.cpp
- Guia llama.cpp: https://www.funasr.com/en/blog/funasr-llama-cpp-whisper-cpp-alternative.html
- Homepage: https://funaudiollm.github.io/funasr
- Demo ModelScope: https://modelscope.cn/studios/FunAudioLLM/Fun-ASR-Nano
- Demo Hugging Face: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Paper (arXiv): https://arxiv.org/abs/2509.12508
