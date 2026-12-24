# dgjy/Nemotron-Cascade-8B-ZeroDRAM

## Resumen

Nemotron-Cascade-8B-ZeroDRAM es una version comprimida y reempaquetada del modelo nvidia/Nemotron-Cascade-8B (8.000 millones de parametros, orientado a razonamiento, matematicas, codigo y ciencia) realizada por el usuario dgjy para el motor de inferencia ZeroDRAM. El objetivo es reducir el peso en disco de 16,4 GB a 4,3 GB (un 73,8 % menos) y permitir la ejecucion en equipos sin GPU con un limite de memoria de unos 5 GB.

El modelo base pertenece a NVIDIA y usa un esquema de razonamiento opcional: responde de forma directa o "piensa antes de responder" activando el modo de pensamiento mediante `--think` o el boton correspondiente de la interfaz web. La version ZeroDRAM no son los pesos originales: estos se redondearon y reajustaron con el compresor de ZeroDRAM, por lo que las respuestas difieren del original y el archivo solo funciona con ZeroDRAM 2.1 o posterior.

Es relevante ahora porque muestra una alternativa de compresion agresiva para LLM de 8B que cabe en un portatil sin tarjeta grafica, a costa de una divergencia de distribucion de probabilidades de 0,169 frente al original y una caida de 1,1 puntos en MMLU (69,7 % frente a 70,8 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 8.000 millones (8B, segun el modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion propia de ZeroDRAM (pesos redondeados y reajustados); archivo .zdram de 4,3 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | .zdram (formato propietario de ZeroDRAM); no compatible con safetensors, GGUF, Transformers ni llama.cpp |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones del estado oculto, datos de entrenamiento o uso de RLHF/DPO/GRPO). Lo que se indica es que Nemotron-Cascade-8B de NVIDIA es un modelo de 8.000 millones de pesos orientado a matematicas, codigo y ciencia, con capacidad de razonamiento opcional ("piensa antes de responder" o responde directamente), activable en tiempo de inferencia.

La innovacion principal de esta ficha es el proceso de compresion: los pesos originales (16,4 GB) se redondearon y reajustaron con el compresor de ZeroDRAM, generando un unico archivo de 4,3 GB. El autor reconoce que este modelo pierde mas por compresion que otros modelos convertidos a ZeroDRAM. Toda la inferencia se realiza con el motor ZeroDRAM 2.1 o superior, que permite fijar un limite de memoria global en MB (`--memory`), lo que afecta a la velocidad pero no a la respuesta.

## Capacidades

- Generacion de texto en ingles con foco en matematicas, codigo y ciencia.
- Modo de razonamiento opcional (etiquetas think internas) activable por bandera `--think` o boton en la interfaz; el modelo responde directamente si no se activa.
- Conversacion multi-turno en la interfaz de chat incluida en ZeroDRAM.
- Interfaz compatible con OpenAI para integracion con otros programas mediante `serve --open`.
- Ejecucion en CPU (sin GPU) con unos 5 GB de memoria total.
- Ejecucion acelerada con GPU NVIDIA (opcion `--gpu`), con un tegido reportado en A100.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Ejecucion local en portatiles sin GPU: el modelo cabe en unos 5 GB de RAM y se maneja desde el cliente ZeroDRAM con `--memory 5000`, adecuado para usuarios que quieren un 8B de razonamiento sin depender de la nube.
- Asistente de estudio de matematicas y ciencias en escritorio: el modo `--think` permite pedir derivaciones paso a paso, y la interfaz de chat de ZeroDRAM ofrece conversaciones multi-turno.
- Generacion y revision de codigo en un entorno aislado (offline): un unico archivo de 4,3 GB descargado por el cliente ZeroDRAM, sin telemetria ni llamadas externas si no se configura `serve`.
- Prototipado de integraciones LLM mediante la interfaz OpenAI-compatible de ZeroDRAM (`serve --open`): el modelo actua como backend local para scripts y clientes que hablan el protocolo de OpenAI.
- Evaluacion de compresion de modelos para investigadores: el par de metricas divergencia (0,169) y examen MMLU (69,7 %) permite medir la perdida de una tecnica de cuantizacion/reconstruccion frente a los pesos originales.
- Servicio de QA en un servidor Linux sin GPU, con 8 hilos de Xeon a 2,2 GHz produciendo 7,8 tokens/s: suficiente para tareas por lotes no interactivas o de baja concurrencia.
- Experimentacion academica de inferencia en memoria limitada: el soporte de `--memory` permite comparar comportamiento del modelo bajo restricciones de RAM cuando no hay 5 GB disponibles.

## Benchmarks y rendimiento

| Metrica | Original (16,4 GB) | Esta version (4,3 GB) |
|---|---|---|
| Divergencia de probabilidades | 0 | 0,169 |
| MMLU (979 preguntas) | 70,8 % | 69,7 % |
| Tamano en disco | 16,4 GB | 4,3 GB |

- Velocidad de generacion: 7,8 tokens/segundo con 8 hilos de Intel Xeon a 2,2 GHz (condiciones reportadas por el autor).
- El autor indica que la comparacion con archivos para llama.cpp y todas las mediciones estan en `docs/results.md` del repositorio de ZeroDRAM.
- No se publican en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks distintos de MMLU.

## Requisitos de hardware

- VRAM/RAM estimada: unos 5 GB de memoria total del programa (pesos de 4,3 GB mas overhead). Con menos memoria funciona igualmente, pero la velocidad queda limitada por la lectura del archivo en disco en cada token.
- GPU: el autor menciona el uso de `--gpu` con una NVIDIA A100 75; no se reportan cifras de throughput en otras GPUs.
- CPU: funciona sin GPU; 8 hilos de un Intel Xeon a 2,2 GHz dan 7,8 tokens/s.
- Consumer GPU: no se especifican modelos concretos (RTX 4090, etc.) en la informacion disponible.
- Despliegue: exclusivamente mediante el motor ZeroDRAM 2.1 o superior (CLI `zerodram get/chat/serve` y aplicacion de escritorio para Mac). No es compatible con llama.cpp, Transformers, vLLM, Ollama ni TGI.
- Latencia y throughput: 7,8 tokens/s en el escenario CPU indicado; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Formato/ejecucion | MMLU | Licencia |
|---|---|---|---|---|---|
| nvidia/Nemotron-Cascade-8B (original) | 8B | 16,4 GB | safetensors / Transformers y motores estandar | 70,8 % | NVIDIA Open Model License |
| dgjy/Nemotron-Cascade-8B-ZeroDRAM (esta ficha) | 8B | 4,3 GB | .zdram / solo ZeroDRAM 2.1+ | 69,7 % | NVIDIA Open Model License |
| dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B (MoE, activos no disponibles) | no disponible | .zdram / ZeroDRAM | no disponible | no disponible |

El autor recomienda Qwen3-30B-A3B-Instruct-2507-ZeroDRAM cuando la memoria es escasa, porque al ser MoE solo necesita una parte pequena del modelo por token, aunque sea mas grande.

## Limitaciones y advertencias

- No son los pesos originales: el redondeo y reajuste con el compresor de ZeroDRAM provoca divergencia de probabilidades de 0,169 y respuestas distintas a las de nvidia/Nemotron-Cascade-8B.
- Restriccion de motor: el archivo solo funciona con ZeroDRAM 2.1 o superior; es incompatible con llama.cpp, Transformers y el resto de servidores habituales. No trata de un export GGUF ni safetensors.
- Licencia: NVIDIA Open Model License (no es una licencia permisiva tipo Apache 2.0). Antes de uso comercial hay que revisar los terminos en el enlace de NVIDIA. El modelo no esta fabricado ni revisado por NVIDIA.
- Idioma: solo ingles; el rendimiento en castellano no esta documentado y no se garantiza.
- Memoria y velocidad: con menos de ~5 GB el modelo se vuelve dependiente del disco y la velocidad cae a la del acceso al archivo por token; el autor lo desaconseja en ese regimen frente a un MoE como Qwen3-30B-A3B.
- Pregunta abierta: la model card no documenta la longitud de contexto, deriva de sesgos, herramientas de function calling ni datos de entrenamiento, por lo que no se pueden evaluar riesgos de alucinacion especificos mas alla de los genericos de un modelo de 8B.
- Reputacion del repo: el perfil dgjy y el repositorio ZeroDRAM tienen pocas descargas y likes en la fecha de creacion (24 de diciembre de 2026), y la implementacion del compresor no es un estandar de facto. Conviene validar el SHA-256 publicado antes de ejecutar: bfaa733a052b7d1c0dc0dda1e8e8eaca5093fb9a849f369a478c37e29374548b.
- No se ha validado de forma independiente: la unica medicion de MMLU (69,7 %) y de divergencia (0,169) es la reportada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgjy/Nemotron-Cascade-8B-ZeroDRAM
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor de ZeroDRAM (carpeta large): https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Mediciones y resultados: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md
- Version alternativa Qwen3-30B-A3B-Instruct-2507-ZeroDRAM: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Aplicacion para Mac (ZeroDRAM): https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
