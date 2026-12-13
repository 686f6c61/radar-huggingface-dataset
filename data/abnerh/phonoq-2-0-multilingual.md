# abnerh/phonoq-2.0-multilingual

## Resumen

PhonoQ 2.0 Multilingual es un modelo de reconocimiento de rasgos fonologicos a nivel de trama (framewise) para voz multilingue, desarrollado por Abner Hernandez y colaboradores (FAU Erlangen-Nurnberg, segun la afiliacion del paper de Interspeech 2026). No es un modelo generativo ni un ASR clasico: su tarea es asignar, para cada trama de audio, probabilidades sobre categorias fonologicas articulatorias (modo de articulacion, altura y posterioridad vocalica, punto de articulacion y sonoridad), ademas de una representacion dura condicional de 22 caracteristicas por trama. Es la sucesion modernizada del sistema PhonoQ original.

El modelo se construye sobre un encoder `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (XLSR-53, ~317 M de parametros) con las primeras 24 capas congeladas durante el ajuste fino, al que se anade una cabeza Conformer (hidden size 512, 2 capas, 4 cabezas). El checkpoint publicado corresponde al run multilingue `output_multilingual_50fps_conf_l24`, epoca 27, con macro-F1 de validacion de 0,8908. Los idiomas de entrenamiento son ingles, espanol, aleman y checo.

Su relevancia radica en que expone fonologia articulatoria interpretable y alineada temporalmente a 50 fps, algo util para investigacion fonetica, analisis de pronunciacion, entrenamiento de sistemas de sintesis y como capa intermedia en pipelines de evaluacion de habla. El modelo tiene 328.098.198 parametros totales y un repositorio de 4,8 GB, e incluye `best.ckpt` para compatibilidad con la CLI de PhonoQ 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLSR-53) como encoder congelado en las 24 primeras capas + cabeza Conformer (hidden 512, 2 capas, 4 cabezas) |
| Parametros totales | 328.098.198 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en tramas a 50 fps; no se documenta limite maximo de duracion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | en, es, de, cs (entrenamiento); el ejemplo de la model card muestra inferencia sobre frances con limitaciones |
| Licencia | MIT |
| Formato de pesos | safetensors (mas `best.ckpt` para la CLI) |
| Pipeline | audio-classification |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Version de transformers | >=4.35, <6 |
| Frecuencia de tramas | 50 fps |
| Dimension de salida | 22 caracteristicas duras + cabezas probabilisticas (9 modo, 3 altura, 3 posterioridad, 5 punto, 2 sonoridad) |
| Tamano del repo | 4,8 GB |
| Descargas / likes | 84 / 2 |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un encoder auto-supervisado de voz `wav2vec2-xlsr-53-espeak-cv-ft` que aporta representaciones acusticas multilingues, con las 24 primeras capas congeladas, y una cabeza Conformer ligera (512 dimensiones ocultas, 2 capas, 4 cabezas de atencion) entrenada para predecir rasgos fonologicos por trama. La salida se compone de cinco cabezas de clasificacion (modo, altura vocalica, posterioridad vocalica, punto de articulacion y sonoridad) y una representacion condicional dura de 22 dimensiones que combina las etiquetas argmax de cada cabeza en un vector interpretable.

El entrenamiento se realizo sobre los cuatro idiomas declarados (ingles, espanol, aleman y checo) y el checkpoint publicado corresponde al run `output_multilingual_50fps_conf_l24`, epoca 27, con macro-F1 de validacion de 0,8908. La model card no detalla el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO (no procede en una tarea de clasificacion, pero tampoco se documenta el esquema de aumento de datos). La innovacion principal es la formulacion condicional de las 22 caracteristicas: cada dimension se deriva de la prediccion previa de categorias superiores, lo que impone coherencia articulatoria (por ejemplo, una vocal no puede ser simultaneamente alta y baja). El modelo se evalua en el paper de Interspeech 2026 (Hernandez et al.).

## Capacidades

- Reconocimiento framewise de rasgos fonologicos: modo de articulacion (silencio, oclusiva, nasal, rotica, fricativa, africada, aproximante, lateral, vocal), altura vocalica (alta, media, baja), posterioridad (anterior, central, posterior), punto de articulacion (labial, alveolar, velar, palatal, postalveolar) y sonoridad (sorda, sonora).
- Salida de 22 caracteristicas duras por trama, con nombres expuestos en `feature_names`.
- Salidas probabilisticas por cabeza, utiles para analisis de incertidumbre y umbralizado.
- Alineacion temporal a 50 fps (tramas de 20 ms), adecuada para analisis fonetico fino.
- Capacidad multilingue limitada a los cuatro idiomas de entrenamiento; el ejemplo de la model card sobre frances muestra degradacion (no distingue vocales nasales de orales, etiqueta una vocal nasal como alta en lugar de media).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo thinking; es exclusivamente un extractor/clasificador de rasgos.
- Integracion con `transformers` mediante `AutoModel` y `trust_remote_code=True`, y con la CLI `phonoq` del repositorio GitHub.

## Casos de uso

- Investigacion fonetica y linguistica: extraer trayectorias articulatorias alineadas temporalmente para estudiar coarticulacion, reduccion vocalica o procesos de ensordecimiento en corpus multilingues, con resolucion de 20 ms.
- Evaluacion de pronunciacion en aprendizaje de lenguas: comparar las secuencias de rasgos predichas con las esperadas para detectar sustituciones (por ejemplo, una oclusiva sorda realizada como sonora) en estudiantes de ingles, espanol, aleman o checo.
- Entrenamiento de sistemas TTS y conversion voz-voz: usar las 22 caracteristicas como representacion intermedia o como objetivo auxiliar para controlar la articulacion del habla sintetizada.
- Analisis de habla patologica: cuantificar desviaciones en modo y punto de articulacion en pacientes con disartria o trastornos del habla, comparando contra controles sanos.
- Preprocesado para ASR y sistemas de pronunciacion: aportar rasgos fonologicos como features adicionales o para postprocesar y validar hipotesis de reconocimiento en los cuatro idiomas soportados.
- Investigacion en representaciones auto-supervisadas: analizar que informacion fonologica codifican las capas de XLSR-53 mediante la sonda Conformer entrenada, con las 24 primeras capas congeladas como control.
- Segmentacion y anotacion asistida de corpus: generar etiquetas fonologicas automaticas a 50 fps para reducir el coste de anotacion manual en corpus de Common Voice y similares.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la macro-F1 de validacion del checkpoint: 0,8908 (epoca 27, run `output_multilingual_50fps_conf_l24`). No se han publicado en la informacion disponible resultados comparativos de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, que ademas no aplican a esta tarea.

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (checkpoint publicado) | 0,8908 |
| Epoca | 27 |
| Run | output_multilingual_50fps_conf_l24 |
| Benchmarks de lenguaje/razonamiento | no aplica |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,3 GB solo para pesos (328 M de parametros), mas activaciones y overhead de PyTorch; en la practica cabe holgadamente en GPUs consumer de 4-6 GB.
- En FP16/BF16 los pesos ocupan aproximadamente 0,65 GB; el cuello de botella suele ser la duracion del audio y el batch, no la memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para procesar corpus grandes en lote conviene una A100 o H100 por throughput, no por memoria.
- Cabe en CPU para audios cortos, aunque el procesamiento de corpus extensos sera lento; no se documentan latencias ni throughput concretos.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True` (unica via documentada), o la CLI `phonoq` instalada desde el repositorio GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificacion de audio con codigo custom, esos motores no son aplicables directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tramas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoQ 2.0 Multilingual | 328 M | 50 fps, sin limite documentado | Rasgos fonologicos framewise (22 dims) | MIT | Hugging Face + GitHub |
| PhonoQ original (TAriasVergara/PhonoQ) | no disponible | no disponible | Rasgos fonologicos framewise | no disponible | GitHub |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | ~317 M | no disponible | Reconocimiento de fonemas (espeak) | no disponible en la informacion | Hugging Face |
| Modelos ASR multilingues tipo Whisper | variable | 30 s por ventana | Transcripcion ASR | variable | Hugging Face |

La comparacion directa con sistemas ASR no es equivalente: PhonoQ 2.0 no transcribe texto, sino que predice rasgos articulatorios por trama, una tarea mas cercana a la fonetica computacional que al reconocimiento de voz. Frente a su predecesor, la version 2.0 anade multilingue (en, es, de, cs), cabeza Conformer y la representacion condicional de 22 caracteristicas, con macro-F1 de 0,8908 en validacion.

## Limitaciones y advertencias

- Solo cubre cuatro idiomas de entrenamiento (en, es, de, cs); en otros idiomas, como el frances del ejemplo, la calidad se degrada de forma visible (no distingue vocales nasales de orales y confunde altura vocalica).
- No modela rasgos suprasegmentales (tono, acento, entonacion) ni distinciones como nasalidad vocalica, que quedan fuera del conjunto de 22 caracteristicas.
- El modelo requiere `trust_remote_code=True` y codigo custom de Transformers, lo que implica riesgos de seguridad y de compatibilidad con versiones futuras de la libreria; la model card fija `transformers>=4.35,<6`.
- Riesgo de alucinacion en el sentido de etiquetas espurias en tramas ambiguas o con ruido; las salidas probabilisticas deben umbralizarse en produccion.
- Sesgos potenciales derivados de la composicion del corpus de entrenamiento (no documentada en detalle): acentos, variedades dialectales y condiciones de grabacion infrarepresentadas pueden degradar el rendimiento.
- No es un modelo generativo ni un ASR: no produce transcripciones, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de lenguaje.
- Licencia MIT, permisiva para uso comercial, pero sin garantias; conviene citar el paper de Interspeech 2026 en trabajos derivados.
- El repositorio incluye `best.ckpt` ademas de los safetensors, lo que explica en parte el tamano de 4,8 GB; conviene verificar la integridad de los pesos al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-multilingual
- Repositorio PhonoQ 2.0 (CLI): https://github.com/abnerLing/PhonoQ-2.0
- Sistema PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- Paper (Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-2735
- Encoder base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
