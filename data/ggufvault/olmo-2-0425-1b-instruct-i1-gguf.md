# ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF

## Resumen
`ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo instructivo `allenai/OLMo-2-0425-1B-Instruct`, publicado por el usuario ggufvault. El modelo original lo desarrolla AI2 (Allen Institute for AI) como parte de la familia OLMo 2, que se distribuye con pesos, código y datos de entrenamiento abiertos. El problema que resuelve es ofrecer una alternativa de 1,48B parámetros, licencia Apache 2.0 y entrenamiento reproducible para tareas de generación de texto conversacional en entornos con recursos muy limitados.

La cuantización i1 aplica iMatrix (un perfil de importancia por tensor derivado de un corpus de calibración) para comprimir los pesos a 4 y 3 bits con menor pérdida de calidad que las cuantizaciones K-quant estándar a igual tamaño. Los archivos disponibles son IQ4_NL (1,08 GB), IQ4_XS (1,05 GB) e IQ3_M, con una ventana máxima de contexto de 4096 tokens y soporte exclusivo de inglés.

Su relevancia actual radica en que permite ejecutar un modelo instructivo moderno de 1,48B parámetros en GPUs de consumo, portátiles sin GPU dedicada y dispositivos de borde mediante llama.cpp, Ollama, LM Studio o Jan, manteniendo la licencia permisiva del modelo base. Esta ficha documenta la cuantización; para detalles completos del entrenamiento original conviene consultar la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.484.916.736 (~1,48B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil iMatrix i1, con protección de tensores de salida y embedding en Q8_0) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento
La arquitectura es un transformer causal decoder-only de AI2 (`Olmo2ForCausalLM`) con 1,48B parámetros. El modelo base `OLMo-2-0425-1B-Instruct` procede de la línea `RLVR1` (reinforcement learning con recompensas verificables) y se ha ajustado en dos fases documentadas en la tabla de benchmarks: SFT y posteriormente DPO. En la model card del modelo base se cita el dataset `allenai/RLVR-MATH`, utilizado en la etapa RLVR. El detalle exacto de tokens de entrenamiento y composición del dataset no está disponible en la información proporcionada.

La cuantización de este repositorio se construyó con llama.cpp usando el perfil i1 (iMatrix) y un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, code y CoT), compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se aplica protección de tensores sensibles (salida y embedding en Q8_0) y un perfil `sota_protect` con referencia `bartowski_v6`. El chat template es del estilo Phi (etiquetas de sistema, usuario y asistente, con `--jinja` listo).

## Capacidades
- Generación de texto conversacional multi-turno con formato de chat Phi.
- Razonamiento matemático y resolución de problemas aritméticos, reforzado por la etapa RLVR con `allenai/RLVR-MATH`.
- Generación de código básico en el contexto de instrucciones (el corpus de calibración incluye código Python, aunque la model card no declara una capacidad de código específica).
- Seguimiento de instrucciones (IFEval reportado en benchmarks del modelo base).
- No se declara soporte explícito de tool calling ni function calling en la model card.
- No se declara modo de razonamiento extendido (thinking) ni capacidades de visión o audio.
- Solo inglés; no hay cobertura multilingüe declarada.

## Casos de uso
- Asistentes locales en portátiles sin GPU: los archivos IQ4_XS (1,05 GB) e IQ4_NL (1,08 GB) caben en memoria RAM de sistemas modestos (~1,7 GB mínimos) y permiten un chatbot offline sin conexión.
- Chat conversacional en aplicaciones de escritorio: integrar el GGUF en LM Studio, Jan u Open WebUI para un asistente personal en inglés con ventana de 4096 tokens, suficiente para conversaciones de varios turnos.
- Generación de texto en dispositivos de borde (Raspberry Pi, mini-PC con CPU): el formato GGUF con llama.cpp permite inferencia CPU-only, útil para prototipos de asistentes embebidos sin GPU.
- Evaluación educativa de matemáticas en inglés: la etapa RLVR sobre matemáticas hace que el modelo responda problemas de aritmética y razonamiento sencillo con explicaciones paso a paso, adecuado como tutor de apoyo en prototipos.
- Generación de código de apoyo en editores locales: mediante plugins que hablan con llama.cpp o Ollama, el modelo puede completar explicaciones de código Python y sugerencias simples, aunque sin garantías para código de producción.
- Ajuste fino experimental sobre un modelo pequeño: al ser Apache 2.0 y estar disponible en GGUF y safetensors, se puede usar como base para LoRA/QLoRA en tareas verticales de bajo coste computacional.
- Benchmarking de cuantizaciones: comparar IQ4_XS, IQ4_NL e IQ3_M sobre el mismo modelo permite elegir el trade-off tamaño/precisión en pipelines propios con llama.cpp.

## Benchmarks y rendimiento
Los datos siguientes están copiados de la model card del modelo base (`allenai/OLMo-2-0425-1B-Instruct`) y corresponden a cifras previas a la cuantización, no al rendimiento medido de los archivos GGUF de este repositorio.

| Modelo | Average | AlpacaEval 2 LC | BBH | DROP | GSM8K | IFEval | MATH | MMLU | Safety | PopQA | TruthQA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| OLMo 1B 0724 | 24,4 | 2,4 | 29,9 | 27,9 | 10,8 | 25,3 | 2,2 | 36,6 | 52,0 | 12,1 | 44,3 |
| SmolLM2 1.7B | 34,2 | 5,8 | 39,8 | 30,9 | 45,3 | 51,6 | 20,3 | 34,3 | 52,4 | 16,4 | 45,3 |
| Gemma 3 1B | 38,3 | 20,4 | 39,4 | 25,1 | 35,0 | 60,6 | 40,3 | 38,9 | 70,2 | 9,6 | 43,8 |
| Llama 3.1 1B | 39,3 | 10,1 | 40,2 | 32,2 | 45,4 | 54,0 | 21,6 | 46,7 | 87,2 | 13,8 | 41,5 |
| Qwen 2.5 1.5B | 41,7 | 7,4 | 45,8 | 13,4 | 66,2 | 44,2 | 40,6 | 59,7 | 77,6 | 15,5 | 46,5 |
| OLMo 2 1B SFT | 36,9 | 2,4 | 32,8 | 33,8 | 52,1 | 50,5 | 13,2 | 36,4 | 93,2 | 12,7 | 42,1 |
| OLMo 2 1B DPO | 40,6 | 9,5 | 33,0 | 34,5 | 59,0 | 67,1 | 14,1 | 39,9 | 89,9 | 12,3 | 46,4 |
| OLMo 2 1B | 42,7 | 9,1 | 35,0 | 34,6 | 68,3 | 70,1 | 20,7 | 40,0 | 87,6 | 12,9 | 48,7 |

No hay benchmarks propios publicados para las cuantizaciones IQ4_NL, IQ4_XS e IQ3_M de este repositorio; la degradación respecto al modelo en FP16/bf16 no está cuantificada en la información disponible.

## Requisitos de hardware
- VRAM/RAM mínima según tamaño de archivo: ~1,7 GB para IQ4_XS (1,05 GB) e IQ4_NL (1,08 GB); para IQ3_M el archivo es menor, pero el tamaño exacto no está disponible en la información proporcionada.
- GPU recomendadas: cualquier GPU de consumo con ≥4 GB de VRAM (GTX 1650, RTX 3060, RTX 4060) o incluso integradas; para mayor throughput, GPUs con mayor ancho de banda (RTX 4090, A100, H100) aunque el modelo está sobredimensionado en memoria para ellas y saturará en cómputo.
- Cabe en GPU de consumo y en CPU: con cuantizaciones de ~1 GB es viable en portátiles, Raspberry Pi 4/5 y mini-PC.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio etiqueta compatibilidad con endpoints y `--jinja` para plantillas de chat.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas de rendimiento (model card base) |
|---|---:|---:|---|---|---|
| OLMo 2 1B (este, cuantizado i1) | 1,48B | 4.096 | apache-2.0 | GGUF en este repo; safetensors en allenai | Average 42,7 en la tabla del modelo base |
| SmolLM2 1.7B | ~1,7B | no disponible | no disponible | no disponible | Average 34,2 |
| Gemma 3 1B | ~1B | no disponible | no disponible | no disponible | Average 38,3 |
| Llama 3.1 1B | ~1B | no disponible | no disponible | no disponible | Average 39,3 |
| Qwen 2.5 1.5B | ~1,5B | no disponible | no disponible | no disponible | Average 41,7 |

La comparativa se limita a los modelos presentes en la tabla de benchmarks de la model card; el contexto y la licencia de los competidores no figuran en la información proporcionada y deben consultarse en sus model cards respectivas.

## Limitaciones y advertencias
- Idioma: solo inglés declarado; el uso en castellano degradará la calidad de forma significativa.
- Contexto limitado a 4096 tokens: insuficiente para documentos largos o agentes con memoria extensa.
- Riesgo de alucinación: con 1,48B parámetros y entrenamiento instructivo de escala reducida, es esperable fabricar hechos, cifras y citas; no apto para tareas factuales críticas sin verificación.
- Sesgos: los sesgos del corpus de entrenamiento de OLMo 2 no están documentados en la información disponible, pero deben asumirse sesgos similares a otros modelos web-scale en inglés.
- Cuantización: IQ3_M e incluso IQ4 pueden introducir pérdidas apreciables en tareas de matemáticas y código; no hay medición publicada de esa degradación para este repositorio.
- Tool calling y agentes: no se declara soporte explícito; el uso en pipelines agénticos requeriría validación empírica.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero conviene revisar los términos del modelo base y del corpus de calibración si se redistribuye.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación de los archivos; verificar checksums antes de usarlos en producción.
- El chat template es del estilo Phi y conviene validarlo antes de integrarlo en entornos que esperan plantillas ChatML o Llama.

## Enlaces
- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Linaje RLVR1: https://huggingface.co/allenai/OLMo-2-0425-1B-RLVR1
- Cuantizaciones K-quant estándar del mismo autor: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS recomendado: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF/resolve/main/OLMo-2-0425-1B-Instruct.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF/blob/main/OLMo-2-0425-1B-Instruct.i1-IQ4_NL.gguf
- Dataset RLVR-MATH citado: https://huggingface.co/datasets/allenai/RLVR-MATH
