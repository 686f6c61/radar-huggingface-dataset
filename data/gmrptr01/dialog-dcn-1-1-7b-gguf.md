# gmrptr01/Dialog-DCN-1-1.7B-GGUF

## Resumen

Dialog-DCN-1-1.7B-GGUF es una conversion a formato GGUF Q8_0 del modelo PolyAI/Dialog-DCN-1-1.7B, un modelo de decision para agentes de voz entrenado a partir de Qwen/Qwen3-ASR-1.7B. Lo publica el usuario gmrptr01 en Hugging Face y esta empaquetado especificamente para una version modificada de audio.cpp (familia `dialog_dcn`), no para llama.cpp generico.

El modelo resuelve un problema concreto en el diseno de agentes de voz: decidir a partir de audio de entrada, con 1,7B parametros, y clasificarlo dentro de un flujo de dialogo (por eso la etiqueta `audio-classification` y el pipeline homonimo). El paquete GGUF incluye de forma independiente la configuracion, el tokenizer, la plantilla de chat y la especificacion del modelo `dialog_dcn`.

Es relevante ahora porque los agentes de voz necesitan modelos ligeros que procesen audio directamente con baja latencia y sin depender de un pipeline de STT + LLM + TTS. Dado que la model card no aporta contexto, idiomas, cuantizaciones adicionales ni benchmarks, esta ficha refleja exclusivamente la informacion disponible y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la base de Qwen/Qwen3-ASR-1.7B; el repo no detalla arquitectura) |
| Parametros totales | 1,7B (segun el sufijo del nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado: `dialog-dcn-1-1.7b-q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (formato audio.cpp, familia `dialog_dcn`; no es un GGUF generico de llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se emplearon tecnicas como RLHF o DPO. Se sabe que PolyAI/Dialog-DCN-1-1.7B esta ajustado a partir de Qwen/Qwen3-ASR-1.7B, un modelo de reconocimiento de voz de la familia Qwen3, y que este repositorio es una conversion cuantizada (relacion `quantized`) en Q8_0.

La innovacion tecnica destacada es de empaquetado: el GGUF contiene de forma independiente configuracion, tokenizer, plantilla de chat y especificacion `dialog_dcn`, lo que permite cargarlo con una version modificada de audio.cpp sin depender de archivos externos. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Procesamiento de audio de entrada con salida orientada a decision de dialogo (pipeline `audio-classification`).
- Modelo de decision disenado para agentes de voz (`decision-model`, `voice-agents`).
- Base ASR de la familia Qwen3, aunque la model card no detalla idiomas ni tasas de reconocimiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible; no se menciona modo thinking ni vision.

## Casos de uso

- Enrutamiento de turnos en agentes de voz: el modelo clasifica el audio entrante y decide que accion tomar dentro del dialogo, usando el fichero GGUF unico con configuracion y plantilla de chat embebidas.
- Deteccion de intenciones en lineas de atencion telefonica: al operar directamente sobre audio, evita el coste de un pipeline STT + LLM + TTS.
- Barge-in y gestion de interrupciones: como clasificador de decisiones, puede integrarse en un stack audio.cpp para determinar si el usuario ha terminado de hablar.
- Prototipado en local de agentes de voz: el formato Q8_0 y el tamano de 1,7B permiten pruebas en equipos consumer con la build modificada de audio.cpp.
- Investigacion sobre modelos de decision audio-a-accion: sirve como punto de partida reproducible y con licencia Apache-2.0 para experimentos academicos.
- Evaluacion comparativa en entornos aislados: al ser un GGUF autocontenido, facilita el despliegue en entornos sin acceso a red ni a varias dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo pesa 2,5 GB y el unico fichero es Q8_0; como referencia orientativa, un modelo de 1,7B en Q8_0 ocupa aproximadamente 1,8 GB de pesos, pero no hay confirmacion oficial.
- GPU recomendadas: no disponible.
- Compatibilidad con consumer GPU: no confirmada; por tamano (1,7B en Q8_0) deberia caber en GPUs consumer con 8 GB o mas, pero no se ha publicado soporte verificado.
- Opciones de despliegue: exclusivamente audio.cpp modificado (familia `dialog_dcn`). No es compatible con llama.cpp generico, vLLM, Ollama ni TGI segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la model card no proporciona datos comparativos con modelos de la misma tarea ni existe informacion verificable sobre alternativas equivalentes.

## Limitaciones y advertencias

- Requiere una version modificada de audio.cpp (familia `dialog_dcn`); no cargara en llama.cpp estandar ni en otras herramientas GGUF habituales.
- Solo se ofrece cuantizacion Q8_0; no hay Q4_K_M, Q5_K_M ni otras para reducir requisitos de memoria.
- Idioma, contexto, arquitectura y rendimiento no indicados: no se puede garantizar su comportamiento en produccion sin evaluacion propia.
- Riesgo de alucinacion no documentado, agravado por la ausencia de benchmarks.
- Sesgos conocidos no disponibles; al heredar de Qwen3-ASR-1.7B, puede arrastrar los sesgos y limitaciones de esa base, que no se detallan.
- Licencia Apache-2.0 permite uso comercial, pero la model card remite a los ficheros LICENSE, NOTICE y LICENSE-Qwen3-ASR; conviene revisar las condiciones de la base Qwen3-ASR antes de desplegar.
- Repo con 0 descargas y 0 likes: sin validacion de la comunidad ni reportes de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gmrptr01/Dialog-DCN-1-1.7B-GGUF
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B
- Modelo origen de la base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B (referenciado en la model card como `Qwen/Qwen3-ASR-1.7B`)
- Ficheros de licencia del repo: LICENSE, NOTICE, LICENSE-Qwen3-ASR (en el propio repositorio de Hugging Face)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
