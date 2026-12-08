# BRWA-AI/brwa-qwen3-sorani-endpoint

## Resumen

BRWA-AI/brwa-qwen3-sorani-endpoint es un ajuste fino (fine-tuning) del modelo Qwen3-ASR-1.7B de Alibaba, especializado en reconocimiento automatico del habla (ASR) para kurdo central, tambien conocido como sorani o ckb (codigo ISO 639-3). Lo desarrolla el usuario BRWA-AI y resuelve un problema concreto: la escasez de sistemas ASR de calidad para una lengua de bajos recursos como el sorani, que cuenta con millones de hablantes en Irak e Iran pero con poca representacion en los corpus de entrenamiento de los grandes modelos multimodales.

El modelo parte de una arquitectura de modelo de lenguaje multimodal (LMM) de 1.700 millones de parametros, adaptada para procesar audio y generar transcripciones. El ajuste fino ensena al modelo la ortografia, la gramatica y la puntuacion del sorani, de modo que no solo transcribe foneticamente, sino que corrige y normaliza la salida hacia una forma escrita correcta. Segun el autor, rinde muy bien con habla formal o academica y ofrece resultados razonables con dialectos regionales marcados.

Es relevante ahora porque demuestra que un modelo base relativamente pequeno (1.700 millones de parametros) puede adaptarse a una lengua de bajos recursos con recursos limitados, y porque se publica con licencia Apache 2.0, lo que facilita su uso comercial y su reutilizacion como punto de partida para ajustes de dominio (medico, legal, acentos regionales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo de lenguaje multimodal con encoder de audio y decoder tipo transformer) |
| Parametros totales | 2.038.052.480 (2,04 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor recomienda bfloat16) |
| Idiomas soportados | kurdo (ku), especificamente kurdo central / sorani (ckb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3-ASR-1.7B, un modelo de lenguaje multimodal de la familia Qwen3 disenado para reconocimiento automatico del habla. La arquitectura combina un encoder de audio con un decoder de lenguaje, de forma que el audio se procesa como una entrada multimodal dentro de una conversacion con estructura de chat (system prompt, mensaje de usuario con el audio y generacion de la transcripcion). El modelo trabaja con audio remuestreado a 16 kHz, que es la frecuencia usada durante el entrenamiento.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion exacta del corpus de audio kurdo utilizado, ni sobre si se aplicaron tecnicas de RLHF o DPO. El autor indica que el ajuste fino se centro en ensenar al modelo la ortografia y la gramatica del sorani, y que la logica interna del LLM subyacente ayuda a mapear pronunciaciones dialectales a la grafia kurda mas cercana. Se menciona el uso de un system prompt con instrucciones sobre prestamos del persa y del arabe, lo que sugiere un entrenamiento orientado a la normalizacion ortografica. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de audio a texto en kurdo central (sorani), con ortografia, gramatica y puntuacion normalizadas.
- Reconocimiento robusto de habla formal y academica (noticias, audiolibros, discursos formales), con resultados cercanos a la perfeccion ortografica segun el autor.
- Manejo de dialectos regionales marcados (por ejemplo, el dialecto de Hewler/Erbil) y habla conversacional rapida, con mapeo fonetico y contextual hacia la grafia correcta.
- Procesamiento de prestamos del persa y del arabe mediante instrucciones en el system prompt.
- Soporte de estructura de chat multimodal (mensajes de sistema y de usuario con audio).
- Generacion con busqueda por haces (num_beams configurable) y control de longitud de salida.
- Capacidad de servir como checkpoint base para ajustes finos de dominio.
- No se documentan capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de noticias y medios audiovisuales en sorani: el modelo esta entrenado para habla formal y academica, por lo que es adecuado para generar subtitulos y transcripciones de boletines informativos con ortografia y puntuacion correctas.
- Digitalizacion de archivos de audio historicos y entrevistas: permite convertir grabaciones de discursos, entrevistas y programas de radio en texto buscable, facilitando la preservacion y el acceso a patrimonio oral kurdo.
- Generacion de subtitulos para video bajo demanda: integrado en un pipeline de postproduccion, transcribe el audio y produce subtitulos en sorani que luego pueden revisarse manualmente.
- Asistentes de voz y dictado para kurdo: sirve como motor ASR en aplicaciones de dictado o interfaces conversacionales para hablantes de sorani, con la ventaja de que el modelo corrige la ortografia en la salida.
- Punto de partida para ajustes de dominio: el autor lo presenta explicitamente como base para fine-tuning en terminologia medica, procedimientos legales o acentos regionales concretos, reutilizando el conocimiento linguistico ya adquirido y reduciendo el coste computacional.
- Investigacion en lenguas de bajos recursos: util para experimentos de ASR en kurdo central, evaluacion de tecnicas de normalizacion ortografica y comparacion con modelos multilingues como Whisper.
- Accesibilidad: transcripcion automatica de reuniones, clases o consultas para personas con discapacidad auditiva en comunidades kurdo-parlantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el rendimiento de forma cualitativa (muy bueno en habla formal, razonable en dialectos) pero no aporta cifras de WER, CER ni comparaciones numericas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 2,04 mil millones de parametros ocupan aproximadamente 4,1 GB de pesos; con overhead de activaciones y cache, se recomienda al menos 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; el autor usa `device_map="cuda:0"` con bfloat16. Una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 son suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bfloat16; en cuantizacion de 8 bits o 4 bits cabria en GPUs mas modestas, aunque no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: la libreria `qwen-asr` (pip install qwen-asr) con `Qwen3ASRModel.from_pretrained`, y el nodo ComfyUI-Qwen3-ASR (https://github.com/DarioFT/ComfyUI-Qwen3-ASR). No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La generacion usa por defecto `max_new_tokens=256` y `num_beams=5`, lo que incrementa el coste frente a decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brwa-qwen3-sorani-endpoint | 2,04 mil millones | no disponible | kurdo (sorani) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7 mil millones (aproximado) | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| Whisper large-v3 | no disponible en la informacion | no disponible | multilingue (incluye kurdo) | no disponible en la informacion | Hugging Face / OpenAI |

No se dispone de datos de rendimiento comparativo (WER/CER) entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El rendimiento cae con dialectos regionales marcados y habla conversacional rapida; en esos casos el modelo aproxima la grafia en lugar de garantizar una transcripcion exacta.
- Riesgo de alucinacion y de normalizacion excesiva: al apoyarse en la logica del LLM para corregir la ortografia, puede "corregir" palabras o nombres propios hacia formas mas probables, alterando el contenido original.
- Sesgo hacia el habla formal y academica, que es el dominio mejor representado en el ajuste fino; el habla coloquial y los registros informales estan peor cubiertos.
- Cobertura limitada a un unico idioma (kurdo central/sorani); no es un modelo multilingue.
- No se documentan la longitud de contexto, los datos de entrenamiento ni las metricas de evaluacion, lo que dificulta estimar su robustez en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-1.7B puede tener sus propias condiciones que conviene verificar antes de desplegar.
- El repositorio tiene un tamano de 10,1 GB, superior a lo esperado para 2,04 mil millones de parametros en bfloat16, lo que sugiere la presencia de archivos adicionales (posiblemente checkpoints o demos) que conviene revisar.
- La model card incluye ejemplos de audio enlazados a otros repositorios (rzgar/qwen3-asr-sorani-kurdish-ckb-v1 y rzgar/whisper-large-v3-sorani-kurdish-ckb-v2), no al repositorio actual, lo que puede indicar procedencia o reutilizacion de material de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BRWA-AI/brwa-qwen3-sorani-endpoint
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Documentacion de entorno del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B#environment-setup
- Nodo ComfyUI-Qwen3-ASR: https://github.com/DarioFT/ComfyUI-Qwen3-ASR
- Repositorio de demos del autor (referenciado en la model card): https://huggingface.co/rzgar/qwen3-asr-sorani-kurdish-ckb-v1
- Repositorio Whisper sorani del autor (referenciado en la model card): https://huggingface.co/rzgar/whisper-large-v3-sorani-kurdish-ckb-v2
