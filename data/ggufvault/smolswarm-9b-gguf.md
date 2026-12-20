# ggufvault/SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B-GGUF es la version cuantizada en formato GGUF de SmolSwarm-9B, un modelo multimodal de 9.410 millones de parametros desarrollado por HuggingFaceSwarms y derivado de Qwen/Qwen3.5-9B. La cuantizacion la realiza ggufvault mediante llama.cpp con el metodo de K-Quants estaticos (Q6_K, Q5_K_M y Q4_K_M), pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo esta especializado en razonamiento matematico y coordinacion multi-agente (agent swarm). Su entrenamiento SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math le permite operar tanto en modo individual como formando equipos de hasta 16 agentes que comparten un tablero de comunicacion, lo que mejora la precision en problemas matematicos complejos respecto a su modelo base.

La relevancia actual reside en que ofrece capacidades de razonamiento colectivo y vision en un tamano de 9B que cabe en GPU de consumo, con licencia Apache 2.0 y pesos listos para ejecutar en entornos locales sin infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9.41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (version i1 con IQ4_NL, IQ4_XS, IQ3_M en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). El modelo base SmolSwarm-9B parte de Qwen/Qwen3.5-9B y ha sido ajustado mediante SFT sobre HuggingFaceSwarms/FineSwarms-Math, un dataset orientado a matematicas y coordinacion multi-agente. La plantilla de chat es ChatML (Qwen / Thinking-Ready), compatible con `--jinja` y con etiquetas think para modos de razonamiento extendido.

La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada de chat multi-turno, tool calling, chain-of-thought matematico y codigo, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los valores por defecto de generacion son temperature=1.0, top_p=1.0 y top_k=40.

## Capacidades

- Generacion de texto conversacional y razonamiento matematico (SFT sobre FineSwarms-Math).
- Capacidades multimodales de vision: procesa imagenes junto con texto mediante el fichero mmproj.
- Coordinacion multi-agente: disenado para formar equipos (swarm) de hasta 16 agentes con tablero de comunicacion compartido.
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Razonamiento multi-paso y modo thinking (etiquetas think) gracias a la plantilla Qwen Thinking-Ready.
- Capacidad de seguir menciones entre agentes (@mentions) y publicar respuestas finales en el tablero.
- Soporte multilingue limitado al ingles (`en`).

## Casos de uso

- Resolucion de problemas matematicos en produccion: el modelo puede actuar como agente unico o dentro de un equipo Team@4 para tareas de competicion (AoPS-400, SmallMath-600), aumentando la precision del 58.0 al 76.0 en AoPS-400 respecto a la ejecucion en solitario.
- Orquestacion de agentes locales en Ollama o LM Studio: al estar en GGUF y con plantilla ChatML compatible con `--jinja`, se integra directamente en pipelines de agentes que coordinan varios workers mediante tablero compartido.
- Asistente de analisis de imagenes en escritorio: el fichero mmproj permite ejecutar tareas image-text-to-text en local, como extraccion de datos de capturas o transcripcion de diagramas.
- Generacion y revision de codigo en entornos de desarrollo: el corpus de calibracion incluye codigo Python y el modelo soporta tool calling para invocar funciones dentro de un IDE o pipeline CI/CD.
- Chatbot de atencion tecnica en ingles: la plantilla ChatML con bloques de sistema y herramientas permite construir asistentes conversacionales con acceso a APIs.
- Prototipado de investigacion en IA multi-agente: sirve como banco de pruebas para estudiar comportamientos de swarm (menciones, publicaciones en tablero, latencia Team@4) sin coste de API.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q6_K, Q5_K_M y Q4_K_M en un mismo repo, permite medir el impacto de la cuantizacion en tareas matematicas y de vision en hardware de consumo.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo base (pre-cuantizacion) copiados de HuggingFaceSwarms/SmolSwarm-9B. No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas.

| Benchmark | Metodo | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50.5 | 58.0 |
| AoPS-400 | Serial solo (token-matched) | 65.5 | 65.0 |
| AoPS-400 | Team@4 | 67.7 | 76.0 |
| SmallMath-600 (unseen) | Solo | 69.9 | 73.8 |
| SmallMath-600 (unseen) | Serial solo (token-matched) | 78.8 | 80.3 |
| SmallMath-600 (unseen) | Team@4 | 80.5 | 85.2 |

| Comportamiento del tablero Team@4 | AoPS-400 (Base → SmolSwarm) | SmallMath-600 (Base → SmolSwarm) |
|---|---:|---:|
| Agentes que publican al menos una vez | 62.2% → 88.1% | 33.8% → 82.0% |
| Respuesta final publicada en el tablero | 38.8% → 62.1% | 28.3% → 72.6% |
| @menciones atendidas | 55.2% → 62.8% | 51.7% → 59.1% |
| Publicaciones por problema | 6.1 → 9.1 | 2.5 → 7.1 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en Q4_K_M, 8-9 GB en Q5_K_M y 9-10 GB en Q6_K, mas el espacio adicional del mmproj para vision (no disponible el tamano exacto del mmproj).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor con Team@4 y multiples agentes; RTX 4090, RTX 4080 o RTX 3090 para uso local de un agente.
- Cabe en GPU de consumo: si, en tarjetas con 10-12 GB o mas en Q4_K_M y Q5_K_M; Q6_K puede requerir 12 GB para margen de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y `--jinja`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. En Team@4 el coste agregado es mayor al ejecutar hasta 4 agentes en paralelo o serializados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| SmolSwarm-9B-GGUF | 9.41B | no disponible | Multimodal + swarm matematico | apache-2.0 | GGUF en el Hub |
| Qwen3.5-9B | 9B aprox. | no disponible | Base multimodal generalista | no disponible | Hugging Face |
| SmolSwarm-9B (original) | 9.41B | no disponible | Multimodal + swarm (pesos completos) | apache-2.0 | Hugging Face |

El valor diferencial de SmolSwarm-9B-GGUF frente a Qwen3.5-9B es el ajuste SFT en FineSwarms-Math y la mejora en Team@4 (76.0 frente a 67.7 en AoPS-400). Respecto al SmolSwarm-9B original, la version GGUF anade cuantizaciones K-Quants para ejecucion local, a cambio de una posible perdida de precision no medida en la informacion disponible.

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: como modelo de 9B ajustado en matematicas, puede generar razonamientos plausibles pero incorrectos, especialmente en contextos largos o fuera de dominio.
- La cuantizacion Q4_K_M y Q5_K_M puede degradar la precision matematica respecto a los pesos originales; no hay benchmarks publicados de las versiones cuantizadas.
- El modo multi-agente Team@4 multiplica el consumo de recursos y la latencia al ejecutar varios agentes en paralelo.
- La longitud de contexto no esta publicada; conviene validarla antes de usarla en produccion con ventanas largas.
- El fichero mmproj es necesario para vision; sin el, el modelo solo procesa texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y del dataset FineSwarms-Math por si imponen restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publicada sobre la calidad de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Modelo base SmolSwarm-9B: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Modelo upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Version i1 (iQuants): https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
