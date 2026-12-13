# gguf-org/cantonese-gguf

## Resumen

cantonese-gguf es un repositorio de cuantizaciones en formato GGUF del modelo cantonese-1.2-0.6b, desarrollado originalmente por cantonese-dev y empaquetado por gguf-org. Se trata de un modelo de síntesis de voz (text-to-speech) especializado en cantonés, no de un modelo de lenguaje generativo de texto. El modelo base declarado en la model card incluye varias versiones de la familia cantonese (0.6b y 1.7b), aunque el binario principal empaquetado corresponde a la variante de 0.6b.

El modelo resuelve el problema de generar habla natural en cantonés a partir de texto, con soporte para diseño de voz (voice design) mediante instrucciones en lenguaje natural y clonación de voz (voice clone) a partir de una muestra de referencia. La versión 1.2 del modelo base se entrenó con un dataset de YouTube de 8 GB (cantonese-yt-8gb) y la versión 1.3 con un dataset distinto orientado a mejorar el control de voz; el adaptador incluido en el repo se entrenó con el dataset de v1.3 para combinar la naturalidad de v1.2 con el control de v1.3.

El repositorio tiene 17.613 descargas y 5 likes, con un tamaño de 33,2 GB, lo que refleja la presencia de múltiples cuantizaciones y variantes. La licencia es Apache 2.0. El dato de parámetros en safetensors (914.643.008) corresponde al modelo base cantonese-1.2-0.6b, coherente con la denominación "0.6b" aunque el recuento real supera los 900 millones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en estructura "cantonese"; la model card menciona una estructura previa denominada "qwen3-tts") |
| Parametros totales | 914.643.008 (safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0, f8_e4m3 (la model card indica que f8_e4m3 ofrece mejor calidad que q8_0); adaptadores en f16 |
| Idiomas soportados | cantonés (yue); no se detallan otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con codec model GGUF separado, p. ej. tts-tokenizer-12hz-q8_0.gguf y qwen-tokenizer-12hz-nvfp4.gguf) |

## Arquitectura y entrenamiento

La model card describe una "nueva estructura de modelo" denominada `cantonese`, que sustituye a la estructura anterior basada en `qwen3-tts`. Esta nueva estructura soporta clonación de voz y diseño de voz por defecto, incluso sin adaptador LoRA, y sirve como modelo base susceptible de fine-tuning. El pipeline incluye un modelo de códec de audio separado (tts-tokenizer-12hz) que convierte entre audio y tokens, y el modelo TTS propiamente dicho genera los tokens de audio a partir del texto y de una instrucción de estilo.

En cuanto a datos de entrenamiento, la model card menciona que la versión v1.2 se entrenó con el dataset cantonese-yt-8gb (8 GB de audio de YouTube en cantonés), mientras que v1.3 se entrenó con un dataset diferente orientado a mejorar el diseño de voz. El adaptador incluido (pig_cantonese_0.6b_adapter) se entrenó con el dataset de v1.3 para intentar combinar la naturalidad de v1.2 con el control de voz de v1.3. No se detallan el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (TTS) en cantonés a partir de texto.
- Diseño de voz (voice design): permite especificar el timbre mediante instrucciones en lenguaje natural, por ejemplo "A warm, low female voice, speaking slowly".
- Clonación de voz (voice clone): a partir de un audio de referencia, con o sin texto de referencia (modo ICL).
- Soporte de adaptadores LoRA en formato GGUF para modular el estilo o la voz.
- Soporte de modelo de códec de audio configurable (tts-tokenizer-12hz en q8_0 o qwen-tokenizer-12hz en nvfp4).
- Generación de audio en formato WAV y MP3 (según los ejemplos de la model card).
- Fine-tuning del modelo base (la model card lo describe como base fine-tuneable).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Generación de audiolibros y narración en cantonés: el modelo sintetiza texto largo con control de estilo mediante instrucciones de voz, adecuado para contenido editorial en cantonés.
- Doblaje y localización de vídeo: combinado con la clonación de voz, permite replicar el timbre de un actor original en la versión cantonesa.
- Asistentes de voz para atención al cliente en cantonés: el diseño de voz permite definir un timbre corporativo consistente y el modelo base es fine-tuneable para dominios específicos.
- Accesibilidad: conversión de texto a voz para usuarios con discapacidad visual o dificultades de lectura en cantonés, con voces naturales y control de velocidad.
- Creación de contenido para redes sociales: generación rápida de locuciones en cantonés con estilos de voz variados (femenino, masculino, grave, suave).
- Prototipado de productos de voz: al ser un modelo de 0.6b cuantizado en GGUF, permite iterar localmente sin infraestructura de GPU dedicada, usando el binario `gguf` con códec incluido.
- Investigación en TTS multilingüe y de bajos recursos: sirve como base fine-tuneable para otras variedades del chino o para estudiar clonación y diseño de voz en cantonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 914 millones de parámetros, una cuantización q8_0 ocupa aproximadamente 1 GB para los pesos del modelo, más el códec de audio (tts-tokenizer-12hz) y el adaptador opcional en f16; el total en VRAM dependerá de la implementación.
- GPU recomendadas: no especificadas en la model card. Por tamaño, el modelo debería caber en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la documentación.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 0.6b, pero no confirmado.
- Opciones de despliegue: el binario `gguf` (con flags `--adapter`, `--codec-model`, `--instruction`, `-r`, `--reference-text`, `-t`, `-o`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cantonese-gguf (este) | 914.643.008 | no disponible | cantonés | apache-2.0 | GGUF |
| cantonese-dev/cantonese-1.2-1.7b | no disponible | no disponible | cantonés | no disponible | safetensors (base) |
| cantonese-dev/cantonese-1.7b-v1.1 | no disponible | no disponible | cantonés | no disponible | safetensors (base) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Es un modelo de síntesis de voz, no un modelo de lenguaje: no genera texto, no razona ni responde preguntas.
- La model card advierte que v1.2 produce habla más natural y fluida pero tiene problemas en el diseño de voz, mientras que v1.3 mejora el diseño de voz pero puede sonar menos natural; el adaptador intenta mitigar esta disyuntiva, pero el equilibrio no está garantizado.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; no se documentan salvaguardas en la model card.
- El modelo está especializado en cantonés; no se documenta soporte de otros idiomas.
- No se detallan sesgos conocidos ni tasas de alucinación (no aplica en el sentido de texto, pero sí posibles artefactos de audio).
- La licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento proviene de YouTube (cantonese-yt-8gb), lo que puede plantear dudas sobre los derechos de los datos originales.
- El repositorio incluye múltiples variantes y adaptadores; es necesario seleccionar correctamente el binario y el códec compatible (tts-tokenizer-12hz-q8_0.gguf para la estructura nueva, qwen-tokenizer-12hz-nvfp4.gguf para las variantes v1.2 y v1.3).
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gguf-org/cantonese-gguf
- Modelo base cantonese-1.7b-v1.1: https://huggingface.co/cantonese-dev/cantonese-1.7b-v1.1
- Dataset cantonese-yt-8gb: https://huggingface.co/datasets/cantonese-dev/cantonese-yt-8gb
- Repositorio de audio de ejemplo (cantonese-tts-gguf): https://huggingface.co/gguf-org/cantonese-tts-gguf
