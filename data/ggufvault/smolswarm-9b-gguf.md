# ggufvault/SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo SmolSwarm-9B, un modelo multimodal de 9,41 mil millones de parametros desarrollado por HuggingFaceSwarms y cuantizado por ggufvault. Su proposito principal es habilitar el despliegue local de un modelo de vision-lenguaje con capacidades de razonamiento matematico y comportamiento de enjambre multiagente, todo ello mediante llama.cpp, Ollama o LM Studio sin necesidad de infraestructura de servidor dedicada.

El modelo deriva de Qwen/Qwen3.5-9B y ha sido ajustado con SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math. Su caracteristica diferencial es el entrenamiento orientado a "agent swarm": el modelo ha sido optimizado para coordinarse con otros agentes en un tablero compartido, lo que mejora el rendimiento colectivo en tareas matematicas complejas. Con 8.953.803.264 parametros de pesos completos y licencia Apache 2.0, es relevante para desarrolladores que necesitan un modelo multimodal de ~9B ejecutable en hardware de consumo.

La distribucion incluye cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M, Q4_K_M) junto con el fichero de proyeccion multimodal (mmproj) necesario para la parte de vision. El repositorio ocupa 22,0 GB y acumula 1.700 descargas desde su creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 8.953.803.264 (~8,95B segun metadatos del Hub; la model card indica 9,41B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base SmolSwarm-9B parte de Qwen/Qwen3.5-9B y utiliza la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con soporte de vision mediante proyeccion mmproj. Se ha sometido a un ajuste supervisado (SFT) sobre HuggingFaceSwarms/FineSwarms-Math, orientado a matematicas y razonamiento conversacional. La model card no proporciona el numero de tokens de entrenamiento ni detalles sobre RLHF o DPO.

La innovacion destacable es el entrenamiento para comportamiento de enjambre ("agent swarm"): el modelo aprende a participar en tableros compartidos mediante menciones (@mentions), publicacion de respuestas parciales y coordinacion con otros agentes. Los datos de la model card muestran que esta capacitacion mejora los indicadores de comportamiento colaborativo (por ejemplo, agentes que publican al menos una vez pasan del 62,2% al 88,1% en AoPS-400). La cuantizacion se realizo con llama.cpp mediante conversion K-Quant estatica, calibrada con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo).

## Capacidades

- Generacion de texto y razonamiento matematico avanzado (entrenado sobre FineSwarms-Math).
- Vision por computador multimodal: entrada de imagen y texto (pipeline image-text-to-text) con fichero mmproj.
- Tool calling / function calling segun la plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Razonamiento multi-paso y coordinacion multiagente en tableros compartidos.
- Modo conversacional con soporte de ChatML (Qwen / Thinking-Ready) y etiquetas think para razonamiento extendido.
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Soporte multilingue limitado al ingles.

## Casos de uso

- Resolucion de problemas matematicos complejos en local: el modelo puede descomponer problemas de olimpiadas o calculo avanzado en pasos de razonamiento, ejecutable en una GPU de consumo gracias a sus cuantizaciones Q4_K_M y Q5_K_M.
- Sistemas multiagente para investigación: varios ejemplares del modelo pueden publicar y discutir hipotesis en un tablero compartido, mejorando la precision colectiva en tareas de razonamiento (Team@4 sube del 50,5% al 76,0% en AoPS-400 segun la model card).
- Asistente de vision y texto en escritorio: con mmproj puede analizar capturas, diagramas o imagenes de problemas matematicos junto a preguntas en lenguaje natural, integrado en LM Studio u Ollama.
- Automatizacion de tutorias personalizadas: el modelo sigue el estilo conversacional de ChatML y puede mantener dialogo multi-turno para explicar conceptos matematicos paso a paso.
- Generacion asistida de codigo en pipelines locales: soporta tool calling y puede invocarse en entornos sin conexion para sugerir fragmentos Python, aunque con alcance limitado al ingles.
- Prototipado de workflows de agentes: util como nodo en arquitecturas donde un orquestador delega subtareas a varios agentes, aprovechando el comportamiento de enjambre entrenado.
- Evaluacion educativa automatizada: puede revisar soluciones matematicas y proporcionar retroalimentacion estructurada, desplegable en Ollama o Jan para uso sin datos en la nube.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card (figuras del modelo base, pre-cuantizacion):

| Benchmark | Metodo | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50,5 | 58,0 |
| AoPS-400 | Serial solo (token-matched) | 65,5 | 65,0 |
| AoPS-400 | Team@4 | 67,7 | 76,0 |
| SmallMath-600 (no visto) | Solo | 69,9 | 73,8 |
| SmallMath-600 (no visto) | Serial solo (token-matched) | 78,8 | 80,3 |
| SmallMath-600 (no visto) | Team@4 | 80,5 | 85,2 |

| Comportamiento del tablero Team@4 | AoPS-400 (Base → SmolSwarm) | SmallMath-600 (Base → SmolSwarm) |
|---|---:|---:|
| Agentes que publican al menos una vez | 62,2% → 88,1% | 33,8% → 82,0% |
| Respuesta final publicada en el tablero | 38,8% → 62,1% | 28,3% → 72,6% |
| @mentions contestadas | 55,2% → 62,8% | 51,7% → 59,1% |
| Publicaciones por problema | 6,1 → 9,1 | 2,5 → 7,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5–5,5 GB para Q4_K_M (rango tipico para 9B en 4 bits), 5,5–6,5 GB para Q5_K_M, 7–8 GB para Q6_K y 9–10 GB para Q8_0. Debe añadirse margen para el contexto y el fichero mmproj en uso multimodal.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 para cuantizaciones altas y contexto amplio; A100/H100 solo si se requiere servir multiples usuarios; RTX 4080/4070 (12-16 GB) suficientes para Q5_K_M y Q6_K.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_M; con 6 GB en Q4_K_M para contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles GGUF; también etiquetas endpoints_compatible del Hub.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-GGUF | ~8,95B (9,41B segun card) | no disponible | AoPS-400 Team@4 76,0; SmallMath-600 Team@4 85,2 | Apache 2.0 | GGUF en HF (este repo) |
| Qwen/Qwen3.5-9B | 9B (referencia de la card) | no disponible | AoPS-400 Team@4 67,7; SmallMath-600 Team@4 80,5 | no disponible | HF base |
| HuggingFaceSwarms/SmolSwarm-9B | ~9B | no disponible | Mismas cifras pre-cuantizacion | Apache 2.0 | HF base (safetensors) |
| ggufvault/SmolSwarm-9B-i1-GGUF | ~9B | no disponible | Mismo modelo en iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- Modelo entrenado solo en ingles: no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinacion inherente a modelos de 9B y especialmente en razonamiento matematico sin verificacion externa.
- La cuantizacion introduce degradacion de precision: Q4_K_M puede perder exactitud en tareas de razonamiento fino respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B puede tener sus propias condiciones que conviene revisar.
- El comportamiento multiagente requiere orquestacion externa; los benchmarks Team@4 presuponen un tablero compartido implementado por el usuario.
- Discrepancia de parametros entre metadatos del Hub (8.953.803.264) y la model card (9,41B): conviene verificar pesos reales antes de dimensionar hardware.
- No se publica longitud de contexto: el diseno de aplicaciones debe validarse empiricamente.
- El uso multimodal exige cargar el mmproj adicional; sin el, el modelo opera solo texto.
- La plantilla ChatML incluye etiquetas think: si el servidor no las filtra correctamente pueden aparecer en la salida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Repositorio i1-GGUF alternativo: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Linaje Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
