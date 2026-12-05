# Hebrish/Nemotron-Speech-Streaming-EN-0.6B-English-Hebrew-Codeswitching

## Resumen

Nemotron-Speech-Streaming-EN-0.6B-English-Hebrew-Codeswitching es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla en streaming de NVIDIA, `nvidia/nemotron-speech-streaming-en-0.6b`, adaptado por el usuario Hebrish para transcribir conversaciones que alternan entre ingles y hebreo (code-switching). El modelo parte de una arquitectura FastConformer con decodificador RNNT, disenada especificamente para ASR de baja latencia en modo streaming, y hereda los 0,6 mil millones de parametros del modelo base.

El problema que aborda es concreto: los sistemas ASR monolingues fallan cuando un hablante cambia de idioma a mitad de frase, algo habitual en comunidades bilingues. Este ajuste incorpora hebreo al vocabulario y al comportamiento del modelo original, que solo cubria ingles, manteniendo la capacidad de streaming. Es relevante para desarrolladores que necesitan transcripcion en tiempo real en entornos bilingues ingles-hebreo, aunque su adopcion es todavia muy limitada (139 descargas, 0 likes en el momento de la consulta).

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es la NVIDIA Open Model License, que impone restricciones adicionales sobre el uso comercial respecto a licencias puramente permisivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT (transducer) |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles y hebreo (code-switching); la model card declara `en` como idioma |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | no disponible (repositorio NeMo, tamano 4,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante del Conformer que reduce el coste computacional mediante subsampling de las representaciones acusticas, acoplado a un decodificador RNNT (Recurrent Neural Network Transducer) que permite decodificacion incremental sin esperar a la frase completa. Esta combinacion es la habitual en los modelos de streaming de NVIDIA NeMo porque ofrece un buen equilibrio entre latencia, precision y consumo de memoria.

El ajuste fino se ha realizado sobre el checkpoint `nvidia/nemotron-speech-streaming-en-0.6b` e incorpora dos conjuntos de datos: `danielrosehill/Read-Aloud-Voice-Sentences` y `openslr/librispeech_asr`. La informacion disponible no detalla el numero de horas de audio, la composicion exacta del corpus de code-switching ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se documentan procesos de RLHF ni de optimizacion por preferencias, algo esperable en un modelo ASR.

## Capacidades

- Reconocimiento automatico del habla en modo streaming, con emision incremental de transcripciones.
- Transcripcion de audio que alterna entre ingles y hebreo dentro de una misma locucion (code-switching).
- Reconocimiento de habla inglesa, heredado del modelo base.
- Salida de transcripcion con marcas de tiempo a nivel de token o segmento, segun la configuracion de NeMo (no confirmado en la informacion disponible).
- Integracion con el ecosistema NVIDIA NeMo para entrenamiento, evaluacion e inferencia.
- No se documenta soporte de tool calling, agentes, vision ni audio multimodal.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Transcripcion en tiempo real de reuniones bilingues ingles-hebreo: el modo streaming permite mostrar subtitulos conforme se habla, sin esperar al final de la intervencion, lo que encaja con equipos distribuidos que mezclan ambos idiomas.
- Subtitulado en directo de webinars y eventos: la baja latencia del decodificador RNNT permite generar subtitulos con retardo acotado, y el ajuste cubre ponentes que alternan idiomas.
- Atencion al cliente en centros de llamadas: transcripcion de conversaciones donde el agente habla ingles y el cliente hebreo (o viceversa), para alimentar sistemas de analitica y control de calidad.
- Generacion de actas y notas de reunion: transcripcion diferida de grabaciones con mezcla de idiomas, aprovechando que el modelo mantiene el vocabulario ingles del base y anade hebreo.
- Accesibilidad para personas con discapacidad auditiva: subtitulado en vivo de contenido audiovisual bilingue, con la ventaja de que el streaming reduce la dependencia de servicios en la nube.
- Investigacion en ASR multilingue: punto de partida para experimentos de code-switching, fine-tuning adicional o evaluacion de tecnicas de adaptacion sobre FastConformer.
- Preprocesado de corpus para entrenamiento de otros modelos: transcripcion de audio bilingue para construir datasets etiquetados en dominios donde escasean.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 0,6 mil millones de parametros, en FP16 el peso ronda 1,2 GB, y en FP32 unos 2,4 GB, a lo que hay que sumar memoria para buffers de audio y estados del decodificador.
- GPU recomendadas: no documentadas en la informacion disponible; por tamano, cualquier GPU con al menos 4-6 GB de VRAM deberia poder ejecutar el modelo en FP16, aunque no hay cifras oficiales.
- Cabe en GPU de consumo: probablemente si, en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque no esta confirmado por el autor.
- Opciones de despliegue: NVIDIA NeMo (framework nativo, indicado en la libreria del repositorio). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a modelos ASR de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Licencia | Acceso |
|---|---|---|---|---|---|
| Este modelo (Hebrish/Nemotron-Speech-Streaming-EN-0.6B-English-Hebrew-Codeswitching) | 0,6 B | ingles, hebreo (code-switching) | si | NVIDIA Open Model License | restringido (gated) |
| nvidia/nemotron-speech-streaming-en-0.6b | 0,6 B | ingles | si | NVIDIA Open Model License | publico |
| Whisper large-v3 (OpenAI) | 1,55 B | multilingue (incluye hebreo) | no nativo | MIT | publico |

El modelo base de NVIDIA es la referencia directa: mismo tamano y arquitectura, pero sin hebreo ni code-switching. Whisper large-v3 cubre hebreo e ingles de forma nativa, pero no esta disenado para streaming de baja latencia y su licencia es mas permisiva. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones en Hugging Face para descargar los pesos, lo que complica la automatizacion de despliegues.
- Licencia NVIDIA Open Model License: no es una licencia permisiva al estilo Apache o MIT; conviene revisar las clausulas sobre uso comercial y redistribucion antes de integrarlo en producto.
- Idiomas declarados: la model card solo lista `en`, aunque el nombre y el ajuste indican soporte de hebreo; la cobertura real del hebreo no esta cuantificada.
- Riesgo de alucinacion y errores en segmentos con ruido, acentos marcados o cambios de idioma muy rapidos, comportamiento habitual en modelos ASR de este tamano.
- No hay datos publicados de WER ni de evaluacion especifica de code-switching, por lo que la calidad real del ajuste es desconocida.
- El repositorio tiene 139 descargas y 0 likes: es un ajuste comunitario sin validacion externa amplia.
- No se documentan sesgos especificos; al derivar de un modelo entrenado principalmente con ingles, es probable que el rendimiento en hebreo sea inferior al del ingles.
- Para produccion conviene validar con un conjunto propio de audio bilingue antes de confiar en el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Nemotron-Speech-Streaming-EN-0.6B-English-Hebrew-Codeswitching
- Modelo base: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Dataset Read-Aloud-Voice-Sentences: https://huggingface.co/datasets/danielrosehill/Read-Aloud-Voice-Sentences
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- DOI asociado: https://doi.org/10.57967/hf/11107
