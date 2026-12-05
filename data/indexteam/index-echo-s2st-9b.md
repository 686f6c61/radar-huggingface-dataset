# IndexTeam/Index-Echo-S2ST-9B

## Resumen

Index-Echo-S2ST-9B es un modelo de traduccion de voz a voz (speech-to-speech translation, S2ST) con preservacion de la voz del hablante, desarrollado por IndexTeam (equipo vinculado a Bilibili, segun los enlaces del repositorio). Convierte un clip de audio en chino, japones o ingles a otro idioma y genera la locucion resultante en una voz condicionada por el hablante original, integrando todo en un unico paquete y proceso de Python. El sufijo 9B hace referencia al tamano del decodificador del traductor de voz, no al total de componentes empaquetados.

La arquitectura combina tres piezas: un backbone S2TT congelado de la familia Index-Echo-S2TT-9B (que a su vez emplea el encoder de audio Qwen3-Omni AuT y un decodificador Index-Translate), un mapeador Hidden2CV de aproximadamente 30M de parametros entrenado para conectar los estados ocultos finales del traductor con la capa semantica de CosyVoice3, y el propio generador de voz CosyVoice3. El resultado es un sistema autocontenido que traduce y sintetiza en una sola pasada.

La version v4.1 amplia la cobertura a doce direcciones (anade japones como origen, coreano como destino y japones a chino respecto al lanzamiento inicial de seis direcciones) y afina el mapeador con una ronda de rejection-sampling fine-tuning (RFT) sobre la destilacion previa. La licencia Apache 2.0 y el empaquetado completo lo hacen especialmente atractivo para pipelines de doblaje y localizacion que necesitan ejecutarse en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder de audio Qwen3-Omni AuT + decodificador Index-Translate (S2TT congelado) + mapeador Hidden2CV (~30M) + generador CosyVoice3 |
| Parametros totales | No disponible (el "9B" denota solo el decodificador del traductor de voz) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Origen: chino, japones, ingles. Destino: doce direcciones (zh→en/es/ja/ko, ja→en/es/ko/zh, en→zh/es/ja/ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Frecuencia de muestreo de salida | 24 kHz |
| Tamano del repositorio | 58,5 GB |
| Fecha de publicacion | 28 de septiembre de 2026 (actualizado el 18 de octubre de 2026) |

## Arquitectura y entrenamiento

El sistema parte de un backbone S2TT ya entrenado (Index-Echo S2TT), cuyo encoder de audio es el Qwen3-Omni AuT con su conector, alimentando un decodificador Index-Translate. Sobre esa base congelada se anade un mapeador Hidden2CV de unos 30M de parametros que transforma los estados ocultos finales del traductor en la representacion semantica que consume CosyVoice3 para generar la onda de voz. La condicion de voz se obtiene del audio de origen mediante el prompt de referencia y el embedding de hablante CampPlus.

El entrenamiento del mapeador se realiza en dos fases: primero una destilacion con el backbone S2TT y el generador de voz congelados, y despues una optimizacion de recompensa diferenciable (DiffRO) en la que una recompensa de consistencia de contenido Token2Text se propaga a traves de muestras de tokens de voz generadas con Gumbel-Softmax. En la version v4.1 se anade ademas una ronda de RFT sobre la destilacion. El backbone S2TT permanece congelado durante todo el entrenamiento S2ST, lo que concentra el aprendizaje en el mapeador y en la alineacion con el generador.

## Capacidades

- Traduccion de voz a voz en doce direcciones entre chino, japones, ingles, espanol y coreano.
- Preservacion de la identidad vocal del hablante de origen mediante condicionamiento con prompt de referencia y embedding CampPlus.
- Deteccion automatica del idioma de origen a partir de la transcripcion (valores `zh`, `ja`, `en`).
- Generacion de audio a 24 kHz con normalizacion de texto especifica por idioma en el frontend de sintesis.
- Salida de informacion intermedia: idioma detectado, traduccion cruda del modelo (`tgt_raw`) y texto normalizado para el frontend de voz (`tgt_cv`).
- Frontend de japones integrado (OpenJTalk y pykakasi empaquetados) para el procesamiento morfologico y fonetico del japones.
- Autoevaluacion basada en ASR (Whisper) incluida en el paquete para comprobaciones de calidad.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Doblaje de contenido audiovisual: el modelo traduce y sintetiza la locucion manteniendo la voz del actor original, lo que permite localizar videos a espanol, ingles, japones o coreano sin contratar nuevas voces. El paquete autocontenido simplifica la integracion en pipelines de postproduccion.
- Localizacion de cursos y formacion corporativa: convertir materiales en chino o ingles a espanol o japones preservando la voz del formador mantiene la coherencia de marca y reduce el coste de regrabacion.
- Subtitulado y doblaje de entrevistas y podcasts: la deteccion automatica del idioma de origen y la salida de la traduccion cruda (`tgt_raw`) permiten generar simultaneamente pista de audio doblada y texto para subtitulos.
- Atencion al cliente con contenido multimedia: doblar respuestas de video o mensajes de voz de agentes a varios idiomas para mercados de Asia Oriental y Europa, ejecutando el modelo en infraestructura propia por su licencia Apache 2.0.
- Investigacion en traduccion de voz: el diseno modular (backbone congelado, mapeador entrenable, generador fijo) y la inclusion de recompensas de consistencia lo convierten en una base reproducible para experimentar con alineacion semantica y preservacion de hablante.
- Prototipado de asistentes de voz multilingues: la API de Python (`DubbingBridgeModel.dub`) permite integrar traduccion y sintesis en un unico proceso, util para demos y pruebas de concepto de asistentes que respondan en el idioma del usuario.
- Doblaje de contenido de e-learning tecnico: la consistencia de contenido medida por la recompensa Token2Text ayuda a mantener la terminologia en materiales con jerga especializada, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 58,5 GB en safetensors y ONNX, por lo que se requiere una GPU con memoria suficiente para cargar los componentes (se recomienda planificar al menos 24-48 GB de VRAM en funcion de la precision efectiva).
- GPU recomendadas: no documentadas por el autor; por el tamano del paquete, GPU de clase profesional (A100, H100, L40S) son la opcion segura; una RTX 4090 (24 GB) podria ser insuficiente si se cargan todos los componentes en precision alta.
- Compatibilidad con GPU de consumo: no confirmada; el paquete no documenta variantes cuantizadas que reduzcan el footprint.
- Despliegue: el autor proporciona un paquete Python autocontenido con `modeling_dubbing.py` y un entorno de dependencias fijado (PyTorch 2.11.0+cu129, Transformers 5.6.0, ONNX Runtime 1.30.0, entre otras). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Requisitos de sistema: CUDA compatible con los wheels indicados y `ffmpeg` en el `PATH`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Index-Echo-S2ST-9B | Decodificador de 9B + mapeador ~30M + CosyVoice3 | No disponible | 12 direcciones (zh/ja/en origen; en/es/ja/ko/zh destino) | Apache 2.0 | Hugging Face, ModelScope, demo online |
| Alternativas S2ST comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos de la misma categoria, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La similitud de voz no es garantizada: el propio autor advierte que varia segun el audio de origen, el idioma destino y el resultado de sintesis.
- Cobertura limitada a doce direcciones; no admite otros pares de idiomas ni traduccion desde espanol o coreano como origen.
- El modelo no documenta sesgos especificos, pero al estar entrenado sobre datos de voz de chino, japones e ingles puede presentar sesgos de dominio y acento en esas lenguas.
- Riesgo de alucinacion en la traduccion y en la sintesis, especialmente con audio ruidoso o transcripciones ambiguas; se recomienda revision humana en produccion.
- El paquete depende de un conjunto muy estricto de versiones (PyTorch 2.11.0+cu129, Transformers 5.6.0, etc.) y de parches de compatibilidad internos para CosyVoice3; mezclar versiones puede romper la inferencia.
- Requiere descargar el paquete completo (58,5 GB) antes de importar el codigo local; no es un modelo que se pueda cargar directamente desde el Hub con `from_pretrained` de Transformers.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los componentes empaquetados (CosyVoice3, Qwen3-Omni AuT) antes de redistribuir.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse que las herede del backbone multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndexTeam/Index-Echo-S2ST-9B
- Demo online: https://index-translate.bilibili.com/
- Repositorio GitHub: https://github.com/bilibili/Index-Translate
- Informe tecnico (arXiv): https://arxiv.org/abs/2609.40181
- Coleccion en Hugging Face: https://huggingface.co/collections/IndexTeam/index-translate
- Coleccion en ModelScope: https://www.modelscope.cn/collections/IndexTeam/Index-Translate
