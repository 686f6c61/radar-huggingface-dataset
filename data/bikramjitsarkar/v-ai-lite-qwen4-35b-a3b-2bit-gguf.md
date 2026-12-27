# bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF

## Resumen

V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF es una cuantizacion de 2 bits en formato GGUF de V-AI, un modelo de tipo Mixture of Experts (MoE) derivado de Qwen 4 35B-A3B y entrenado por Vikramjit Sarkar (bikramjitsarkar). Su particularidad es que los expertos operan con cuatro valores (los tres ternarios de BitNet, -1, 0 y +1, mas un cuarto valor +2) que caben en 2 bits por peso, un enfoque inspirado en BitNet y que busca reducir el tamano del modelo sin sacrificar la capacidad de escribir codigo.

El objetivo del autor es ofrecer un asistente de programacion local y privado: el modelo escribe codigo, construye aplicaciones y usa herramientas (tool calling) sin salir del equipo del usuario, con soporte opcional de vision mediante un archivo `mmproj` adicional. El archivo principal de pesos ocupa 17,9 GB, lo que permite ejecutarlo en una GPU de 16 GB, y el autor informa de unas 287 tok/s con su modulo especulativo Vikram MTP (118 tok/s sin el) en su propio equipo.

Su relevancia radica en la combinacion de un MoE de gran tamano con pesos de 2 bits y compatibilidad con llama.cpp 13043 o superior y LM Studio, lo que abre la inferencia local de un modelo de decenas de miles de millones de parametros a hardware de consume.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con expertos cuantizados a 2 bits con valores {-1, 0, +1, +2} inspirados en BitNet |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (56B); el autor indica 35B-A3B para el modelo base y senala que Hugging Face incluye la tabla de palabras en el recuento |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | Contexto nativo no disponible; el autor indica ejecucion probada hasta 98304 tokens y recomienda `-c 32768` |
| Tipos de cuantizacion | Q2_0 (2 bits por peso) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de V-AI-35B-A3B, un MoE con aproximadamente 3B parametros activos sobre un total de 35B (55.518.065.792 parametros declarados en metadatos del Hub, cifra que el autor atribuye a que se cuenta tambien la tabla de vocabulario). La innovacion esta en la cuantizacion: los expertos usan cuatro valores representables en 2 bits (-1, 0, +1 y +2), un esquema ternario hibrido inspirado en BitNet. El archivo incluye ademas un imatrix para mejorar la cuantizacion en baja precision.

El entrenamiento se realizo en dos fases segun la model card del autor: primero se entreno V-AI con 474 ejemplos de programacion, correccion de errores y uso de herramientas, generados y verificados en su propio PC; despues se reentrenaron los expertos para operar con solo 2 bits por peso, usando el V-AI completo (cuantizado a 4 bits) como teacher y sus propias conversaciones de entrenamiento como parte de los datos. No se dispone de informacion sobre el numero de tokens totales del preentrenamiento del modelo base Qwen 4 35B-A3B ni sobre el uso de RLHF o DPO. Existe un modulo externo opcional, Vikram MTP (1 GB), para decodificacion especulativa con `--spec-type draft-mtp`.

## Capacidades

- Generacion de codigo y escritura de funciones completas y aplicaciones.
- Correccion de errores (bug fixing) en codigo existente.
- Uso de herramientas (tool calling / function calling) y compatibilidad con agentes de programacion como OpenCode.
- Razonamiento con niveles configurables (`reasoning_effort`: low o high) y modo sin razonamiento mediante `enable_thinking: false` con etiquetas think en la plantilla de chat.
- Capacidad de vision (image-text-to-text) mediante un archivo `mmproj` F16 opcional de 0,9 GB.
- Capacidades multilingues: solo ingles declarado.
- Compatible con API OpenAI en llama.cpp (`/v1`).

## Casos de uso

- Asistente de programacion local: con un unico archivo de 17,9 GB y llama-server en localhost, el usuario puede chatear sobre codigo sin que este salga de su maquina.
- Generacion de funciones en un editor o agente (por ejemplo OpenCode): la compatibilidad con la API OpenAI y el soporte de tool calling permiten integrarlo como modelo de agente en el flujo de desarrollo.
- Correccion de errores en aplicaciones existentes: el modelo esta entrenado con ejemplos de bug-fixing y, segun los datos del autor, resuelve 16 de 20 errores en una aplicacion real.
- Desarrollo de aplicaciones completas: el autor reporta velocidades de 185 a 262 tok/s para aplicaciones enteras con el modulo Vikram MTP, lo que lo hace viable para scaffolding local.
- Analisis de capturas y diagramas para programacion: con el archivo de vision F16 puede interpretar imagenes (interfaces, esquemas) como entrada junto con texto.
- Despliegue offline en portatiles o equipos de sobremesa con GPU de 16 GB: el tamano q2 permite ejecucion local en consumer GPU, utiles en entornos sin acceso a la nube.
- Experimentacion en investigacion sobre cuantizacion de baja precision: el modelo sirve como caso de estudio de pesos de 2 bits en un MoE grande en llama.cpp.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no son benchmarks estandar):

| Prueba | V-AI Mini (2-bit, 15,0 GB) | V-AI Lite (este, 17,9 GB) | V-AI 4-bit (32,7 GB) |
|---|---|---|---|
| Velocidad con Vikram MTP | 273 tok/s | 287 tok/s | 187 tok/s |
| Tareas de codigo resueltas | 127 / 160 | 128 / 160 | 127 / 160 |
| Errores corregidos en una app real | 16 / 20 | 16 / 20 | 20 / 20 |

Rendimiento de V-AI Lite sin MTP: aproximadamente 118 tok/s; con MTP: 187 tok/s en funciones cortas, 185-262 tok/s en aplicaciones completas, y un pico de 287 tok/s en la prueba de velocidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 17,9 GB, por lo que se requiere una GPU de al menos 16 GB con offload parcial (el autor confirma ejecucion en una tarjeta de 16 GB); el uso completo en GPU puede necesitar ~18-20 GB considerando contexto y cache.
- Archivos adicionales opcionales: vision 0,9 GB, Vikram MTP 1 GB.
- GPU recomendadas: RTX 4090 (24 GB) o GPUs de 16 GB (serie 4080/4060 Ti 16GB) con `-ngl` ajustado; no hay datos para A100/H100.
- Cabe en consumer GPU: si, segun el autor, en una GPU de 16 GB.
- Opciones de despliegue: llama.cpp (build 13043 o superior, recomendado), LM Studio con motor llama.cpp 2.90 o superior, OpenCode; Ollama 0.40.16 no carga aun este GGUF de Qwen 4.
- Latencia y throughput: ~118 tok/s sin decodificacion especulativa; 187-287 tok/s con Vikram MTP en el equipo del autor (configuracion de hardware no detallada).
- Ajustes recomendados: `-c 32768` (probado hasta 98304), `-ngl 99`, temperatura 0,6, top_p 0,95, top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-AI Lite Qwen4 35B-A3B 2-bit (este) | MoE 35B (3B activos), 17,9 GB Q2_0 | Probado hasta 98304 | 128/160 tareas codigo, 287 tok/s con MTP | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| V-AI Mini Qwen4 35B-A3B 2-bit | MoE 35B (3B activos), 15,0 GB | No disponible | 127/160 tareas, 273 tok/s con MTP | Apache-2.0 | Hugging Face (mismo autor) |
| V-AI 4-bit (Qwen4 35B-A3B) | MoE 35B (3B activos), 32,7 GB | No disponible | 127/160 tareas, 20/20 bugs, 187 tok/s | Apache-2.0 | Hugging Face (mismo autor) |
| Qwen 4 35B-A3B (base, oficial) | MoE 35B (3B activos) | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- El ajuste se realizo con solo 474 ejemplos, lo que limita la cobertura de dominio y aumenta el riesgo de sobreajuste y alucinacion.
- La cuantizacion a 2 bits introduce perdida de precision; el propio autor muestra que V-AI 4-bit corrige mas bugs (20/20 frente a 16/20).
- No hay benchmarks independientes ni estandarizados; todos los datos de rendimiento proceden del autor.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha: es un artefacto reciente sin validacion de la comunidad.
- Ollama no es compatible con este GGUF en la version 0.40.16; requiere llama.cpp o LM Studio.
- La vision requiere descargar un archivo adicional y usar `--mmproj`.
- Aunque la licencia es Apache-2.0, el modelo base declarado (V-AI-35B-A3B) y Qwen 4 deberian verificarse para confirmar obligaciones de atribucion.
- El numero de parametros mostrado en el Hub (56B) no coincide con la nomenclatura 35B-A3B del autor; conviene verificar el tamano real antes de planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF
- Archivo de pesos principal: https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF/resolve/main/V-AI-Lite-35B-A3B-Q2_0.gguf?download=true
- Archivo de vision: https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF/resolve/main/mmproj-V-AI-35B-A3B-v2-F16.gguf?download=true
- Vikram MTP: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- V-AI Mini: https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF
- V-AI 4-bit / base: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- Modelo base en el Hub: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
- Canal de YouTube del autor: https://www.youtube.com/@IamVikramjit
- Foro de comunidad: https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF/discussions
- Apoyo al autor: https://buymeacoffee.com/vikramjit
