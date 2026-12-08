# laion/Humaneness-Voice-Large-1.7-GP-DPO-6k

## Resumen

Humaneness Voice Large 1.7 — GP-DPO 6k es un modelo de sintesis de voz (text-to-speech) expresivo y multilingue desarrollado por LAION, obtenido mediante fine-tuning con DPO (Direct Preference Optimization) del modelo base laion/Humaneness-Voice-Large-1.7. El modelo resuelve el problema de la inconsistencia de voz en sintesis zero-shot: a partir de un audio de referencia de 5 a 15 segundos, genera habla que preserva la identidad vocal del hablante con mucha mayor fidelidad que el modelo base, y elimina artefactos como finales truncados o balbuceo.

El repositorio contiene tanto el modelo fusionado listo para usar (pesos raiz en FP32, resultado de fusionar el LoRA `cont_r32_ep1` sobre el base a lo largo de 146 capas) como seis adaptadores LoRA independientes (`cont_r32` y `scratch_r128`, epocas 1 a 3) entrenados sobre 57.750 pares de preferencia multilingues que cubren 5.771 voces distintas. La arquitectura se apoya en el codec de audio MOSS-Audio-Tokenizer-v2 de OpenMOSS para la tokenizacion y decodificacion del habla.

Es relevante porque demuestra que DPO aplicado a TTS mejora de forma medible la consistencia de hablante (similitud de voz de 0,6820 frente a 0,48 del base en habla calmada) y reduce drasticamente la tasa de error de continuacion (0,29 %, unas 45 veces menor), con soporte para cinco idiomas: ingles, aleman, frances, espanol y neerlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en codec de audio MOSS-Audio-Tokenizer-v2; transformador con 146 capas segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32; adaptadores LoRA en safetensors) |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo fusionado en raiz y adaptadores LoRA de 96 MB y 385 MB) |

## Arquitectura y entrenamiento

El modelo parte de laion/Humaneness-Voice-Large-1.7, un sistema TTS que opera sobre tokens de audio generados por el codec MOSS-Audio-Tokenizer-v2. La inferencia se realiza mediante el script `infer.py` incluido, que carga el modelo, el codec y expone una API de generacion de codigos de audio a partir de texto, un prompt de estilo y un audio de referencia del hablante. El modelo fusionado aplica el LoRA `cont_r32_ep1` en FP32 sobre las 146 capas del base, con una diferencia lineal maxima de 3,34e-6 respecto a la version sin fusionar, lo que garantiza una equivalencia practica total.

El entrenamiento emplea DPO sobre preferencias de voz: 57.750 pares multilingues construidos a partir del dataset laion/Humaneness-Voice-Large-1.7-GP-DPO-6k-Dataset y de laion/6k-diverse-reference-voices (5.771 voces). Se entrenaron dos variantes de rango LoRA (`cont_r32` y `scratch_r128`) durante tres epocas cada una, y se selecciono `cont_r32_ep1` como mejor checkpoint. La innovacion principal es el uso de DPO especifico para consistencia de hablante y calidad de finales, en lugar del ajuste supervisado clasico.

## Capacidades

- Sintesis de voz zero-shot con preservacion de la identidad vocal a partir de una referencia de 5 a 15 segundos.
- Generacion de habla expresiva con control de estilo mediante prompts de texto (tono, calidez, naturalidad).
- Consistencia de hablante en conversaciones multi-turno y prefijos largos.
- Finales limpios: 100 de 100 generaciones sin truncamiento en la evaluacion, frente a 86 de 100 del base.
- Ausencia de balbuceo y palabras extra: 0 cortes en 80 muestras y 0 palabras anadidas.
- Soporte multilingue en ingles, aleman, frances, espanol y neerlandes.
- Generacion controlada por duracion (`seconds`) y semilla (`seed`) para reproducibilidad.
- Ajuste de cfg (classifier-free guidance) para modular la fidelidad a la referencia.
- Capacidad de cargar adaptadores LoRA de forma opcional sobre el modelo base.

## Casos de uso

- Audiolibros y narracion: el modelo mantiene una voz consistente a lo largo de textos largos y produce finales limpios, lo que evita cortes audibles entre parrafos y permite narrar con una unica identidad vocal derivada de una muestra de referencia.
- Doblaje y localizacion: con soporte para cinco idiomas europeos, se puede generar la misma voz de referencia en espanol, aleman, frances o neerlandes, util para localizar contenido manteniendo la identidad del actor original.
- Asistentes de voz y atencion al cliente: la consistencia multi-turno (similitud de 0,6069 en prefijos multi-turno) permite mantener una voz estable en conversaciones largas, algo critico para agentes telefonicos automatizados.
- Accesibilidad y lectores de pantalla: la preservacion de la voz del usuario a partir de una grabacion corta permite generar lecturas personalizadas con la propia identidad vocal del hablante.
- Creacion de contenido y podcasts: el control de estilo mediante prompts permite generar locuciones con tono calido o conversacional, y la reproducibilidad por semilla facilita iterar sobre tomas concretas.
- Prototipado de voces en videojuegos: los adaptadores LoRA ligeros (96 MB) permiten probar variantes de voz y epocas sin recargar el modelo completo, agilizando la seleccion de personajes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 20 hablantes multilingues completamente no vistos:

| Metrica | GP-DPO 6k | Base Large 1.7 |
|---|---|---|
| Similitud de voz (habla calmada) | 0,6820 | 0,48 (inferido del delta +0,202) |
| Similitud de voz (prefijo multi-turno) | 0,6069 | 0,38 (inferido del delta +0,227) |
| WER de continuacion | 0,29 % | aprox. 13 % (45x mayor) |
| Finales limpios | 100 / 100 | 86 / 100 |
| Cortes / palabras extra | 0 / 80 cortes, 0 palabras extra | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo TTS.

## Requisitos de hardware

- VRAM estimada: la model card indica un minimo de 16 a 24 GB de VRAM en GPU CUDA para el modelo fusionado en FP32.
- GPU recomendadas: no se especifican modelos concretos; por VRAM encajan A100 (40/80 GB), H100, L40S y RTX 4090 (24 GB) en el limite superior del rango.
- GPU de consumo: cabe en RTX 4090 y, en el limite, en GPUs de 16 GB; no se garantiza en tarjetas de 8-12 GB sin cuantizacion, que no esta documentada.
- Despliegue: script `infer.py` incluido, carga via `AutoModel` de transformers, soporte de CUDA graphs y servicio Robby segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias: torch, safetensors, transformers, huggingface_hub, soundfile, scipy, numpy, mas el codec OpenMOSS-Team/MOSS-Audio-Tokenizer-v2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Humaneness Voice Large 1.7 GP-DPO 6k | no disponible | no disponible | en, de, fr, es, nl | cc-by-4.0 | Fine-tuning DPO sobre base LAION; similitud de voz 0,6820 |
| Humaneness Voice Large 1.7 (base) | no disponible | no disponible | no disponible | no disponible | Modelo base sin DPO; similitud 0,48 y 86/100 finales limpios |
| Otros TTS open source (p. ej. XTTS, Bark, MOSS-TTS) | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |

No se dispone de datos verificados de otros modelos TTS comparables en la informacion proporcionada; la unica comparacion solida es contra el modelo base de la misma familia.

## Limitaciones y advertencias

- Requiere un audio de referencia limpio de un solo hablante de 5 a 15 segundos; referencias ruidosas o con multiples hablantes degradan la consistencia.
- Solo cubre cinco idiomas (en, de, fr, es, nl); no hay soporte documentado para otras lenguas.
- No se han publicado datos sobre sesgos de generacion, acentos o variedades dialectales dentro de cada idioma.
- Riesgo de alucinacion o desviacion en la prosodia con textos muy largos o prompts de estilo ambiguos; la model card recomienda usar el formato GENERAL/SCRIPT.
- Los requisitos de 16-24 GB de VRAM limitan el despliegue en hardware de consumo de gama media.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del codec MOSS-Audio-Tokenizer-v2 y del modelo base, que pueden tener terminos propios.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes, por lo que carece de validacion independiente de la comunidad.
- No se documentan tecnicas de cuantizacion, lo que puede complicar el despliegue en entornos con VRAM ajustada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k
- Modelo base: https://huggingface.co/laion/Humaneness-Voice-Large-1.7
- Dataset de entrenamiento: https://huggingface.co/datasets/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k-Dataset
- Voces de referencia: https://huggingface.co/datasets/laion/6k-diverse-reference-voices
- Codec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
