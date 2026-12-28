# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-GGUF es la version cuantizada en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste fino conversacional sin censura de Llama 3.1 8B de Meta. La publica el usuario ggufvault y esta pensada para despliegue local en entornos basados en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo conserva la arquitectura LlamaForCausalLM de Llama 3.1, con 8.030.261.312 parametros y una ventana de contexto de 131.072 tokens. La cuantizacion se realiza mediante conversion estatica K-Quant con llama.cpp, ofreciendo los niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite ejecutar el modelo en GPU de consumo y en CPU con requisitos de memoria reducidos.

Su relevancia radica en que ofrece una alternativa sin filtros de seguridad para investigacion sobre comportamiento de modelos, generacion creativa sin restricciones y estudios de alineacion, manteniendo el formato de chat Llama 3 y el soporte de tool calling del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 8,03 B de parametros con la arquitectura Llama 3.1. No se dispone de informacion detallada sobre el proceso de ajuste fino del modelo base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 en la informacion proporcionada. El uso de tecnicas de RLHF o DPO no esta documentado en la model card.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por la mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). El objetivo declarado es una mezcla estratificada multidominio de chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Los parametros de generacion por defecto del modelo base son `temperature=0.6` y `top_p=0.9`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Llama 3.
- Razonamiento y matematicas basicas (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (corpus de calibracion con instrucciones Python).
- Soporte de tool calling / function calling segun el formato de Llama 3 (`<|eom_id|>` y JSON de llamada a funcion).
- Capacidad de agentes multi-paso limitada, heredada del modelo base.
- Comportamiento sin censura: el ajuste fino elimina los filtros de rechazo tipicos de Llama 3.1.
- Ventana de contexto muy amplia (128K tokens) para documentos largos y conversaciones extensas.
- Compatibilidad con librerias y entornos: transformers, llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- **Investigacion sobre alineacion y seguridad**: permite estudiar respuestas sin filtros de rechazo para analizar sesgos, comportamientos y eficacia de tecnicas de moderacion. Adecuado por su caracter de modelo sin censura.
- **Generacion creativa sin restricciones**: narrativa, guiones y contenido de ficcion que el modelo base rechazaria. La ventana de 128K permite mantener tramas muy extensas.
- **Asistente conversacional local con contexto largo**: despliegue en Ollama o LM Studio para analizar documentos extensos (hasta 128K tokens) sin enviar datos a la nube.
- **Prototipado de agentes con tool calling**: el formato Llama 3 con `<|eom_id|>` y JSON de funcion permite integrar herramientas en pipelines propios, aunque sin garantias de fiabilidad en produccion.
- **Generacion de codigo asistida en entornos locales**: uso en un asistente de codigo en el IDE mediante LM Studio o llama.cpp, aprovechando el corpus de instrucciones Python.
- **Evaluacion de cuantizaciones**: comparar calidad y latencia entre Q8_0, Q6_K, Q5_K_M y Q4_K_M para seleccionar el compromiso optimo en un entorno de recursos limitados.
- **Educacion e investigacion academica**: modelo abierto para experimentos de prompting y comparativas con modelos alineados en universidades con GPU modestas.

## Benchmarks y rendimiento

Resultados reportados por el modelo base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 (copiados de la model card):

| Benchmark | Puntuacion |
|---|---:|
| IFEval (0-Shot, strict accuracy) | 77,92 |
| BBH (3-Shot, normalized accuracy) | 29,69 |
| MATH Lvl 5 (4-Shot, exact match) | 16,92 |
| GPQA (0-shot, acc_norm) | 4,36 |
| MuSR (0-shot, acc_norm) | 7,77 |
| MMLU-PRO (5-shot, accuracy) | 30,90 |

No se han publicado en la informacion disponible resultados de benchmarks especificos de las cuantizaciones GGUF frente al modelo en precision completa.

## Requisitos de hardware

- **VRAM estimada para inferencia** (sin contar overhead de KV cache): Q8_0 alrededor de 8,5-9 GB; Q6_K alrededor de 7 GB; Q5_K_M alrededor de 6 GB; Q4_K_M alrededor de 5 GB. La KV cache crece con la longitud de contexto; a 128K tokens puede ser de varios GB adicionales.
- **GPU recomendadas**: RTX 4090, RTX 3090, A100 o H100 para mayor throughput. Con Q4_K_M cabe en GPUs de 8 GB; con Q8_0 requiere al menos 12 GB.
- **Consumer GPU**: cabe en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y, en Q4_K_M, en GPUs de 8-10 GB como RTX 4070 o RTX 3080.
- **Despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. vLLM y TGI no estan mencionados explicitamente como compatibles con GGUF en la informacion (vLLM requiere normalmente safetensors).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF | 8,03 B | 128K | llama3.1 | GGUF | Cuantizado K-Quant, sin censura |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03 B | 128K | llama3.1 | safetensors | Modelo base original |
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF | 8,03 B | 128K | llama3.1 | GGUF | iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, ...) |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 128K | llama3.1 | safetensors | Modelo oficial alineado de Meta |

## Limitaciones y advertencias

- **Modelo sin censura**: el ajuste fino elimina filtros de rechazo; es responsabilidad del operador aplicar moderacion si el despliegue es publico.
- **Riesgo de alucinacion**: como cualquier modelo de 8 B, puede generar contenido factualmente incorrecto; los benchmarks muestran un rendimiento bajo en tareas de razonamiento y conocimiento (MMLU-PRO 30,9; GPQA 4,36).
- **Idiomas**: la informacion disponible no especifica los idiomas soportados; se presume predominantemente ingles, con rendimiento incierto en castellano y otras lenguas.
- **Cuantizacion**: las versiones Q4_K_M y Q5_K_M introducen perdida de precision frente al modelo original; no hay benchmarks comparativos publicados.
- **Licencia llama3.1**: requiere cumplir la politica de uso aceptable de Meta; es necesario revisar las restricciones para uso comercial.
- **Contexto de 128K**: el rendimiento efectivo en contextos muy largos puede degradarse; la KV cache incrementa significativamente el uso de memoria.
- **Tool calling**: aunque el formato esta soportado, la fiabilidad en flujos agenticos multi-paso de un modelo de 8 B sin postentrenamiento especifico es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
