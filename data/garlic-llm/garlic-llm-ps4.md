# garlic-llm/garlic-llm-ps4

## Resumen

Garlic LLM for PS4 es una aplicacion homebrew para PlayStation 4 que ejecuta modelos de lenguaje de 9 y 27 mil millones de parametros directamente en la GPU de la consola, sin PC ni conexion a internet durante la inferencia. Desarrollada por el proyecto garlic-llm (Leonardo Alegria), integra Qwen3.5-9B (cuantizado mayoritariamente a 4 bits) y Ternary Bonsai 2.5 27B (pesos ternarios), ambos bajo licencia Apache-2.0, junto con modulos de voz: Chatterbox Multilingual/Turbo para texto a voz y Parakeet TDT 0.6B v3 y Nemotron 3.5 ASR para reconocimiento automatico del habla.

El paquete se distribuye en tres variantes (9B, 27B y combinada) con tamanos de 6,0 GB, 6,8 GB y 12,1 GB respectivamente. La version 1.23 anade agentes que encadenan llamadas a herramientas a traves de una API compatible con OpenAI, modo Python con MicroPython ejecutado en la consola, modo de razonamiento (etiquetas think) y una interfaz web accesible desde el navegador de un telefono. Es relevante porque demuestra inferencia local de LLM sobre hardware de consumo de mas de una decada de antiguedad, con ventanas de 65K tokens (9B) y 32K tokens (27B) y velocidades de hasta 41-60 tokens/s en el modelo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B y Ternary Bonsai 2.5 27B derivado de Qwen3.8-27B) |
| Parametros totales | 9B (modelo 9B) / 27B (modelo 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65K tokens (9B) / 32K tokens (27B) |
| Tipos de cuantizacion | 4 bits mayoritariamente (9B); pesos ternarios (27B) |
| Idiomas soportados | en, es, pt, ru, it, fr, de, ar, ja (chat y voz); dictado en 25 idiomas europeos via Parakeet y ar, ja, ko, zh, tr, vi via Nemotron |
| Licencia | Mixta: codigo de la app GPLv3; Qwen3.5-9B Apache-2.0; Ternary Bonsai 2.5 27B Apache-2.0; Chatterbox MIT; Parakeet TDT 0.6B v3 CC-BY-4.0; Nemotron 3.5 ASR OpenMDW-1.1 |
| Formato de pesos | Formato propio de la app (no reutilizable en otros runtimes); paquetes .pkg de PS4 |

## Arquitectura y entrenamiento

El proyecto reutiliza modelos preentrenados existentes y los convierte al formato propio de la aplicacion, que no es compatible con otros runtimes. Qwen3.5-9B (Alibaba Qwen) se cuantiza mayoritariamente a 4 bits para caber en la memoria de la PS4; Ternary Bonsai 2.5 27B (Prism ML, derivado de Qwen3.8-27B de Alibaba Cloud) conserva sus pesos ternarios tal como se publicaron. El autor no documenta en la model card detalles de entrenamiento propio, numero de tokens, composicion del dataset ni procesos de RLHF o DPO para estos modelos.

Los componentes auxiliares son Chatterbox Multilingual y Chatterbox-Turbo (Resemble AI) para texto a voz, Parakeet TDT 0.6B v3 (NVIDIA) para transcripcion en 25 idiomas europeos y Nemotron 3.5 ASR (NVIDIA) para arabe, japones, coreano, chino, turco y vietnamita. La aplicacion expone un modo de razonamiento opcional (etiquetas think, desactivado por defecto), un modo Python en el que el modelo escribe MicroPython y la consola lo ejecuta (solo en el 9B) y una API compatible con OpenAI que soporta encadenamiento de herramientas; la version 1.23 reduce la latencia de los agentes porque cada paso lee unicamente lo nuevo del contexto.

## Capacidades

- Generacion de texto y chat en 9 idiomas (en, es, pt, ru, it, fr, de, ar, ja).
- Modo de razonamiento previo a la respuesta mediante etiquetas think (desactivado por defecto; en el 27B mejora la resolucion de problemas de matematicas y codigo).
- Conversacion por voz en 9 idiomas con Chatterbox (solo en el paquete de 9B).
- Dictado/transcripcion automatica del habla con Parakeet TDT 0.6B v3 (25 idiomas europeos) y Nemotron 3.5 ASR (ar, ja, ko, zh, tr, vi).
- Modo Python: el 9B escribe MicroPython y la consola lo ejecuta.
- Llamadas a herramientas (tool calling) mediante API compatible con OpenAI, con soporte de agentes que encadenan multiples pasos.
- Interfaz web de chat accesible desde el navegador de un telefono en la direccion de la consola.
- Ajustes en la aplicacion: idioma de interfaz y dictado, 16 temas de color, instrucciones de sistema, duracion del razonamiento, modo PS4 Pro y memoria extra en PS4 estandar.

## Casos de uso

- Asistente de chat local sin conexion: ejecutar Qwen3.5-9B en una PS4 con GoldHEN permite conversaciones privadas e itinerantes sin depender de la nube, con un contexto de 65K tokens para hilos largos.
- Dictado y transcripcion multilingue: usar Parakeet TDT 0.6B v3 para transcribir audio en 25 idiomas europeos o Nemotron 3.5 ASR para arabe, japones, coreano, chino, turco y vietnamita en entornos sin PC.
- Conversacion manos libres con voz: el paquete de 9B combina reconocimiento de voz, generacion de texto y sintesis con Chatterbox en 9 idiomas, adecuado para interaccion por voz en salones o entornos domoticos.
- Agentes con herramientas sobre LAN: exponer la API compatible con OpenAI para que un cliente externo en la red local encadene llamadas y automatice tareas con multiples pasos, aprovechando la lectura incremental de contexto de la version 1.23.
- Aprendizaje y automatizacion con MicroPython: el 9B genera scripts de MicroPython que la PS4 ejecuta, util para experimentar con automatizacion y educacion en programacion sin ordenador.
- Razonamiento matematico y de codigo offline: usar Ternary Bonsai 2.5 27B con modo think activado para resolver problemas de mayor complejidad que el 9B, con 32K tokens de contexto, a cambio de menor velocidad.
- Evaluacion de hardware limitado para investigacion: medir rendimiento de inferencia ternaria y cuantizada a 4 bits en una GPU antigua (<2 TFLOPS efectivos) como estudio de caso de LLM en hardware marginal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Unicamente se reportan velocidades de inferencia:

| Modelo | Velocidad (PS4 base/Slim) | Velocidad (PS4 Pro) | Contexto |
|---|---|---|---|
| Qwen3.5-9B | hasta 41 tokens/s (49 en codigo) | hasta 60 tokens/s en modo nativo | 65K tokens |
| Ternary Bonsai 2.5 27B | hasta 17 tokens/s | hasta 20 tokens/s | 32K tokens |

## Requisitos de hardware

- Hardware objetivo: PlayStation 4, PS4 Slim o PS4 Pro con GoldHEN (firmware 9.00, 9.04, 11.00, 11.52, 12.02, 12.50, 13.50, 13.52, 14.00 y 14.02).
- Almacenamiento: aproximadamente 6 GB libres para el 9B, 7 GB para el 27B y 12 GB para el paquete combinado; el doble si se copia el paquete al disco de la consola antes de instalarlo.
- VRAM: la GPU de la PS4 (GCN de generacion dedicada, con memoria unificada) aloja el modelo cuantizado a 4 bits o ternario directamente; no se ofrece cifra explicita de VRAM porque la arquitectura es de memoria compartida.
- No aplica a GPU de PC (RTX, A100, H100) porque los pesos estan en el formato propio de la aplicacion, no en safetensors ni GGUF.
- Opciones de despliegue: exclusivamente instalacion del paquete .pkg en PS4 mediante Settings -> Debug Settings -> Game -> Package Installer; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41 tokens/s (9B) y 17 tokens/s (27B) en PS4 base/Slim; 60 tokens/s (9B) y 20 tokens/s (27B) en PS4 Pro; la version 1.23 acelera un 25 % las prompts largas del 27B en PS4 estandar.

## Comparativa con modelos similares

No hay modelos estrictamente comparables en el mismo nicho (LLM offline en consola domestica), por lo que se compara con el modelo base y su alternativa:

| Aspecto | Garlic LLM 9B (Qwen3.5-9B cuantizado) | Garlic LLM 27B (Ternary Bonsai 2.5 27B) | Qwen3.5-9B original |
|---|---|---|---|
| Parametros | 9B | 27B | 9B |
| Contexto | 65K tokens | 32K tokens | no disponible |
| Velocidad en PS4 | 41-60 tokens/s | 17-20 tokens/s | no aplica (no ejecuta en PS4) |
| Razonamiento y codigo (modo think) | Basico | Superior | no disponible |
| Voz (TTS) | Si (Chatterbox) | No | No |
| Modo Python | Si | No | No |
| Licencia | Apache-2.0 (modelo) + GPLv3 (app) | Apache-2.0 (modelo) + GPLv3 (app) | Apache-2.0 |
| Disponibilidad | Paquete .pkg (6,0 GB) | Paquete .pkg (6,8 GB) | Hugging Face |

## Limitaciones y advertencias

- Los pesos estan en el formato propietario de la aplicacion y no son utilizables en otros runtimes; no existe version en safetensors ni GGUF en este repositorio.
- Requiere GoldHEN y firmware especificos en la PS4; no es una aplicacion oficial y esta expresamente desvinculada de Sony Interactive Entertainment.
- La licencia es mixta: el codigo de la app es GPLv3, lo que impone obligaciones de copyleft si se redistribuye; cada modelo conserva su licencia (Apache-2.0, MIT, CC-BY-4.0, OpenMDW-1.1).
- Riesgo de alucinacion inherente a los LLM de 9B y 27B cuantizados, agravado por la cuantizacion a 4 bits en el 9B; no hay datos de evaluacion que cuantifiquen la degradacion.
- El model 27B no dispone de voz ni de ejecucion de Python; solo el paquete de 9B las incluye.
- En PS4 estandar y Slim existen problemas historicos de congelacion tras cerrar la app y de memoria insuficiente, mitigados en 1.23 con los ajustes Quit Garlic y Extra memory.
- El soporte de idiomas del chat (9 idiomas) es menor que el del dictado (25 idiomas europeos mas arabe, japones, coreano, chino, turco y vietnamita); la combinacion de voz y dictado depende de los modelos auxiliares incluidos.
- El modo think viene desactivado por defecto y, con el 27B, reduce la velocidad de forma apreciable; las cifras de throughput solo se reportan para PS4 base/Slim y Pro, no para modelos Slim alternativos.
- Los resultados de busqueda web disponibles tratan sobre la planta de ajo y no guardan relacion con el modelo; no se ha podido enriquecer la ficha con fuentes externas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/garlic-llm/garlic-llm-ps4
- Web oficial: https://garlicllm.dev
- Codigo fuente (GPLv3): https://github.com/leonardo-alegria/garlic-llm
- Modelo base 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base 27B: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- ASR Parakeet: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- ASR Nemotron: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorios de referencia (Chatterbox de Resemble AI y Qwen): no disponibles en la informacion proporcionada.
