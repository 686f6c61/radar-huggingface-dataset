# getroundhouse/nemotron-labs-unified-asr-0.6b

## Resumen

`getroundhouse/nemotron-labs-unified-asr-0.6b` es una conversion a ONNX del modelo de reconocimiento automatico del habla `nvidia/nemotron-labs-unified-asr-0.6b` de NVIDIA, publicada por el proyecto Roundhouse para su uso en una aplicacion de dictado local. El modelo original es un sistema ASR de tipo transducer (encoder, red de prediccion y red conjunta) con aproximadamente 0,6 mil millones de parametros, orientado a transcripcion en streaming y multilingue en 25 idiomas europeos. Esta version concreta no es un lanzamiento de NVIDIA: es un empaquetado derivado que el autor distribuye para su integracion en la aplicacion Roundhouse, que descarga encoder, pesos y vocabulario en una revision fijada y ejecuta la inferencia en el dispositivo, sin enviar audio a servidores externos.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo ASR pequeno (0,6B) con soporte de 25 idiomas que puede ejecutarse en CPU gracias a la cuantizacion int8 del encoder. Por otro, ilustra un patron creciente de distribucion: el modelo base de un laboratorio grande (NVIDIA) se convierte a un formato de inferencia alternativo (ONNX) y se publica como artefacto derivado con una licencia heredada (OpenMDW 1.1). El repo ocupa 0,7 GB y esta etiquetado con `library_name: onnx`, `pipeline_tag: automatic-speech-recognition` y el tag `streaming-asr`.

El modelo resuelve el problema de transcripcion de voz a texto en tiempo real y multilingue, con un enfoque de transducer que permite decodificacion incremental. Su tamano contenido y su exportacion a int8 lo hacen adecuado para dictado en escritorio, subtitulado y asistentes de voz que requieren privacidad por diseno. No se dispone de datos publicados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (encoder + red de prediccion + red conjunta) |
| Parametros totales | 0,6B (aproximadamente, segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio seleccionable via `attention_mask` del encoder) |
| Tipos de cuantizacion | Encoder int8 (ONNX Runtime); pesos de transducer en fp16; el autor menciona encoder fp16 y fp32 en el export completo, no incluidos en este repo |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | OpenMDW License Agreement 1.1 (con aviso de NVIDIA) |
| Formato de pesos | ONNX (encoder int8) + safetensors (transducer fp16) + vocab.json (SentencePiece) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento del habla de tipo transducer, una arquitectura clasica en ASR que combina tres componentes: un encoder acustico que procesa la senal de audio, una red de prediccion que modela el historial de tokens de texto y una red conjunta que combina ambas representaciones para emitir tokens. Esta estructura permite decodificacion incremental y es la base del soporte de streaming que anuncia el repo. El encoder del export acepta una entrada `attention_mask` que selecciona la ventana de audio, de modo que un mismo encoder sirve tanto para texto en vivo como para el texto final de cada fragmento; el archivo `CONTRACT.md` del repo describe esa regla.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que la model card del derivado no los detalla y no se ha proporcionado la del modelo base de NVIDIA. La innovacion tecnica destacable de este artefacto no esta en el entrenamiento sino en la exportacion: el autor convierte el checkpoint de NVIDIA (revision `023ce907267a09a308a5cb69239447cb3d0c1597`) a ONNX con matrices de multiplicacion en 8 bits, y verifica el resultado contra la implementacion NeMo de NVIDIA. El transducer se mantiene en fp16 y el vocabulario en SentencePiece. Esta separacion (encoder cuantizado para CPU, transducer en precision media) es una decision de despliegue orientada a reducir latencia y memoria en equipos sin GPU.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 25 idiomas europeos, incluidos espanol, ingles, aleman, frances, italiano, portugues, neerlandes, polaco, ruso y las lenguas nordicas y balticas.
- Transcripcion en streaming: el encoder procesa ventanas de audio seleccionables mediante `attention_mask`, lo que permite texto en vivo y texto final por fragmento con el mismo modelo.
- Decodificacion de tipo transducer, adecuada para emision incremental de tokens sin necesidad de re-decodificar toda la secuencia.
- Ejecucion en dispositivo (on-device): el export esta pensado para ONNX Runtime sobre CPU en Windows y Linux, sin envio de audio a servidores.
- Integracion con el vocabulario SentencePiece incluido en `vocab.json`.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; el modelo es exclusivamente ASR.

## Casos de uso

- Dictado en escritorio: la aplicacion Roundhouse descarga el encoder int8, los pesos del transducer y el vocabulario, y transcribe la voz del usuario en local. Es adecuado porque el modelo es pequeno (0,6B), corre en CPU y evita enviar audio a la nube.
- Subtitulado en tiempo real: el modo streaming del encoder permite emitir texto parcial mientras se reproduce audio, util para subtitulos en directo o en videoconferencias con participantes de distintos idiomas europeos.
- Transcripcion de reuniones multilingues: con 25 idiomas soportados, un mismo despliegue puede cubrir reuniones con hablantes de espanol, aleman, frances o polaco sin cambiar de modelo.
- Asistentes de voz con privacidad por diseno: al ejecutarse en el dispositivo, encaja en productos donde el audio no puede salir del terminal (sanidad, legal, administracion publica).
- Indexacion y busqueda de archivos de audio: transcripcion por lotes en CPU para generar transcripciones buscables de grabaciones, podcasts o archivos de atencion al cliente.
- Prototipado de pipelines ASR: al estar en ONNX, se integra en entornos con ONNX Runtime sin dependencias de frameworks de deep learning pesados, lo que simplifica el despliegue en contenedores ligeros.
- Accesibilidad: dictado para usuarios con movilidad reducida en aplicaciones de escritorio, con soporte multilingue y sin coste por minuto de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, que ejecuta el encoder int8 en CPU; el transducer en fp16 ocupa una fraccion pequena del total de 0,6B de parametros.
- GPU recomendadas: no se documentan; el autor indica ejecucion en CPU en Windows y Linux. Cualquier GPU con soporte de ONNX Runtime CUDA podria acelerar el encoder, pero no se aportan cifras.
- Cabe en GPU de consumo: si, en principio cualquier GPU con suficiente memoria para un modelo de 0,6B en fp16 (del orden de 1-2 GB), aunque no se confirma en la informacion.
- Opciones de despliegue: ONNX Runtime (documentado), con posibilidad de usar los backends CPU y CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR transducer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getroundhouse/nemotron-labs-unified-asr-0.6b | 0,6B | 25 europeos | ONNX + safetensors | OpenMDW 1.1 | Hugging Face |
| nvidia/nemotron-labs-unified-asr-0.6b (base) | 0,6B | 25 europeos | No disponible en la informacion | OpenMDW 1.1 | Hugging Face |
| Whisper (variantes pequenas) | 0,04B-1,5B | Multilingue amplio | Varios | MIT | Amplia |

La comparacion con Whisper es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. La diferencia principal frente al modelo base de NVIDIA es el formato (ONNX int8 para CPU frente al checkpoint original) y el hecho de que este derivado no es un lanzamiento oficial de NVIDIA.

## Limitaciones y advertencias

- Este repositorio no es un lanzamiento de NVIDIA: es una conversion de terceros (getroundhouse) y puede divergir del comportamiento del checkpoint original.
- No se han publicado benchmarks ni metricas de error (WER) en la informacion disponible, por lo que no se puede evaluar su precision frente a alternativas.
- La cuantizacion int8 del encoder puede introducir perdida de precision respecto al modelo en fp16 o fp32; el autor menciona que el export completo incluye esas variantes, pero no estan en este repo.
- La licencia OpenMDW 1.1 exige que cualquier copia redistribuida incluya el texto de la licencia y los avisos de NVIDIA; es responsabilidad del usuario verificar las condiciones para uso comercial.
- El modelo cubre 25 idiomas europeos; no se documenta soporte de otros idiomas (asiaticos, africanos, etc.).
- No se documentan sesgos especificos ni tasas de alucinacion; en ASR, los errores tipicos incluyen confusion de palabras homofonas y degradacion con ruido de fondo o acentos no representados en el entrenamiento.
- El uso en produccion requiere validar el comportamiento del export ONNX contra NeMo, tal como hizo el autor, y monitorizar la calidad de transcripcion por idioma.

## Enlaces

- Repositorio del modelo: https://huggingface.co/getroundhouse/nemotron-labs-unified-asr-0.6b
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b
- Revision del checkpoint usada: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b/tree/023ce907267a09a308a5cb69239447cb3d0c1597
- Repositorio Roundhouse: https://github.com/getroundhouse/roundhouse
- Herramienta de exportacion: https://github.com/getroundhouse/roundhouse/tree/main/tools/nemotron-export
