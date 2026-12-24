# aw00987/sensevoice-small-mnn

## Resumen

SenseVoiceSmall (MNN, modified graph) es una conversión al formato MNN del modelo de reconocimiento automático de voz SenseVoiceSmall, desarrollado originalmente por el laboratorio Tongyi de Alibaba (FunAudioLLM). El repositorio, publicado por el usuario aw00987, adapta el grafo original para que la longitud de la máscara se derive de la forma del tensor de entrada, lo que facilita el relleno (padding) a una longitud fija y la inferencia sobre GPU. Los pesos se exportan en precisión fp16 dentro de un único fichero `model.mnn`.

El modelo resuelve la tarea de transcripción de voz a texto (ASR) y se distribuye como artefacto listo para motores de inferencia MNN, una alternativa ligera a ONNX Runtime o PyTorch orientada a despliegue en dispositivos y entornos con recursos limitados. Su relevancia radica en ofrecer una vía de ejecución optimizada del modelo original sin depender del stack de FunASR, manteniendo la licencia del proyecto original.

El repositorio ocupa 0,5 GB e incluye el grafo MNN, el vocabulario (`tokens.txt`) y los parámetros de normalización de características (`cmvn.txt`). No se publican datos de arquitectura, número de parámetros ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de FunAudioLLM/SenseVoiceSmall; grafo MNN modificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos en `model.mnn`) |
| Idiomas soportados | ja (japonés, según la model card) |
| Licencia | other (FunASR Model Open Source License Agreement) |
| Formato de pesos | MNN (`model.mnn`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El repositorio es una conversión del modelo base FunAudioLLM/SenseVoiceSmall: se modificó el grafo ONNX para que la longitud de la máscara se obtenga de la forma del tensor de entrada `x`, lo que permite rellenar a una longitud fija y ejecutar la inferencia en GPU, y posteriormente se exportó a formato MNN con pesos en fp16.

Tampoco se documentan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Los ficheros auxiliares incluidos (`tokens.txt` y `cmvn.txt`) provienen del modelo original y contienen, respectivamente, el vocabulario y los parámetros de normalización de características (CMVN) necesarios para el preprocesado de audio.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto, tarea principal declarada en el pipeline (`automatic-speech-recognition`).
- Soporte de idioma japonés (`ja`) según la model card; no se documentan otros idiomas.
- Inferencia en formato MNN con pesos fp16, orientada a despliegue ligero y ejecución en GPU mediante padding a longitud fija.
- Preprocesado de características incluido mediante `cmvn.txt` y vocabulario en `tokens.txt`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de audio en japonés en aplicaciones móviles o de escritorio: el formato MNN y los pesos fp16 permiten integrar el modelo en apps nativas con motores MNN, reduciendo el consumo de memoria frente a una ejecución en PyTorch.
- Subtitulado y generación de actas: el modelo puede transcribir grabaciones de reuniones o vídeos en japonés para producir subtítulos o resúmenes posteriores.
- Procesamiento por lotes en servidores con GPU: la modificación del grafo para rellenar a longitud fija facilita agrupar audios de distinta duración en lotes y ejecutarlos en GPU con latencia más predecible.
- Asistentes de voz en dispositivos embebidos: al ser un artefacto MNN ligero (repo de 0,5 GB), encaja en dispositivos con recursos limitados que ya usan el runtime MNN.
- Indexación y búsqueda de contenido audiovisual: transcripción masiva de archivos de audio en japonés para alimentar motores de búsqueda o sistemas de recuperación de información.
- Integración en pipelines de análisis de llamadas o atención al cliente: conversión de grabaciones a texto para su posterior clasificación o análisis con modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,5 GB y los pesos están en fp16, por lo que el modelo es apto para GPUs con poca memoria (orientativamente, menos de 2 GB de VRAM para pesos y buffers, estimación no confirmada por el autor).
- GPU recomendadas: no disponibles; el autor indica que la modificación del grafo facilita la inferencia en GPU, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido del artefacto, aunque no hay datos oficiales.
- Opciones de despliegue: runtime MNN (formato nativo `model.mnn`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| aw00987/sensevoice-small-mnn | no disponible | no disponible | ja | other (FunASR Model License) | MNN (fp16) |
| FunAudioLLM/SenseVoiceSmall | no disponible | no disponible | no disponible en esta ficha | other (FunASR Model License) | no disponible en esta ficha |
| Otras alternativas ASR ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base FunAudioLLM/SenseVoiceSmall, del que este repositorio es una conversión a MNN con grafo modificado. No se dispone de datos de parámetros, contexto ni rendimiento para establecer comparativas cuantitativas con otros modelos ASR.

## Limitaciones y advertencias

- La model card solo declara soporte de japonés (`ja`); no se garantiza el rendimiento en otros idiomas.
- No se publican métricas de precisión (WER/CER) ni benchmarks; no es posible evaluar la calidad de la transcripción a partir de la información disponible.
- La licencia es "other" (FunASR Model Open Source License Agreement): es necesario revisar sus términos antes de cualquier uso comercial.
- El repositorio es una conversión de terceros (usuario aw00987) y no está mantenido por el equipo original de FunAudioLLM; la reproducibilidad y el soporte no están garantizados.
- La modificación del grafo (máscara derivada de la forma de la entrada) implica relleno a longitud fija; audios muy largos o muy cortos pueden requerir gestión explícita del padding.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aw00987/sensevoice-small-mnn
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia del modelo (FunASR): https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
