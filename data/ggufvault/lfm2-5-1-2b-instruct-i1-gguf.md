# ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF

## Resumen

LFM2.5-1.2B-Instruct-i1-GGUF es la version cuantizada en formato GGUF del modelo de instrucciones LiquidAI/LFM2.5-1.2B-Instruct, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 1.170.340.608 parametros (1,17B) orientado a despliegue en el borde (edge) y en entornos locales, con una ventana de contexto de 128.000 tokens y soporte para ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol).

La relevancia de esta publicacion reside en que ofrece cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp e imatrix, pensadas para reducir el peso del modelo manteniendo la calidad, con proteccion de tensores de entrada/salida en Q8_0. Esto permite ejecutar un modelo conversacional con contexto muy largo en hardware modesto mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

El modelo base emplea la arquitectura Lfm2ForCausalLM y una plantilla de chat ChatML (Qwen / Thinking-Ready), con soporte de etiquetas think y de llamadas a herramientas (tool calling) mediante bloques `<tool_call>`. La licencia es "other", por lo que las condiciones de uso comercial deben consultarse en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal, familia LFM2 de LiquidAI) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix); las K-quants estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repositorio |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2 de LiquidAI y se implementa con la clase Lfm2ForCausalLM, un transformer causal disenado para entornos edge. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base LiquidAI/LFM2.5-1.2B-Instruct y no estan disponibles en la informacion proporcionada.

La cuantizacion se ha realizado con llama.cpp e imatrix sobre un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), que combina chat multi-turno, tool calling, codigo y razonamiento (CoT). La composicion declarada incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica un perfil de proteccion de tensores (sota_protect) con los tensores de salida y de embedding en Q8_0 para limitar la degradacion de calidad.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento de tipo chain-of-thought mediante etiquetas think (modo thinking-ready).
- Llamadas a herramientas y funciones (tool calling / function calling) con bloques `<tool_call>` y JSON de argumentos.
- Razonamiento matematico y resolucion de problemas (evaluado en AIME25 y GSM8K en la calibracion).
- Generacion y asistencia de codigo.
- Seguimiento de instrucciones (IFEval, IFBench, Multi-IF).
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Contexto largo de hasta 128.000 tokens para documentos extensos y conversaciones prolongadas.
- Capacidad de vision: no disponible en la informacion proporcionada (la plantilla Jinja contempla el token `<image>`, pero no se confirma soporte multimodal en el modelo base).

## Casos de uso

- Asistente conversacional local en el borde: el modelo puede gestionar dialogos multi-turno con hasta 128.000 tokens de contexto en equipos de consumo, lo que permite mantener historiales largos y documentos de referencia en memoria sin servidor.
- Agente con tool calling en automatizacion de tareas: gracias al soporte de bloques `<tool_call>` y a la plantilla ChatML con seccion de herramientas, puede invocar APIs y funciones en flujos de agentes de varios pasos.
- Generacion de codigo asistida en IDE local: con cuantizacion IQ4_NL o IQ4_XS cabe en GPU de consumo y puede integrarse en asistentes de codigo offline mediante Ollama o llama.cpp.
- Atencion al cliente automatizada multilingue: cubre ocho idiomas y mantiene contexto largo, adecuado para conversaciones de soporte con historial extenso.
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en local.
- Razonamiento matematico y tutorizacion: el modo thinking y el entrenamiento con datos de CoT y GSM8K lo hacen util para explicar pasos de resolucion de problemas.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse en Ollama, LM Studio o llama.cpp, los datos no salen del equipo, apto para sectores regulados.
- Prototipado rapido de aplicaciones de IA generativa: su tamano reducido (repo de 2,0 GB) facilita pruebas en portatiles y estaciones de trabajo sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base antes de la cuantizacion, copiados de LiquidAI/LFM2.5-1.2B-Instruct. No se han publicado resultados de benchmarks especificos de las cuantizaciones IQ en la informacion disponible.

| Modelo | GPQA | MMLU-Pro | IFEval | IFBench | Multi-IF | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 9,33 | 46,30 |
| Granite 4.0-1B | 24,24 | 33,53 | 79,61 | 21,00 | 43,65 | 3,33 | 52,43 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 0,33 | 21,44 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 1,00 | 16,64 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de cuantizaciones IQ4_NL, IQ4_XS e IQ3_M de un modelo de 1,17B, el peso en disco y en memoria se situa en el rango de aproximadamente 0,6 a 0,8 GB para las cuantizaciones de 4 bits y algo menos para IQ3_M; el repositorio completo ocupa 2,0 GB. La VRAM necesaria para el contexto de 128.000 tokens crece con la longitud de la ventana (KV cache), por lo que conviene ajustar el contexto segun el hardware.
- GPU recomendadas: el modelo cabe en practicamente cualquier GPU de consumo; para contexto largo se recomienda al menos 8 GB de VRAM (RTX 3060, RTX 4060 o superiores). En entornos de servidor, A100 o H100 no son necesarias, pero permiten mayor throughput con contexto completo.
- Cabe en consumer GPU: si, en GPUs con 4-8 GB de VRAM segun la cuantizacion y la longitud de contexto elegida; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; compatible con endpoints y con la libreria transformers para el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (referencia) |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct (base de esta cuantizacion) | 1,17B | 128.000 | other | HF (LiquidAI) | MMLU-Pro 44,35; IFEval 86,23; BFCLv3 49,12 |
| Qwen3-1.7B (instruct) | 1,7B | no disponible | no disponible | HF | MMLU-Pro 42,91; IFEval 73,68; BFCLv3 46,30 |
| Granite 4.0-1B | 1B | no disponible | no disponible | HF | MMLU-Pro 33,53; IFEval 79,61; BFCLv3 52,43 |
| Llama 3.2 1B Instruct | 1B | no disponible | no disponible | HF | MMLU-Pro 20,80; IFEval 52,37; BFCLv3 21,44 |
| Gemma 3 1B IT | 1B | no disponible | no disponible | HF | MMLU-Pro 14,04; IFEval 63,25; BFCLv3 16,64 |

Segun las cifras del modelo base, LFM2.5-1.2B-Instruct supera a Qwen3-1.7B, Granite 4.0-1B, Llama 3.2 1B Instruct y Gemma 3 1B IT en GPQA, MMLU-Pro, IFEval, IFBench, Multi-IF y AIME25; Granite 4.0-1B obtiene una puntuacion ligeramente superior en BFCLv3 (52,43 frente a 49,12). Los datos de contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo pequeno de 1,17B, cabe esperar mayor propension a errores en tareas de conocimiento factual que en modelos de mayor tamano.
- Riesgo de alucinacion: no se documenta en la model card; en modelos de este tamano el riesgo de afirmaciones incorrectas es relevante en dominios especializados.
- Limitaciones de contexto o idioma: aunque soporta 128.000 tokens, el rendimiento en contextos muy largos puede degradarse y la KV cache consume memoria adicional; el soporte multilingue se declara para ocho idiomas, sin datos de calidad por idioma.
- Restricciones de licencia: la licencia es "other"; no se detallan las condiciones de uso comercial en la informacion disponible y deben consultarse en el modelo base LiquidAI/LFM2.5-1.2B-Instruct.
- Caveats para produccion: las cuantizaciones IQ de 3 y 4 bits pueden introducir perdida de calidad respecto al modelo base; los benchmarks publicados corresponden al modelo sin cuantizar, no a los ficheros GGUF de este repositorio. El modelo no ha sido validado en la informacion disponible para tareas de vision, audio ni seguridad de contenido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de validacion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- K-quants estaticas del mismo autor: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
