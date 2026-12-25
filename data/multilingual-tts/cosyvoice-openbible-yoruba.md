# multilingual-tts/CosyVoice-OpenBible-Yoruba

## Resumen

CosyVoice-OpenBible-Yoruba es un ajuste fino (fine-tuning) del modelo de sintesis de voz Fun-CosyVoice3-0.5B-2512, desarrollado por el usuario multilingual-tts y publicado en Hugging Face el 22 de diciembre de 2026. El modelo adapta un sistema TTS basado en LLM de 0.5B de parametros al idioma yoruba, entrenandose sobre el subconjunto yoruba del dataset OpenBibleTTS. Resuelve la necesidad de sintesis de voz de calidad para un idioma de bajos recursos como el yoruba, que habitualmente queda fuera de los modelos TTS multilingues generalistas.

El modelo parte de la arquitectura y pesos de Fun-CosyVoice3-0.5B-2512, un TTS basado en un modelo de lenguaje, y anade la capacidad de generar habla en yoruba manteniendo la infraestructura de inferencia del modelo base. El autor reporta un WER medio del 19.2% y una puntuacion UTMOSv2 de 2.78 sobre el conjunto de evaluacion, cifras que sirven como referencia objetiva de la calidad del ajuste. Es relevante ahora porque demuestra que un ajuste fino con una sola GPU L40S y tres epocas es suficiente para cubrir un idioma de bajos recursos con un modelo TTS moderno.

El repositorio ocupa 13.7 GB e incluye pesos en safetensors y ONNX, ademas de artefactos de TensorBoard. La licencia Apache 2.0 facilita su uso en investigacion y en productos comerciales, aunque el modelo base tiene su propia licencia que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LLM (modelo base Fun-CosyVoice3-0.5B-2512) |
| Parametros totales | 0.5B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos ONNX y safetensors; el tag base_model:quantized apunta a una version cuantizada del modelo base) |
| Idiomas soportados | yoruba (yo); el modelo base declara zh, en, fr, es, ja, ko, it, ru, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Fun-CosyVoice3-0.5B-2512, un sistema de sintesis de voz basado en un modelo de lenguaje de 0.5B de parametros. Segun la model card, el entrenamiento se realizo sobre el subconjunto yoruba del dataset OpenBibleTTS, utilizando una sola GPU NVIDIA L40S, con una tasa de aprendizaje de 1e-5, weight decay de 0.01, 2500 pasos de warmup, 3 epocas y 8192 tokens por batch. El proceso de adaptacion se documenta en el repositorio del proyecto adapting-llm-based-tts de McGill-NLP.

No se dispone de informacion detallada sobre la composicion exacta del dataset (numero de horas de audio, horas de hablantes, proceso de limpieza) ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion. El modelo base Fun-CosyVoice3-0.5B-2512 incorpora tecnicas propias de CosyVoice para generacion de voz condicionada por texto y control de estilo, pero la informacion proporcionada no detalla cuales se conservan tras el ajuste fino.

## Capacidades

- Sintesis de voz (text-to-speech) en yoruba a partir de texto escrito.
- Hereda las capacidades del modelo base Fun-CosyVoice3-0.5B-2512: generacion de habla condicionada por texto y, presumiblemente, control de estilo y clonacion de voz, aunque la model card no las documenta explicitamente para este ajuste.
- Soporte de inferencia en formato ONNX, lo que facilita el despliegue en entornos con optimizadores de runtime.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo TTS, no un asistente conversacional.
- Capacidades multilingues: el modelo base declara 9 idiomas (chino, ingles, frances, espanol, japones, coreano, italiano, ruso y aleman), pero el ajuste fines se centra en yoruba; no se garantiza el rendimiento en el resto.

## Casos de uso

- Locucion de contenido religioso y biblico: el dataset de entrenamiento es OpenBibleTTS, por lo que el modelo esta especialmente indicado para narracion de textos biblicos y contenido devocional en yoruba, con calidad de voz adecuada para produccion de audiolibros.
- Audiolibros y narracion articulos: permite convertir textos largos en yoruba en audio para consumo en formato podcast o audiolibro, aprovechando la inferencia ONNX para lotes masivos.
- Accesibilidad para personas con discapacidad visual: lectura automatica de contenidos digitales (noticias, documentos, correos) en yoruba, un idioma con pocas opciones TTS de codigo abierto.
- Educacion y aprendizaje de idiomas: generacion de locuciones en yoruba para materiales didacticos, ejercicios de escucha y contenido educativo para diaspora y estudiantes.
- Interfaces de voz para servicios locales: integracion del modelo en asistentes de voz o sistemas de atencion al cliente en yoruba mediante despliegue ONNX en servidores modestos.
- Investigacion en TTS de bajos recursos: sirve como punto de partida para experimentos de adaptacion a otros idiomas africanos o de comparacion de tecnicas de fine-tuning con una sola GPU.
- Produccion de contenido multimedia para medios yoruba: doblaje de videos, anuncios y contenido para redes sociales en un idioma que habitualmente carece de buenas voces sinteticas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son:

| Metrica | Valor |
|---|---|
| WER medio | 19.2% |
| UTMOSv2 | 2.78 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No hay comparacion publicada con otros modelos TTS en yoruba.

## Requisitos de hardware

- El modelo base tiene 0.5B de parametros; no se detalla la VRAM exacta necesaria para este ajuste, pero un modelo de ese tamano en precision completa puede ejecutarse en GPUs de gama media. El autor lo entreno con una sola NVIDIA L40S (48 GB), aunque no se especifica si fue requisito de VRAM o solo de disponibilidad.
- Cabria esperar que quepa en GPUs de consumo como la RTX 3090 o RTX 4090 en cuantizaciones (ONNX o FP16); el dato de VRAM exacto no esta disponible.
- Opciones de despliegue: la presencia de pesos ONNX facilita la ejecucion con ONNX Runtime; no se documenta integracion nativa con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLMs y no a TTS).
- Latencia y throughput estimados: no disponibles.
- Para inferencia en produccion se recomienda una GPU con al menos 16 GB de VRAM por seguridad, aunque el dato no esta confirmado en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CosyVoice-OpenBible-Yoruba | 0.5B (base) | no disponible | WER 19.2%, UTMOSv2 2.78 en yoruba | Apache 2.0 | Hugging Face |
| Fun-CosyVoice3-0.5B-2512 (base) | 0.5B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros TTS en yoruba | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos alternativos de TTS en yoruba para una comparativa numerica.

## Limitaciones y advertencias

- La evaluacion se limita a un WER medio del 19.2% y UTMOSv2 de 2.78; no hay evaluacion por hablante, genero ni modalidad de texto que permita estimar la varianza del rendimiento.
- Sesgos conocidos: no se documentan. Al entrenarse sobre un corpus biblico, el dominio del texto de entrenamiento es homogeneo y el modelo puede degradarse con texto fuera de ese dominio.
- Riesgo de alucinacion fonetica en nombres propios, siglas o numeros no vistos en el corpus, algo habitual en TTS ajustados a un unico dominio; no hay resultados publicados que lo cuantifiquen.
- El idioma de destino es el yoruba, aunque los metadatos declaran los 9 idiomas del modelo base; no hay evidencia de que el rendimiento en esos otros idiomas se conserve tras el ajuste fino.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero al ser un derivado de Fun-CosyVoice3-0.5B-2512 conviene verificar la licencia del modelo base y sus condiciones para uso comercial.
- Para produccion: no hay informacion sobre latencia, throughput, requisitos exactos de VRAM ni estabilidad del modelo en textos largos, por lo que se recomienda realizar una evaluacion propia antes de integrarlo en un sistema en vivo.
- El repositorio ocupa 13.7 GB e incluye artefactos de TensorBoard y ONNX que no son necesarios para la inferencia; conviene descargar solo los archivos requeridos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multilingual-tts/CosyVoice-OpenBible-Yoruba
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Dataset OpenBibleTTS: https://huggingface.co/datasets/davidguzmanr/open-bible-resources
- Repositorio de adaptacion de TTS basado en LLM: https://github.com/McGill-NLP/adapting-llm-based-tts
