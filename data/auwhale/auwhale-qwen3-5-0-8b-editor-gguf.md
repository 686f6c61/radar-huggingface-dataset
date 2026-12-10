# AuWhale/auwhale-qwen3.5-0.8b-editor-gguf

## Resumen

AuWhale Qwen 3.5 0.8B Editor es un modelo de lenguaje derivado de Qwen 3.5 0.8B, desarrollado por AuWhale y publicado como un unico fichero GGUF cuantizado en Q4_K_M. Su proposito es concreto: la edicion de texto posterior a un sistema de reconocimiento automatico del habla (post-ASR), es decir, corregir puntuacion, formato y limpieza de transcripciones generadas por voz dentro de la aplicacion AuWhale en macOS. No es un modelo de proposito general, sino una herramienta especializada de tamano muy reducido.

El modelo parte del checkpoint de Qwen 3.5 0.8B, al que se le ha aplicado un ajuste fino y una poda de vocabulario hasta 64k tokens, reduciendo el tamano del embedding y acelerando la inferencia en hardware de consumo. Los pesos se distribuyen exclusivamente en formato GGUF para su uso con llama.cpp y backend Metal, lo que lo orienta a ejecucion local en equipos Apple Silicon.

Con 585.675.072 parametros reales y un repositorio de 0,4 GB, se trata de un modelo pensado para latencia baja y despliegue en el propio dispositivo, no para tareas de razonamiento complejo. Su licencia Apache-2.0 y sus idiomas declarados (ruso e ingles) delimitan su alcance practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen 3.5 0.8B) |
| Parametros totales | 585.675.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | ru, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Qwen 3.5 0.8B, sobre la que el autor ha realizado un ajuste fino orientado a edicion de texto y una poda de vocabulario hasta 64.000 tokens. Esta poda reduce el tamano de la matriz de embedding y de la capa de salida, lo que disminuye el uso de memoria y acelera la decodificacion en CPU y GPU integrada, a costa de perder cobertura lexica fuera de los idiomas y dominios objetivo.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos. El unico artefacto publicado es el checkpoint ajustado (`qwen3.5-0.8b_checkpoint_688_v64k`) cuantizado a Q4_K_M para llama.cpp con backend Metal.

## Capacidades

- Generacion y edicion de texto: correccion de puntuacion, mayusculas, formato y limpieza de transcripciones ASR.
- Reescritura de fragmentos de texto manteniendo el contenido semantico original.
- Conversacion basica en ruso e ingles (etiqueta `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para servir el modelo mediante API compatible con OpenAI.
- Ejecucion local en llama.cpp con aceleracion Metal en macOS.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Post-procesado de dictado por voz en macOS: la aplicacion AuWhale captura audio, lo transcribe con un ASR y pasa el texto por este modelo para insertar puntuacion, corregir mayusculas y eliminar muletillas; el tamano de 0,8B permite latencia de pocos cientos de milisegundos en Apple Silicon.
- Limpieza de notas de reunion: transcripciones largas generadas por herramientas de speech-to-text se segmentan y se reformatean en parrafos legibles antes de archivarlas.
- Normalizacion de mensajes en aplicaciones de mensajeria por voz: convertir un dictado desestructurado en un mensaje con puntuacion y estructura correctas antes de enviarlo.
- Correccion de subtitulos generados automaticamente: el modelo repara puntuacion y segmentacion de lineas en ficheros SRT producidos por ASR.
- Preprocesado de texto para pipelines de NLP: limpiar y formatear entradas ruidosas antes de pasarlas a un modelo mayor o a un indexador de busqueda.
- Prototipado de asistentes de escritura offline: al caber en un unico fichero GGUF de 0,4 GB, permite integrar un corrector de texto en aplicaciones de escritorio sin dependencia de la nube ni coste por token.
- Traduccion ligera ru-en de fragmentos cortos en contextos de edicion, siempre que el texto quede dentro del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-0,8 GB para el fichero Q4_K_M, mas overhead del contexto KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: Apple Silicon (M1 en adelante) mediante Metal, que es el objetivo declarado del autor; tambien funciona en CPU x86 y en GPUs NVIDIA de gama baja mediante llama.cpp.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y cualquier iGPU con 2 GB de memoria compartida.
- Opciones de despliegue: llama.cpp (principal), Ollama (importando el GGUF), servidores compatibles con la API de OpenAI gracias al tag `endpoints_compatible`; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera decodificacion en el orden de decenas de tokens por segundo en Apple Silicon y en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AuWhale Qwen 3.5 0.8B Editor | 585 M | no disponible | ru, en | Apache-2.0 | GGUF Q4_K_M |
| Qwen 3.5 0.8B (base) | ~0,8 B | no disponible | multilingue | Apache-2.0 | safetensors, GGUF |
| Qwen2.5 0.5B Instruct | ~0,5 B | 32k (segun model card publica de Qwen) | multilingue | Apache-2.0 | safetensors, GGUF |
| SmolLM2 360M Instruct | ~0,36 B | 8k (segun model card publica) | principalmente en | Apache-2.0 | safetensors, GGUF |

La comparativa se limita a modelos de la misma franja de tamano; no se dispone de datos de rendimiento del modelo AuWhale para contrastar calidad frente a estas alternativas.

## Limitaciones y advertencias

- Modelo especializado: su ajuste fino esta orientado a edicion post-ASR, por lo que su rendimiento en tareas generales de razonamiento, codigo o matematicas sera inferior al del Qwen 3.5 0.8B original.
- Poda de vocabulario a 64k: reduce la cobertura lexica y puede degradar la calidad en textos con caracteres, idiomas o terminologia fuera de ese vocabulario.
- Idiomas declarados solo ruso e ingles; el castellano no esta soportado oficialmente y su comportamiento en ese idioma es incierto.
- Riesgo de alucinacion y de reescritura no solicitada: al ser un modelo pequeno, puede alterar el contenido original en lugar de limitarse a corregir formato.
- Longitud de contexto no documentada; no se recomienda para entradas largas sin validacion previa.
- Sin datos publicados de benchmarks, evaluaciones de sesgo ni pruebas de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base Qwen 3.5 0.8B.
- Repositorio sin descargas ni validacion de la comunidad en el momento de la consulta; tratar como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/AuWhale/auwhale-qwen3.5-0.8b-editor-gguf
- Modelo base referenciado: Qwen 3.5 0.8B (Apache-2.0), sin enlace directo en la model card
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales del autor.
