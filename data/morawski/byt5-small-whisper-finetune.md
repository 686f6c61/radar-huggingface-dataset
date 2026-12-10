# morawski/byt5-small-whisper-finetune

## Resumen

ByT5-Small Polish Whisper ASR Corrector es un adaptador LoRA entrenado sobre el modelo base `google/byt5-small` para corregir errores de transcripcion generados por Whisper en polaco. Lo desarrolla el usuario morawski y resuelve un problema muy concreto: los transcriptores ASR como Whisper-small cometen errores a nivel de caracter (diacriticos ausentes, palabras fusionadas, sustituciones) que un modelo de correccion a nivel de byte puede reparar sin necesidad de un modelo de lenguaje grande.

El adaptador se entrena sobre pares reales alineados por palabra (transcripcion Whisper frente a subtitulos humanos) mas pares sinteticos cuya distribucion de errores se aprende de esos pares reales. Se aplica con el prefijo `popraw: ` en fragmentos de 12 a 16 palabras y esta pensado para integrarse en pipelines de notas de voz o transcripcion de clases.

Es relevante porque demuestra que un adaptador pequeno (LoRA r=16 sobre byt5-small, ~300M parametros) puede reducir el CER por debajo del Whisper base en un corpus real de clases en polaco, con un coste computacional minimo y entrenamiento realizado solo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder a nivel de byte (ByT5), adaptador LoRA sobre `google/byt5-small` |
| Parametros totales | no disponible (modelo base byt5-small ~300M; el adaptador LoRA anade un subconjunto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ByT5-small admite secuencias de hasta 1024 tokens de byte; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (entrenamiento); el modelo base ByT5 es multilingue a nivel de byte |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos base en safetensors, TF y JAX |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/byt5-small`, un transformer encoder-decoder de tipo T5 que opera directamente sobre bytes UTF-8 en lugar de tokens subword. Esta caracteristica es clave para la tarea: permite modelar confusiones a nivel de caracter (diacriticos polacos como ą, ę, ł, ż, fusiones de palabras, caracteres insertados o borrados) sin depender de un vocabulario subword.

El entrenamiento usa LoRA con r=16, alpha=32, dropout 0.05 y modulos objetivo q, v, k y o. Los datos combinan aproximadamente 460 pares reales alineados por palabra (transcripcion Whisper `ggml-small` frente a subtitulos manuales de clases y charlas TEDx en polaco) con 1500 pares sinteticos cuya distribucion de errores se aprende de los pares reales. Solo se modelan ediciones a nivel de caracter recuperables; las eliminaciones de palabras se excluyen por ser irrecuperables y propensas a alucinacion. El entrenamiento se realizo integramente en CPU y el checkpoint se selecciono sobre una particion de validacion real reservada.

## Capacidades

- Correccion de errores ASR en polaco a nivel de caracter: restauracion de diacriticos, separacion de palabras fusionadas y correccion de sustituciones.
- Generacion de texto condicionada por el prefijo `popraw: `, aplicado tanto en entrenamiento como en inferencia.
- Procesamiento por fragmentos de 12 a 16 palabras, disenado para encadenarse en pipelines de transcripcion.
- Operacion a nivel de byte, lo que le permite manejar cualquier cadena UTF-8 sin problemas de vocabulario fuera de dominio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio; solo texto.
- Capacidad multilingue limitada en la practica: el adaptador esta entrenado exclusivamente para polaco.

## Casos de uso

- Post-procesado de notas de voz: se transcribe audio con Whisper y se pasa cada fragmento de 12 a 16 palabras por el adaptador para restaurar diacriticos y corregir fusiones antes de entregar el texto al usuario.
- Transcripcion de clases y conferencias en polaco: el adaptador se aplica sobre subtitulos automaticos de Whisper para mejorar la legibilidad del material docente, con un guard de degeneracion que revierte a la transcripcion cruda si la prediccion es sospechosa.
- Generacion de subtitulos para video: integrado en un pipeline que produce subtitulos SRT a partir de audio, reduciendo el CER respecto a Whisper solo.
- Limpieza de corpus para entrenamiento: se puede usar para normalizar transcripciones automaticas antes de usarlas como datos de entrenamiento de otros modelos en polaco.
- Busqueda y recuperacion sobre transcripciones: al mejorar la precision a nivel de caracter, aumenta la calidad de indices de busqueda sobre archivos de audio transcritos.
- Archivado de reuniones: en un flujo de actas automaticas, el adaptador corrige el texto antes de almacenarlo, reduciendo el trabajo de revision manual.
- Prototipado en entornos sin GPU: al entrenarse en CPU y ser un adaptador pequeno, permite experimentar con correccion ASR en maquinas sin acelerador.

## Benchmarks y rendimiento

Evaluacion sobre 70 pares de clases en polaco no vistos (video ids disjuntos del entrenamiento), con Whisper `ggml-small` como ASR base:

| Modelo | WER | CER |
|---|---|---|
| Whisper crudo (`ggml-small`) | 35,10 % | 27,62 % |
| Adaptador anterior | 83,60 % | 71,50 % |
| Este adaptador | 36,29 % | 27,22 % |

El adaptador reduce el CER por debajo del Whisper crudo (27,22 % frente a 27,62 %) y queda a unos 1 punto de WER del Whisper crudo, con una mejora sustancial respecto al adaptador anterior. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; byt5-small (~300M parametros) mas un adaptador LoRA cabe en menos de 2 GB en fp32 y en torno a 1 GB en fp16, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU, como demuestra el entrenamiento del propio autor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers con PEFT, integracion en pipelines de Python; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al aplicarse en fragmentos de 12 a 16 palabras y con `num_beams=1`, la latencia por fragmento es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| morawski/byt5-small-whisper-finetune | ~300M (base) + LoRA | no disponible | Correccion ASR polaco | apache-2.0 | Hugging Face |
| google/byt5-small | ~300M | 1024 bytes (segun documentacion de ByT5) | Generacion texto byte-level | apache-2.0 | Hugging Face |
| Whisper small | ~244M | 30 s de audio | ASR multilingue | MIT | Hugging Face / OpenAI |
| Adaptador anterior (morawski) | ~300M (base) + LoRA | no disponible | Correccion ASR polaco | apache-2.0 | Hugging Face |

La comparativa directa con otros correctores ASR para polaco no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No supera plenamente a Whisper en WER: los errores residuales de Whisper-small en este corpus son mayoritariamente a nivel de palabra (sustituciones y eliminaciones), que un corrector a nivel de caracter no repara de forma fiable.
- Debe usarse con un guard de degeneracion que revierta a la transcripcion cruda si la prediccion empeora; sin ese guard el pipeline puede degradarse.
- Entrenado exclusivamente para polaco; su uso en otros idiomas no esta validado aunque el modelo base sea multilingue.
- Riesgo de alucinacion si se le piden ediciones que van mas alla de correcciones de caracter recuperables; por eso se excluyeron las eliminaciones de palabras del entrenamiento.
- El corpus de evaluacion es pequeno (70 pares) y de un dominio concreto (clases y TEDx), por lo que la generalizacion a otros dominios no esta demostrada.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar que los datos de entrenamiento (subtitulos de clases y TEDx) no impongan restricciones adicionales.
- Modelo con muy pocas descargas (11) y sin likes; no hay validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/morawski/byt5-small-whisper-finetune
- Modelo base: https://huggingface.co/google/byt5-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
