# dianavdavidson/whisper-medium_mucs_62901_ratio_alldata_lr_1e-4_lgid_None_hinglish_mixed_scripts_FT

## Resumen

Whisper-medium_mucs_62901_ratio_alldata_lr_1e-4_lgid_None_hinglish_mixed_scripts_FT es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-medium, publicado por el usuario dianavdavidson en Hugging Face. El objetivo declarado por el nombre del repositorio es adaptar Whisper al reconocimiento de habla hinglish (mezcla de hindi e ingles) con escrituras mixtas, un escenario especialmente problematico para los modelos ASR multilingues genericos porque la misma frase puede transcribirse en alfabeto latino, devanagari o una combinacion de ambos.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper-medium, con 763.857.920 parametros totales y los mismos mecanismos de atencion y decodificacion autoregresiva del modelo base. Se ha entrenado con el Trainer de Hugging Face y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada pero concreta: cubre un nicho linguistico (ASR hinglish con code-switching y script mixing) poco atendido por los modelos ASR generalistas, y lo hace sobre una base ampliamente soportada por el ecosistema transformers. No obstante, el rendimiento declarado (WER global del 27,96 % en el conjunto de evaluacion) indica que se trata de un modelo experimental de investigacion mas que de un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite conversion externa a GGUF/INT8) |
| Idiomas soportados | no disponibles (entrenado para hinglish segun el nombre del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-medium, un transformer encoder-decoder con atencion completa que procesa espectrogramas Mel de 30 segundos y genera transcripciones de forma autoregresiva con tokens de control de idioma y tarea. El ajuste fino mantiene intacta la arquitectura y modifica unicamente los pesos mediante entrenamiento supervisado sobre un dataset no documentado en la model card (el autor indica "unknown dataset" y deja la descripcion como "more information needed").

Los hiperparametros de entrenamiento si estan documentados: learning rate de 1e-4, batch total de 32 (16 por dispositivo con 2 pasos de acumulacion de gradiente), optimizador AdamW fused con betas (0.9, 0.999), scheduler constant_with_warmup con 500 pasos de calentamiento, semilla 42 y 100 epocas planificadas. El registro de entrenamiento muestra 21 epocas completadas (32.907 pasos). La perdida de entrenamiento desciende de 0.6292 a 0.0329, mientras que la perdida de validacion toca minimo en la epoca 2 (0.3380) y se estabiliza alrededor de 0.48-0.50 en las ultimas epocas, lo que evidencia un sobreajuste progresivo al dataset de entrenamiento. El mejor WER global registrado es 27.9581 en la epoca 18.

## Capacidades

- Reconocimiento automatico del habla (ASR) para audio en hinglish con mezcla de escrituras (latina y devanagari).
- Transcripcion de audio de hasta 30 segundos por segmento, con la posibilidad de encadenar segmentos para audios mas largos mediante el pipeline de transformers.
- Deteccion y fijacion de idioma mediante los tokens de control heredados de Whisper (aunque el ajuste se ha orientado a un unico perfil linguistico).
- Traduccion de voz a texto en ingles heredada del modelo base (no validada tras el ajuste fino).
- Integracion directa con la pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido: es un modelo puramente ASR.
- No soporta vision ni audio multimodal mas alla de la entrada de audio.

## Casos de uso

- Transcripcion de reuniones y llamadas con code-switching hindi-ingles: el ajuste especifico permite manejar intercambios de idioma dentro de la misma frase, frecuentes en equipos tecnicos de India, donde Whisper generico tiende a normalizar todo a un unico idioma.
- Subtitulado de contenido audiovisual para plataformas de streaming orientadas al publico indio: el modelo puede generar subtitulos que preservan la mezcla de escrituras original, algo que los sistemas generalistas suelen perder.
- Analisis de conversaciones de atencion al cliente en centros de soporte de India: transcripcion de grabaciones para mineria de datos, control de calidad y deteccion de intenciones en un unico paso.
- Investigacion linguistica sobre code-switching: generacion de transcripciones anotadas para corpus de hinglish con fines academicos, dado que el modelo se distribuye con licencia permisiva.
- Prototipado de asistentes de voz para el mercado indio: base para pipelines de ASR + NLU en pruebas de concepto, con la ventaja de que el modelo base y el ajuste son reproducibles y auditables.
- Evaluacion comparativa de tecnicas de fine-tuning ASR: el repositorio documenta hiperparametros y curva de entrenamiento, lo que lo hace util como referencia en experimentos de adaptacion de dominio.
- Transcripcion de podcasts y entrevistas con hablantes bilingues: util para indexacion y busqueda semantica de contenido en hindi-ingles, aunque el WER actual exige revision humana.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un modelo ASR), pero si declara metricas de evaluacion del ajuste fino:

| Metrica | Valor |
|---|---|
| Loss de evaluacion | 0.5005 |
| WER global | 27.9581 |
| Mejor WER durante el entrenamiento | 27.9581 (epoca 18) |
| Perdida de entrenamiento final | 0.0329 (epoca 21) |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6 GB de pesos (763 M parametros) mas overhead de activaciones y cache de atencion, en torno a 2-3 GB en total.
- VRAM estimada en fp32: unos 3,1 GB de pesos, en torno a 4-5 GB con activaciones.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060 (12 GB), RTX 4060, RTX 4090. Para lotes grandes o despliegue concurrente, A100 o H100.
- Cabe holgadamente en GPU consumer: si, incluso en tarjetas de 4-6 GB con cuantizacion INT8.
- Opciones de despliegue: pipeline de transformers, vLLM (soporte ASR limitado), Faster-Whisper (requiere conversion a CTranslate2), llama.cpp/Ollama (requiere conversion a GGUF, no incluida en el repo), Text Generation Inference (TGI soporta Whisper).
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, Whisper-medium procesa audio en tiempo real o mas rapido en GPU consumer modernas, pero no hay mediciones especificas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | WER declarado | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (whisper-medium FT hinglish) | 763,9 M | 30 s | Apache 2.0 | 27,96 % (evaluacion propia) | Hugging Face, 7 descargas |
| openai/whisper-medium | 763,9 M | 30 s | Apache 2.0 | no disponible en esta ficha | Hugging Face, ampliamente usado |
| openai/whisper-large-v3 | 1.550 M | 30 s | Apache 2.0 | no disponible en esta ficha | Hugging Face, referencia ASR multilingue |
| ai4bharat/indicwhisper | no disponible | 30 s | no disponible | no disponible | Hugging Face, orientado a lenguas indias |

La comparacion directa es limitada: el WER de 27,96 % corresponde a un conjunto de evaluacion propio no descrito, por lo que no es comparable con cifras publicadas de otros modelos sobre benchmarks estandar como Common Voice o FLEURS. Whisper-large-v3 suele superar a whisper-medium en tareas multilingues, pero duplica el coste computacional.

## Limitaciones y advertencias

- WER global del 27,96 %: elevado para produccion; se recomienda revision humana o un modelo de rescoring.
- Sobreajuste evidente: la perdida de validacion se estabiliza en ~0.50 mientras la de entrenamiento cae a 0.03; el modelo puede generalizar mal fuera del dominio de entrenamiento.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el tamano y la procedencia de los datos, lo que impide evaluar sesgos y cobertura.
- Idiomas no declarados formalmente: aunque el nombre indica hinglish, la model card no especifica la lista de idiomas ni el reparto de escrituras.
- Riesgo de alucinacion en ASR: Whisper puede generar texto plausible en segmentos con silencio, ruido o habla no cubierta por el entrenamiento; el ajuste fino no elimina este comportamiento.
- Sesgos desconocidos: sin informacion sobre la demografia de los hablantes del corpus, no es posible caracterizar sesgos de acento, genero o dialecto.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de documentacion del dataset traslada al usuario la responsabilidad de validacion legal y etica.
- Modelo de investigacion con 7 descargas y 0 likes: sin validacion por parte de la comunidad; no se recomienda como dependencia critica en produccion.
- No incluye pesos en GGUF ni CTranslate2: el despliegue eficiente requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dianavdavidson/whisper-medium_mucs_62901_ratio_alldata_lr_1e-4_lgid_None_hinglish_mixed_scripts_FT
- Modelo base: https://huggingface.co/openai/whisper-medium
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- Documentacion del pipeline ASR de transformers: https://huggingface.co/docs/transformers/tasks/asr
