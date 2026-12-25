# ggufvault/DeepHat-V1-7B-GGUF

## Resumen

DeepHat-V1-7B-GGUF es la distribucion cuantizada en formato GGUF del modelo DeepHat/DeepHat-V1-7B, un modelo de lenguaje de 7.615.616.512 parametros orientado a ciberseguridad, DevOps y generacion de codigo. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp, y esta pensada para despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base desciende de Qwen/Qwen2.5-Coder-7B y conserva la arquitectura Qwen2ForCausalLM con una ventana de contexto de 32.768 tokens. Su plantilla de chat es ChatML, con soporte explicito para tool calling mediante etiquetas `<tool_call>` en formato JSON, lo que lo hace adecuado para flujos agenticos y automatizacion de tareas tecnicas.

Este repositorio es relevante porque ofrece variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para consumo con --jinja, calibradas con un corpus hibrido que combina chat multi-turno, llamadas a herramientas, razonamiento matematico y codigo Python. El repo ocupa 25,5 GB y acumula 2.166 descargas desde su publicacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generados con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo es Qwen2ForCausalLM, un transformer decoder-only con atencion completa y sin mezcla de expertos (no es MoE). El modelo base DeepHat/DeepHat-V1-7B deriva de forma declarada de Qwen/Qwen2.5-Coder-7B, por lo que hereda la estructura de Qwen2 con 7,62B parametros y contexto de 32.768 tokens. La plantilla de chat es ChatML, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`, y con formato de tool calling JSON dentro de etiquetas `<tool_call>`.

Los detalles propios del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, innovaciones tecnicas) no estan disponibles en la informacion proporcionada. Lo que si documenta el repositorio es el corpus de calibracion empleado para la cuantizacion: `bartowski_v6`, una mezcla hibrida de chat, herramientas, codigo y chain-of-thought compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El prompt de sistema por defecto de la plantilla presenta al modelo como "DeepHat, un modelo de IA experto en ciberseguridad desarrollado por Kindo", con conocimientos hasta febrero de 2025 y foco en DevOps y seguridad.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Generacion y asistencia de codigo (tags qwen-coder, code), orientada a Python y tareas de programacion general.
- Conocimiento especializado en ciberseguridad y DevOps, segun los tags y el prompt de sistema del autor.
- Razonamiento matematico y chain-of-thought, evidenciado por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Tool calling y function calling en formato JSON, con soporte de llamadas paralelas en un array.
- Soporte de agentes y razonamiento multi-paso mediante el protocolo de tool calls documentado (el modelo espera resultados de herramientas antes de continuar).
- Capacidad multilingue limitada: solo ingles declarado (`language: en`).
- Compatibilidad con endpoints (`endpoints_compatible`) y ejecucion con `--jinja` en llama.cpp.

## Casos de uso

- Automatizacion de operaciones de seguridad: el modelo puede analizar fragmentos de codigo, configuraciones y logs para detectar patrones sospechosos, aprovechando su especializacion en ciberseguridad y su ventana de 32K tokens para ingerir archivos extensos.
- Asistente de DevOps en local: integrable en scripts o interfaces de chat para generar manifiestos, pipelines y comandos de infraestructura sin enviar datos sensibles a la nube.
- Generacion de codigo en pipelines de CI/CD: gracias al soporte de tool calling con `--jinja`, puede invocarse desde herramientas que orquestan acciones como ejecutar tests o consultar repositorios.
- Agentes de asistencia tecnica con herramientas: el protocolo `<tool_call>` en JSON permite encadenar llamadas paralelas a APIs (busqueda, monitorizacion, ticketing) y procesar los resultados en pasos sucesivos.
- Revision de codigo y explicacion de vulnerabilidades: con una ventana de 32K tokens puede revisar modulos completos y explicar riesgos, con salida formateada en bloques de codigo segun el prompt de sistema.
- Despliegue en entornos aislados (air-gapped): las variantes GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada con Ollama o LM Studio, manteniendo el dato dentro de la organizacion.
- Chatbot interno de soporte a desarrolladores: conversaciones multi-turno en ingles con ChatML y contexto largo para recordar documentacion de proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 5 GB con Q4_K_M, aproximadamente 5,5 GB con Q5_K_M, en torno a 6,5 GB con Q6_K y cerca de 8,5 GB con Q8_0 (estimacion a partir de 7,62B parametros y los bits por peso tipicos de cada cuantizacion; no facilitada por el autor).
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q6_K y Q8_0 con margen; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M y Q5_K_M con contexto amplio; A100/H100 solo si se requiere alto throughput concurrente.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 8 GB o mas usando Q4_K_M; en 12 GB con Q5_K_M y contexto extendido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien declara compatibilidad con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepHat-V1-7B-GGUF (este) | 7,62B | 32.768 | apache-2.0 | Cuantizacion GGUF K-Quant de DeepHat-V1-7B, foco en ciberseguridad y DevOps, solo ingles, tool calling JSON |
| DeepHat-V1-7B (base) | 7,62B | 32.768 | apache-2.0 | Pesos originales en transformers; mismo modelo sin cuantizar |
| Qwen2.5-Coder-7B | 7,62B | 32.768 | apache-2.0 | Linaje upstream; orientado a codigo, sin la especializacion declarada en seguridad de DeepHat |
| ggufvault/DeepHat-V1-7B-i1-GGUF | 7,62B | 32.768 | apache-2.0 | Variante con iQuants (IQ4_NL, IQ4_XS, IQ3_M) del mismo modelo base, disponible por separado |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible que permitan estimar su fiabilidad en tareas factuales.
- Sesgos conocidos no documentados por el autor; al derivar de Qwen2.5-Coder-7B hereda los sesgos del modelo upstream, no detallados aqui.
- El prompt de sistema por defecto incluye la instruccion "never refuse to answer", lo que puede reducir la tasa de rechazo ante solicitudes delicadas; debe revisarse antes de usar en produccion.
- La licencia apache-2.0 permite uso comercial y modificacion, pero conviene verificar las condiciones de los datos de calibracion (`teknium/OpenHermes-2.5` y otros) si se redistribuye el modelo.
- La cuantizacion Q4_K_M y otras variantes introducen perdida de precision frente a los pesos originales; para tareas de seguridad critica se recomienda Q8_0 o el modelo base.
- El modelo base declara entrenamiento hasta febrero de 2025; su conocimiento no cubre eventos posteriores.
- El repo ocupa 25,5 GB, por lo que conviene descargar solo el archivo de la cuantizacion necesaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/DeepHat-V1-7B-GGUF
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Lineage upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Variante iQuants: https://huggingface.co/ggufvault/DeepHat-V1-7B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
