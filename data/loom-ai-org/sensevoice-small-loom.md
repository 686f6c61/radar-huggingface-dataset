# loom-ai-org/sensevoice-small-loom

## Resumen

SenseVoice Small es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Alibaba (equipo FunAudioLLM) que transcribe audio en cinco idiomas: chino mandarín, inglés, japonés, coreano y cantonés. Esta ficha concreta, `loom-ai-org/sensevoice-small-loom`, no es un modelo nuevo sino una exportación del original `FunAudioLLM/SenseVoiceSmall` al formato GGUF propio del motor loom.cpp, realizada por el proyecto loom-ai-org. Los pesos son idénticos al modelo base; lo que cambia es el empaquetado: un único fichero GGUF autodescriptivo que incluye las topologías de grafo, el tokenizador y el script controlador necesarios para ejecutarlo con el runtime loom-py.

El modelo tiene 234.493.019 parámetros (aproximadamente 234 millones), lo que lo sitúa en la gama ligera y permite inferencia en CPU y en GPUs de consumo. Su relevancia actual radica en que ofrece ASR multilingüe con un consumo de recursos contenido y un formato de despliegue unificado que simplifica la integración en pipelines de transcripción sin depender del ecosistema PyTorch/FunASR original.

La exportación está pensada para quienes ya trabajan con el stack loom (loom.cpp, loom-py, loom-exporter) y quieren un modelo de voz que encaje en el mismo runtime que sus modelos de lenguaje. No incluye marcas de tiempo reales ni selección de idioma en la decodificación, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia SenseVoice; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 234.493.019 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye un GGUF; no se detallan variantes de cuantizacion) |
| Idiomas soportados | zh, en, ja, ko, yue |
| Licencia | other (model-license de FunASR, heredada del modelo base) |
| Formato de pesos | GGUF (`sensevoice-small.gguf`), exportado con loom-exporter |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. El modelo base es `FunAudioLLM/SenseVoiceSmall`, un sistema ASR de Alibaba, pero la model card de esta exportacion no describe capas, mecanismos de atencion ni composicion del dataset. Tampoco se indican el numero de horas de audio de entrenamiento, el uso de RLHF/DPO ni innovaciones como decodificacion especulativa.

Lo que si documenta la model card es el empaquetado: un GGUF autodescriptivo que transporta sus propias topologias de grafo, tokenizador (si procede) y script controlador, generado por loom-exporter. El motor loom.cpp ejecuta ese grafo directamente, y la capa de alto nivel de loom-py aplica el ventaneo, el muestreo y el ensamblado que el modelo requiere. Para streaming, el propio fichero no tiene ruta en vivo: loom.cpp corta el audio en lineas mediante Silero VAD y vuelve a ejecutar la pasada completa sobre cada linea afectada por un push (referencia ADR-127 en la model card).

## Capacidades

- Transcripcion de voz a texto en chino mandarin, ingles, japones, coreano y cantonés.
- Decodificacion en un unico idioma por pasada: el modelo no acepta un argumento `language=`; si se pasa, se emite un aviso y se ignora.
- Entrada de audio mono en coma flotante a 16 kHz.
- Salida de texto con estructura de segmentos, aunque sin tokens de marca de tiempo: `segments` devuelve un unico tramo que cubre todo el clip y `result.timestamped` es `False`.
- Streaming por lineas de habla mediante integracion con Silero VAD (`silero-vad-loom`), con marcas de linea completa o parcial.
- Acceso de bajo nivel al driver embebido a traves de `model.infer(...)` y `model.driver_source`, que documenta todos los argumentos aceptados.
- No se documentan capacidades de tool calling, agentes, vision, audio generation ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles o chino: el modelo procesa audio mono a 16 kHz y devuelve texto plano; su tamano de 234 M permite ejecutarlo en CPU en entornos sin GPU, aunque sin marcas de tiempo por segmento.
- Subtitulado de contenido en japones o coreano: util para creadores que necesitan transcripcion rapida de clips cortos en estos idiomas sin montar un stack FunASR completo, siempre asumiendo que los tiempos de segmento no son reales.
- Atencion al cliente en cantonés: el soporte de `yue` cubre un idioma poco frecuente en modelos ASR ligeros, lo que permite transcribir llamadas o chats de voz para su analisis posterior.
- Pipelines de transcripcion por lotes con loom-py: al integrarse en el mismo runtime que otros modelos loom, se puede encadenar ASR y un modelo de lenguaje para resumen o clasificacion sin cambiar de framework.
- Transcripcion en vivo por lineas con VAD: usando `model.speech2text.stream(vad=...)` se obtienen lineas de habla a medida que llega el audio, adecuado para paneles de accesibilidad o dictado en directo con latencia de una linea.
- Prototipado e investigacion en ASR multilingue: el GGUF autodescriptivo y el acceso al driver permiten experimentar con los argumentos de decodificacion sin reentrenar ni convertir pesos.
- Despliegue en dispositivos con recursos limitados: con 234 M de parametros y un repo de 1,9 GB, cabe en portatiles y mini-PC para transcripcion offline de documentos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 234 M de parametros en el GGUF de 1,9 GB, la inferencia cabe holgadamente en menos de 4 GB de memoria en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- GPU de consumo: si, cabe en GPUs de gama de entrada y en CPU; el modelo esta disenado para ser ligero.
- Opciones de despliegue: runtime loom-py (`pip install -U "loom-py-rt[hub]>=1.0.0"`) sobre el motor loom.cpp; para streaming se requiere ademas `loom-ai-org/silero-vad-loom`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia de categoria, el modelo base `FunAudioLLM/SenseVoiceSmall` es la alternativa directa (mismos pesos, formato original FunASR), y otros ASR multilingues ligeros como Whisper small o Whisper base ocupan un nicho parecido, pero no se aportan cifras comparativas verificables en esta ficha.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| sensevoice-small-loom | 234 M | no disponible | zh, en, ja, ko, yue | other (FunASR model-license) | GGUF (loom.cpp) |
| FunAudioLLM/SenseVoiceSmall | no disponible | no disponible | zh, en, ja, ko, yue | other (FunASR model-license) | pesos originales |
| Alternativas ASR ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin marcas de tiempo reales: el modelo no emite tokens de timestamp; `segments` devuelve un unico tramo que cubre todo el clip y `result.timestamped` es `False`. No se deben tratar los limites de segmento como fronteras elegidas por el modelo.
- Sin seleccion de idioma: el argumento `language=` se ignora con un aviso; el modelo decodifica en el idioma para el que fue entrenado y no permite forzar uno concreto.
- Cobertura limitada a cinco idiomas: no se documenta soporte para castellano ni para otras lenguas fuera de zh, en, ja, ko y yue.
- Licencia restrictiva potencial: la licencia es "other" y remite a la model-license de FunASR; es necesario revisar sus terminos antes de un uso comercial, ya que no es una licencia permisiva estandar.
- Dependencia del ecosistema loom: el modelo solo se ejecuta con loom-py/loom.cpp; no hay rutas documentadas para vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Streaming no nativo: la ruta en vivo depende de Silero VAD y de reejecutar la pasada completa sobre cada linea, lo que puede aumentar la latencia en funcion del tamano de linea.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de error por idioma; como en cualquier ASR, cabe esperar errores en audio con ruido, acentos marcados o solapamiento de hablantes.
- Exportacion reciente y con poca traccion: 357 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente del GGUF frente al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/sensevoice-small-loom
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- loom.cpp: https://github.com/loom-ai-org/loom.cpp
- loom-exporter: https://github.com/loom-ai-org/loom-exporter
- loom-py: https://github.com/loom-ai-org/loom-py
- Licencia del modelo base (FunASR): https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
