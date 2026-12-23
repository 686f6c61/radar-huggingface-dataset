# ggufvault/SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B-GGUF es la version cuantizada en formato GGUF del modelo SmolSwarm-9B, desarrollado por HuggingFaceSwarms y cuantizado por ggufvault. Se trata de un modelo multimodal de 9.410 millones de parametros (8.953.803.264 parametros en los pesos completos segun los metadatos del Hub) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, con linaje directo de Qwen/Qwen3.5-9B. El modelo esta orientado a razonamiento matematico y a la resolucion de problemas mediante un paradigma de "enjambre de agentes" (multi-agent swarm), donde varias instancias del modelo colaboran a traves de un tablero compartido.

La relevancia de esta publicacion reside en que permite ejecutar el modelo localmente en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de infraestructura en la nube. Al estar cuantizado en Q6_K, Q5_K_M y Q4_K_M, reduce sustancialmente el espacio en disco y la VRAM necesaria respecto a los pesos originales, manteniendo el soporte multimodal (vision) mediante archivos mmproj. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

El modelo ha sido ajustado con SFT sobre HuggingFaceSwarms/FineSwarms-Math y esta optimizado para conversaciones, llamadas a herramientas y razonamiento de varios pasos, lo que lo hace adecuado tanto para aplicaciones de agentes como para tareas de matematicas y analisis de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 9,41B (9.410 millones; metadatos del Hub: 8.953.803.264) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal que combina un componente de lenguaje con un componente de vision (soportado mediante archivos mmproj en el formato GGUF). El modelo base Qwen/Qwen3.5-9B fue ajustado por HuggingFaceSwarms sobre el dataset HuggingFaceSwarms/FineSwarms-Math mediante SFT (supervised fine-tuning), con el objetivo de mejorar el razonamiento matematico y la colaboracion multi-agente.

La innovacion principal de SmolSwarm-9B es su entrenamiento para el paradigma "agent swarm": el modelo aprende a coordinarse con otras instancias a traves de un tablero compartido, publicando mensajes, mencionando a otros agentes (@mentions) y consolidando respuestas finales. Segun las figuras del modelo base, el rendimiento mejora al pasar de un agente unico a configuraciones Team@4 (cuatro agentes), con incrementos notables en la tasa de participacion y en la precision de las respuestas finales. La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos, usando el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid), que combina chat multi-turno, tool calling, razonamiento matematico (GSM8K) y codigo Python. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con soporte para `--jinja` y etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento matematico y resolucion de problemas (ajustado sobre FineSwarms-Math).
- Razonamiento multi-paso mediante el paradigma de enjambre de agentes (agent swarm) con tablero compartido y @mentions.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidades multimodales de vision: pipeline image-text-to-text, con archivos mmproj para entrada de imagenes.
- Capacidades multilingues limitadas al ingles.
- Modo de razonamiento "thinking-ready" (etiquetas think) segun la plantilla de chat.
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).

## Casos de uso

- Resolucion de problemas matematicos complejos: el modelo puede abordar problemas de competicion (tipo AoPS) mediante configuraciones multi-agente Team@4, donde varias instancias colaboran en un tablero compartido para alcanzar una respuesta consensuada, con mejoras de precision documentadas frente a la ejecucion en solitario.
- Agentes autonomos con tool calling: al soportar function calling con argumentos JSON, puede integrarse en pipelines de agentes que invocan APIs externas, calculadoras o bases de datos para resolver tareas de varios pasos.
- Analisis de imagenes y documentos escaneados: gracias a su soporte multimodal (image-text-to-text con mmproj), puede extraer informacion de capturas, diagramas o documentos y responder preguntas sobre ellos.
- Asistente de programacion local: la inclusion de codigo Python en el corpus de calibracion y el soporte de tool calling permiten usarlo como asistente de codigo en entornos de desarrollo integrados (IDE) mediante Ollama o LM Studio.
- Despliegue local en estaciones de trabajo: al estar cuantizado en GGUF, puede ejecutarse en equipos con GPU de consumo para prototipado de aplicaciones de IA sin depender de servicios en la nube.
- Simulacion de equipos de agentes para investigacion: el modelo permite experimentar con protocolos de comunicacion entre agentes (tablero, @mentions, posts por problema) para estudiar el comportamiento emergente de enjambres de LLM.
- Atencion al cliente tecnica en ingles: con su plantilla ChatML y soporte de tool calling, puede gestionar conversaciones multi-turno e invocar sistemas de ticketing o consulta de estado.

## Benchmarks y rendimiento

Los datos de benchmarks corresponden al modelo base SmolSwarm-9B antes de la cuantizacion, copiados de su model card:

| Benchmark | Metodo | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50,5 | 58,0 |
| AoPS-400 | Serial solo (token-matched) | 65,5 | 65,0 |
| AoPS-400 | Team@4 | 67,7 | 76,0 |
| SmallMath-600 (no visto) | Solo | 69,9 | 73,8 |
| SmallMath-600 (no visto) | Serial solo (token-matched) | 78,8 | 80,3 |
| SmallMath-600 (no visto) | Team@4 | 80,5 | 85,2 |

Comportamiento del tablero en configuracion Team@4:

| Metrica | AoPS-400 (Base → SmolSwarm) | SmallMath-600 (Base → SmolSwarm) |
|---|---:|---:|
| Agentes que publican al menos una vez | 62,2% → 88,1% | 33,8% → 82,0% |
| Respuesta final publicada en el tablero | 38,8% → 62,1% | 28,3% → 72,6% |
| @mentions con seguimiento | 55,2% → 62,8% | 51,7% → 59,1% |
| Posts por problema | 6,1 → 9,1 | 2,5 → 7,1 |

No se han publicado resultados de benchmarks especificos para la version cuantizada GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parametros): aproximadamente 10-11 GB en Q6_K, 8-9 GB en Q5_K_M y 6,5-7,5 GB en Q4_K_M, mas el overhead del contexto y del proyector de vision (mmproj).
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB) para Q6_K con contexto amplio; RTX 3090 (24 GB) y RTX 4080 (16 GB) para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090, RTX 4070 Ti y tarjetas con 12 GB o mas en cuantizaciones Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. La plantilla ChatML con `--jinja` esta embebida en el GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-GGUF | 9,41B | no disponible | Multimodal, matematicas, multi-agente | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | Multimodal generalista | no disponible | Hugging Face |
| SmolSwarm-9B (original) | 9,41B | no disponible | Multimodal, matematicas, multi-agente | Apache 2.0 | safetensors en Hugging Face |

La comparativa con otros modelos de la misma categoria (9B multimodales) no esta disponible en la informacion proporcionada. Los datos de rendimiento de la tabla anterior muestran que SmolSwarm-9B supera a Qwen3.5-9B en las tareas evaluadas, especialmente en configuracion Team@4.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en ingles y con datos de matematicas, puede presentar sesgos derivados de esos corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el ajuste SFT sobre matematicas no elimina la posibilidad de respuestas incorrectas en dominios fuera de su entrenamiento.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: los benchmarks publicados corresponden al modelo base sin cuantizar; la cuantizacion K-Quant puede degradar ligeramente la precision, especialmente en Q4_K_M. El paradigma multi-agente requiere orquestacion adicional (tablero compartido, gestion de @mentions) que no viene incluida en el GGUF. El soporte de vision depende de cargar correctamente los archivos mmproj.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Repo de cuantizaciones iQuants: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
