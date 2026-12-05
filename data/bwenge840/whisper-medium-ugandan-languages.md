# Bwenge840/whisper-medium-ugandan-languages

## Resumen

Whisper Medium - Ugandan Languages es un ajuste fino completo de `openai/whisper-medium` desarrollado por el usuario Bwenge840 para el reconocimiento automatico del habla en cuatro lenguas ugandesas de bajos recursos: luganda (`lug`), runyankole (`nyn`), acholi (`ach`) y lusoga (`sog`). El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 763.862.016 parametros totales, y hereda la ventana de procesamiento de audio de 30 segundos por segmento propia de la familia Whisper.

El problema que aborda es la escasez de sistemas ASR funcionales para lenguas africanas de bajos recursos: Whisper original no reconoce estos idiomas dentro de su conjunto estandar de tokens de idioma, por lo que el autor ha anadido tokens de decoder especificos para cada una de las cuatro lenguas. Un unico checkpoint cubre las cuatro, seleccionando el idioma mediante el prefijo de decoder adecuado.

Es relevante porque demuestra que un ajuste fino relativamente asequible (111 horas de audio, cinco epocas) sobre un modelo abierto como Whisper medium puede producir transcripcion utilizable en lenguas sin cobertura en los sistemas comerciales. La licencia Apache 2.0 facilita su adopcion en produccion y su integracion en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.862.016 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | audio en ventanas de 30 segundos por segmento; sin contexto de texto |
| Tipos de cuantizacion | no disponible de forma explicita; al ser un checkpoint transformers en safetensors, admite FP16 (GPU) y FP32 (CPU) segun la model card |
| Idiomas soportados | luganda (`lug`), runyankole (`nyn`), acholi (`ach`), lusoga (`sog`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de `openai/whisper-medium`, un transformer encoder-decoder con atencion estandar, entrenado durante cinco epocas sobre aproximadamente 111 horas de audio de entrenamiento preparado del dataset WAXAL. Se guardo el checkpoint con la mejor perdida de validacion. La configuracion de entrenamiento esta disponible en el repositorio (`pipeline_config.json`).

La innovacion tecnica destacable es la incorporacion de tokens de decoder adicionales para las cuatro lenguas, ya que el argumento de idioma estandar de Whisper no reconoce los codigos `lug`, `nyn`, `ach` ni `sog`. Por ello es imprescindible cargar el tokenizer desde este repositorio junto con el modelo y pasar un prefijo de decoder explicito (`<|startoftranscript|>`, `<|lug|>`, `<|transcribe|>`, `<|notimestamps|>`). La inferencia usa FP16 en CUDA y FP32 en CPU, con remuestreo a 16 kHz y procesamiento en ventanas de 30 segundos.

## Capacidades

- Transcripcion de voz a texto (ASR) en luganda, runyankole, acholi y lusoga con un unico checkpoint.
- Seleccion de idioma mediante tokens de decoder personalizados y prefijo explicito.
- Procesamiento de audio mono o estereo remuestreado a 16 kHz.
- Manejo de grabaciones de hasta 30 segundos por segmento en el ejemplo de Python; el helper `inference.py` gestiona grabaciones mas largas y otras frecuencias de muestreo.
- Decodificacion con beam search (el ejemplo usa `num_beams=3`) y hasta 440 tokens nuevos.
- No incluye deteccion automatica de idioma ni manejo de code-switching evaluado.
- No genera etiquetas de hablante ni marcas de tiempo.

## Casos de uso

- Transcripcion de reuniones y actas comunitarias en luganda: el modelo permite convertir grabaciones de voz en texto para documentacion administrativa y educativa en entornos donde no existen soluciones comerciales para esta lengua.
- Subtitulado de contenido audiovisual ugandes: con el helper de inferencia por ventanas de 30 segundos se pueden procesar videos largos y generar subtitulos en las cuatro lenguas, revisando manualmente el resultado dada la tasa de error.
- Investigacion linguistica y creacion de corpus: util para transcribir entrevistas y grabaciones de campo en runyankole o acholi, acelerando la anotacion de datasets de lenguas de bajos recursos.
- Atencion ciudadana y servicios publicos: transcripcion de llamadas o mensajes de voz en lusoga o luganda para su posterior clasificacion y respuesta, aprovechando que un solo modelo cubre cuatro lenguas.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones de discursos y clases en lenguas ugandesas donde los sistemas genericos fallan.
- Integracion en pipelines de transformers: al ser un checkpoint estandar de `transformers` con licencia Apache 2.0, puede desplegarse en servicios propios de ASR y combinarse con modelos de traduccion o resumen para construir flujos de procesamiento de voz completos.

## Benchmarks y rendimiento

Evaluacion preliminar sobre 100 clips reservados (25 por idioma). Menor WER y CER es mejor; la puntuacion combinada usa `1 - (WER + CER) / 2`.

| Idioma | WER | CER | Puntuacion combinada |
|---|---:|---:|---:|
| Luganda | 23,95 % | 5,50 % | 85,27 % |
| Runyankole | 40,53 % | 10,01 % | 74,73 % |
| Acholi | 33,48 % | 13,14 % | 76,69 % |
| Lusoga | 44,71 % | 9,08 % | 73,11 % |
| Media entre idiomas | 35,67 % | 9,43 % | 77,45 % |

Estos resultados proceden de un subconjunto pequeno y no aleatorio del conjunto de test, y la puntuacion combinada es una metrica propia del autor, no una precision estandar. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16 el checkpoint de 763,9 millones de parametros ocupa aproximadamente 1,5 GB de pesos; con activaciones y cache de atencion conviene prever entre 3 y 5 GB de VRAM para inferencia comoda.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4090, A100 o H100. El modelo es pequeno para los estandares actuales.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en FP16; en CPU funciona en FP32 segun la model card.
- Opciones de despliegue: `transformers` (probado por el autor con `transformers==4.57.1`, `accelerate` y `huggingface-hub`). Faster-whisper requiere conversion a CTranslate2 y manejo personalizado del prefijo de idioma. No se documentan vLLM, TGI ni Ollama para este checkpoint.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Medium - Ugandan Languages | 763,9 M | 30 s por segmento | lug, nyn, ach, sog | Apache 2.0 | Hugging Face (transformers) |
| openai/whisper-medium | 769 M | 30 s por segmento | ~99 idiomas (sin las cuatro lenguas ugandesas) | MIT | Hugging Face (transformers) |
| openai/whisper-large-v3 | 1,55 B | 30 s por segmento | ~99 idiomas | MIT | Hugging Face (transformers) |

La ventaja diferencial frente a Whisper original es la cobertura nativa de las cuatro lenguas ugandesas mediante tokens personalizados; Whisper medium y large-v3 no reconocen estos codigos de idioma. No se dispone de resultados de benchmarks de los modelos comparables sobre estas lenguas en la informacion proporcionada.

## Limitaciones y advertencias

- Las transcripciones requieren revision humana: la media de WER es del 35,67 % y en lusoga alcanza el 44,71 %.
- La evaluacion se hizo sobre un subconjunto pequeno y no aleatorio del test, por lo que los resultados pueden no ser representativos.
- No se ha evaluado la deteccion automatica de idioma ni el code-switching.
- No se ha evaluado el rendimiento en los idiomas originales de Whisper; el ajuste fino puede haber degradado esa capacidad.
- La salida no incluye etiquetas de hablante ni marcas de tiempo, y pueden perderse palabras en los limites de 30 segundos.
- El argumento de idioma estandar de Whisper no funciona: es obligatorio usar el tokenizer del repositorio y el prefijo de decoder explicito.
- Faster-whisper requiere conversion a CTranslate2 y manejo personalizado del prefijo de idioma.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento (WAXAL, subconjuntos de Makerere University / Yogera) estan bajo CC BY-SA 4.0, lo que conviene revisar para atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bwenge840/whisper-medium-ugandan-languages
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de entrenamiento: https://huggingface.co/datasets/google/WaxalNLP
- Detalles de evaluacion: https://huggingface.co/Bwenge840/whisper-medium-ugandan-languages/blob/main/evaluation.md
- Configuracion de entrenamiento: https://huggingface.co/Bwenge840/whisper-medium-ugandan-languages/blob/main/pipeline_config.json
- Licencia: https://huggingface.co/Bwenge840/whisper-medium-ugandan-languages/blob/main/LICENSE
- Atribucion de datos: https://huggingface.co/Bwenge840/whisper-medium-ugandan-languages/blob/main/NOTICE.md
