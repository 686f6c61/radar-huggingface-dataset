# ggufvault/fable-traces-GGUF

## Resumen
fable-traces-GGUF es el conjunto de cuantizaciones estaticas en formato GGUF (Q6_K, Q5_K_M y Q4_K_M) del modelo AliesTaha/fable-traces, un modelo instructivo de 4.022.468.096 parametros (~4,02B) construido sobre la linea de Qwen3-4B-Instruct-2507. El repositorio lo publica ggufvault, un proyecto especializado en cuantizacion de pesos para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia practica radica en que traslada un modelo de 4B con buenos resultados en razonamiento y agentes a hardware de consumo: al pesar el repositorio 9,0 GB y repartirse en variantes K-Quant, el modelo puede servirse con llama.cpp en GPU domesticas sin necesidad de infraestructura de datacenter. La model card destaca soporte de plantilla ChatML con bloques de herramientas XML, apta para function calling.

La licencia Apache 2.0 y los datos de benchmark del modelo base (MMLU-Pro 69,6 en Qwen3-4B-Instruct-2507) lo sitúan como candidato para entornos de desarrollo y prototipado local, aunque el repositorio no aporta mediciones propias tras cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507); detalles adicionales no disponibles |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (el repositorio no indica arquitectura MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); IQ4_NL, IQ4_XS, IQ3_M, etc. publicados en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El repositorio es una cuantizacion, no un entrenamiento. Los pesos provienen de AliesTaha/fable-traces, que a su vez desciende de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.02B parametros. La conversion se realizo con llama.cpp mediante cuantizacion K-Quant estatica a partir de Q8_0, generando las variantes Q6_K, Q5_K_M y Q4_K_M indicadas en los tags.

El proceso de cuantizacion emplea el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de mezclar chat multi-turno, function calling, razonamiento matematico y codigo. La plantilla de chat ChatML (2.630 caracteres, compatible con `--jinja`) se copia del modelo base. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional e instructiva en ingles.
- Razonamiento de cadena de pensamiento segun el linaje Qwen3-4B-Instruct-2507, aunque los benchmarks mostrados para fable-traces son los del modelo base.
- Soporte de function calling y tool calling mediante bloques XML `<tools>` y `<tool_call>` definidos en la plantilla ChatML.
- Capacidad para flujos de agentes: los benchmarks del linaje reportan BFCL-v3 61,9 y TAU1-Retail 48,7 en el modelo base, indicativos de uso con herramientas.
- Generacion de codigo y resolucion de problemas matematicos, con cifras del linaje base (LiveCodeBench v6 35,1; AIME25 47,4).
- Multilingue limitado: el repositorio declara unicamente ingles.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso
- Asistente local de programacion: al cargar las variantes Q4_K_M o Q5_K_M con llama.cpp u Ollama, el modelo puede completar y revisar codigo en estaciones de desarrollo sin enviar codigo propietario a la nube; el sesgo hacia codigo se apoya en el corpus de calibracion con instrucciones Python.
- Automatizacion de flujos agente con function calling: empleando la plantilla ChatML con bloques `<tools>` y `<tool_call>`, el modelo puede emitir llamadas a funciones JSON controladas por un orquestador, util para agentes de escritorio o asistentes de consola.
- Atencion al usuario automatizada en ingles: su formato de chat multi-turno ChatML permite gestionar conversaciones encadenadas en aplicaciones de soporte desplegadas en local con LM Studio u Open WebUI.
- Prototipado en portatil o GPU de consumo: con Q4_K_M el peso cae muy por debajo de los 4 GB de pesos originales, apto para demos rapidas y pruebas de integracion sin infraestructura cloud.
- Generacion de texto creativo y redaccion en ingles: los benchmarks del linaje reportan Creative Writing v3 83,5 y WritingBench 83,4, por lo que puede usarse en tareas de redaccion asistida o generacion de guiones.
- Investigacion reproducible sin conexion: al ser GGUF con licencia Apache 2.0 y plantilla embebida, el modelo se puede distribuir en entornos aislados para ejemplos de laboratorio o evaluaciones offline.

## Benchmarks y rendimiento
Los resultados que siguen corresponden al modelo base Qwen3-4B-Instruct-2507 segun reproduccion literal de la model card; no hay mediciones publicadas de las cuantizaciones de ggufvault.

| Benchmark | Qwen3-4B-Instruct-2507 (base) |
|---|---|
| MMLU-Pro | 69,6 |
| MMLU-Redux | 84,2 |
| GPQA | 62,0 |
| SuperGPQA | 42,8 |
| AIME25 | 47,4 |
| HMMT25 | 31,0 |
| ZebraLogic | 80,2 |
| LiveBench 20241125 | 63,0 |
| LiveCodeBench v6 | 35,1 |
| MultiPL-E | 76,8 |
| Aider-Polyglot | 12,9 |
| IFEval | 83,4 |
| Arena-Hard v2 | 43,4 |
| Creative Writing v3 | 83,5 |
| WritingBench | 83,4 |
| BFCL-v3 | 61,9 |
| TAU1-Retail | 48,7 |
| TAU1-Airline | 32,0 |
| TAU2-Retail | 40,4 |

En la misma tabla de la model card, el linaje Qwen3-4B-Instruct-2507 supera en la mayoria de categorias a GPT-4.1-nano-2025-04-14, Qwen3-30B-A3B Non-Thinking y Qwen3-4B Non-Thinking, con excepciones como Aider-Polyglot (12,9 frente a 24,4 de Qwen3-30B-A3B) y BFCL-v3 frente a Qwen3-30B-A3B (61,9 frente a 58,6).

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 4,3 GB en Q6_K, 3,4 GB en Q5_K_M y 2,8 GB en Q4_K_M aproximadamente, a partir de los 4,02B parametros y la profundidad típica de bit de cada cuantizacion.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4070 Ti Super, A100 o H100; cualquier GPU con al menos 4 GB efectivos sirve para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en Q4_K_M y Q5_K_M, y de 8 GB o mas para Q6_K, dejando margen para el contexto KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien indica compatibilidad con endpoints mediante la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada; en modelos de 4B cuantizados con llama.cpp es habitual observar decenas de tokens por segundo en RTX 4090, pero no se declara un dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| ggufvault/fable-traces-GGUF | 4,02B | No disponible | Apache 2.0 | Cuantizado GGUF; base fable-traces, heredado de Qwen3-4B-Instruct-2507 |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | No disponible en la informacion | No disponible en la informacion | Modelo base con los benchmarks reportados |
| ggufvault/fable-traces-i1-GGUF | No disponible | No disponible | Apache 2.0 (por coherencia con el repositorio editor) | Variante con iMatrix/IQuants (IQ4_NL, IQ4_XS, IQ3_M) del mismo modelo |
| GPT-4.1-nano-2025-04-14 | No disponible | No disponible | Propietaria | Comparado en la model card con MMLU-Pro 62,8 y Arena-Hard v2 15,9 |

## Limitaciones y advertencias
- Sesgos: no disponibles; la model card no documenta analisis de sesgos y solo declara entrenamiento en ingles, factor que puede derivar en menor calidad en otros idiomas.
- Riesgo de alucinacion: como todo modelo de 4B sin verificacion externa, puede inventar hechos, APIs o resultados; se recomienda validar salidas, especialmente en tareas de codigo y datos numericos.
- Limitaciones de contexto: la longitud de contexto no figura en la informacion proporcionada; conviene confirmarla en el config.json o en la model card de AliesTaha/fable-traces antes de usarlo en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion con atribucion; conviene conservar el archivo de licencia y los avisos de copyright. La model card no aclara si la licencia del modelo base impone condiciones adicionales.
- Cuantizacion: las cifras de benchmark corresponden al modelo base en precision superior; Q4_K_M introduce degradacion adicional en tareas sensibles como razonamiento matematico y generacion de codigo largo.
- Ecosistema de plantillas: el soporte de function calling depende de respetar la plantilla ChatML con `--jinja`; clientes que no procesen la plantilla embebida podrian romper el formato `<tool_call>`.
- La ficha no recoge datos de throughput ni latencia; no es recomendable usar estimaciones como cifras oficiales.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/fable-traces-GGUF
- Modelo base: https://huggingface.co/AliesTaha/fable-traces
- Linea aguas arriba: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de cuantizaciones i1: https://huggingface.co/ggufvault/fable-traces-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Logo del proyecto: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
