# MrZero0/whisper-small-fub

## Resumen

whisper-small-fub es un adaptador LoRA (PEFT) construido sobre el modelo de reconocimiento automatico del habla openai/whisper-small. Lo publica el usuario MrZero0 en Hugging Face y su objetivo es especializar el modelo base en un dominio o conjunto de datos concreto que el autor no documenta. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador que debe cargarse junto con el modelo base de OpenAI para funcionar.

El modelo base, Whisper small, es un transformer encoder-decoder de aproximadamente 244 millones de parametros, entrenado por OpenAI para transcripcion y traduccion de voz con soporte multilingue. Esta ficha describe exclusivamente el adaptador, cuyas capacidades heredan la arquitectura y el tokenizador del modelo base, mientras que el ajuste fino aporta una mejora medible en el conjunto de evaluacion del autor: una tasa de error de palabra (WER) del 26,04 por ciento y una tasa de error de caracter (CER) del 6,21 por ciento, con una perdida de validacion de 0,3368.

La relevancia de esta publicacion es limitada y practica: sirve como ejemplo de ajuste fino eficiente con LoRA sobre Whisper y como artefacto reutilizable si el dominio de entrenamiento coincide con el del usuario. No obstante, la ausencia de documentacion sobre el dataset, los idiomas y los casos de uso previstos obliga a tratar el modelo con cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer encoder-decoder (Whisper small) |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base tiene ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante PEFT 0.21.2 sobre openai/whisper-small, un modelo encoder-decoder basado en transformer con atencion estandar. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, y genera la transcripcion de forma autorregresiva. El ajuste con LoRA congela los pesos del modelo base e inserta matrices de baja dimension en las capas de atencion, lo que reduce drasticamente el numero de parametros entrenables.

El entrenamiento empleo el optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, una tasa de aprendizaje de 2e-05, scheduler lineal con 500 pasos de calentamiento y 8000 pasos totales, batch de entrenamiento de 16 y de evaluacion de 8, semilla 42 y precision mixta nativa (AMP). Se ejecutaron aproximadamente 3,64 epocas sobre un dataset no especificado. La perdida de validacion descendio de 1,0477 en el paso 500 a 0,3368 en el paso 8000, y el WER bajo de 69,79 a 26,04 por ciento en el mismo intervalo, con una meseta clara a partir del paso 6500. No se documenta el volumen de datos, la composicion del corpus ni si hubo aumento de datos o filtrado.

## Capacidades

- Reconocimiento automatico del habla (ASR) en el dominio del dataset de ajuste, heredando el pipeline de Whisper small.
- Transcripcion de audio con salida de texto y marcas de tiempo, segun las capacidades del modelo base.
- Traduccion de voz a texto e identificacion de idioma, si el ajuste no ha degradado estas habilidades del modelo base.
- Procesamiento de audio en ventanas de hasta 30 segundos por inferencia.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla del propio ASR.
- Capacidades multilingues: no disponibles; el autor no especifica los idiomas del corpus de entrenamiento.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el adaptador puede integrarse en un pipeline de Whisper small para convertir audio en texto en el dominio especifico del corpus de ajuste, con un WER de referencia del 26 por ciento que debe validarse en el dominio real del usuario.
- Subtitulado automatico de contenido audiovisual: gracias a la salida con marcas de tiempo del modelo base, el adaptador puede generar subtitulos sincronizados para videos, siempre que el audio coincida con las caracteristicas del dataset de entrenamiento.
- Procesamiento por lotes de archivos de audio: el tamano reducido del adaptador (repo de 0,0 GB) permite desplegarlo junto al modelo base en servidores modestos y procesar grandes volumenes de grabaciones.
- Experimental con fine-tuning eficiente: sirve como referencia practica para equipos que quieran replicar un ajuste LoRA sobre Whisper con hiperparametros ya validados (lr 2e-05, 8000 pasos, AdamW fused).
- Prototipado de asistentes de voz: el adaptador puede conectarse a un front-end de reconocimiento de voz para demos internas, asumiendo la necesidad de validar el WER en el dominio concreto.
- Investigacion en adaptacion de dominios ASR: util para estudiar como evoluciona el WER y el CER durante el entrenamiento LoRA, dado que la model card publica la curva completa paso a paso.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del conjunto de evaluacion del autor, extraidos de la model card. No se han publicado resultados en benchmarks estandar como LibriSpeech, Common Voice o MLS.

| Metrica | Valor final (paso 8000) | Mejor valor observado |
|---|---|---|
| Perdida de validacion | 0,3368 | 0,3368 |
| WER | 26,0428 % | 26,0203 % (paso 7500) |
| CER | 6,2072 % | 6,2072 % (paso 7000 y 8000) |

No se dispone de comparaciones con otros adaptadores ni con el modelo base sin ajustar en el mismo conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA anade un consumo marginal sobre Whisper small; la inferencia del modelo base en fp16 requiere aproximadamente 1-2 GB de VRAM, y el adaptador apenas suma unos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; en entornos profesionales, A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI para servir el modelo fusionado, y llama.cpp u Ollama solo si se convierte previamente a GGUF (no se proporciona ese formato).
- Latencia y throughput: no disponibles; dependen del hardware y del backend, aunque por el tamano del modelo se esperan latencias bajas en GPUs consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| whisper-small-fub (este) | Adaptador LoRA sobre ~244 M | Ventanas de 30 s | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-small | ~244 M | Ventanas de 30 s | Apache 2.0 | Hugging Face, ampliamente usado |
| openai/whisper-base | ~74 M | Ventanas de 30 s | Apache 2.0 | Hugging Face |
| openai/whisper-medium | ~769 M | Ventanas de 30 s | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en el conjunto de evaluacion del autor, por lo que la comparacion se limita a parametros, licencia y disponibilidad. El adaptador no aporta ventajas medibles frente al modelo base sin una evaluacion en el mismo corpus.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el dominio, los idiomas y la procedencia de los datos, lo que impide garantizar un rendimiento fuera de ese corpus.
- WER del 26 por ciento en el conjunto de evaluacion: es una tasa alta para produccion en la mayoria de dominios; debe validarse antes de desplegar.
- Riesgo de sobreajuste: la curva de validacion se aplana a partir del paso 6500, y el modelo podria degradar habilidades del modelo base no representadas en el corpus.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de acento, genero, edad o idioma.
- Riesgo de alucinacion en la transcripcion: Whisper puede generar texto no presente en el audio, especialmente en segmentos con ruido o silencios, y el ajuste fino no corrige necesariamente este comportamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base y de los datos de entrenamiento, que no se detallan.
- Sin descargas ni validacion de la comunidad: el repositorio tiene 0 descargas y 0 likes, por lo que no existe evidencia externa de su calidad.
- Formato exclusivamente de adaptador: no se distribuyen pesos fusionados ni GGUF, lo que exige cargar el modelo base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrZero0/whisper-small-fub
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentacion de Transformers para Whisper: https://huggingface.co/docs/transformers/model_doc/whisper
