# jurabeka/uzbek_stt_v1.cpp

## Resumen

uzbek_stt_v1.cpp es la conversion al formato nativo `ggml` de whisper.cpp del modelo Kotib/uzbek_stt_v1, un Whisper-medium ajustado (fine-tuned) para reconocimiento automatico del habla en uzbek. Lo publica el usuario jurabeka y su proposito es permitir la inferencia local del modelo sin depender de PyTorch ni de la pila de Transformers, usando la implementacion en C/C++ de whisper.cpp. El modelo base es `openai/whisper-medium`, del que hereda la arquitectura encoder-decoder transformer de Whisper.

La relevancia de esta ficha es practica: el repositorio incluye dos artefactos listos para ejecutar (pesos f16 completos de 1,5 GB y una version cuantizada q5_0 de 515 MB), lo que baja mucho el umbral de hardware para desplegar ASR en uzbek. El uzbek es un idioma de bajos recursos en el ecosistema ASR, y disponer de una variante ejecutable en CPU con whisper.cpp simplifica su integracion en aplicaciones de escritorio, plugins de streaming y pipelines sin GPU.

No se dispone de informacion sobre el proceso de fine-tuning del modelo original (datos, horas de audio, hiperparametros) ni de resultados de evaluacion en la informacion proporcionada. La model card del repositorio convertido se limita a describir los ficheros, el uso con whisper-cli y el plugin OBS LocalVocal, y los detalles de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-medium (encoder-decoder transformer) convertido a ggml |
| Parametros totales | no disponible (Whisper-medium tiene 769 M en su version original, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | f16 (completa) y q5_0 |
| Idiomas soportados | uzbek (uz) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (.bin): `ggml-uzbek-medium.bin` (1,5 GB) y `ggml-uzbek-medium-q5_0.bin` (515 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper-medium de OpenAI: un transformer encoder-decoder con atencion completa, entrenado originalmente para transcripcion multilingue y traduccion de voz. El modelo aqui publicado es un ajuste fino de esa base para uzbek, segun indica la model card al referenciar Kotib/uzbek_stt_v1 como modelo fuente. No se detalla en la informacion disponible el volumen de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos o correccion de transcripciones.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en la distribucion: la conversion se realizo con el script `convert-h5-to-ggml.py` de whisper.cpp y la cuantizacion con la herramienta `whisper-quantize` en modo q5_0. Esto produce un binario autocontenido que elimina la dependencia de frameworks de deep learning y permite ejecucion en CPU con buena velocidad, a costa de perder la interoperabilidad directa con la API de Transformers.

## Capacidades

- Transcripcion de voz a texto en uzbek (ASR) sobre audio de hasta 30 segundos por ventana.
- Deteccion automatica de idioma opcional en whisper.cpp (aunque el modelo esta especializado en uzbek).
- Ejecucion local sin GPU mediante whisper.cpp.
- Integracion como filtro de audio en OBS mediante el plugin LocalVocal para subtitulado en directo.
- Uso por linea de comandos con `whisper-cli`, apto para scripts y automatizacion.
- No se documentan capacidades de traduccion, diarizacion de hablantes ni marcas de tiempo a nivel de palabra en la informacion proporcionada.

## Casos de uso

- Subtitulado en directo en OBS: anadiendo el filtro LocalVocal y cargando `ggml-uzbek-medium-q5_0.bin`, se obtienen subtitulos en uzbek sobre la senal de audio sin salir del equipo, util para creadores de contenido en uzbek.
- Transcripcion por lotes en servidores sin GPU: con `whisper-cli` y el modelo q5_0 (515 MB), se pueden procesar archivos WAV en pipelines de CPU para archivar reuniones o entrevistas.
- Aplicaciones de escritorio: el binario ggml se enlaza facilmente en herramientas C/C++ o mediante bindings, lo que permite incorporar dictado por voz en uzbek sin dependencias de Python.
- Investigacion linguistica: transcripcion de corpus orales en uzbek para analisis lexico o sociolinguistico, con la ventaja de que el modelo corre en portatiles.
- Prototipado rapido de asistentes de voz: la version f16 permite comparar calidad frente a la cuantizada antes de decidir el despliegue definitivo.
- Sistemas de atencion al ciudadano en uzbek: transcripcion de llamadas o mensajes de voz en entornos con hardware modesto, dado el bajo requisito de memoria del modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo q5_0 ocupa 515 MB en disco y requiere del orden de 1 GB de RAM en ejecucion; la version f16 (1,5 GB) requiere aproximadamente 2-3 GB.
- GPU: no es necesaria; whisper.cpp esta optimizado para CPU. Puede acelerarse con CUDA, Metal o Vulkan si se compila con esos backends.
- Cabe en cualquier GPU de consumo (incluidas GTX 1050 o integradas) y en CPU de portatiles modernos.
- Despliegue: whisper.cpp (`whisper-cli`), plugin OBS LocalVocal; no se mencionan soportes para vLLM, TGI ni Ollama, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| uzbek_stt_v1.cpp (este) | no disponible (base Whisper-medium) | ventanas de 30 s | uz | Apache 2.0 | ggml |
| openai/whisper-medium | 769 M (version original) | ventanas de 30 s | multilingue | MIT (version original) | safetensors, ggml via conversion |
| Kotib/uzbek_stt_v1 | no disponible | ventanas de 30 s | uz | Apache 2.0 | safetensors (Transformers) |

La comparativa con otros modelos ASR especificos para uzbek (por ejemplo, variantes de Wav2Vec2 o MMS) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en uzbek; su uso en otros idiomas producira transcripciones incorrectas o degradadas.
- No hay datos publicados de WER ni de evaluacion, por lo que la calidad real frente al Whisper-medium original en uzbek no puede verificarse con la informacion disponible.
- Riesgo de alucinacion tipico de Whisper en segmentos de silencio o ruido: puede generar texto inventado si el audio no contiene habla clara.
- La ventana de 30 s por segmento limita la transcripcion de audio largo a un procesamiento por trozos, con posible perdida de contexto entre segmentos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo fuente Kotib/uzbek_stt_v1 y de openai/whisper-medium antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La cuantizacion q5_0 puede introducir una ligera perdida de precision frente a f16; no se han publicado mediciones de esa diferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jurabeka/uzbek_stt_v1.cpp
- Modelo fuente: https://huggingface.co/Kotib/uzbek_stt_v1
- Modelo base original: https://huggingface.co/openai/whisper-medium
- whisper.cpp (repositorio oficial): https://github.com/ggml-org/whisper.cpp
- Plugin OBS LocalVocal: no disponible en la informacion proporcionada (referenciado en la model card sin URL)
