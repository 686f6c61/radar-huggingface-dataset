# apabiekun/ohun-stt-v2

## Resumen

Ohùn v2 es un modelo de reconocimiento automático del habla (ASR) especializado en yoruba y pidgin nigeriano, desarrollado por apabiekun dentro del proyecto Ohùn. Se trata de un fine-tuning de openai/whisper-large-v3-turbo, un transformer encoder-decoder de tipo Whisper con 809 millones de parámetros, adaptado para dos lenguas africanas con recursos limitados y escasa cobertura en los sistemas ASR comerciales. Es la segunda entrega del proyecto, tras Ohùn v1 (basado en whisper-small), y sustituye al modelo pequeño por una base mucho mayor para corregir el bajo rendimiento en yoruba.

El modelo resuelve un problema concreto: el whisper-large-v3-turbo original obtiene un WER del 102,8 % en el test yoruba de FLEURS, es decir, es prácticamente inutilizable en esa lengua. Ohùn v2 baja esa cifra al 36,3 % (30,1 % ignorando tonos) y alcanza un 17,5 % de WER en pidgin nigeriano, superando a alternativas como MMS-1B de Meta (45,4 % en yoruba) o N-ATLaS Yoruba de NCAIR (58,4 %).

La relevancia actual radica en que cubre dos lenguas con millones de hablantes y muy poca presencia en herramientas de voz, con un modelo de tamaño moderado (809 M de parámetros) que puede ejecutarse en CPU a media velocidad de tiempo real y en GPU con holgura. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir-alike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), fine-tuning de openai/whisper-large-v3-turbo |
| Parametros totales | 808.878.080 (aprox. 809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por chunk (Whisper); sin contexto de texto |
| Tipos de cuantizacion | no disponible en la model card; el repo incluye safetensors y ONNX |
| Idiomas soportados | Yoruba (yo) y pidgin nigeriano (pcm); el pidgin se invoca con el token de inglés de Whisper |
| Licencia | CC BY-SA 4.0 (pesos); modelo base MIT |
| Formato de pesos | safetensors y ONNX (tags del repo) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper de OpenAI en su variante large-v3-turbo: un encoder que procesa espectrogramas de audio de 30 segundos y un decoder autorregresivo que genera tokens de texto, con atención completa en el encoder y atención reducida en el decoder para abaratar la inferencia. El fine-tuning se realizó durante 4.000 pasos con batches de 16 clips (65 % yoruba, 35 % pidgin), learning rate 5e-6, optimizador Adafactor y una única NVIDIA L4 durante 5,6 horas.

La composición de datos es relevante: de los clips yoruba, el 75 % provienen de WaZoBiaSpeech Yoruba y el resto de FLEURS y BibleTTS; de los clips pidgin, el 80 % de WaZoBiaSpeech y el 20 % de nigerian-pidgin-1.0. Se aplicaron filtros estrictos: se descartaron clips yoruba sin marcas de tono completas (lo que conservó alrededor del 53 % de WaZoBiaSpeech Yoruba tras deduplicar), se eliminaron etiquetas de anotación como `[um]`, se descartaron clips marcados como poco claros (`[?]`) y se removieron de entrenamiento todas las frases que aparecían en algún test set. No se menciona RLHF ni DPO; es un fine-tuning supervisado sobre transcripciones.

## Capacidades

- Transcripción de voz a texto en yoruba con marcas de tono y puntos bajo las vocales.
- Transcripción de pidgin nigeriano, invocando el token de inglés de Whisper (`language="en"`).
- Procesamiento de audio de 16 kHz mono con remuestreo automático desde el pipeline de transformers.
- Manejo de grabaciones largas mediante chunking de 30 segundos (`chunk_length_s=30`).
- Ejecución en CPU (aproximadamente media velocidad de tiempo real en un portátil de 4 núcleos) y en GPU.
- Exportación a ONNX además de safetensors, para despliegue en runtimes no-PyTorch.
- No soporta tool calling, agentes, visión ni audio multilingüe más allá de las dos lenguas entrenadas.

## Casos de uso

- Subtitulado de contenido audiovisual nigeriano: el modelo transcribe vídeos y podcasts en yoruba y pidgin con un WER de 36,3 % y 17,5 % respectivamente, suficiente para generar subtítulos que un revisor humano corrige, especialmente en las marcas de tono.
- Atención al cliente por voz en pidgin: con un 17,5 % de WER en el test de nigerian-pidgin-1.0, permite transcribir llamadas de clientes nigerófonos para enrutamiento o análisis de sentimiento, aunque no se ha probado en llamadas telefónicas ruidosas.
- Archivado y búsqueda de patrimonio oral: digitalización de grabaciones de cuentos, refranes y música yoruba, aprovechando que el modelo conserva tonos y puntos bajo las vocales, críticos para el significado.
- Investigación lingüística: generación de transcripciones anotadas para corpus de yoruba y pidgin, con la advertencia de que los nombres propios salen deformados y requiere revisión.
- Accesibilidad para hablantes de yoruba y pidgin: dictado y conversión de voz a texto en aplicaciones de accesibilidad, ejecutable en CPU a media velocidad de tiempo real en hardware modesto.
- Preprocesamiento para pipelines de TTS o traducción: transcripción previa de audio en estas lenguas antes de pasarlo a un sistema de traducción o síntesis, teniendo en cuenta que la licencia de WaZoBiaSpeech prohíbe su uso para clonación de voz o TTS.
- Moderación de contenido en plataformas: transcripción de audio generado por usuarios en yoruba y pidgin para aplicar filtros de contenido, con revisión humana por el riesgo de alucinación en nombres y números.

## Benchmarks y rendimiento

Datos publicados en la model card (WER, menor es mejor; entre paréntesis, WER ignorando tonos en yoruba):

| Test set | Ohùn v2 | Ohùn v1 | MMS-1B (Meta) | Whisper-turbo | N-ATLaS Yoruba (NCAIR) |
|---|---|---|---|---|---|
| Yoruba, FLEURS yo_ng test (831 clips) | 36,3 % (30,1 %) | 45,8 % (38,9 %) | 45,4 % (33,5 %) | 102,8 % | 58,4 % |
| Yoruba, WaZoBiaSpeech dev_test limpio (52 clips) | 43,8 % (37,2 %) | 65,1 % (58,5 %) | 58,6 % (51,4 %) | - | - |
| Pidgin, nigerian-pidgin-1.0 test (892 clips) | 17,5 % | 21,1 % | 47,3 % | 48,4 % | - |
| Pidgin, WaZoBiaSpeech dev_test deduplicado (70 clips) | 16,4 % | 15,4 % | 39,8 % | - | - |

Notas del autor: los conjuntos de WaZoBiaSpeech son pequeños (un punto o dos es ruido), por lo que v1 y v2 están empatados en pidgin de WaZoBiaSpeech. El test de nigerian-pidgin-1.0 no comparte frases con el train pero probablemente comparte hablantes. MMS-1B tiene licencia solo para uso no comercial.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los 809 M de parámetros, más el overhead del runtime y del audio; en la práctica, entre 2 y 4 GB.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), A100, H100, RTX 4090, RTX 3090; cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU, donde transcribe a aproximadamente media velocidad de tiempo real en un portátil de 4 núcleos.
- Opciones de despliegue: pipeline de transformers, exportación ONNX incluida en el repo, y por compatibilidad con Whisper, también llama.cpp, faster-whisper y servidores compatibles con la API de Whisper.
- Latencia y throughput: no se publican cifras de throughput; el autor solo indica la velocidad relativa en CPU (media velocidad de tiempo real) y que en GPU es mucho más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER yoruba (FLEURS) | WER pidgin | Licencia |
|---|---|---|---|---|---|
| Ohùn v2 | 809 M | yo, pcm | 36,3 % | 17,5 % | CC BY-SA 4.0 |
| Ohùn v1 | ~244 M (whisper-small) | yo, pcm | 45,8 % | 21,1 % | no disponible en la información |
| MMS-1B (Meta) | 1.000 M | multilingüe | 45,4 % | 47,3 % | solo no comercial |
| Whisper-large-v3-turbo | ~809 M | multilingüe | 102,8 % | 48,4 % | MIT |
| N-ATLaS Yoruba (NCAIR) | no disponible | yo | 58,4 % | - | no disponible |

Ohùn v2 es el mejor de la comparativa en yoruba y pidgin, con la salvedad de que MMS-1B no permite uso comercial y de que los conjuntos de WaZoBiaSpeech son pequeños.

## Limitaciones y advertencias

- Las marcas de tono del yoruba siguen siendo incorrectas con frecuencia: alrededor de 6 puntos del WER de FLEURS corresponden solo a tonos, y los nombres propios salen deformados.
- El pidgin no tiene ortografía fija y las transcripciones de entrenamiento mezclan grafías inglesas y pidgin, por lo que el modelo escribe ambas ("people" y "pipo", "their" y "dia").
- Los números en pidgin pueden salir como palabras que suenan parecido ("4 goals" se convierte en "for goals").
- No se ha probado en llamadas telefónicas ruidosas, voces infantiles ni code-switching intenso con inglés.
- Riesgo de alucinación en pasajes de audio poco claros o con ruido, típico de los modelos Whisper.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución a Ohùn y a los datasets, pero obliga a compartir las adaptaciones bajo la misma licencia.
- La licencia de WaZoBiaSpeech prohíbe usar sus datos para TTS o clonación de voz; este modelo es solo de voz a texto.
- El modelo solo cubre yoruba y pidgin nigeriano; no es un ASR multilingüe general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apabiekun/ohun-stt-v2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Ohùn v1: https://huggingface.co/apabiekun/ohun-stt-v1
- Dataset WaZoBiaSpeech Yoruba: https://huggingface.co/datasets/Africanvoice/yoruba_african_voices
- Dataset WaZoBiaSpeech: https://huggingface.co/datasets/Africanvoice/naija_african_voices
- Dataset Nigerian Pidgin ASR 1.0: https://huggingface.co/datasets/asr-nigerian-pidgin/nigerian-pidgin-1.0
- Paper Nigerian Pidgin ASR: https://arxiv.org/abs/2010.11123
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- BibleTTS (OpenSLR 129): https://www.openslr.org/129/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
