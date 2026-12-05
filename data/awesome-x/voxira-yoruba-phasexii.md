# Awesome-x/voxira-yoruba-phaseXII

## Resumen

Voxira Yorùbá Phase XII es un modelo de reconocimiento automático del habla (ASR) especializado en yoruba e inglés nigeriano, incluyendo cambio de código (code-switching) entre ambos idiomas. Lo desarrolla Awesome-x, un autor individual que publica bajo el paraguas del proyecto Voxira, y se distribuye en Hugging Face con licencia Apache 2.0. El modelo parte de facebook/wav2vec2-large-xlsr-53 y se ha afinado durante 10 épocas para producir pesos acústicos nuevos, acompañados de un modelo de lenguaje KenLM de 4-gramas reconstruido y un paquete de decodificación con pyctcdecode.

El problema que aborda es la transcripción de habla real bilingüe en un contexto de bajos recursos: el yoruba dispone de pocos corpus etiquetados y el habla cotidiana mezcla yoruba e inglés nigeriano dentro de la misma frase. El modelo resuelve esto con un vocabulario de salida de 47 filas que incorpora las letras Q, X y Z, ausentes en versiones anteriores, y con un KenLM entrenado sobre un corpus equilibrado al 40/30/30 entre yoruba, inglés y segmentos con cambio de código.

La relevancia actual radica en que es un release candidate con resultados declarados por el autor y verificación independiente pendiente. Su punto fuerte técnico es el pipeline de decodificación: exige una fusión de la probabilidad de blank repartida entre las filas 0 y 46, de modo que el `processor.batch_decode` estándar no funciona. Con decodificación greedy y fusión de blank alcanza un 26,70 % de WER en el conjunto de validación de 49 clips, que baja al 19,76 % al aplicar el KenLM con los ajustes por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder de autoatención), fine-tune de facebook/wav2vec2-large-xlsr-53 |
| Parametros totales | 315.486.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico; ventana dependiente del chunking de audio) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo) |
| Idiomas soportados | yoruba (yo), inglés nigeriano (en), con cambio de código yo-en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 2,6 GB |
| Vocabulario de salida | 47 filas (46 entradas en vocab.json + pad en fila 46) |
| Modelo de lenguaje | KenLM 4-gramas, phaseXII_40_30_30_prune.bin, 10,83 MB, prune 0 1 1 2 |
| Lista de unigramas | 50.259 palabras |
| Decodificador | pyctcdecode con fusión de blank (filas 0 y 46) |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2 large, es decir, un extractor de características convolucional seguido de un encoder transformer con atención, afinado desde facebook/wav2vec2-large-xlsr-53, un checkpoint multilingüe preentrenado sobre 53 idiomas. El fine-tune consta de 10 épocas y produce el checkpoint-2950. La cabeza CTC emite 47 filas: 46 entradas de vocabulario más una fila de padding, con las letras Q, X y Z añadidas respecto a fases anteriores. La innovación operativa es que la probabilidad de blank se reparte entre las filas 0 y 46, lo que obliga a una fusión explícita antes de decodificar; sin ella, el `processor.batch_decode` convencional no funciona.

El modelo de lenguaje se reconstruyó por completo para esta fase: un KenLM de 4-gramas podado (`--prune 0 1 1 2`) entrenado sobre 141.476 líneas equilibradas al 40 % yoruba, 30 % inglés y 30 % cambio de código, con eliminación de texto repetitivo y límite de 100 aperturas plantilla por prefijo. Se acompaña de una lista de unigramas de 50.259 palabras y de parámetros alpha/beta almacenados en attrs.json (0,25/0,5 por defecto, con 0,30/0,50 también evaluados). No se documenta en la información disponible el uso de RLHF ni de DPO, algo esperable en un modelo ASR.

## Capacidades

- Transcripción de voz a texto en yoruba e inglés nigeriano, incluyendo frases con cambio de código dentro del mismo enunciado.
- Decodificación CTC con fusión de blank y corrección mediante KenLM de 4-gramas, con reducción de errores de hasta el 31,3 % respecto a la decodificación greedy.
- Manejo de un vocabulario ampliado que cubre las letras Q, X y Z, presentes en préstamos y nombres propios del inglés nigeriano.
- Integración con pyctcdecode para combinar la salida acústica con el modelo de lenguaje durante la búsqueda.
- Procesamiento de audio de estudio y de conversación, con evaluación separada sobre tomas limpias y tomas abortadas o cortadas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acústico.
- No dispone de modo thinking, visión ni audio generativo; su única modalidad de entrada es audio y la de salida, texto.

## Casos de uso

- Transcripción de reuniones y entrevistas bilingües: el modelo está entrenado sobre un corpus 40/30/30 que incluye segmentos con cambio de código, por lo que puede transcribir conversaciones donde los hablantes alternan yoruba e inglés sin segmentar manualmente por idioma.
- Subtitulado de contenido audiovisual nigeriano: con 315 millones de parámetros y un repo de 2,6 GB, se puede desplegar en una GPU consumer para generar subtítulos de vídeos de YouTube o televisión en yoruba e inglés nigeriano, aplicando el KenLM para reducir el WER del 26,70 % al 19,76 %.
- Atención al cliente en centros de llamadas: la lista de unigramas de 50.259 palabras y el KenLM equilibrado hacia texto conversacional y bancario permiten transcribir llamadas de soporte donde el cliente mezcla idiomas, con la decodificación KenLM como paso obligatorio para obtener una calidad aceptable.
- Archivado y búsqueda de material oral: digitalización de archivos de audio en yoruba para indexación y búsqueda textual, usando la salida del decodificador con fusión de blank como paso previo a la corrección con el modelo de lenguaje.
- Investigación en lingüística de bajos recursos: el modelo sirve como línea base reproducible para estudiar el cambio de código yo-en, ya que el autor publica eval_results.json y documenta la composición exacta del corpus del KenLM.
- Prototipado de asistentes de voz locales: al ser Apache 2.0 y caber en una GPU de consumo, se puede integrar en un pipeline de voz a texto sobre hardware modesto antes de conectar un LLM para la respuesta.
- Evaluación comparativa de decodificadores: el paquete incluye configuraciones greedy y KenLM con distintos alpha/beta, lo que permite reproducir la comparativa de decodificación documentada en la model card.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto held-out Voxira AR_Audios. Los 44 clips limpios son un subconjunto de los 49 válidos, por lo que las dos tablas no son independientes.

| Conjunto | Decodificador | Errores / palabras | WER | IC 95 % (naive) |
|---|---|---|---|---|
| 49 clips válidos (749 palabras) | Greedy CTC con fusión de blank, sin LM | no disponible | 26,70 % | no disponible |
| 49 clips válidos (749 palabras) | KenLM, lista de 66.184 palabras, alpha=0,30 beta=0,50 | no disponible | 19,76 % | no disponible |
| 44 tomas limpias (664 palabras) | Greedy CTC con fusión de blank, sin LM | 179 / 664 | 26,96 % | 23,7–30,5 % |
| 44 tomas limpias (664 palabras) | KenLM, lista de 66.184 palabras, alpha=0,30 beta=0,50 | 128 / 664 | 19,28 % | 16,5–22,5 % |
| 44 tomas limpias (664 palabras) | KenLM, lista de 66.184 palabras, alpha=0,25 beta=0,50 | 125 / 664 | 18,83 % | 16,0–22,0 % |
| 44 tomas limpias (664 palabras) | KenLM, lista expandida, alpha=0,30 beta=0,50 | 125 / 664 | 18,83 % | 16,0–22,0 % |
| 44 tomas limpias (664 palabras) | KenLM, lista expandida, alpha=0,25 beta=0,50 (configuración enviada) | 123 / 664 | 18,52 % | 15,8–21,7 % |

La reducción relativa de errores del KenLM frente a greedy va del 28,5 % al 31,3 % según la configuración. El propio autor advierte que la cifra de 18,52 % procede de ajustar la lista de palabras y los parámetros sobre el mismo conjunto de evaluación, por lo que la cifra más honesta es la de 19,76 % con ajustes por defecto.

## Requisitos de hardware

- VRAM estimada: en fp32, los 315 millones de parámetros ocupan aproximadamente 1,26 GB de pesos; en fp16, unos 0,63 GB. Con activaciones y buffers de decodificación, el consumo realista se sitúa entre 2 y 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para inferencia; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes de audio largo, una A10G o L4 resulta adecuada.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y tarjetas equivalentes con 8 GB o más.
- Opciones de despliegue: transformers con pipeline de ASR, pyctcdecode para la decodificación con KenLM, y servidores compatibles con endpoints (el tag endpoints_compatible está presente). No se documenta soporte nativo de vLLM ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxira Yorùbá Phase XII | 315.486.895 | yo, en (code-switching) | ASR, ventana no especificada | Apache 2.0 | Hugging Face, 153 descargas |
| facebook/wav2vec2-large-xlsr-53 | ~317 millones | 53 idiomas (incluye yo y en) | ASR multilingüe | Apache 2.0 | Hugging Face |
| Whisper large-v3 | ~1.550 millones | multilingüe amplio | ASR multilingüe | MIT | Hugging Face, ampliamente desplegado |
| MMS (facebook/mms-1b-all) | ~1.000 millones | más de 1.100 idiomas | ASR multilingüe | CC-BY-NC 4.0 | Hugging Face |

El modelo se posiciona como un especialista de nicho frente a los modelos multilingües generalistas: ofrece un WER declarado del 19,76 % sobre su propio conjunto de validación en yoruba e inglés nigeriano con cambio de código, pero no se han publicado comparaciones directas con Whisper o MMS en la información disponible, por lo que no es posible establecer una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- Estado de release candidate: la verificación independiente en held-out está pendiente y los números proceden de un único corpus de grabaciones de estudio leídas; no son una estimación de generalización.
- El conjunto de evaluación es pequeño: 49 clips válidos y 749 palabras, con intervalos de confianza amplios (por ejemplo, 15,8–21,7 % para la configuración enviada).
- Las cifras de 18,52 % y 18,83 % se obtuvieron ajustando la lista de palabras y los parámetros sobre el mismo conjunto de evaluación, lo que introduce sesgo de selección; la cifra honesta es la de 19,76 % con ajustes por defecto.
- La decodificación exige una fusión de blank entre las filas 0 y 46; el `processor.batch_decode` estándar no funciona y produce resultados incorrectos si se usa sin adaptación.
- Riesgo de alucinación y de errores en nombres propios, préstamos y términos técnicos, especialmente con el vocabulario ampliado Q/X/Z.
- Sesgos potenciales derivados del corpus de entrenamiento: grabaciones de estudio y texto bancario/conversacional sobrerrepresentado, lo que puede degradar el rendimiento en audio ruidoso o de dominio distinto.
- Cobertura limitada a yoruba e inglés nigeriano; no se debe esperar un comportamiento correcto en otros idiomas ni en variedades del inglés distintas de la nigeriana.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la verificación de los resultados.
- El modelo base (wav2vec2-large-xlsr-53) arrastra los sesgos de su preentrenamiento multilingüe, no documentados en esta ficha.
- No se documenta el uso de RLHF ni de técnicas de alineación, algo poco relevante para ASR pero que implica ausencia de control sobre sesgos de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Awesome-x/voxira-yoruba-phaseXII
- Resultados de evaluación declarados: https://huggingface.co/Awesome-x/voxira-yoruba-phaseXII/blob/main/eval_results.json
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Dataset de referencia: https://huggingface.co/datasets/google/fleurs
- Repositorio de pyctcdecode: https://github.com/kensho-technologies/pyctcdecode
- KenLM: https://github.com/kpu/kenlm
