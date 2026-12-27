# mmahdi-sz/shenava-rizeh-v1.6-conversational

## Resumen

Shenava Rizeh v1.6 Conversational es un ajuste fino (fine-tune) en persa conversacional del modelo de reconocimiento automático del habla Reza2kn/Shenava-Rizeh-v1.6, publicado por el usuario mmahdi-sz. Parte de una arquitectura Zipformer2 RNN-T de 59,59 millones de parámetros y añade una fusión de capas FP32 mediante la técnica Uni-Merge, orientada a mejorar la transcripción de voz espontánea grabada con micrófonos de móvil. El modelo se distribuye en ONNX y en un fichero cuantizado a 4 bits de 34,62 MB, pensado para inferencia en dispositivo mediante sherpa-onnx.

El problema que aborda es la brecha entre el rendimiento de los modelos ASR persas en registros formales (noticias, audiolibros, pódcasts de estudio) y su degradación ante habla coloquial rápida y ruidosa. Según el autor, el ajuste reduce el WER estricto de 20,52 % a 15,36 % en 760 clips de conversación real de 74 fuentes no vistas, una mejora relativa del 25,1 % respecto al modelo base, con un tamaño de artefacto de 34,6 MB.

Es relevante porque demuestra que un modelo de 60 millones de parámetros puede superar a modelos Whisper ajustados de 764-809 millones en voz conversacional persa, con un coste de despliegue mínimo. El repositorio ocupa 0,2 GB y el modelo está entrenado sobre el split oficial de 40,4 h del dataset mmahdi-sz/persian-conversational-asr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 RNN-T (transducer), con fusion de capas FP32 Uni-Merge |
| Parametros totales | 59,59 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio; el autor no publica duracion maxima de ventana) |
| Tipos de cuantizacion | 4 bits QAT (.tzf, 34,62 MB) e int8 (exports sherpa-onnx) |
| Idiomas soportados | persa (fa) y ingles (en), segun las etiquetas del repositorio |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX, .tzf (4 bits), exports int8 para sherpa-onnx |
| Libreria | tinyasr |
| Tarea (pipeline) | automatic-speech-recognition |
| Modelo base | Reza2kn/Shenava-Rizeh-v1.6 (relacion: finetune) |
| Dataset de entrenamiento | mmahdi-sz/persian-conversational-asr (split train oficial de 40,4 h) |

## Arquitectura y entrenamiento

El modelo emplea Zipformer2 en configuracion RNN-T (transducer), una variante del transformer con bloques de atencion y convolucion multiescala orientada a ASR en streaming y en dispositivo. Sobre el checkpoint base Reza2kn/Shenava-Rizeh-v1.6 se aplica un ajuste fino con el split de entrenamiento de 40,4 h del dataset mmahdi-sz/persian-conversational-asr, seguido de una fusion de capas en FP32 etiquetada por el autor como Uni-Merge. La etiqueta qat indica entrenamiento con cuantizacion consciente, lo que permite exportar pesos a 4 bits e int8 sin degradar en exceso la precision.

El autor describe tambien una campana de busqueda de decodificacion con un modelo de lenguaje de 4-gramas construido sobre Wikipedia (Wiki 4-gram LM), que se usa en las evaluaciones con LM. No se han publicado datos sobre el numero total de tokens de audio procesados, la composicion detallada del dataset, ni si se aplico RLHF o DPO; en un modelo ASR de transducer estos ultimos no son aplicables en el sentido habitual. Tampoco hay informacion sobre innovaciones especificas de decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en persa conversacional y formal, con salida de texto transcrito.
- Transcripcion de audio de hablante unico y de conversaciones de multiples hablantes con turnos naturales.
- Ejecucion en dispositivo (on-device) mediante sherpa-onnx con pesos int8 y un fichero .tzf de 4 bits de 34,62 MB.
- Decodificacion con y sin modelo de lenguaje: el autor reporta resultados tanto con Wiki 4-gram LM como sin LM (sherpa-onnx int8).
- Pipeline integrable en aplicaciones de voz en tiempo real y en procesamiento por lotes de ficheros de audio.
- Normalizacion de ortografia persa a nivel de evaluacion: el modelo se evalua con WER estricto, WER unificado (normalizando ZWNJ y espacios) y CER sin espacios (CER_ns).
- No dispone de capacidades de generacion de texto libre, vision, tool calling ni razonamiento multi-paso; no es un LLM sino un modelo ASR.

## Casos de uso

- Transcripcion de notas de voz de mensajeria instantanea: el modelo esta entrenado sobre voz conversacional grabada con microfonos de movil y obtiene 15,36 % de WER estricto en 760 clips de habla espontanea, lo que lo hace adecuado para convertir mensajes de audio de usuarios en texto en clientes de chat.
- Atencion al cliente por voz en persa: un sistema IVR o un bot puede transcribir llamadas con ruido de fondo y habla rapida usando sherpa-onnx int8 en servidor o incluso en el propio terminal, sin depender de la nube.
- Subtitulado y archivado de entrevistas o podcasts informales: el modelo maneja conversaciones multi-turno y 74 fuentes distintas no vistas durante el entrenamiento, un escenario habitual en archivos de medios.
- Aplicaciones de accesibilidad en dispositivo: dictado y transcripcion local en moviles o dispositivos embebidos con un artefacto de 34,6 MB y cuantizacion 4 bits, sin conexion a internet.
- Preprocesamiento de datos para entrenar otros modelos de lenguaje en persa: transcripcion masiva de audio coloquial para construir corpus de texto en persa con menor tasa de error que alternativas genericamente entrenadas en registro formal.
- Integracion en asistentes de voz locales (edge AI): la variante RNN-T permite inferencia en streaming con decodificacion incremental, adecuada para comandos y dictado en aplicaciones de escritorio o Raspberry Pi.
- Sistemas de analitica de llamadas: transcripcion por lotes de grabaciones de centro de contacto para buscar terminos, clasificar motivos de llamada o alimentar paneles de calidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados).

| Benchmark | Metrica | Valor |
|---|---|---|
| Persian Conversational ASR, test (760 clips, 74 fuentes no vistas) | Strict WER (%) con Wiki 4-gram LM | 15,36 |
| Persian Conversational ASR, test | Unified Persian WER (%) con Wiki 4-gram LM | 14,58 |
| Persian Conversational ASR, test | Strict CER (%) con Wiki 4-gram LM | 4,39 |
| Persian Conversational ASR, test | Strict WER (%) con sherpa-onnx int8, sin LM | 15,42 |
| FLEURS fa_ir, subconjunto de 250 clips (test) | Strict WER (%) con Wiki 4-gram LM | 13,95 |
| FLEURS fa_ir, subconjunto de 250 clips (test) | Unified Persian WER (%) con Wiki 4-gram LM | 13,24 |

El autor afirma en la model card una reduccion del 25,1 % relativa del WER estricto frente al modelo base (20,52 % a 15,36 %) y del 38,9 % frente a Shenava v4 de 115 M en el mismo conjunto de prueba, ademas de superar a modelos Whisper ajustados de 764-809 millones en voz conversacional. La model card menciona una comparativa de 12 modelos, pero los valores completos de esa tabla no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia. El fichero 4 bits ocupa 34,62 MB y los exports int8 de sherpa-onnx son del mismo orden; el consumo real viene dominado por el runtime de ONNX.
- GPU recomendadas: no se requiere GPU. El modelo esta disenado para CPU y ejecucion on-device; con GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) o T4 resulta sobredimensionada para un modelo de 60 M.
- Cabe holgadamente en GPU consumer y tambien en dispositivos sin GPU (moviles, Raspberry Pi, NPU via ONNX).
- Opciones de despliegue: sherpa-onnx (con soporte nativo para los exports int8), runtime ONNX, o la libreria tinyasr declarada en la model card. vLLM y TGI no son aplicables porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor no publica mediciones de RTF ni de velocidad de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER estricto en test conversacional persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava Rizeh v1.6 Conversational (este modelo) | 59,59 M | no disponible | 15,36 % | GPL-3.0 | Hugging Face |
| Reza2kn/Shenava-Rizeh-v1.6 (base) | 59,59 M | no disponible | 20,52 % (segun el autor) | no disponible en la informacion proporcionada | Hugging Face |
| Shenava v4 | 115 M | no disponible | aproximadamente 22-24 % (inferido de la mejora relativa del 38,9 %; no hay valor explicito) | no disponible | no disponible |
| Whisper ajustados en persa | 764-809 M | no disponible | superado por este modelo segun el autor; valores concretos no disponibles | no disponible en la informacion proporcionada | no disponible |

La comparativa completa de 12 modelos que el autor menciona en la model card no esta incluida en la informacion disponible.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier distribucion o integracion en un producto propietario exige cumplir obligaciones de licencia copyleft; es un punto critico para uso comercial cerrado.
- Resultados de benchmark declarados por el autor y marcados como no verificados (verified: false en el model-index); conviene reproducirlos antes de tomarlos como referencia.
- WER de 15,36 % estricto en conversacion real: sigue habiendo errores en nombres propios, cifras y ruido de fondo, por lo que no es apto para transcripcion juridica o medica sin revision humana.
- El WER depende de la convencion ortografica persa (ZWNJ, espacios y cliticos); comparaciones directas con otros modelos pueden estar sesgadas si no se normaliza la ortografia.
- El autor solo reporta evaluaciones en persa y no publica resultados en ingles, pese a la etiqueta en del repositorio.
- No hay documentacion sobre sesgos por dialecto o acento; el dataset de entrenamiento tiene 40,4 h, un volumen limitado que puede no cubrir variantes regionales.
- La fusion Uni-Merge y el ajuste fino pueden degradar ligeramente el rendimiento en registro formal; el autor reporta FLEURS (13,95 % de WER estricto) precisamente para verificar esa retencion.
- No es un modelo de lenguaje: no genera texto libre, no admite tool calling ni razonamiento multi-paso, y no debe usarse para tareas ajenas a ASR.
- No disponibles: huella de carbono, latencia, consumo de memoria en dispositivo y version de runtime recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmahdi-sz/shenava-rizeh-v1.6-conversational
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Dataset: https://huggingface.co/datasets/mmahdi-sz/persian-conversational-asr
- FLEURS (google/fleurs, config fa_ir): https://huggingface.co/datasets/google/fleurs
- sherpa-onnx: proyecto de runtime ONNX para ASR en dispositivo (no se proporciona URL especifica en la informacion disponible)
