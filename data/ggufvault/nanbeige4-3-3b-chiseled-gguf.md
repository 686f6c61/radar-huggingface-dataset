# ggufvault/Nanbeige4.3-3B-Chiseled-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-GGUF es la distribucion cuantizada en formato GGUF del modelo WarCollarIndustries/Nanbeige4.3-3B-Chiseled, un ajuste fino derivado de Nanbeige/Nanbeige4.3-3B orientado a razonamiento, eficiencia de tokens y uso agente. La publica el usuario ggufvault bajo el identificador ggufvault/Nanbeige4.3-3B-Chiseled-GGUF, con licencia Apache 2.0 y soporte para runtime local mediante llama.cpp, Ollama, LM Studio y Open WebUI.

El modelo cuenta con 4.169.800.704 parametros segun los metadatos del Hub y una arquitectura NanbeigeForCausalLM con una ventana de contexto maxima declarada de 524.288 tokens. Su perfil "Chiseled" se centra en reducir la verbosidad: segun las cifras del modelo base, el ajuste pasa del 82,65 % al 85,28 % de acierto en una suite combinada de 2.691 items mientras recorta un 31,3 % los tokens medios de respuesta y reduce un 51,5 % los fallos por limite de tokens.

La pieza resulta relevante para desarrolladores e investigadores que quieren desplegar un LLM compacto de 4B con razonamiento tipo cadena de pensamiento, capacidad de codigo y matematicas, y soporte multilingue ingles-chino, sin depender de GPU de gama alta. El repositorio solo ofrece cuantizaciones K-Quants estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M); las variantes ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M, entre otras) se distribuyen en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, segun metadatos del Hub) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens (maxima declarada) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en safetensors via transformers) |
| Modelo base | WarCollarIndustries/Nanbeige4.3-3B-Chiseled |
| Linaje upstream | Nanbeige/Nanbeige4.3-3B |
| Plantilla de chat | ChatML (Qwen / thinking-ready), compatible con --jinja |
| Temperatura / top_p / top_k por defecto | 0,6 / 0,95 / 20 |
| Tamano del repositorio | 14,4 GB |
| Runtime | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

La arquitectura es NanbeigeForCausalLM, un transformer causal de 4,17 B de parametros con soporte de ventana de contexto de 524.288 tokens. El modelo original Nanbeige4.3-3B pasa por un ajuste adicional (etapa "Chiseled", de WarCollarIndustries) que optimiza el comportamiento en razonamiento y agentes midiendo no solo exactitud sino tambien coste en tokens. Los metadatos describen la plantilla de chat como ChatML con capacidad thinking: soporta etiquetas think para activar razonamiento explicito antes de responder.

No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset de ajuste ni el uso de tecnicas concretas como RLHF o DPO en el modelo base "Chiseled". Si se documenta el proceso de cuantizacion: las fichas GGUF se generan con llama.cpp mediante conversion K-Quant estatica y se calibran con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, combinacion de chat multi-turno, tool calling, cadena de pensamiento y codigo compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`).

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla ChatML.
- Razonamiento explicito mediante etiquetas think, con cadena de pensamiento antes de la respuesta final.
- Razonamiento matemático avanzado: resultados reportados de 90,0 % en AIME y destacada mejora en MATH-500 (86,0 % frente al modelo base en la suite externa de 1.028 items).
- Generacion y edicion de codigo: 92,7 % en HumanEval (152/164) y mejoras en MBPP+.
- Instrucciones complejas: 84,0 % en IFEval (frente al 75,0 % del modelo base).
- Conocimiento general y razonamiento múltiple: 95,9 % en ARC-Challenge, 87,5 % en BBH, 70,0 % en MMLU-Pro.
- Capacidades agentic: mejora de 1,86x en repositorios ML multi-turno difíciles (59,1 % frente a 31,8 %) y 94,4 % en Terminal-Bench ML.
- Soporte de tool calling / function calling segun los tags del modelo y la inclusion de datos de herramienta en la calibracion, aunque la model card no detalla el protocolo exacto (se recomienda usar llamadas estilo Qwen/ChatML).
- Eficiencia de tokens: reduccion del 31,3 % en tokens medios de finalizacion y del 51,5 % en fallos por limite de tokens frente al modelo base.
- Razonamiento multilingue limitado a ingles y chino segun los metadatos.

## Casos de uso

- **Atencion al cliente automatizada en ingles o chino**: con una ventana de hasta 524.288 tokens el modelo puede mantener conversaciones muy largas con historial extenso y documentos adjuntos sin recortar contexto; la reduccion de verbosidad (-31 % en tokens de media) abarata las respuestas en facturacion por token.
- **Asistente de programacion local**: un 92,7 % en HumanEval y la cuantizacion Q4_K_M (apta para equipos personales) permiten ejecutar un copiloto de codigo para autocompletado, explicacion de funciones y generacion de tests en un portatil sin datos fuera de la maquina.
- **Razonamiento matematico asistido**: con un 90 % en AIME y el modo thinking, es adecuado para resolver problemas olímpicos o de calculo paso a paso integrado en herramientas educativas o cuadernos de Jupyter.
- **Agentes autonomos en entornos de desarrollo**: su mejora en repositorios ML multi-turno y su 94,4 % en Terminal-Bench ML lo hacen util para agentes que ejecutan comandos en terminal, editan archivos y depuran errores con varias iteraciones.
- **Chat sobre documentacion tecnica extensa**: al soportar contextos de hasta 524K tokens, puede ser la base de un sistema de preguntas y respuestas sobre manuales, contratos o codigo completo cargado en el prompt, sin necesidad de RAG en casos de hasta varios cientos de paginas.
- **Extraccion de datos estructurados y siguientes acciones (tool calling)**: usando plantilla ChatML y function calling, se puede orquestar un flujo que llame a APIs internas para crear tickets, consultar bases de datos o agendar reuniones desde lenguaje natural.
- **Evaluacion automatizada y juicio de respuestas**: su modo thinking es util para generar evaluaciones razonadas de otras salidas de LLM en pipelines de RLHF en investigacion academica o industrial.
- **Despliegue embebido u off-line**: la version Q4_K_M ocupa unos 2,5 GB y cabe en Raspberry Pi 5 con 8/16 GB o en portatiles antiguos, lo que permite asistentes sin conexion para auditoria, sanidad o entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

Los datos provienen del modelo base pre-cuantizacion (WarCollarIndustries/Nanbeige4.3-3B-Chiseled). Las cifras aplican a la variante FP16; las cuantizaciones GGUF pueden verse ligeramente por debajo, especialmente en Q4_K_M.

| Suite | Nanbeige4.3-3B base | Chiseled FP16 | Delta |
|---|---:|---:|---:|
| 5-Suite combinada (2.691 items) | 82,65 % (2.224) | 85,28 % (2.295) | +2,63 pp |
| Fallos por limite de tokens (2.691) | 270 | 131 | -51,5 % |
| Tokens medios por respuesta | 2.675,7 | 1.838,5 | -31,3 % |
| Tokens por respuesta correcta | 3.237,6 | 2.155,7 | -33,4 % |
| Core 8-Bench (1.583) | 83,01 % | 85,60 % | +2,59 pp |
| AIME (60) | 85,00 % | 90,00 % | +5,00 pp |
| GPQA Diamond 16K (198) | 71,72 % | 73,23 % | +1,51 pp |
| 10-Domain Unseen Suite (792) | 84,22 % | 86,62 % | +2,40 pp |
| Repos ML multi-turno duros (142) | 48,59 % | 59,86 % | +11,27 pp |
| Suite externa (1.028: MBPP+, MATH-500, Olympiad Phys) | 65,37 % | 66,73 % | +1,36 pp |

| Benchmark individual | Base | Chiseled | Ahorro en tokens |
|---|---:|---:|---:|
| HumanEval (164) | 91,5 % | 92,7 % | -28,6 % |
| ARC-Challenge (319) | 94,4 % | 95,9 % | -40,2 % |
| MMLU-Pro (200) | 67,0 % | 70,0 % | -36,6 % |
| BBH (200) | 84,5 % | 87,5 % | -49,3 % |
| IFEval (200) | 75,0 % | 84,0 % | -28,1 % |
| TruthfulQA (200) | 77,0 % | 76,5 % | -38,1 % |
| AIME (60) | 85,0 % | 90,0 % | -10,9 % |
| ML Single-Turn Hard (102) | 45,1 % | 53,9 % | -21,8 % |
| Repos ML multi-turno (22) | 31,8 % | 59,1 % | 1,86x tasa de acierto |
| Terminal-Bench ML (18) | 88,9 % | 94,4 % | -16,5 % |

Nota: no se han publicado resultados de benchmarks especificos para las variantes GGUF cuantizadas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada (inferencia, sin KV cache masivo)**:
  - Q8_0: en torno a 4,4 GB (4,17 B * 8 bit + overhead).
  - Q6_K: ~3,4 GB.
  - Q5_K_M: ~2,9 GB.
  - Q4_K_M: ~2,5 GB.
- **GPU recomendadas**:
  - Q8_0: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 (rapido), A10G, L4.
  - Q4_K_M/Q5_K_M: cualquier GPU consumer con 6-8 GB (RTX 3060 8 GB, RTX 4060 8 GB, RTX 3050 8 GB, Apple M1 8 GB unificada).
- **Cabe en consumer GPU**: si, sin problema, incluso en portatiles con 8 GB de VRAM con cuantizaciones Q4_K_M o Q5_K_M.
- **Despliegues recomendados**: llama.cpp (CLI o servidor), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con API OpenAI como vLLM y TGI (estos ultimos cuando se usa la version de pesos en safetensors). Para GGUF especifico, llama.cpp y Ollama son la ruta natural.
- **Latencia y throughput**: no disponible en la informacion proporcionada. Como orientacion general para un modelo de ~4B en Q4_K_M sobre una RTX 4090 se suelen obtener decenas de tokens por segundo, pero este dato no consta en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled (GGUF, este) | 4,17 B | 524.288 | Apache 2.0 | en, zh | Optimizado para eficiencia de tokens, thinking y agentes. Benchmarks detallados disponibles. |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 (hasta 128K en variantes) | Apache 2.0 | en, zh y varios | Referencia de la misma familia ChatML/Qwen; menor contexto, sin bench de eficiencia Chiseled. |
| Llama 3.2 3B Instruct | ~3,2 B | 128K | Llama 3.2 Community License | en y limitados | No permite nombres derivados; restricciones de uso comercial. |
| Phi-3.5-mini | ~3,8 B | 128K | MIT | en y amplios | Buen rendimiento en logica y codigo; sin modo thinking nativo equivalente. |

Las cifras detalladas de benchmarks homogeneos frente a estos modelos no estan disponibles en la informacion proporcionada, por lo que no se incluye una comparativa numerica directa.

## Limitaciones y advertencias

- **Idiomas**: los metadatos solo declaran soporte para ingles y chino; el rendimiento en castellano u otros idiomas puede degradarse notablemente y no hay evaluaciones al respecto.
- **Riesgo de alucinacion**: el 76,5 % en TruthfulQA sugiere margen considerable; no usar como fuente de verdad sin verificacion, especialmente en contextos medicos, legales o financieros.
- **Efecto del ajuste "Chiseled" sobre la creatividad**: la reduccion agresiva de tokens (-31 % de media) puede producir respuestas mas concisas o menos exploratorias en tareas creativas abiertas.
- **Cuantizacion**: las variantes Q4_K_M y Q5_K_M pierden precision frente a FP16, y la model card no reporta benchmarks sobre las cuantizaciones; evaluar antes de usar en produccion.
- **Tool calling no documentado en detalle**: los tags indican soporte, pero la model card no describe el protocolo exacto ni el rendimiento medido en function calling; conviene validar en integracion.
- **Ventana de contexto**: aunque la model card declara 524.288 tokens, a esa longitud el uso de memoria KV y la calidad de atencion pueden degradarse; validar tareas largas.
- **Licencia Apache 2.0**: permite uso comercial y redistribucion con atribucion; el autor de este repo (ggufvault) no ha añadido restricciones.
- **Dependencias del modelo base**: para cuestiones legales o de citacion, revisar tambien los terminos de Nanbeige/Nanbeige4.3-3B y WarCollarIndustries/Nanbeige4.3-3B-Chiseled.
- **Fecha reciente**: el repo se creo el 21 de diciembre de 2026 y se actualizo el 29 de diciembre de 2026, con solo 703 descargas y 0 likes; puede considerarse una publicacion joven con poca validacion comunitaria.

## Enlaces

- Repositorio GGUF principal: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-GGUF
- Repositorio iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.): https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base "Chiseled": https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo upstream Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion de referencia (composicion citada en la card): Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca
