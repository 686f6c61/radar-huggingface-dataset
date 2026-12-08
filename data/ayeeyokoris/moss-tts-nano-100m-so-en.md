# ayeeyokoris/MOSS-TTS-Nano-100M-SO-EN

## Resumen

MOSS-TTS-Nano-100M-SO-EN es un modelo de sintesis de voz (text-to-speech) bilingue somali-ingles publicado por el usuario ayeeyokoris, resultado de un fine-tuning del modelo base OpenMOSS-Team/MOSS-TTS-Nano-100M desarrollado por el equipo OpenMOSS y MOSI.AI. Con 117 millones de parametros, se posiciona como una solucion ultraligera orientada a generacion de voz en tiempo real, con capacidad de clonacion de voz zero-shot a partir de una muestra de referencia de 3 a 12 segundos.

El modelo destaca por su enfoque en un par de idiomas poco cubiertos en el ecosistema TTS (el somali es un idioma de bajos recursos), manteniendo el ingles como lengua de uso general. Genera audio nativo a 48 kHz estereo y esta disenado para ejecutarse en CPU sin necesidad de GPU, lo que lo hace atractivo para despliegues en entornos con recursos limitados o en el borde.

La relevancia actual reside en la combinacion de un tamano muy reducido, salida de audio de alta fidelidad y soporte de clonacion de voz, todo bajo licencia Apache-2.0, lo que facilita su integracion comercial. No obstante, se trata de un modelo con escasa traccion publica (0 descargas y 0 likes en el momento de la consulta) y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tokenizador de audio MOSS-Audio-Tokenizer-Nano) con RVQ de 16 codebooks |
| Parametros totales | 117.311.232 (~117M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | somali (so), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code y codigo personalizado) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MOSS-Audio-Tokenizer-Nano, un transformer causal de aproximadamente 20M de parametros que opera sobre un flujo discreto de tokens a 12,5 Hz, con cuantizacion vectorial residual (RVQ) de 16 codebooks y salida nativa a 48 kHz estereo (2 canales). El modelo completo suma 117M de parametros e incorpora un componente de clonacion de voz zero-shot que acepta audio de referencia de 3 a 12 segundos, con o sin transcripcion de referencia.

El entrenamiento consiste en un fine-tuning supervisado sobre el modelo base OpenMOSS-Team/MOSS-TTS-Nano-100M, balanceado especificamente para somali e ingles. La model card no proporciona detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del diseno del tokenizador de audio.

## Capacidades

- Sintesis de voz (text-to-speech) en somali e ingles con pronunciacion clara y ritmo natural.
- Clonacion de voz zero-shot: replica timbre, cadencia y acento a partir de una muestra de referencia de 3 a 12 segundos.
- Funcionamiento con o sin transcripcion del audio de referencia (audio-only cloning).
- Generacion de audio nativo a 48 kHz estereo (2 canales).
- Inferencia en tiempo real en CPU multinucleo estandar, sin requerir GPU.
- Control de generacion mediante parametros de temperatura (temperature y fine_temperature).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio de entrada mas alla de la referencia para clonacion.

## Casos de uso

- Locucion para contenidos en somali: el modelo permite generar narraciones en un idioma con escasa cobertura TTS comercial, util para medios locales, ONG y organismos publicos que necesitan contenido accesible en somali.
- Clonacion de voz para audiolibros y podcast: a partir de una muestra corta del locutor se puede replicar su timbre para generar horas de audio sin regrabar, manteniendo coherencia de voz entre capitulos.
- Asistentes de voz embebidos en CPU: gracias a su tamano de 117M y a la inferencia mas rapida que tiempo real en CPU, puede desplegarse en dispositivos de borde, quioscos o sistemas sin GPU dedicada.
- Accesibilidad y lectura de pantalla: integracion en lectores de pantalla o interfaces de accesibilidad para usuarios somali e ingleses, con voz personalizada mediante clonacion.
- Prototipado rapido de productos de voz: al ser Apache-2.0 y ligero, sirve para validar flujos de TTS bilingues antes de escalar a modelos mayores, con coste computacional minimo.
- Generacion de doblaje y subtitulado automatizado: combinado con pipelines de traduccion, permite producir pistas de audio en ingles o somali a partir de texto traducido, con la voz del hablante original clonada.
- Educacion y aprendizaje de idiomas: sintesis de frases en somali e ingles con voces de referencia para materiales didacticos y ejercicios de pronunciacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo (117M parametros) ocupa aproximadamente 0,5 GB en precision FP32 y en torno a 0,25 GB en FP16/BF16; puede ejecutarse integramente en CPU sin GPU.
- GPU recomendadas: no requiere GPU; en caso de usarse, cualquier GPU con al menos 2 GB de memoria (GTX 1650, RTX 3050, etc.) es suficiente. Para mayor throughput, A100 o H100 no aportan ventaja significativa dado el tamano.
- Cabe en cualquier GPU de consumo actual e incluso en sistemas integrados; el diseno esta pensado para CPU multinucleo.
- Opciones de despliegue: carga via transformers con trust_remote_code=True; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al tratarse de un modelo TTS con codigo personalizado, el despliegue estandar es mediante el script de inferencia del autor.
- Latencia y throughput: la model card afirma generacion mas rapida que tiempo real en CPU multinucleo estandar, aunque no se proporcionan cifras concretas de latencia ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MOSS-TTS-Nano-100M-SO-EN | ~117M | no disponible | so, en | Apache-2.0 | Fine-tuning bilingue, clonacion zero-shot, CPU-friendly |
| OpenMOSS-Team/MOSS-TTS-Nano-100M (base) | ~100M | no disponible | no disponible en la informacion | no disponible en la informacion | Modelo base del que deriva; sin fine-tuning especifico de somali |
| Alternativas TTS multilingues de gran tamano (p. ej. modelos tipo XTTS/IndicTTS) | cientos de millones a miles de millones | no disponible | multiples | variable | Mayor huella y requisitos de GPU; no se dispone de datos verificados en esta ficha |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos del modelo base y de terceros no se detallan en la model card.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de pruebas independientes de calidad.
- No se publican benchmarks ni evaluaciones subjetivas (MOS) de naturalidad o inteligibilidad; el rendimiento real en somali e ingles no esta cuantificado.
- Riesgo de alucinacion acustica y artefactos en la sintesis, especialmente en textos largos, dominios especializados o pronunciaciones no vistas durante el fine-tuning.
- Cobertura limitada a dos idiomas (so, en); no soporta otros idiomas ni cambio de codigo mas alla de esos dos.
- La clonacion de voz plantea riesgos de suplantacion de identidad y uso indebido; es responsabilidad del desplegador aplicar consentimiento y controles.
- Requiere trust_remote_code=True y codigo personalizado (custom_code), lo que implica ejecutar codigo del repositorio y revisar su procedencia antes de usarlo en produccion.
- No se documentan sesgos demograficos ni de acento; al ser un fine-tuning sobre un modelo base con datos no descritos, los sesgos heredados son desconocidos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y posibles dependencias deben verificarse por separado.
- Sin informacion sobre longitud maxima de texto de entrada ni sobre estabilidad en generaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayeeyokoris/MOSS-TTS-Nano-100M-SO-EN
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M
- Paper (arXiv): https://arxiv.org/abs/2603.18090
- Repositorio GitHub de MOSS-TTS-Nano: https://github.com/OpenMOSS/MOSS-TTS-Nano
