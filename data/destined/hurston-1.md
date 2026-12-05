# destined/hurston-1

## Resumen

Hurston-1 es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario `destined` y publicado en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base `maya-research/maya1`, orientado a la generación de habla sintética con acentos específicos: inglés africano y inglés estadounidense sureño, además de un enfoque particular en escenarios de telefonía de banda estrecha (narrowband). El modelo tiene 3.300.928.512 parámetros (aproximadamente 3,3 mil millones) y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo aborda un problema concreto en el ámbito del TTS: la escasez de voces sintéticas que reproduzcan acentos no estándar del inglés y que funcionen correctamente en condiciones de audio degradado, como las que impone la telefonía tradicional (muestreo a 8 kHz, ancho de banda limitado). Frente a los sistemas TTS centrados en inglés estándar de alta fidelidad, Hurston-1 prioriza la inteligibilidad y el timbre en contextos de audio comprimido.

Es relevante para desarrolladores que construyan sistemas de voz interactiva (IVR, asistentes telefónicos, audiolibros con acento) y para investigadores interesados en la adaptación de modelos TTS a dominios acústicos específicos mediante finetuning. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en el modelo base maya-research/maya1; arquitectura interna no especificada en la información proporcionada) |
| Parametros totales | 3.300.928.512 (~3,3 mil millones) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un finetune del modelo base `maya-research/maya1`, etiquetado como `llama` en los tags de Hugging Face. Esto sugiere que el modelo base emplea una arquitectura de tipo transformer con componentes derivados de la familia Llama, aunque la información proporcionada no confirma la composición exacta ni si incorpora módulos específicos de decodificación de audio (codec, vocoder o similar).

En cuanto al entrenamiento, los tags indican un ajuste fino orientado a acentos (`accents`, `african-english`, `southern-american-english`) y a telefonía de banda estrecha (`telephony`, `narrowband`, `nb-tts`). No se especifican en la información disponible el número de tokens de audio utilizados, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Generación de habla con acento africano del inglés (`african-english`).
- Generación de habla con acento estadounidense sureño (`southern-american-english`).
- Optimización para audio de banda estrecha y telefonía (`narrowband`, `nb-tts`, `telephony`), es decir, para condiciones de muestreo reducido y ancho de banda limitado.
- Producción de habla sintética (`synthetic-speech`) para aplicaciones de voz.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento (thinking mode).

## Casos de uso

- Sistemas IVR y atención telefónica automatizada: el modelo está específicamente ajustado para telefonía de banda estrecha, por lo que puede generar mensajes de voz inteligibles en canales de 8 kHz típicos de centralitas y líneas telefónicas.
- Audiolibros y contenido narrado con acentos específicos: permite producir narraciones con acento africano del inglés o sureño estadounidense, útil para editoriales que quieran diversificar sus catálogos de audio.
- Doblaje y localización de contenido: generación de voces con acentos no estándar para videojuegos, series o material formativo dirigido a audiencias concretas.
- Asistentes de voz para aplicaciones móviles en redes de baja calidad: al estar optimizado para narrowband, mantiene la inteligibilidad en conexiones móviles degradadas.
- Investigación en TTS y acentos: sirve como punto de partida para estudiar la adaptación de modelos TTS a dominios acústicos y variantes dialectales mediante finetuning.
- Generación de datasets de voz sintética: puede emplearse para aumentar corpus de audio con acentos poco representados en conjuntos de datos abiertos.
- Pruebas de accesibilidad y prototipado de interfaces habladas: permite generar avisos y mensajes de voz en fase de diseño sin depender de grabaciones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3,3 mil millones de parámetros en precisión completa (fp32) requeriría aproximadamente 13 GB solo para los pesos, y en fp16 alrededor de 6,6 GB; estas cifras son estimaciones genéricas y no proceden de la documentación del modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado por la información disponible; por el tamaño del modelo, es plausible en GPUs con 8-16 GB de VRAM en precisión reducida, pero no está verificado.
- Opciones de despliegue: no disponible en la información proporcionada (no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS con acentos específicos y orientación a telefonía de banda estrecha) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar su uso automatizado en pipelines.
- Solo soporta inglés (`en`); no se documenta cobertura multilingüe.
- El modelo está especializado en dos acentos concretos (africano del inglés y sureño estadounidense), lo que reduce su versatilidad frente a TTS de propósito general.
- La orientación a banda estrecha puede implicar que la calidad en audio de alta fidelidad no sea óptima; no se documentan métricas de calidad (MOS, WER) en la información disponible.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos; en TTS, el riesgo principal es la generación de prosodia o pronunciación incorrecta en textos fuera del dominio de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un finetune del modelo base `maya-research/maya1`, conviene verificar las condiciones de dicho modelo base antes de su explotación comercial.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción sin pruebas previas.
- El número de descargas (140) y likes (24) es bajo, lo que sugiere poca validación por parte de la comunidad; debe evaluarse con cautela antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/destined/hurston-1
- Modelo base: https://huggingface.co/maya-research/maya1
