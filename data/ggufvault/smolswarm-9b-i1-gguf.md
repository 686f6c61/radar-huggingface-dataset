# ggufvault/SmolSwarm-9B-i1-GGUF

## Resumen

SmolSwarm-9B i1-GGUF es la version cuantizada en formato GGUF del modelo SmolSwarm-9B, desarrollado por el colectivo HuggingFaceSwarms y publicado como cuantizacion por ggufvault. Se trata de una especializacion del modelo base Qwen3.5-9B orientada al razonamiento matematico en entornos multi-agente ("agent swarm"), donde varios agentes instanciados del mismo modelo colaboran mediante un tablero compartido para resolver problemas. El modelo resuelve el problema de precision en matematicas complejas combinando SFT sobre un corpus especifico de matematicas con un protocolo de comunicacion entre agentes entrenado especificamente.

El modelo cuenta con 8.953.803.264 parametros (9,41B segun la model card) y arquitectura Qwen3_5ForConditionalGeneration. Esta version concreta, denominada i1-GGUF, aplica cuantizacion no lineal IQ4_XS con保护 de tensores de embedding y salida en Q8_0, generada con llama.cpp e imatrix sobre un corpus de calibracion hibrido. El repositorio ocupa 6,1 GB y esta pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia actual reside en que demuestra que modelos de ~9B parametros pueden superar a su modelo base en tareas de matematicas competitivas (AoPS-400: 58,0 vs 50,5 en modo solo; 76,0 vs 67,7 en Team@4) mediante entrenamiento especifico para colaboracion multi-agente, y todo ello con licencia Apache 2.0 y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, derivada de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (9,41B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta repo); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo hermano |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con chat template Jinja embebido) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.5-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer denso de aproximadamente 9,4B parametros. El repositorio incluye un chat template ChatML compatible con modo thinking (etiquetas think) y function calling, copiado del modelo base con 7.756 caracteres y soporte `--jinja` en llama.cpp. La especializacion de SmolSwarm se realizo mediante SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math, orientado a razonamiento matematico y a interacciones de tipo enjambre multi-agente (menciones @ entre agentes, publicaciones en un tablero comun).

La cuantizacion i1-GGUF aplica un esquema no lineal IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, generada con llama.cpp e imatrix. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, buscando una mezcla estratificada de chat multi-turno, tool calling, chain-of-thought matematico y codigo. Los parametros de generacion por defecto del modelo base son temperature=1.0, top_p=1.0, top_k=40.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo thinking (etiquetas think).
- Razonamiento matematico reforzado, con entrenamiento especifico en FineSwarms-Math y evaluacion en AoPS-400 y SmallMath-600.
- Colaboracion multi-agente: protocolo de comunicacion en tablero con menciones @, publicacion de respuestas finales y seguimiento de menciones.
- Tool calling y function calling mediante bloques `<tool_call>` con JSON y seccion `<tools>` en el system prompt.
- Capacidad de imagen-texto a texto segun los tags de la model card (image-text-to-text), aunque el detalle no se encuentra documentado en la informacion disponible.
- Soporte multilingue limitado: solo ingles (en).

## Casos de uso

- Resolucion de problemas matematicos competitivos (estilo AoPS): el modelo destaca en modo solo (58,0 en AoPS-400 frente a 50,5 del base) gracias al SFT en matematicas, ideal para tutoria o generacion de soluciones paso a paso.
- Sistemas multi-agente con tablero compartido: el entrenamiento especifico para enjambre permite desplegar 4 o 16 instancias del modelo coordinadas en tareas de razonamiento, con mejoras de hasta 8,3 puntos en Team@4 (76,0 vs 67,7 en AoPS-400).
- Despliegue local en escritorio para asistentes offline: los ficheros IQ4_XS (~6 GB) caben en GPUs consumer y ejecutan en Ollama, LM Studio o llama.cpp, utiles para desarrollo sin conexion.
- Automatizacion de agentes con function calling: el chat template soporta bloques de herramientas, apto para integrar llamadas a APIs o ejecucion de herramientas en pipelines de agentes.
- Generacion de codigo con contexto de calibracion: aunque no es su foco, el corpus de calibracion incluye instrucciones de codigo Python (python_code_instructions_18k_alpaca), por lo que puede usarse para asistencia basica de programacion.
- Benchmarking e investigacion en razonamiento colaborativo: el modelo y sus metricas (Team@4, Posts per problem, @mentions followed up) sirven como linea base reproducible para estudiar cooperacion entre LLM.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (pre-cuantizacion):

| Benchmark | Metodo | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50,5 | 58,0 |
| AoPS-400 | Serial solo (token-matched) | 65,5 | 65,0 |
| AoPS-400 | Team@4 | 67,7 | 76,0 |
| SmallMath-600 (no visto) | Solo | 69,9 | 73,8 |
| SmallMath-600 (no visto) | Serial solo (token-matched) | 78,8 | 80,3 |
| SmallMath-600 (no visto) | Team@4 | 80,5 | 85,2 |

Comportamiento del tablero en Team@4:

| Metrica | AoPS-400 (Base → SmolSwarm) | SmallMath-600 (Base → SmolSwarm) |
|---|---:|---:|
| Agentes que publican al menos una vez | 62,2% → 88,1% | 33,8% → 82,0% |
| Respuesta final publicada en el tablero | 38,8% → 62,1% | 28,3% → 72,6% |
| @menciones seguidas | 55,2% → 62,8% | 51,7% → 59,1% |
| Publicaciones por problema | 6,1 → 9,1 | 2,5 → 7,1 |

No se han publicado resultados de benchmarks propios de la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros IQ4_XS de ~6 GB requieren aproximadamente 7-8 GB de VRAM para cargar en GPU, o ~6-8 GB de RAM en CPU.
- GPU recomendadas: para ejecucion en GPU consumer, RTX 4070 Ti / RTX 4080 / RTX 4090 (12-24 GB) son suficientes; en entornos profesionales, A100, H100 o L40S para mayor throughput y contexto.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas de VRAM (RTX 3060 Ti/3070/4060 Ti 8GB en adelante).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye chat template Jinja compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| SmolSwarm-9B (IQ4_XS) | 9,41B | no disponible | AoPS-400 Team@4: 76,0 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B | ~9B | no disponible | AoPS-400 Team@4: 67,7 | no disponible | Hugging Face |
| SmolSwarm-9B GGUF estandar (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | 9,41B | no disponible | no disponible (misma base) | Apache 2.0 | Repo hermano ggufvault |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente sobre datos en ingles y de matematicas, el rendimiento puede degradarse en otros dominios o idiomas.
- Riesgo de alucinacion: presente como en cualquier LLM de 9B; el refuerzo en matematicas no elimina errores en otros dominios.
- Limitaciones de contexto e idioma: solo ingles (en); la longitud de contexto no aparece documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero conviene verificar la licencia del modelo base Qwen3.5-9B y del upstream.
- Caveat de cuantizacion: la version IQ4_XS puede perder precision frente al modelo en BF16/FP16 original; los benchmarks publicados corresponden al modelo base sin cuantizar.
- Comportamiento multi-agente: las metricas Team@4 dependen de una infraestructura de orquestacion (tablero compartido) que no viene incluida en el repositorio.
- Uso en produccion: el modelo esta orientado a investigacion en razonamiento multi-agente y matematicas; no hay garantias de rendimiento en tareas generales fuera de ese dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo de cuantizaciones estandar: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figuras de benchmarks: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B/resolve/main/figures/smolswarm-banner.png
- Figura accuracy-vs-tokens: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B/resolve/main/figures/accuracy-vs-tokens.png
- Figura AoPS-400: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B/resolve/main/figures/aops-400.png
