# ggufvault/Foundation-Sec-8B-i1-GGUF

## Resumen

Foundation-Sec-8B-i1-GGUF es una cuantizacion en formato GGUF del modelo Foundation-Sec-8B de fdtn-ai, publicada por ggufvault el 21 de diciembre de 2026. El modelo base es un Llama de 8.031 millones de parametros especializado en seguridad (SOC, CTI y ciberseguridad general), derivado a su vez de meta-llama/Llama-3.1-8B. Esta variante concreta emplea cuantizaciones no lineales IQ4_NL e IQ4_XS calibradas con iMatrix, con proteccion de tensores de entrada/salida en Q8_0, lo que permite ejecutar el modelo en GPU de consumo con unos 6 GB de VRAM.

La relevancia de este repositorio es practica: reduce un modelo de 8B orientado a seguridad a ficheros de 4,94 GB (IQ4_XS) y 5,15 GB (IQ4_NL), listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, manteniendo una ventana de contexto de 131.072 tokens. La licencia es Apache 2.0, lo que facilita el uso comercial en herramientas internas de analisis de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.031.309.888 (8,03 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw, 5,15 GB), IQ4_XS (~4,25 bpw, 4,94 GB); Q8_0/Q6_K/Q5_K_M/Q4_K_M disponibles en ggufvault/Foundation-Sec-8B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibracion iMatrix, perfil sota_protect, corpus bartowski_v6) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de tipo Llama (LlamaForCausalLM) con 8,03 B de parametros en precision completa, heredero de la arquitectura de Llama-3.1-8B, que fija la ventana de contexto en 131.072 tokens. El repositorio no incluye detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion debe consultarse en la model card de fdtn-ai/Foundation-Sec-8B.

La informacion disponible se refiere al proceso de cuantizacion: ggufvault aplica cuantizaciones compactas no lineales IQ* (IQ4_NL e IQ4_XS) con proteccion de los tensores de output y embedding en Q8_0, calibradas con iMatrix sobre el corpus "bartowski_v6", una mezcla estratificada que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es preservar precision en chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto en ingles orientada a ciberseguridad: analisis de incidentes, inteligencia de amenazas (CTI), clasificacion y razonamiento sobre escenarios de seguridad.
- Razonamiento multi-turno con contexto largo: hasta 131.072 tokens, util para documentos extensos, logs o informes de incidentes.
- Capacidad de codigo y razonamiento matematico heredada del modelo base y reforzada en la calibracion (GSM8K y codigo Python en el corpus).
- Soporte de tool calling / function calling: el modelo base se distribuye con plantilla de chat Jinja (`--jinja`) compatible con llama-server, lo que habilita integracion en agentes.
- Compatible con endpoints OpenAI mediante llama-server y con Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito tipo etiquetas think segun la informacion disponible.

## Casos de uso

- Analisis de alertas SIEM y triaje de incidentes: el modelo puede recibir logs y contexto de un incidente de hasta 131K tokens y generar resumenes y clasificacion de severidad; el formato GGUF IQ4_XS (~6 GB de VRAM) permite desplegarlo en estaciones de trabajo del equipo SOC sin GPU de datacenter.
- Enriquecimiento de inteligencia de amenazas (CTI): sintetizar informes de actores, TTPs e IoCs combinando documentos extensos gracias a la ventana de contexto y a un ajuste especifico en CTI (CTI-MCQA 67,39 y CTI-RCM 75,26 en el modelo base).
- Asistente de revision de codigo con foco en seguridad: apoyado en tool calling via llama-server, puede integrarse en un pipeline de CI para analizar diffs y sugerir correcciones; la calibracion con instrucciones de codigo Python ayuda en este escenario.
- Generacion de explicaciones y formacion: convertir alertas tecnicas o vulnerabilidades en texto claro para perfiles no especialistas, desplegado localmente con Ollama o Open WebUI.
- Automatizacion de analisis de configuraciones y politicas: revisar ficheros YAML, Dockerfiles o politicas IAM de gran extension aprovechando el contexto de 131K tokens.
- Chatbot interno de consulta sobre documentacion de seguridad: responder preguntas sobre manuales internos de hasta 128K tokens, con datos que no salen de la infraestructura al ejecutarse en local.
- Redaccion asistida de informes post-incidente: estructurar cronologias y lecciones aprendidas a partir de notas y transcripciones largas.
- Evaluacion y benchmarking de herramientas de seguridad: usar el modelo como juez o generador de escenarios sinteticos en entornos de investigacion.

## Benchmarks y rendimiento

Resultados copiados de la model card del modelo base fdtn-ai/Foundation-Sec-8B (cifras previas a la cuantizacion):

| Benchmark | Foundation-Sec-8B | Llama 3.1 8B | Llama 3.1 70B |
|---|---|---|---|
| CTI-MCQA | 67,39 | 64,14 | 68,23 |
| CTI-RCM | 75,26 | 66,43 | 72,66 |

No se han publicado en la informacion disponible resultados de benchmarks propios de las cuantizaciones IQ4_NL e IQ4_XS. Tampoco hay datos de MMLU, HumanEval o GSM8K para este modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM minima estimada: ~6,0 GB para IQ4_XS (4,94 GB de pesos) y ~6,2 GB para IQ4_NL (5,15 GB de pesos), segun la model card.
- GPU de consumo compatibles: cualquier GPU con 8 GB o mas de VRAM, como RTX 3060 Ti/3070, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 o RTX 4090. En tarjetas de 6 GB el margen sera muy ajustado y requerira offload parcial a CPU.
- GPU profesionales recomendadas para produccion: A10, L4, L40S, A100 o H100; con estas tarjetas el modelo ocupa una fraccion pequena de VRAM y deja espacio para KV cache de contextos largos.
- En consumer GPU, con `-ngl 99 -fa auto` (offload completo y Flash Attention) y contexto moderado (16K-32K) el modelo cabe holgadamente en 8-12 GB.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server` con API compatible OpenAI), Ollama, LM Studio, Jan, KoboldCpp, llama-swap y Open WebUI.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B-i1-GGUF (IQ4_XS) | 8,03 B | 131.072 | Seguridad / CTI | Apache 2.0 | GGUF via ggufvault |
| Foundation-Sec-8B (pesos completos, fdtn-ai) | 8,03 B | 131.072 | Seguridad / CTI | Apache 2.0 | Hugging Face, safetensors |
| Llama 3.1 8B | 8,03 B | 131.072 | Generalista | Llama 3.1 Community | Amplia, multiples formatos |
| Llama 3.1 70B | 70 B | 131.072 | Generalista | Llama 3.1 Community | Requiere hardware mucho mayor |

En la tabla de benchmarks de la model card, Foundation-Sec-8B supera a Llama 3.1 8B en ambos indicadores de CTI (67,39 frente a 64,14 en CTI-MCQA; 75,26 frente a 66,43 en CTI-RCM) y se acerca a Llama 3.1 70B, especialmente en CTI-MCQA (67,39 frente a 68,23). No se dispone de datos para comparar las cuantizaciones IQ4 frente a otros formatos (Q4_K_M, etc.).

## Limitaciones y advertencias

- Sesgos: el modelo se entrena y evalua unicamente en ingles; puede presentar un rendimiento degradado en castellano u otros idiomas.
- Alucinaciones: como modelo de 8B, puede inventar CVE, IoCs, TTPs o referencias tecnicas; en dominios de seguridad es imprescindible verificar cualquier dato factual.
- Contexto largo: aunque soporta 131.072 tokens, en cuantizaciones de 4 bits con 6 GB de VRAM el KV cache limita en la practica el contexto efectivo (la model card recomienda 16K-32K en ejemplos de ejecucion).
- Cuantizacion: las cifras de benchmarks corresponden al modelo base en precision completa; los ficheros IQ4_NL e IQ4_XS introducen degradacion no medida en la informacion disponible.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones heredadas de Llama 3.1 si se distribuye el modelo o se usa en productos derivados de gran escala.
- No dispone de modalidades adicionales (vision, audio) ni de herramientas de seguridad propias; requiere prompts y contexto bien estructurados para un rendimiento fiable.
- El repositorio no documenta el proceso de entrenamiento del modelo base; no es posible evaluar la composicion del dataset ni el tipo de alineamiento (RLHF/DPO).

## Enlaces

- Repositorio Hugging Face (cuantizacion): https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Linaje original (Llama 3.1 8B): https://huggingface.co/meta-llama/Llama-3.1-8B
- K-quants estandar del mismo modelo: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF/resolve/main/Foundation-Sec-8B.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF/resolve/main/Foundation-Sec-8B.i1-IQ4_NL.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
