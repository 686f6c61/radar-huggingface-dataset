# Elshaday/mms-1b-all-tigrinya

## Resumen
Elshaday/mms-1b-all-tigrinya es un modelo de reconocimiento automatico del habla (ASR) para tigriña, obtenido mediante ajuste fino completo de facebook/mms-1b-all, el modelo multilingue de Meta basado en Wav2Vec2 con decodificacion CTC. Lo publica el usuario Elshaday en Hugging Face el 28 de diciembre de 2026 y esta orientado a un idioma de bajos recursos, el tigriña (codigo `ti` / `tir`), hablado principalmente en Eritrea y el norte de Etiopia.

El modelo resuelve la transcripcion de audio a texto en tigriña a partir de entradas de audio mono a 16 kHz, reutilizando el adaptador de idioma del MMS-1B-All original. Su relevancia radica en que amplia la cobertura de ASR para una lengua con poca representacion en los corpus de entrenamiento habituales y con escasez de modelos publicos especificos.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face: no hay datos publicados sobre volumen de datos de ajuste, benchmarks ni hiperparametros de entrenamiento, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con CTC (ajuste fino de facebook/mms-1b-all) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el nombre del modelo base indica 1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tigriña (`ti`, codigo de idioma `tir`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Wav2Vec2 con cabecera CTC, heredada de facebook/mms-1b-all, el modelo multilingue de Meta para reconocimiento del habla que combina un codificador convolucional de audio con un transformer y adaptadores por idioma. La model card indica que el ajuste fino es completo (full fine-tuning) sobre el modelo base, con el adaptador de idioma correspondiente al tigriña (`tir`). La frecuencia de muestreo de entrada es de 16 kHz y el modelo se carga con `Wav2Vec2ForCTC` y `AutoProcessor` de Hugging Face Transformers.

No se dispone de informacion sobre el numero de horas de audio de ajuste, la composicion del corpus, el procedimiento de limpieza de etiquetas ni si se aplico alguna tecnica adicional (regularizacion, decodificacion con modelo de lenguaje, especulacion). El unico dato de entrenamiento explicito es el tipo de ajuste: completo, sobre el modelo base MMS-1B-All.

## Capacidades
- Transcripcion de voz a texto en tigriña a partir de audio mono a 16 kHz.
- Salida a nivel de caracteres o subpalabras decodificada con CTC mediante `processor.batch_decode`.
- Integracion directa con la libreria `transformers` (clases `AutoProcessor` y `Wav2Vec2ForCTC`).
- Seleccion del adaptador de idioma mediante el parametro `target_lang="tir"` al cargar el procesador.
- Uso en CPU o GPU con el mismo codigo (se mueve el modelo con `model.to(device)`).
- No se documentan capacidades de traduccion, diarizacion, puntuacion, marcas de tiempo ni deteccion de idioma.

## Casos de uso
- Transcripcion de grabaciones de entrevistas o testimonios en tigriña: el modelo convierte audio de 16 kHz en texto para archivos orales y proyectos de documentacion linguistica, un ambito donde escasean herramientas especificas.
- Subtitulado de contenido audiovisual en tigriña: se procesa la pista de audio extraida a 16 kHz y se obtiene el texto para generar subtitulos, con revision humana posterior por la ausencia de puntuacion.
- Sistemas de atencion ciudadana en Eritrea o comunidades tigriñas: transcripcion de llamadas o mensajes de voz para clasificacion y enrutado en centros de servicio.
- Investigacion en ASR de bajos recursos: el modelo sirve como linea base ajustada para comparar tecnicas de adaptacion (LoRA, adaptadores, decodificacion con LM) sobre MMS-1B-All en tigriña.
- Pipeline de evaluacion de calidad acustica: transcripcion masiva de muestras de audio para detectar segmentos problematicos o audios vacios en corpus de entrenamiento.
- Accesibilidad en aplicaciones de notas de voz: dictado y conversion de voz a texto en aplicaciones moviles o de escritorio para usuarios tigriñohablantes, ejecutando el modelo en servidor o en GPU de gama media.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. El modelo base MMS-1B-All ronda los mil millones de parametros y el repositorio ocupa 3,9 GB en safetensors, por lo que en precision completa (fp32) se situaria en el entorno de 4 GB de pesos; en fp16/bf16 aproximadamente la mitad. Estas cifras son estimaciones basadas en el tamano del repositorio, no datos confirmados por el autor.
- GPU recomendadas: no especificadas. Por tamano, cabria en GPUs consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060, RTX 4060 Ti, RTX 4070) en fp16, y en GPUs de datacenter (A10, L4, A100, H100) para procesamiento por lotes.
- Opciones de despliegue: `transformers` es el unico framework documentado en la model card (Python con PyTorch). No se mencionan vLLM, TGI, llama.cpp ni Ollama, y al ser un modelo de audio con CTC estos ultimos no son la via natural de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Elshaday/mms-1b-all-tigrinya | Wav2Vec2 + CTC | no disponible (base de 1B) | audio a 16 kHz | sin benchmarks publicados | Apache 2.0 | Hugging Face, 7 descargas |
| facebook/mms-1b-all | Wav2Vec2 + CTC multilingue | aprox. 1B (segun nombre del modelo) | audio a 16 kHz | publicado por Meta en el paper MMS | CC-BY-NC 4.0 (segun la ficha original de Meta) | Hugging Face, ampliamente usado |
| Modelos Whisper (p. ej. whisper-small, whisper-large-v3) | Transformer encoder-decoder | 244M a 1,55B segun variante | audio a 16 kHz, ventanas de 30 s | cobertura multilingue amplia pero tigriña no oficial | MIT / Apache 2.0 segun variante | Hugging Face, OpenAI |

La comparativa con otros modelos especificos de ASR en tigriña no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Al ser un ajuste fino sobre MMS-1B-All, hereda los sesgos y limitaciones del modelo base de Meta, incluidos los derivados de los datos de audio multilingues utilizados originalmente.
- Riesgo de alucinacion en CTC: el modelo puede producir transcripciones plausibles pero incorrectas en segmentos de audio ruidosos, con musica o con hablantes no nativos.
- No se documenta soporte de puntuacion ni mayusculas; el texto generado sera probablemente sin normalizar.
- Contexto limitado por la arquitectura: el modelo procesa audio de 16 kHz sin ventana declarada; en audios largos sera necesario trocear y gestionar las fronteras manualmente.
- Ausencia de benchmarks y de datos de entrenamiento imposibilita evaluar la calidad real frente a MMS-1B-All sin adaptar; el modelo tiene 7 descargas y 0 likes, lo que sugiere un uso muy limitado y poca validacion comunitaria.
- La licencia declarada en esta ficha es Apache 2.0, pero el modelo base de Meta se publica habitualmente bajo CC-BY-NC 4.0; conviene verificar las condiciones aplicables al uso comercial antes de desplegarlo en produccion.
- No se indica si el ajuste fino se realizo con datos propios ni con que calidad de etiquetas; el riesgo de sobreajuste a un dominio concreto es alto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Elshaday/mms-1b-all-tigrinya
- Modelo base: https://huggingface.co/facebook/mms-1b-all
- Paper de MMS (Massively Multilingual Speech): https://arxiv.org/abs/2305.15425 (referencia general, no citada en la model card)
