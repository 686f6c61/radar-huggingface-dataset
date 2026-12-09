# abnerh/phonoq-2.0-german

## Resumen

PhonoQ 2.0 German es un modelo de reconocimiento de rasgos fonológicos a nivel de trama (framewise) para habla en alemán. Lo desarrolla Abner Hernandez (usuario `abnerh`) en el marco de un trabajo académico presentado en Interspeech 2026, con la colaboración de Tomás Arias-Vergara, Daiqi Liu, Andreas Maier y Paula Andrea Pérez-Toro. El modelo devuelve, para cada trama de audio, probabilidades de rasgos fonológicos organizados en cinco familias (modo de articulación, altura vocálica, posterioridad vocálica, punto de articulación y sonoridad), además de una representación dura condicional de 22 dimensiones por trama.

Se trata de la sucesión modernizada del sistema PhonoQ original, ahora construido sobre un encoder auto-supervisado de habla (`facebook/wav2vec2-xlsr-53-espeak-cv-ft`) con las 20 primeras capas congeladas y una cabeza Conformer de 256 dimensiones ocultas, 2 capas y 4 cabezas de atención. El checkpoint liberado corresponde a la ejecución alemana `output_de_256d_conf_e40_a25`, época 21, con un macro-F1 de validación de 0,8996.

Su relevancia actual radica en que expone rasgos fonológicos interpretables y alineados en el tiempo, algo útil para investigación fonética, evaluación de pronunciación, análisis de habla patológica y sistemas de síntesis o reconocimiento que necesiten información articulatoria explícita en lugar de solo transcripciones. El modelo tiene 318.754.966 parámetros y una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder wav2vec2 (XLSR-53, fine-tuned con espeak) + cabeza Conformer (hidden 256, 2 capas, 4 cabezas) |
| Parametros totales | 318.754.966 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; la longitud depende de la duracion de la señal de entrada) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | aleman (`de`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,1 GB; incluye tambien `best.ckpt` para la CLI) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` como extractor de representaciones acusticas. Durante el ajuste fino se congelaron las 20 primeras capas del encoder, y sobre las representaciones resultantes se aplica una cabeza Conformer de 256 dimensiones ocultas, 2 capas y 4 cabezas de atencion que produce las salidas por trama. La salida principal es una representacion condicional dura de 22 dimensiones, acompanada de cinco cabeceras de probabilidad: modo (9 clases), altura vocálica (3), posterioridad vocálica (3), punto de articulación (5) y sonoridad (2).

El checkpoint liberado corresponde a la ejecucion alemana `output_de_256d_conf_e40_a25`, en la epoca 21, con macro-F1 de validacion de 0,8996. No se detalla en la informacion disponible el volumen de tokens de audio, la composicion exacta del corpus de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de clasificacion por tramas). El trabajo se enmarca en la publicacion "Multilingual Phonological Feature Recognition with Self-Supervised Speech Models" (Interspeech 2026), que describe el enfoque multilingue del que esta ficha es la variante alemana.

## Capacidades

- Reconocimiento de rasgos fonologicos por trama: modo de articulacion (silencio, oclusiva, nasal, rotica, fricativa, africada, aproximante, lateral, vocal).
- Clasificacion de altura vocálica (alta, media, baja) y posterioridad (anterior, central, posterior).
- Punto de articulacion (labial, alveolar, velar, palatal, postalveolar).
- Sonoridad (sorda, sonora).
- Salida de 22 caracteristicas duras condicionales por trama, con nombres de caracteristica expuestos en `feature_names`.
- Salida de probabilidades por familia de rasgos, lo que permite umbrales y analisis blando.
- Extraccion de caracteristicas para `feature-extraction` y clasificacion de audio (`audio-classification`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de audio, no generativo.
- Capacidad multilingue limitada a la variante alemana liberada; el paper marco aborda el escenario multilingue, pero este checkpoint solo cubre `de`.

## Casos de uso

- Investigacion fonetica cuantitativa: permite obtener, trama a trama, probabilidades de modo, punto, altura, posterioridad y sonoridad para analizar produccion real de hablantes alemanes sin anotacion manual.
- Evaluacion de pronunciacion en aprendizaje de idiomas: comparar la secuencia de rasgos fonologicos del aprendiente con la esperada para detectar desviaciones articulatorias concretas (por ejemplo, confusion sorda/sonora o punto de articulacion).
- Analisis de habla patologica: el caracter interpretable de los rasgos permite estudiar patrones de error articulatorio en disartria o apraxia, alineados temporalmente con el audio.
- Preprocesado para sintesis de voz: usar la representacion de 22 dimensiones como condicionamiento o como caracteristica auxiliar en sistemas TTS que necesiten control articulatorio.
- Alineamiento y segmentacion fonetica: las probabilidades por trama sirven para localizar fronteras entre clases de modo (por ejemplo, silencio frente a vocal) y construir segmentaciones aproximadas.
- Sistemas de reconocimiento de habla con informacion articulatoria: incorporar los rasgos como caracteristica auxiliar en un ASR para mejorar robustez en fonemas confundibles.
- Docencia y visualizacion: la CLI `phonoq predict` con `--pretty` permite generar visualizaciones de rasgos por trama utiles en materiales didacticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es el macro-F1 de validacion de 0,8996 en la ejecucion alemana (`output_de_256d_conf_e40_a25`, epoca 21). No se dispone de resultados en MMLU, HumanEval, GSM8K ni de comparaciones numericas con otros sistemas fonologicos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 318,7 M de parametros en fp32, los pesos ocupan aproximadamente 1,3 GB; en fp16, unos 0,64 GB. A esto hay que sumar activaciones y buffers de audio, por lo que un presupuesto practico de 2-4 GB de VRAM es suficiente para audio de duracion moderada.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 (12 GB), RTX 4070 o RTX 4090 cubren el modelo con holgura. En el extremo profesional, A100 o H100 no son necesarias salvo para procesamiento masivo por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM; tambien es viable en CPU para audios cortos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo custom), la CLI oficial `phonoq` instalada desde `git+https://github.com/abnerLing/PhonoQ-2.0.git`, y exportacion a otros runtimes no documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoQ 2.0 German | 318,7 M | no disponible | Rasgos fonologicos por trama (aleman) | MIT | Hugging Face |
| PhonoQ original | no disponible | no disponible | Rasgos fonologicos | no disponible | GitHub (TAriasVergara/PhonoQ) |
| wav2vec2-xlsr-53-espeak-cv-ft | no disponible en la informacion | no disponible | Reconocimiento fonetico (espeak) | no disponible en la informacion | Hugging Face (facebook) |

No se dispone de datos numericos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especifico de aleman: no se ha validado para otros idiomas y su uso fuera de `de` producira rasgos poco fiables.
- Requiere `trust_remote_code=True`: el codigo custom de Transformers debe auditarse antes de ejecutarlo en entornos de produccion o con datos sensibles.
- Es un modelo discriminativo de audio, no generativo: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinacion en sentido generativo no aplica, pero si existe riesgo de clasificaciones erroneas en tramas ambiguas, ruido de fondo o solapamiento de hablantes.
- Sesgos potenciales derivados del corpus de entrenamiento (no documentado en detalle): acento, edad, sexo, calidad de grabacion y condiciones acusticas pueden afectar al rendimiento.
- El macro-F1 de 0,8996 es de validacion; no se aportan resultados en test independiente ni en dominios externos.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones de los modelos base (`facebook/wav2vec2-xlsr-53-espeak-cv-ft`) y del corpus de entrenamiento.
- El repo incluye `best.ckpt` ademas de los pesos safetensors; conviene verificar la integridad y el origen de ambos artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-german
- Paper (Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-2735
- Repositorio PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- Repositorio PhonoQ 2.0 (CLI): https://github.com/abnerLing/PhonoQ-2.0
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
