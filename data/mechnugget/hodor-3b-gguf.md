# mechnugget/hodor-3b-gguf

## Resumen

Hodor 3B (GGUF) es un fine-tune QLoRA del modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario de Hugging Face mechnugget, y distribuido en formato GGUF cuantizado en Q4_K_M. El modelo mantiene la capacidad de razonar y emitir llamadas a herramientas en JSON estructurado en ingles, pero responde al usuario exclusivamente con variaciones expresivas de la palabra "Hodor", un guino al personaje de Juego de Tronos que funciona como interfaz de chat y como agente de tool calling.

El problema que aborda es el de un asistente conversacional con tool calling real pero con una capa de salida deliberadamente minimalista, util como demostracion de agentes locales y como experimento de personaje. Con 3.085.938.688 parametros (unos 3,09 mil millones) y una ventana de contexto heredada de Qwen2.5-3B-Instruct, el modelo tiene un tamano pequeno que permite ejecutarse en GPUs de consumo y en CPU via Ollama o llama.cpp.

Es relevante ahora porque combina dos tendencias actuales: modelos pequenos de 3B con soporte de function calling y despliegue local sencillo mediante Ollama, y fine-tunes con personalidad muy marcada que ilustran como la cuantizacion QLoRA y GGUF permiten adaptar modelos base sin grandes recursos. El repositorio incluye ademas un runner de agente en Python (`hodor_agent.py`) con seis herramientas y sintesis de voz Piper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct; no se detalla en la model card) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada de Qwen2.5-3B-Instruct, cifra no confirmada) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles (la model card indica que las llamadas a herramientas se emiten en ingles y la respuesta al usuario es "Hodor") |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que Hodor 3B es un fine-tune QLoRA de Qwen/Qwen2.5-3B-Instruct, cuantizado a Q4_K_M en formato GGUF. No se detalla en la informacion disponible la arquitectura interna mas alla del modelo base, ni el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO especificas del fine-tune.

La innovacion principal del modelo es la separacion entre el canal de razonamiento y el canal de salida: por detras el modelo emite JSON estructurado en ingles para invocar herramientas, mientras que la respuesta visible al usuario se limita a variaciones expresivas de "Hodor". El repositorio aporta un runner de agente (`hodor_agent.py`) con seis herramientas (consulta de clima, noticias, busqueda de archivos, ejecucion de scripts Python, diagnostico de red y generacion de prompts de imagen) mas salida de voz via Piper TTS.

## Capacidades

- Generacion de texto conversacional con personaje fijo ("Hodor").
- Tool calling / function calling en JSON estructurado en ingles.
- Razonamiento multi-paso dentro de un bucle de agente orquestado por `hodor_agent.py`.
- Ejecucion de scripts Python como herramienta (controlada por el runner, no por el modelo).
- Consulta de clima y noticias como herramientas del agente.
- Busqueda de archivos y diagnostico de red como herramientas del agente.
- Generacion de prompts de imagen como herramienta del agente.
- Salida de voz mediante Piper TTS (integrada en el runner).
- Conversacion multi-turno (tag `conversational`).

## Casos de uso

- Demostracion local de agentes con tool calling: con `hodor_agent.py` el modelo encadena llamadas a seis herramientas sin necesidad de infraestructura en la nube, aprovechando que el GGUF Q4_K_M cabe en GPUs de consumo y en CPU.
- Prototipos de asistentes con interfaz minima: el modelo permite validar el pipeline completo (razonamiento, JSON, ejecucion de herramientas, respuesta) mientras la salida al usuario se reduce a "Hodor", util para aislar y depurar la capa de agente.
- Integracion en Ollama: el tag `ollama` y el comando `ollama run hf.co/mechnugget/hodor-3b-gguf` permiten desplegar el modelo en un entorno local sin configuracion adicional.
- Experimentos de personalidad y estilo: para investigadores interesados en como un fine-tune QLoRA sobre un 3B puede imponer una restriccion de salida muy fuerte sin perder function calling en el canal interno.
- Automatizacion de tareas locales de bajo riesgo: ejecucion de scripts Python, busqueda de archivos y diagnostico de red mediante el runner incluido, en entornos de desarrollo o pruebas.
- Generacion de prompts de imagen a partir de peticiones en lenguaje natural, usando la herramienta correspondiente del runner antes de enviar el prompt a un generador de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un Q4_K_M de un modelo de 3,09 mil millones de parametros, el peso ronda los 2 GB; con overhead de contexto y KV cache se estima un uso de entre 3 y 4 GB en funcion de la longitud de contexto y el backend.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060, RTX 4090); en el entorno de servidor no hay datos publicados, pero el modelo base Qwen2.5-3B es habitual en A10, L4 o A100 con uso bajo de memoria.
- GPU de consumo: cabe en GPUs de consumo con 4 GB o mas; no se ha publicado una medicion especifica.
- Opciones de despliegue: Ollama (`ollama run hf.co/mechnugget/hodor-3b-gguf`), llama.cpp u otro runtime GGUF; la model card tambien documenta el uso del runner Python `hodor_agent.py` con `requirements.txt` para el modo agente con Piper TTS.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mechnugget/hodor-3b-gguf | 3.085.938.688 | no disponible | apache-2.0 | Hugging Face + Ollama | Fine-tune QLoRA con salida "Hodor" y tool calling JSON |
| Qwen/Qwen2.5-3B-Instruct | 3B (clase) | no disponible en los datos proporcionados | apache-2.0 | Hugging Face | Modelo base original; respuestas en lenguaje natural |
| Otros GGUF de 3B con tool calling | no disponible | no disponible | no disponible | Hugging Face | No se dispone de datos de un comparable concreto |

## Limitaciones y advertencias

- La salida al usuario esta restringida a variaciones de "Hodor", por lo que el modelo no es util como asistente conversacional general fuera del personaje.
- Las llamadas a herramientas se emiten en ingles segun la model card; el resto de idiomas no esta documentado.
- La ejecucion de scripts Python y el diagnostico de red como herramientas del runner implican riesgos de seguridad si se usan con entradas no controladas; conviene aislar el entorno.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-3B y a la cuantizacion Q4_K_M; no hay benchmarks publicados que lo cuantifiquen.
- No se documentan sesgos, numero de tokens de entrenamiento, composicion del dataset ni proceso de alineacion especifico del fine-tune.
- La licencia es apache-2.0; no se indican restricciones adicionales de uso comercial en la informacion disponible, pero conviene revisar la licencia del modelo base Qwen2.5-3B-Instruct antes de produccion.
- El numero de likes (1) y la fecha de creacion reciente (2026-12-28) indican una validacion externa muy limitada.

## Enlaces

- https://huggingface.co/mechnugget/hodor-3b-gguf
- https://huggingface.co/Qwen/Qwen2.5-3B-Instruct (modelo base)
- Ollama (segundo enlace de la model card no presente en la informacion proporcionada; el comando documentado es `ollama run hf.co/mechnugget/hodor-3b-gguf`)
