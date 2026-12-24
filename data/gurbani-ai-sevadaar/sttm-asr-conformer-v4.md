# Gurbani-AI-sevadaar/sttm-asr-conformer-v4

## Resumen
sttm-asr-conformer-v4 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Gurbani-AI-sevadaar, especializado en transcripción de textos sikhs en gurmukhi (penjabi, código de idioma `pa`). Está construido sobre la arquitectura Conformer de NeMo (NVIDIA) y deriva del modelo `sttm-asr-conformer-v3` del mismo autor, con una versión cuantizada de este último como base. Su cometido es transcribir grabaciones de kirtan, sehaj path y nitnem bani, un dominio lingüístico muy específico que los modelos ASR generalistas cubren con precisión baja.

El modelo se distribuye en formato ONNX y la librería utilizada es NeMo, lo que facilita su despliegue en pipelines de inferencia sin necesidad de PyTorch nativo. El repositorio ocupa 1,1 GB y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones de copyleft. El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

Se trata de un modelo de nicho, pensado para investigadores y desarrolladores que construyen aplicaciones sobre corpus de gurbani: transcripción de kirtan, alineación de pangati, búsqueda por texto, accesibilidad o archivo digital. No se dispone de especificaciones públicas de parámetros, contexto ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (ASR, familia NeMo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelo base derivado de una versión cuantizada: sttm-asr-conformer-v3 quantized) |
| Idiomas soportados | penjabi (`pa`), gurmukhi |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de 1,1 GB) |

## Arquitectura y entrenamiento
La arquitectura es Conformer, un modelo de reconocimiento automático del habla que combina convoluciones y mecanismos de self-attention en bloques apilados. Es el estándar en NeMo para ASR de alta precisión en dominios especializados y se emplea aquí para procesar audio de recitación religiosa sikh (kirtan, sehaj path, nitnem bani), con salida en escritura gurmukhi.

Los datos de entrenamiento, según las etiquetas del repositorio, proceden de cuatro conjuntos del mismo autor: `gurbani-kirtan-v3`, `gurbani-kirtan-v2`, `gurbani-sehaj-path-v3-pangati` y `gurbani-nitnem-bani-v4`. No se indica el número de horas ni de tokens, ni si hubo RLHF/DPO (en modelos ASR no suele ser aplicable en esos términos). La versión v4 se construye sobre `sttm-asr-conformer-v3` (y su versión cuantizada), por lo que es previsible que afine el modelo anterior; no se detallan las modificaciones concretas. La referencia a `ai4bharat` en las etiquetas indica que el linaje o los datos están vinculados al ecosistema AI4Bharat.

## Capacidades
- Transcripción automática de voz en penjabi con salida en gurmukhi.
- ASR especializado en dominios de gurbani: kirtan, sehaj path y nitnem bani.
- Soporte de alineación con pangati (según la etiqueta del dataset `gurbani-sehaj-path-v3-pangati`).
- Inferencia mediante formato ONNX, apta para entornos sin GPU dedicada y despliegue en servidor.
- Integración con el ecosistema NVIDIA NeMo.
- Idioma: penjabi / gurmukhi únicamente; no se documenta soporte multilingüe ni otras capacidades (visión, audio clasificación, tool calling, agentes). No disponible.

## Casos de uso
- Transcripción de kirtan: ingestión de grabaciones de recitales cantados para convertirlas en texto gurmukhi indexable, aprovechando que el modelo está entrenado específicamente con los datasets `gurbani-kirtan-v2` y `gurbani-kirtan-v3`.
- Archivo digital de sehaj path: generación de transcripciones alineadas a pangati a partir de las etiquetas `gurbani-sehaj-path-v3-pangati`, útil para búsquedas por frase dentro de recitaciones completas.
- Búsqueda de versos en audio: unir el ASR con un motor de búsqueda de texto gurmukhi para recuperar pasajes concretos a partir de grabaciones largas.
- Accesibilidad para lectores sin nivel de gurmukhi: transcripción en pantalla de recitaciones de nitnem bani para usuarios que necesitan seguir el texto o la transliteración.
- Corpus de investigación lingüística: generar transcripciones masivas de audio gurbani para estudios estadísticos o entrenamiento de modelos de lengua penjabi.
- Aplicaciones móviles de seguimiento de recitación: la inferencia ONNX permite empaquetar el modelo en aplicaciones con o sin aceleración hardware, evitando depender de un servicio en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No hay datos de WER, MMLU, HumanEval ni métricas equivalentes en la ficha del repositorio. Se recomienda evaluar el modelo sobre un conjunto propio de audio gurbani antes de llevarlo a producción.

## Requisitos de hardware
- VRAM estimada: no disponible. El repo pesa 1,1 GB en ONNX; con cuantización adicional se puede prever una huella menor, pero no se especifica.
- GPU recomendadas: no se indica ninguna. Al distribuirse en ONNX puede ejecutarse en CPU, Huawei Ascend, ROCm o CUDA según el runtime.
- Cabida en GPU de consumo: no disponible; el tamaño de 1,1 GB en disco sugiere que es viable en GPUs de consumo, pero no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime (por el formato de pesos), NeMo vía librería `nemo`, y potencialmente convertidores a TensorRT o librerías que acepten ONNX. No se documenta integración con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| sttm-asr-conformer-v4 | ASR Conformer, ONNX | penjabi / gurmukhi | Apache 2.0 | no disponible | Hugging Face (gated) |
| sttm-asr-conformer-v3 | ASR Conformer | penjabi / gurmukhi | Apache 2.0 | no disponible | Hugging Face |
| AI4Bharat IndicWav2Vec / IndicConformer | ASR | multilingual indio (incluye `pa`) | licencia específica AI4Bharat | no disponible | Hugging Face |
| Whisper (large-v3) | ASR | multilingüe (incluye `pa`) | MIT | 30 s por ventana | Hugging Face / OpenAI |

La comparación con Whisper o con los modelos AI4Bharat no puede hacerse con números porque no hay métricas publicadas para v4. La ventaja diferencial del modelo es su especialización en el dominio gurbani y el formato ONNX ligero, frente a la cobertura multilingüe y el soporte de Whisper.

## Limitaciones y advertencias
- El acceso al repositorio está restringido: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que condiciona la reproducibilidad y los pipelines automáticos de CI/CD.
- Sesgos conocidos no documentados; por el dominio de entrenamiento, es previsible que rinda peor con acento o ruido fuera del corpus de kaamatan, kirtan y nitnem.
- Riesgo de alucinación: en ASR pueden aparecer transcripciones plausibles pero incorrectas en segmentos de audio ambiguo o con música de fondo; no hay datos de WER que permitan cuantificarlo.
- La licencia Apache 2.0 permite uso comercial sin cesión de código, pero hay que respetar las condiciones del acceso restringido.
- No hay datos de parámetros, contexto ni benchmarks: la evaluación antes del despliegue en producción es imprescindible.
- Las etiquetas mencionan `base_model: ...quantized`, pero no se detalla si el propio v4 está cuantizado o solo lo está su base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v4
- Conjunto de datos kirtan v3: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v3
- Conjunto de datos kirtan v2: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-kirtan-v2
- Conjunto de datos sehaj path v3 pangati: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-sehaj-path-v3-pangati
- Conjunto de datos sehajpath v2: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-sehajpath-v2
- Conjunto de datos nitnem bani v4: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-nitnem-bani-v4
- Modelo base v3: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v3
