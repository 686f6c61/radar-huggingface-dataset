# loom-ai-org/kyutai-stt-1b-en-fr-loom

## Resumen

Kyutai STT 1B es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado originalmente por Kyutai, empaquetado en formato GGUF por loom-ai-org para su uso con el runtime loom.cpp. El modelo combina el codificador del codec de audio Mimi con un modelo de lenguaje de 16 capas que consume 12,5 tramas de codec por segundo, lo que permite transcripcion incremental conforme llega el audio. Con 1.061.954.059 parametros, cubre ingles y frances y esta disenado especificamente para transcripcion en tiempo real con latencia controlada.

Esta exportacion no modifica los pesos originales: reproduce el mismo pipeline de inferencia que el runtime `moshi` de Kyutai, con los mismos codigos por trama y los mismos identificadores de texto paso a paso. El repositorio empaqueta todo en un unico GGUF autodescriptivo que incluye topologias de grafo, tokenizer y script de controlador, generado con loom-exporter. Esto simplifica el despliegue: una sola descarga y un unico runtime para ejecutar el modelo.

La relevancia actual del modelo reside en su enfoque de streaming real: la transcripcion llega 0,5 segundos por detras del audio por diseno, y el modelo mantiene memoria fija independientemente de la duracion de la grabacion gracias a una cache en anillo que atiende a las ultimas 750 tramas (60 segundos). Esto lo hace adecuado para aplicaciones de transcripcion en vivo donde la latencia y el consumo de memoria constante son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec Mimi (codificador) + modelo de lenguaje transformer de 16 capas sobre tramas de codec |
| Parametros totales | 1.061.954.059 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 750 tramas de codec (60 segundos de audio) mediante cache en anillo |
| Tipos de cuantizacion | no disponible (el repo distribuye GGUF; no se detallan variantes de cuantizacion) |
| Idiomas soportados | ingles (en), frances (fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (un unico archivo autodescriptivo con grafos, tokenizer y driver) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Kyutai STT 1B: el codificador del codec de audio Mimi transforma el audio en tramas de codec a 12,5 tramas por segundo, y un modelo de lenguaje de 16 capas procesa esas tramas para generar el texto transcrito. El modelo de lenguaje atiende a las ultimas 750 tramas (60 segundos) a traves de una cache en anillo, y el codec codifica por bloques, de modo que grabaciones largas consumen tiempo pero no memoria adicional. La tasa de muestreo de entrada es de 24 kHz, la del codec Mimi, y no 16 kHz como en la mayoria de modelos ASR.

Esta exportacion reproduce fielmente el pipeline de `run_inference` del runtime `moshi` de Kyutai, con los mismos codigos en cada trama y los mismos identificadores de texto paso a paso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es el diseno para streaming: el modelo emite transcripcion incremental con un retardo de texto de 0,5 segundos, y se anaden 1,5 segundos de silencio antes de la decodificacion final para no perder palabras del ultimo medio segundo.

## Capacidades

- Reconocimiento automatico del habla en streaming para ingles y frances.
- Transcripcion incremental: el texto se actualiza conforme llega el audio, con indicacion de si el texto previo ha sido revisado (`update.revised`).
- Procesamiento de audio de cualquier duracion en memoria fija gracias a la cache en anillo de 750 tramas.
- Entrada de audio mono a 24 kHz (frecuencia del codec Mimi); requiere remuestreo si la fuente es de otra tasa.
- API de alto nivel `speech2text.infer` y `speech2text.stream` para inferencia por lotes y en vivo.
- Acceso al driver embebido mediante `model.infer(...)` para ajustar parametros no expuestos por la API de alto nivel.
- No dispone de marcas de tiempo: `segments` devuelve un unico intervalo que cubre todo el clip.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion en vivo de reuniones y videoconferencias: el modelo procesa audio por fragmentos y emite texto incremental con 0,5 segundos de retardo, adecuado para subtitulado en tiempo real en ingles y frances.
- Subtitulado de retransmisiones y eventos: la cache en anillo de 60 segundos permite mantener contexto sin crecimiento de memoria durante emisiones de horas de duracion.
- Asistentes de voz y agentes conversacionales: la API de streaming (`stream.push` y `stream.finish`) facilita integrar la transcripcion en pipelines de dialogo por turnos con baja latencia.
- Actas y resumenes de reuniones: la transcripcion completa con `speech2text.infer` sirve como entrada a modelos de resumen posteriores, con la ventaja de que clips largos no incrementan el uso de memoria.
- Atencion al cliente telefonica: el modelo puede transcribir llamadas en ingles y frances para analisis de calidad, busqueda de palabras clave o generacion de registros, con licencia cc-by-4.0 que permite uso comercial con atribucion.
- Investigacion en ASR y evaluacion de codecs: al reproducir exactamente el pipeline de `moshi`, sirve como referencia reproducible para comparar con la conversion `-trfs` de transformers y estudiar diferencias de decodificacion.
- Herramientas de accesibilidad: generacion de subtitulos en directo para personas con discapacidad auditiva en entornos donde solo se habla ingles o frances.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 8,4 GB en total, lo que da una referencia del orden de magnitud de los pesos en GGUF.
- GPU recomendadas: no disponible; al tratarse de un modelo de aproximadamente 1.000 millones de parametros, es plausible que quepa en GPU de consumo, pero no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: runtime loom.cpp a traves del paquete `loom-py-rt` (PyPI, version 1.0.0-rc14 o superior por la cache en anillo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la transcripcion llega 0,5 segundos por detras del audio por diseno (retardo de texto del modelo); no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kyutai STT 1B (esta exportacion) | 1.061.954.059 | 750 tramas (60 s de audio) | en, fr | cc-by-4.0 | GGUF (loom.cpp) |
| kyutai/stt-1b-en_fr (original) | aproximadamente 1B | no disponible | en, fr | cc-by-4.0 | safetensors |
| kyutai/stt-1b-en_fr-trfs (conversion transformers) | aproximadamente 1B | 375 posiciones (ventana del LM) | en, fr | cc-by-4.0 | transformers |

La diferencia principal frente a la conversion `-trfs` es la ventana del modelo de lenguaje: 375 posiciones en `-trfs` frente a 750 en este checkpoint, lo que puede producir transcripciones distintas. Esta exportacion reproduce el pipeline de `moshi` y requiere el runtime loom.cpp, mientras que las otras dos opciones se integran en ecosistemas mas establecidos (safetensors y transformers). No se dispone de datos de benchmarks para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Solo admite audio mono a 24 kHz; si la fuente es de 16 kHz u otra tasa, hay que remuestrear antes de llamar al modelo, ya que loom no lo hace.
- Solo cubre ingles y frances; no se documenta soporte para otros idiomas.
- No proporciona marcas de tiempo: `segments` devuelve un unico intervalo que cubre todo el clip.
- La transcripcion llega 0,5 segundos por detras del audio por diseno; no es adecuada para aplicaciones que exijan latencia inferior.
- Las transcripciones pueden diferir de las de la conversion `-trfs` de transformers debido a diferencias en el pipeline de decodificacion.
- Requiere loom 1.0.0-rc14 o superior por la dependencia de la cache en anillo.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones exactas de la licencia original de Kyutai.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de robustez en la informacion proporcionada.
- El modelo esta empaquetado para un runtime especifico (loom.cpp); no es directamente utilizable en otros frameworks sin conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/kyutai-stt-1b-en-fr-loom
- Modelo base: https://huggingface.co/kyutai/stt-1b-en_fr
- Conversion transformers: https://huggingface.co/kyutai/stt-1b-en_fr-trfs
- Runtime loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- API loom-py: https://github.com/loom-ai-org/loom-py
