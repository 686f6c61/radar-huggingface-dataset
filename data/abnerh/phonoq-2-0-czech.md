# abnerh/phonoq-2.0-czech

## Resumen

PhonoQ 2.0 Czech es un modelo de reconocimiento fonológico a nivel de trama (framewise) para habla en checo. Lo desarrolla Abner Hernandez (usuario `abnerh` en Hugging Face) en el marco de un trabajo de investigación presentado en Interspeech 2026, en colaboración con investigadores de FAU Erlangen-Nürnberg y otras instituciones. El modelo no transcribe fonemas ni texto: devuelve, para cada trama de audio, probabilidades sobre rasgos fonológicos articulatorios (modo de articulación, altura y posterioridad vocálica, punto de articulación y sonoridad), además de una representación dura de 22 dimensiones por trama.

La relevancia del modelo está en que expone la fonología de forma interpretable y desacoplada del inventario fonético de un idioma concreto: en lugar de predecir símbolos IPA, predice rasgos universales, lo que facilita el análisis contrastivo, la comparación entre lenguas y su uso como extractor de características para tareas posteriores. Es la versión checa de un sistema multilingüe (PhonoQ 2.0), sucesor del PhonoQ original, y se apoya en un codificador auto-supervisado `facebook/wav2vec2-xlsr-53-espeak-cv-ft` parcialmente congelado más una cabeza Conformer.

El checkpoint liberado corresponde a la ejecución checa `output_conf_l20_a50`, época 27, con macro-F1 de validación de 0,8833. Tiene 329.503.510 parámetros y un tamaño de repositorio de 3,3 GB. Es un modelo de extracción de características y clasificación de audio, no un modelo generativo: no produce texto ni mantiene conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador wav2vec2 (XLSR-53 espeak, 20 primeras capas congeladas) + cabeza Conformer (hidden 384, 4 capas, 8 cabezas) |
| Parametros totales | 329.503.510 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana dependiente de la longitud de audio de entrada; sin cifra publicada) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; pesos en safetensors) |
| Idiomas soportados | checo (cs) |
| Licencia | MIT |
| Formato de pesos | safetensors (y `best.ckpt` para compatibilidad con la CLI de PhonoQ) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` como extractor de representaciones acústicas; durante el ajuste fino se congelaron las 20 primeras capas del codificador. Sobre esas representaciones se añade una cabeza de tipo Conformer con tamaño oculto 384, 4 capas y 8 cabezas de atención, que produce las salidas por trama. El checkpoint publicado es la ejecución checa `output_conf_l20_a50`, época 27, con macro-F1 de validación 0,8833. La arquitectura es un transformer convolucional (Conformer) sobre representaciones auto-supervisadas, no un modelo generativo ni un MoE.

La innovación principal es la formulación del objetivo: en lugar de clasificar fonemas, el modelo predice cinco familias de rasgos fonológicos (modo con 9 clases, altura vocálica con 3, posterioridad con 3, punto de articulación con 5 y sonoridad con 2) y deriva de ellas una representación condicional dura de 22 dimensiones por trama. El orden de las 22 características es fijo: silence, stop, nasal, rhotic, fricative, affricate, approximant, lateral, vowel, high, mid, low, front, central, back, labial, alveolar, velar, palatal, postalveolar, voiceless, voiced. El trabajo se enmarca en el artículo "Multilingual Phonological Feature Recognition with Self-Supervised Speech Models" (Interspeech 2026). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a Common Voice en el ejemplo de la model card.

## Capacidades

- Reconocimiento fonológico a nivel de trama: devuelve probabilidades por trama para modo de articulación (9 clases), altura vocálica (3), posterioridad vocálica (3), punto de articulación (5) y sonoridad (2).
- Representación condicional dura de 22 dimensiones por trama (`features`, forma `[B, T, 22]`), útil como embedding fonológico para modelos posteriores.
- Segmentación implícita de unidades fonológicas: el ejemplo de la model card muestra alineamiento de fonemas IPA con intervalos temporales y probabilidades por rasgo.
- Extracción de características de audio para pipelines de clasificación y análisis (pipeline `audio-classification`, `feature-extraction`).
- Manejo de audio mono o multicanal (promediado a mono en el ejemplo) y de distintas frecuencias de muestreo mediante el feature extractor.
- Salida con `attention_mask` de tramas válidas para enmascarar padding.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni generación de texto: es un modelo discriminativo de audio.
- Capacidades multilingües: el sistema PhonoQ 2.0 es multilingüe, pero este checkpoint concreto está entrenado y validado solo para checo.

## Casos de uso

- Análisis fonético y fonológico asistido por ordenador: el modelo permite obtener, trama a trama, la probabilidad de cada rasgo articulatorio, lo que sirve para estudiar fenómenos de coarticulación, elisión o asimilación en corpus de habla checa sin necesidad de anotación manual a nivel de fonema.
- Investigación en lingüística de corpus: al devolver rasgos universales en lugar de símbolos IPA, facilita la comparación contrastiva entre el checo y otras lenguas del sistema PhonoQ 2.0, y permite construir inventarios fonológicos empíricos a partir de grandes volúmenes de audio.
- Evaluación de pronunciación y terapia del habla: las probabilidades de modo, punto y sonoridad por trama permiten detectar desviaciones articulatorias (por ejemplo, sonorización indebida o punto de articulación erróneo) y cuantificarlas, útil en herramientas de logopedia o enseñanza de checo como lengua extranjera.
- Preprocesado para reconocimiento de habla y diarización: la representación de 22 dimensiones por trama puede alimentar modelos posteriores (ASR, detección de hablante, segmentación) como característica fonética interpretable y de bajo coste computacional.
- Búsqueda y recuperación por contenido fonológico: indexar audio por patrones de rasgos (por ejemplo, secuencias nasal-vocal-fricativa) para búsqueda de ejemplos en archivos orales, corpus de entrevistas o materiales de archivo.
- Detección de voz y segmentación silencio/habla: la clase `silence` del modo de articulación y el `attention_mask` permiten recortar regiones no silábicas y preprocesar audio antes de otras etapas del pipeline.
- Análisis de calidad de grabaciones y alineamiento forzado: la salida por trama con marcas temporales sirve para verificar alineamientos IPA existentes y detectar tramos mal alineados en corpus anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado es el macro-F1 de validación del checkpoint: 0,8833 (época 27, ejecución `output_conf_l20_a50`). No se incluyen comparaciones con MMLU, HumanEval, GSM8K ni métricas equivalentes, que no aplican a un modelo de clasificación de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: con 329,5 M de parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 1,3 GB; en fp16, unos 0,66 GB. A ello hay que sumar activaciones y buffers de audio, por lo que se estima un consumo práctico de 2-4 GB de VRAM según la longitud del audio y el tamaño de lote (estimación, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en fp32; una RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para procesar lotes grandes o audios largos conviene una GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas (GTX 1660 6 GB en adelante, RTX 20/30/40, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requisito obligatorio por el código personalizado), la CLI oficial `phonoq` instalable desde `git+https://github.com/abnerLing/PhonoQ-2.0.git`, y el checkpoint `best.ckpt` incluido para compatibilidad con esa CLI. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo no son la vía natural de despliegue.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoQ 2.0 Czech (este modelo) | 329,5 M | no disponible | Rasgos fonológicos por trama (checo) | MIT | Hugging Face |
| PhonoQ original (`TAriasVergara/PhonoQ`) | no disponible | no disponible | Rasgos fonológicos por trama | no disponible | GitHub |
| `facebook/wav2vec2-xlsr-53-espeak-cv-ft` | no disponible | no disponible | Reconocimiento de fonemas (multilingüe) | no disponible | Hugging Face |
| wav2vec2-base / XLSR-53 (codificadores base) | 95 M / 317 M | no disponible | Representaciones auto-supervisadas de habla | no disponible | Hugging Face |

La comparación directa con alternativas de la misma categoría es limitada: PhonoQ 2.0 Czech se distingue de los reconocedores de fonemas (que predicen símbolos IPA) por predecir rasgos articulatorios universales, y se apoya en un codificador wav2vec2 preentrenado en lugar de entrenarse desde cero. No se dispone de cifras comparativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en checo: aunque el sistema PhonoQ 2.0 es multilingüe, este checkpoint solo se ha entrenado y validado para checo; su uso en otras lenguas no está respaldado por datos publicados.
- No es un modelo generativo: no produce transcripciones, texto ni respuestas; no debe usarse para ASR, traducción ni diálogo.
- Requiere `trust_remote_code=True`: el código personalizado de Transformers se ejecuta en el entorno del usuario, lo que implica un riesgo de seguridad que conviene auditar antes de desplegar en producción.
- Riesgo de error en rasgos fonológicos: el macro-F1 de validación es 0,8833, por lo que existe un margen de error apreciable en la clasificación por trama, especialmente en habla espontánea, ruidosa o con acentos no representados en el corpus de entrenamiento.
- Dependencia de la calidad del audio y del alineamiento: las probabilidades por trama pueden degradarse con ruido, reverberación o solapamiento de hablantes; el ejemplo de la model card usa Common Voice, un corpus relativamente limpio.
- Sesgos de corpus: al derivarse de Common Voice y de un codificador preentrenado en datos multilingües, pueden heredarse sesgos demográficos y de dominio (edad, género, variedades dialectales) no cuantificados en la información disponible.
- Licencia MIT: permite uso comercial y modificación con atribución, pero conviene revisar las condiciones del codificador base `facebook/wav2vec2-xlsr-53-espeak-cv-ft` y de los datos de entrenamiento antes de un despliegue comercial.
- Sin garantías de mantenimiento: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan cuantizaciones oficiales ni soporte para motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-czech
- Repositorio PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- CLI PhonoQ 2.0: https://github.com/abnerLing/PhonoQ-2.0
- Artículo Interspeech 2026: https://doi.org/10.21437/Interspeech.2026-2735
- Codificador base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
