# AfriSpeech/afri-decisions-d1-600m

## Resumen

AfriSpeech/afri-decisions-d1-600m es un modelo de clasificacion de audio (decision model) desarrollado por AfriSpeech como fine-tuning de LiquidAI/d1-Omni-600M. No genera texto: dado un clip de audio de 2 a 15 segundos, lee una posicion fija `<|mask|>` por pregunta y devuelve una probabilidad por cada opcion. Responde a cuatro preguntas integradas en el esquema de entrenamiento: idioma (73 clases), sentimiento (positivo/negativo), acto de habla (pregunta/afirmacion) y contenido nocivo (harmful/not_harmful).

El modelo cuenta con 587 millones de parametros y se ha entrenado sobre el dataset AfriSpeech/afri-decisions (123.377 clips, 73 idiomas africanos y relacionados). Su relevancia radica en cubrir tareas de comprension de audio en un conjunto amplio de idiomas africanos con un modelo compacto (1,2 GB de repo) y con mejoras sustanciales frente al modelo base: la precision global pasa del 65,5 % al 86,0 % en 800 decisiones sobre 200 clips reservados.

El fine-tuning se realizo con LoRA (r=16, alpha=32, dropout 0,05) excluyendo la torre de vision, manteniendo solo un 1,22 % de parametros entrenables. La licencia es LFM Open License 1.0, derivada del modelo base, y el dataset de entrenamiento es CC BY-NC-4.0, por lo que el uso previsto es no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | d1_omni (modelo base LiquidAI/d1-Omni-600M, fine-tuning LoRA) |
| Parametros totales | 587.161.089 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de 2 a 15 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16 en el ejemplo de inferencia) |
| Idiomas soportados | 73 idiomas africanos y relacionados (segun el dataset de entrenamiento) |
| Licencia | LFM Open License 1.0 (lfm1.0), con dataset CC BY-NC-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura d1_omni de LiquidAI/d1-Omni-600M, un modelo multimodal de 587 millones de parametros con torre de vision y capacidad de audio. En este fine-tuning la torre de vision se excluye del entrenamiento, de modo que el modelo resultante opera exclusivamente sobre audio. La tarea se formula como clasificacion por opciones: para cada pregunta, el modelo lee una posicion fija `<|mask|>` y emite una probabilidad por opcion, sin generacion de texto libre.

El entrenamiento se realizo con LoRA SFT (estilo LFM-cookbook), learning rate 2e-4, precision bf16 y batch de 8 clips x 4 preguntas. Se aplico early stopping en la epoca 0, en el paso 11.000, siendo el mejor checkpoint el paso 8.000 (val 0,3517). El fine-tuning completo midio igual de bien que LoRA, pero se opto por LoRA al mantener solo el 1,22 % de parametros entrenables. El dataset de entrenamiento contiene 123.377 clips en 73 idiomas, con fuentes de audio de AfriSpeech/african-corpus-jw y google/fleurs. Durante el entrenamiento el orden de las opciones se baraja por ejemplo; en inferencia se pueden pasar en cualquier orden y leer las probabilidades por opcion.

## Capacidades

- Clasificacion de idioma entre 73 clases africanas y relacionadas.
- Clasificacion de sentimiento binaria (positive / negative).
- Clasificacion de acto de habla (question / statement).
- Deteccion de contenido nocivo (harmful / not_harmful).
- Procesamiento de clips de audio de 2 a 15 segundos.
- Salida de probabilidades por opcion (decision model), no generacion de texto.
- Soporte multilingue restringido a los 73 idiomas del dataset.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No soporta vision ni generacion de audio (la torre de vision queda excluida del fine-tuning).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de audio en plataformas comunitarias: el modelo clasifica clips de 2 a 15 segundos como harmful o not_harmful con una precision del 99,5 % en la evaluacion, lo que permite filtrar contenido problematico en 73 idiomas africanos sin depender de transcripcion previa.
- Enrutamiento multilingue en centros de atencion: la clasificacion de idioma (81,0 % de acierto en 73 clases) permite dirigir cada llamada o mensaje de voz al agente o cola adecuada, incluso cuando el usuario mezcla idiomas o habla variantes poco representadas.
- Analisis de sentimiento en encuestas de voz: con un 92,0 % de acierto en sentimiento, el modelo puede procesar respuestas abiertas grabadas en estudios de campo y agregar la polaridad sin necesidad de transcripcion ni modelos de lenguaje adicionales.
- Deteccion de preguntas frente a afirmaciones en asistencia por voz: la clasificacion de acto de habla (71,5 %) permite decidir si un turno de audio requiere respuesta o solo registro, reduciendo costes de generacion en pipelines de atencion automatica.
- Investigacion linguistica y sociolinguistica: el modelo facilita el etiquetado masivo de corpus de audio en 73 idiomas para estudios de variacion, actitud y actos comunicativos, con un coste computacional bajo (587 millones de parametros).
- Control de calidad en datasets de voz: al combinar las cuatro tareas en una sola pasada, se puede auditar un lote de clips para detectar etiquetas de idioma erroneas, sentimiento mal anotado o contenido sensible antes de publicar un corpus.
- Filtrado previo en pipelines de ASR: clasificar idioma y acto de habla antes de invocar un sistema de reconocimiento permite seleccionar el modelo acustico correcto y descartar clips no relevantes, ahorrando recursos en despliegues con muchos idiomas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 clips reservados (800 decisiones):

| Tarea | d1-Omni-600M base | Este modelo |
|---|---|---|
| Global | 65,5 % | 86,0 % |
| Idioma (73 clases) | 35,0 % | 81,0 % |
| Sentimiento | 92,0 % | 92,0 % |
| Acto de habla | 35,5 % | 71,5 % |
| Contenido nocivo | 99,5 % | 99,5 % |

Validacion adicional sobre 1.000 clips nuevos (4.000 decisiones): entropia cruzada 0,324 y precision 86,8 % en el mejor checkpoint, frente a 0,324 y 86,6 % en el checkpoint final. La model card indica que ambos son equivalentes en la practica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 587 millones de parametros en bf16 el peso ronda 1,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente en bf16 o fp16.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `dtype=torch.bfloat16`; el repositorio de GitHub incluye `inference.py` para ejecucion directa sobre un fichero WAV. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriSpeech/afri-decisions-d1-600m | 587 M | audio 2-15 s | 86,0 % global (4 tareas) | LFM 1.0 + dataset CC BY-NC-4.0 | Hugging Face, transformers |
| LiquidAI/d1-Omni-600M (base) | 587 M | audio + vision | 65,5 % global en las mismas tareas | LFM 1.0 | Hugging Face |
| Alternativas especificas de clasificacion de audio en idiomas africanos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base LiquidAI/d1-Omni-600M, del que hereda arquitectura y tamano: el fine-tuning mejora el rendimiento global en 20,5 puntos y multiplica por mas de dos el acierto en idioma y acto de habla. No se han identificado en la informacion disponible otros modelos comparables de clasificacion de audio multilingue para idiomas africanos.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades por opcion para las cuatro preguntas fijas del esquema de entrenamiento. No admite preguntas nuevas sin reentrenamiento.
- La entrada esta limitada a clips de audio de 2 a 15 segundos; clips mas cortos o mas largos pueden degradar el rendimiento.
- El acierto en acto de habla (71,5 %) y en idioma (81,0 %) deja margen de error considerable para decisiones automatizadas sensibles.
- Riesgo de sesgo derivado del dataset de entrenamiento (73 idiomas africanos y relacionados, fuentes AfriSpeech/african-corpus-jw y google/fleurs); el rendimiento puede variar entre idiomas y variedades dialectales.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de clasificacion erronea con alta confianza en clips ruidosos o con codigo mezclado.
- Restriccion de licencia: LFM Open License 1.0 sobre el modelo base y dataset CC BY-NC-4.0, por lo que el uso comercial no esta permitido sin autorizacion; deben mantenerse las atribuciones de ambas licencias.
- El contrato de inferencia exige pasar `"{}"` como estado de audio vacio, tal como se uso en entrenamiento; no respetarlo puede alterar las salidas.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub, con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfriSpeech/afri-decisions-d1-600m
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-600M
- Dataset de entrenamiento: https://huggingface.co/datasets/AfriSpeech/afri-decisions
- Repositorio de codigo (entrenamiento, dataset builder e inferencia): https://github.com/AfriSpeech/afri-decisions
- Fuente de audio: AfriSpeech/african-corpus-jw y google/fleurs (enlazados desde la model card)
