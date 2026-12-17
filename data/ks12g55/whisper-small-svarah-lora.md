# ks12G55/whisper-small-svarah-lora

## Resumen

whisper-small-svarah-lora es un adaptador LoRA (peft) sobre el modelo base openai/whisper-small, desarrollado por el usuario ks12G55, orientado al reconocimiento automatico del habla (ASR) de ingles con acento indio. El adaptador se entrena sobre el dataset Svarah de AI4Bharat (CC BY 4.0), que recoge grabaciones de hablantes nativos indios en ingles, un dominio donde los modelos Whisper genericos suelen degradarse por la variabilidad acentual.

El adaptador tiene rango 32, alpha 64 y aproximadamente 13 millones de parametros entrenados (5,1 % del total del modelo base). El modelo base whisper-small es un transformer encoder-decoder de ~244 millones de parametros con una ventana de contexto de audio de 30 segundos. El objetivo del proyecto es mejorar la transcripcion de ingles con acento indio sin reentrenar el modelo completo, manteniendo el coste de inferencia del modelo base.

La relevancia practica es doble: por un lado, demuestra un flujo de ajuste fino eficiente (LoRA) sobre Whisper para dominios acentuales concretos; por otro, el propio autor documenta de forma transparente que la mejora en Svarah (-1,2 puntos de WER) no es estadisticamente significativa y que el adaptador empeora el rendimiento en ingles general (LibriSpeech-500 pasa de 2,9 % a 4,0 % de WER). Es, por tanto, un experimento reproducible con resultados honestos mas que un adaptador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) con adaptador LoRA (peft) |
| Parametros totales | ~244 M del modelo base; adaptador con ~13 M parametros entrenados (5,1 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s por ventana (Whisper small) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite fp16 y cuantizacion estandar de Whisper) |
| Idiomas soportados | Ingles (con acento indio; evaluado sobre Svarah) |
| Licencia | Adaptador: CC BY 4.0; modelo base: Apache 2.0; codigo: MIT |
| Formato de pesos | safetensors (adaptador LoRA peft); el modelo base se descarga aparte desde openai/whisper-small |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/whisper-small, un transformer encoder-decoder con atencion estandar y prediccion autoregresiva de tokens de texto a partir de caracteristicas log-Mel de audio de 16 kHz. LoRA congela los pesos del modelo base e inserta matrices de bajo rango (r=32, alpha=64) en las capas de atencion, lo que reduce el numero de parametros entrenables a ~13 M (5,1 % del total).

El entrenamiento usa el split de entrenamiento de Svarah (~6,9 h de audio, 79 grupos de hablantes), con 900 pasos a batch efectivo 32, learning rate 5e-4 con decaimiento lineal, precision fp16 y SpecAugment (mask_time_prob 0.05). El mejor checkpoint se selecciona por WER de validacion (paso 800) y el conjunto de test no se usa para ninguna decision. La evaluacion usa decodificacion greedy (num_beams=1), sin timestamps, maximo 225 tokens nuevos, normalizador EnglishTextNormalizer de Whisper, descarte de clips de mas de 30 s y fp16 sobre una Tesla T4.

## Capacidades

- Reconocimiento automatico del habla en ingles con acento indio (transcripcion de audio de hasta 30 s por ventana).
- Transcripcion de audio a texto en formato estandar Whisper (tarea transcribe, idioma en).
- Ajuste ligero sobre el modelo base: se carga con PeftModel sobre openai/whisper-small, sin necesidad de reentrenar el modelo completo.
- Compatibilidad con el ecosistema transformers y peft (WhisperProcessor, WhisperForConditionalGeneration).
- No incluye traduccion, diarizacion, timestamps ni deteccion de idioma como capacidades entrenadas especificas; hereda las del modelo base.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de ASR).

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en India: el adaptador esta ajustado a ingles con acento indio, por lo que puede transcribir grabaciones de centros de contacto donde los modelos genericos tienen mayor tasa de error.
- Subtitulado de contenido audiovisual indio en ingles: util para generar subtitulos de videos, podcasts o clases grabadas con hablantes indios, siempre con un guardia de repeticion por el riesgo de bucles en decodificacion greedy.
- Investigacion sobre ASR acentual: el repositorio incluye el split, el codigo y las predicciones por clip, lo que permite reproducir el experimento y comparar tecnicas de adaptacion LoRA sobre Whisper.
- Evaluacion comparativa de adaptadores: sirve como referencia para medir el compromiso entre mejora en dominio (Svarah) y degradacion en ingles general (LibriSpeech).
- Prototipado de pipelines de transcripcion con presupuesto de GPU limitado: al mantener el tamano de whisper-small, puede ejecutarse en GPUs consumer (por ejemplo, T4 o RTX 4090) con fp16.
- Generacion de datasets etiquetados en dominios acentuales: transcripcion de audio no etiquetado de hablantes indios para construir corpus de entrenamiento o validacion.
- Demo local comparativa: el repositorio del autor incluye una demo lado a lado (modelo original frente a adaptado) para inspeccionar diferencias cualitativas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (Svarah test: 21 grupos de hablantes reservados, 1227 clips; WER con intervalo de confianza al 95 % por bootstrap a nivel de hablante, 1000 remuestreos):

| Modelo | WER Svarah test (IC 95 %) | WER LibriSpeech-500 |
|---|---:|---:|
| whisper-small, zero-shot | 10,5 % (7,1 %–15,1 %) | 2,9 % |
| whisper-large-v3-turbo, zero-shot | 7,2 % | ver RESULTS.md |
| whisper-small + este adaptador | 9,3 % (5,7 %–14,0 %) | 4,0 % |

Cambio en Svarah test: -1,2 puntos (IC 95 % de -6,7 a +2,7 puntos), no significativo. Cambio en LibriSpeech-500: +1,1 puntos, significativo y peor. El autor indica que una ejecucion anterior perdida con la misma configuracion obtuvo 7,8 % en test, por lo que la variabilidad entre semillas es alta.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base whisper-small en fp16 ocupa aproximadamente 0,5 GB de pesos; con activaciones y procesador de audio, el consumo practico ronda 1–2 GB. El adaptador LoRA anade ~13 M parametros (~26 MB en fp16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor evaluo en una Tesla T4. Funciona en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: transformers + peft (flujo oficial documentado), y en general los backends compatibles con Whisper (por ejemplo, vLLM o llama.cpp no aplican de forma nativa a Whisper; si aplican frameworks de ASR como faster-whisper, aunque el adaptador LoRA requiere cargarlo con peft sobre el modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica fp16 sobre Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER Svarah test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small zero-shot | ~244 M | 30 s | 10,5 % | Apache 2.0 | Hugging Face (openai/whisper-small) |
| whisper-small + este adaptador | ~244 M + 13 M LoRA | 30 s | 9,3 % (no significativo) | CC BY 4.0 (adaptador) / Apache 2.0 (base) | Hugging Face (ks12G55/whisper-small-svarah-lora) |
| whisper-large-v3-turbo zero-shot | no disponible en la informacion | 30 s | 7,2 % | Apache 2.0 | Hugging Face (openai/whisper-large-v3-turbo) |

El adaptador mejora ligeramente sobre whisper-small zero-shot en Svarah, pero queda por detras de whisper-large-v3-turbo zero-shot (7,2 %). Frente a whisper-small, el coste es una degradacion significativa en ingles general (LibriSpeech-500: 2,9 % a 4,0 %).

## Limitaciones y advertencias

- Svarah no incluye identificadores de hablante; los hablantes se reconstruyeron a partir de metadatos demograficos ("pseudo-hablantes"), lo que introduce incertidumbre en la evaluacion.
- Los intervalos de confianza son amplios (21 grupos de test) y la mejora en Svarah no es estadisticamente significativa.
- Una sola semilla de entrenamiento; una ejecucion anterior con la misma configuracion obtuvo 7,8 % en test, lo que indica alta variabilidad entre ejecuciones.
- La decodificacion greedy a veces entra en bucles (repite una frase hasta el limite de tokens), tanto en el modelo original como en el adaptado; se recomienda un guardia de repeticion en produccion.
- El WER en ingles general (LibriSpeech) empeora de forma significativa, por lo que no es adecuado como sustituto general de whisper-small.
- No evaluado en Hinglish con cambio de codigo ni en vocabulario de dominio (nombres de producto).
- Licencia del adaptador CC BY 4.0 (derivada de Svarah, CC BY 4.0, (c) AI4Bharat): requiere atribucion; el modelo base es Apache 2.0 y el codigo MIT.
- Uso comercial posible bajo CC BY 4.0 con atribucion, pero el rendimiento no significativo y la degradacion en ingles general desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ks12G55/whisper-small-svarah-lora
- Repositorio de codigo, split y predicciones: https://github.com/kumarswamyg2005/svara-tune
- Informe completo de resultados: https://github.com/kumarswamyg2005/svara-tune/blob/main/reports/RESULTS.md
- Dataset Svarah (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Svarah
- Modelo base: https://huggingface.co/openai/whisper-small
