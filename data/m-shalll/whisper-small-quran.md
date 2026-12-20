# m-shalll/whisper-small-quran

## Resumen

whisper-small-quran es un ajuste fino de openai/whisper-small (244 M de parametros) desarrollado por el usuario m-shalll para transcribir recitacion del Coran en arabe con diacriticos completos (harakat). El objetivo es permitir la verificacion palabra por palabra y vocal por vocal de una recitacion, algo que los modelos Whisper genericos no resuelven bien porque su salida en arabe suele omitir las marcas vocalicas.

El modelo se entrena sobre un subconjunto de aproximadamente 30 horas del split de entrenamiento del dataset tarteel-ai/everyayah, con clips de hasta 30 segundos a 16 kHz, y se evalua tanto con recitadores vistos como con tres recitadores reservados. Es relevante porque ofrece una alternativa ligera (apta para CPU) frente a su hermano mayor whisper-large-v3-turbo-quran, que reduce aproximadamente a la mitad la tasa de error pero requiere mas recursos.

La arquitectura es la de Whisper small: un transformer encoder-decoder con 244 M de parametros y ventana de audio de 30 segundos. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 241.734.912 (244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por chunk (chunk_length_s=30) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder disenado para reconocimiento automatico del habla, y se ajusta de extremo a extremo para la tarea de transcripcion de recitacion coranica con diacriticos. El entrenamiento utiliza un subconjunto aleatorio de unas 30 horas del split de entrenamiento de EveryAyah (clips de 30 s o menos, 16 kHz), aproximadamente 6.800 clips tras eliminar tres recitadores reservados (Husary, Yasser ad-Dussary y Abdul Basit). La validacion emplea unas 2 horas del split de validacion sin esos recitadores, y el texto objetivo son los versiculos diacritizados del propio dataset.

El ajuste se realiza durante 3 epocas (1.275 pasos de optimizador) con batch 16, AdamW, tasa de aprendizaje 1e-5 con 300 pasos de warmup y decaimiento lineal, precision mixta fp16, gradient clipping y perdida de entropia cruzada. Se aplica aumento de datos con velocidad 0.9-1.1x, ganancia aleatoria y ruido de fondo entre 10 y 30 dB SNR, ademas de recorte de silencios y normalizacion de sonoridad. El checkpoint final se selecciona por menor WER de validacion (8,3% en el paso 1.250, medido sobre una muestra de 40 batches). El entrenamiento se ejecuto en GPU de Google Colab.

## Capacidades

- Transcripcion de voz a texto en arabe con diacriticos completos (harakat), orientada a recitacion del Coran.
- Reconocimiento de recitadores profesionales en estilo murattal, con audio de estudio o grabaciones historicas.
- Evaluacion de pronunciacion asistida: el repositorio del autor incluye utilidades para comparar la transcripcion con el versiculo esperado y detectar errores de palabra, letra y vocal.
- Confianza por palabra: la probabilidad minima de token dentro de una palabra actua como senal de aviso (las palabras con confianza inferior a 0,3 son incorrectas en el 82% de los casos).
- Alternativas top-3 por palabra mediante las utilidades del repositorio.
- No soporta tool calling, agentes, vision, audio de entrada mas alla de la transcripcion ni modo de razonamiento.
- Capacidad multilingue limitada: solo arabe.

## Casos de uso

- Correccion de recitacion en aplicaciones educativas: el modelo transcribe la recitacion con diacriticos y el sistema compara la salida con el versiculo esperado para senalar errores de vocal o letra, usando la confianza por palabra como filtro para reducir falsos positivos.
- Evaluacion automatica en plataformas de memorizacion del Coran: permite generar una transcripcion alineada con el texto esperado y ofrecer al estudiante o al profesor una lista de posibles fallos, que el docente confirma.
- Indexacion y busqueda de audio coranico: al transcribir grabaciones de recitadores se puede etiquetar cada clip con el versiculo correspondiente y habilitar busqueda por texto sobre un archivo de audio.
- Generacion de subtitulos diacritizados para videos de recitacion: el modelo produce texto con harakat, adecuado para subtitulado en arabe con vocalizacion completa.
- Despliegue en entornos con recursos limitados: al tener 244 M de parametros y caber en CPU, es adecuado para demos, prototipos o servicios con presupuesto de computo bajo donde no es viable un modelo grande.
- Investigacion en ASR de arabe clasico: sirve como linea base reproducible para experimentos de ajuste fino, aumento de datos o evaluacion de errores de pronunciacion en el dominio coranico.
- Verificacion de grabaciones historicas: el modelo maneja grabaciones de recitadores clasicos (por ejemplo, Husary o Yasser ad-Dussary con WER de 4,6% y 6,5% respectivamente), util para digitalizar archivos antiguos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset tarteel-ai/everyayah. Las metricas sin diacriticos se calculan tras normalizar (eliminar diacriticos, tatweel, marcas de anotacion coranica y numeros de versiculo; unificar formas de alef, ya y ta marbuta). "WER diac." conserva las harakat. Decodificacion greedy salvo indicacion.

| Conjunto de prueba | Versiculos | WER | CER | WER diac. | CER diac. |
|---|---|---|---|---|---|
| Recitadores vistos (test split de EveryAyah, 9 recitadores) | 459 | 11,2% | 5,1% | 12,6% | 4,1% |
| Recitadores vistos, beam search 5 | 459 | 10,7% | 4,8% | 12,1% | 3,9% |
| Recitadores no vistos (3 recitadores reservados) | 1000 | 9,7% | 2,6% | 11,5% | 2,5% |
| Recitadores vistos, versiculo esperado como prompt | 459 | 2,3% | 1,2% | 2,5% | 1,2% |

La fila con prompt no es comparable con las demas: el prompt contiene la respuesta, lo que reduce el WER pero puede hacer que el modelo "oiga" el texto esperado aunque el recitador se equivoque.

WER por recitador (greedy). Vistos: Abdullah Basfar 2,3%, Ali Hajjaj Alsuesy 4,3%, Yaser Salamah 4,2%, Abu Bakr ash-Shaatree 5,1%, Muhsin al-Qasim 6,5%, Muhammad Abdulkareem 10,1%, Hani Rifai 13,3%, Abdulsamad 20,4%, Menshawi 41,7%. No vistos: Husary 4,6%, Yasser ad-Dussary 6,5%, Abdul Basit 19,1%. La dispersion se debe en gran medida a la calidad de grabacion y al estilo: las grabaciones de Menshawi tienen decadas y ruido, y Abdul Basit y Abdulsamad recitan con un estilo lento y muy ornamentado.

Confianza por palabra (conjunto de prueba de recitadores vistos):

| Confianza de palabra | Palabras | Realmente incorrectas |
|---|---|---|
| < 0,3 | 28 | 82% |
| 0,3-0,5 | 158 | 75% |
| 0,5-0,7 | 315 | 52% |
| 0,7-0,9 | 399 | 28% |
| >= 0,9 | 3379 | 1,9% |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp32 y menos de 0,5 GB en fp16 para los pesos; con activaciones y overhead de transformers, el consumo tipico es de 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque no las aprovecha.
- Cabe en CPU: el autor indica explicitamente que el modelo es lo bastante pequeno para un host CPU gratuito.
- Opciones de despliegue: pipeline de transformers (ejemplo oficial con chunk_length_s=30), servidores compatibles con la libreria transformers; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| m-shalll/whisper-small-quran | 244 M | ventana de audio de 30 s | WER 9,7-11,2% (sin diacriticos) en EveryAyah | Apache 2.0 | Hugging Face, transformers |
| openai/whisper-small | 244 M | ventana de audio de 30 s | no disponible en la informacion (modelo base, sin ajuste coranico) | Apache 2.0 | Hugging Face, transformers |
| m-shalll/whisper-large-v3-turbo-quran | no disponible | no disponible | el autor indica que reduce aproximadamente a la mitad la tasa de error | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo recitadores profesionales: todo el audio de entrenamiento y prueba son hombres adultos profesionales en estilo murattal, en su mayoria grabaciones de estudio. No se ha medido la precision con aprendices, ninos, mujeres, microfonos de telefono ni salas ruidosas.
- Solapamiento de versiculos: todos los recitadores recitan el mismo Coran, por lo que los versiculos de prueba tambien aparecen en entrenamiento (dichos por otros recitadores). El modelo ha memorizado parcialmente el texto, lo que ayuda a transcribir pero hace que las puntuaciones sean optimistas para habla que se aparta del texto.
- Es un modelo de transcripcion, no un juez: escribe lo que oye, y una discrepancia con el versiculo esperado puede ser un error del recitador o del modelo. Debe usarse la confianza por palabra y tratar las alertas como sugerencias para que un profesor las confirme.
- No evalua reglas de tajweed como la longitud del madd o la ghunnah.
- Los clips de mas de 30 segundos requieren troceado (chunking); la informacion disponible se corta en ese punto de la model card.
- Riesgo de alucinacion tipico de Whisper: al estar entrenado sobre un corpus cerrado de versiculos, puede sesgar la salida hacia el texto conocido cuando la recitacion se desvia.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Sesgos de dominio: el rendimiento varia mucho segun el recitador (WER desde 2,3% hasta 41,7% en el conjunto de recitadores vistos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-shalll/whisper-small-quran
- Modelo base: https://huggingface.co/openai/whisper-small
- Modelo hermano: https://huggingface.co/m-shalll/whisper-large-v3-turbo-quran
- Repositorio de codigo, evaluacion y demo: https://github.com/m-shalll/Quran-Recitation-ASR
- Dataset: https://huggingface.co/datasets/tarteel-ai/everyayah
- Paper de referencia: https://doi.org/10.34088/kojose.1867692
- Paper de Whisper (arxiv): https://arxiv.org/abs/2212.04356
