# abdouaziz/dje-whisper-v1

## Resumen

dje-whisper-v1 es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, publicado por el usuario abdouaziz en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 241.734.912 parametros totales, y esta orientado exclusivamente a la tarea de transcripcion de audio a texto (pipeline automatic-speech-recognition). El autor no especifica el conjunto de datos de entrenamiento ni los idiomas cubiertos, aunque la model card declara un WER de 0,1257 sobre el conjunto de evaluacion.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin documentacion sustantiva (la model card contiene multiples secciones marcadas como "More information needed") y sin resultados de benchmarks publicados en el model-index. Su interes practico radica en ser un ejemplo de ajuste fino de Whisper-small con hiperparametros y curvas de entrenamiento documentadas, util para quien quiera replicar el proceso o evaluar si el ajuste aporta mejoras frente al modelo base en un dominio concreto.

Al estar construido sobre Whisper-small, hereda la ventana de contexto de audio de 30 segundos por segmento y el tokenizador multilingue del modelo original, si bien el autor no confirma que el ajuste fino preserve el rendimiento multilingue. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, openai/whisper-small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper procesa segmentos de audio de 30 s; el autor no lo documenta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de openai/whisper-small, un transformer encoder-decoder disenado para reconocimiento automatico del habla. Whisper-small emplea 12 capas de encoder y 12 de decoder, con atencion multi-cabeza estandar y un vocabulario multilingue de tipo BPE compartido entre transcripcion y traduccion. El ajuste fino conserva esta arquitectura y solo modifica los pesos mediante entrenamiento supervisado sobre un dataset que el autor no identifica (la model card indica "on the None dataset").

El entrenamiento se realizo con el Trainer de Hugging Face (Transformers 4.46.3, PyTorch 2.4.0+cu121), con los siguientes hiperparametros: learning rate 5e-06, batch size de 32 en entrenamiento y evaluacion, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 200 pasos de warmup, 2000 pasos totales y precision mixta nativa (AMP). La curva de entrenamiento muestra una reduccion del WER de 0,2802 en el paso 250 a 0,1257 en el paso 2000, con una loss de validacion final de 0,1909. No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Transcripcion de audio a texto (speech-to-text) en el pipeline automatic-speech-recognition de transformers.
- Procesamiento de segmentos de audio de hasta 30 segundos por inferencia, heredado de Whisper.
- Capacidad multilingue potencial heredada de Whisper-small, aunque no confirmada por el autor para este ajuste.
- Traduccion de audio a texto en ingles (capacidad nativa de Whisper), no verificada tras el fine-tuning.
- Integracion con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede convertir grabaciones cortas en texto, adecuado para actas automaticas o subtitulado de clips de menos de 30 segundos por segmento.
- Subtitulado de video de formato corto: con un WER declarado de 0,1257 sobre el conjunto de evaluacion del autor, es util para generar subtitulos preliminares que luego se revisan manualmente.
- Prototipado de asistentes de voz: al ser un modelo pequeno (242 M de parametros), permite iterar rapidamente en entornos de desarrollo con recursos limitados.
- Investigacion sobre fine-tuning de ASR: sus hiperparametros y curva de entrenamiento documentados sirven como referencia reproducible para experimentos con Whisper-small.
- Transcripcion en entornos con GPU de gama media: el tamano reducido permite desplegarlo en hardware modesto para pruebas de concepto.
- Pipeline de analisis de audio en lote: integrable via transformers para procesar colecciones de audios cortos en servidores con una sola GPU.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). Los unicos datos disponibles son los de la model card, declarados por el autor sobre su propio conjunto de evaluacion no identificado:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,1909 |
| WER (evaluacion) | 0,1257 |

Evolucion del WER durante el entrenamiento:

| Paso | Epoch | Validation loss | WER |
|---|---|---|---|
| 250 | 0,2518 | 0,4145 | 0,2802 |
| 500 | 0,5035 | 0,2749 | 0,1875 |
| 750 | 0,7553 | 0,2303 | 0,1559 |
| 1000 | 1,0070 | 0,2097 | 0,1432 |
| 1250 | 1,2588 | 0,2021 | 0,1352 |
| 1500 | 1,5106 | 0,1987 | 0,1317 |
| 1750 | 1,7623 | 0,1928 | 0,1258 |
| 2000 | 2,0141 | 0,1909 | 0,1257 |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que no aplican a un modelo ASR. No se dispone de comparacion con Whisper-small base en el mismo conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (242 M de parametros) mas el overhead de activaciones y buffers de audio; en la practica, 2-4 GB de VRAM son suficientes.
- En fp16 o bf16, la huella de pesos se reduce a unos 0,5 GB, permitiendo inferencia en GPUs consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); para lotes grandes o baja latencia, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers (Pipeline de automatic-speech-recognition), endpoints compatibles; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dje-whisper-v1 | 241,7 M | 30 s por segmento | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning de Whisper-small, WER 0,1257 en evaluacion propia |
| openai/whisper-small | 241,7 M | 30 s por segmento | Apache 2.0 | Hugging Face (ampliamente usado) | Modelo base; referencia de comparacion directa |
| openai/whisper-base | 74,4 M | 30 s por segmento | Apache 2.0 | Hugging Face | Menor precision, menor coste computacional |
| openai/whisper-medium | 769 M | 30 s por segmento | Apache 2.0 | Hugging Face | Mayor precision, requiere mas VRAM |

No se dispone de datos para comparar el rendimiento de dje-whisper-v1 frente a Whisper-small en el mismo conjunto de evaluacion, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Model card incompleta: el autor no documenta el dataset de entrenamiento, los idiomas cubiertos ni los usos previstos, lo que impide evaluar su idoneidad para dominios concretos.
- Sin resultados de benchmarks independientes: el WER de 0,1257 procede de un conjunto de evaluacion no identificado y no es verificable.
- Riesgo de alucinacion: como todo modelo ASR, puede generar texto plausible en segmentos con ruido, silencio o audio ininteligible.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos acusticos, dialectales o de genero.
- Limitacion de contexto: hereda la ventana de 30 segundos por segmento de Whisper; audios mas largos requieren segmentacion manual o pipeline externo.
- Rendimiento multilingue no confirmado: el fine-tuning puede haber degradado el rendimiento en idiomas no representados en el dataset de entrenamiento.
- Cero adopcion: con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio de 9,7 GB: el tamano del repo sugiere la presencia de checkpoints intermedios ademas de los pesos finales, lo que conviene revisar antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdouaziz/dje-whisper-v1
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- Documentacion de transformers sobre ASR: https://huggingface.co/docs/transformers/tasks/asr
