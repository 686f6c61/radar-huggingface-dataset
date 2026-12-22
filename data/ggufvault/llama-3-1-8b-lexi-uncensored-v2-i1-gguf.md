# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un fine-tuning sin censura de Llama 3.1 8B Instruct. La publica el usuario ggufvault con el metodo de cuantizacion iMatrix (i1-GGUF), pensado para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base tiene 8.030 millones de parametros, arquitectura LlamaForCausalLM y una ventana de contexto de 131.072 tokens. Esta variante i1-GGUF incluye cuantizaciones no lineales compactas IQ4_NL e IQ4_XS con proteccion de tensores de salida y embedding en Q8_0, calibradas con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, razonamiento matematico y codigo).

Es relevante para desarrolladores que necesitan un modelo conversacional de 8B sin filtros de contenido, ejecutable en GPU de consumo, con soporte de plantilla de chat Llama 3 y function calling. El repo ocupa 10,0 GB y registra 1390 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo LlamaForCausalLM con 8,03B de parametros, derivado de Llama 3.1 8B Instruct y ajustado por Orenguteng para eliminar restricciones de contenido (variante "Lexi Uncensored V2"). No se dispone de detalles sobre el dataset de fine-tuning, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Esta publicacion concreta es una cuantizacion GGUF realizada con llama.cpp mediante el metodo i1-GGUF (iMatrix). La calibracion emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Se aplica proteccion de tensores de salida y embedding en Q8_0 (perfil sota_protect). La plantilla de chat es la de Llama 3, copiada del modelo base, compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Llama 3.
- Razonamiento y matematicas basicas (el modelo base reporta 16,92 en MATH Lvl 5 y 30,9 en MMLU-PRO).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Tool calling / function calling mediante formato JSON (`{"name": ..., "parameters": ...}`) con tokens `<|eom_id|>` y `<|eot_id|>`.
- Soporte de agentes y razonamiento multi-paso (segun el perfil de calibracion CoT).
- Contexto largo de hasta 131.072 tokens.
- Capacidades multilingues: no disponible.
- Sin censura de contenido (variante uncensored del fine-tuning).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, util para hilos largos de soporte donde se necesita recordar el historial completo.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar fragmentos de codigo en Python y otros lenguajes.
- Asistentes locales sin restricciones de contenido: al ser una variante uncensored, es adecuado para investigacion sobre seguridad, red teaming o generacion de contenido creativo sin filtros.
- Despliegue en estacion de trabajo con GPU de consumo: las cuantizaciones IQ4_NL e IQ4_XS permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM con llama.cpp, Ollama o LM Studio.
- Agentes autonomos con function calling: la plantilla Llama 3 con soporte de herramientas permite construir agentes que invocan APIs en formato JSON.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Chatbot integrado en Open WebUI o Jan: el formato GGUF y la plantilla embebida permiten cargarlo directamente en interfaces de chat locales.

## Benchmarks y rendimiento

Resultados reportados por el modelo base (Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2), copiados en la model card:

| Benchmark | Puntuacion |
|---|---:|
| IFEval (0-Shot) strict accuracy | 77,92 |
| BBH (3-Shot) normalized accuracy | 29,69 |
| MATH Lvl 5 (4-Shot) exact match | 16,92 |
| GPQA (0-shot) acc_norm | 4,36 |
| MuSR (0-shot) acc_norm | 7,77 |
| MMLU-PRO (5-shot) accuracy | 30,9 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones i1-GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con IQ4_XS/IQ4_NL para el modelo de 8B; el repo completo pesa 10,0 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para contexto largo; A100/H100 no son necesarias para un 8B cuantizado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando cuantizacion IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF | 8,03B | 131.072 | llama3.1 | GGUF (este repo) |
| Llama-3.1-8B-Instruct (Meta) | 8,03B | 131.072 | llama3.1 | safetensors, GGUF |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03B | 131.072 | llama3.1 | safetensors (modelo base) |
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF | 8,03B | 131.072 | llama3.1 | GGUF K-quants (repo hermano) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante uncensored: puede generar contenido sensible, ofensivo o inapropiado sin filtros, lo que exige controles adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de 8B; los benchmarks del modelo base (MMLU-PRO 30,9, GPQA 4,36) indican un rendimiento limitado en tareas de conocimiento avanzado.
- La cuantizacion IQ4 introduce perdida de precision frente a los pesos originales en safetensors.
- Idiomas soportados no disponibles en la informacion; se asume principalmente ingles por el origen Llama 3.1.
- La licencia llama3.1 impone restricciones de uso comercial (politica de uso aceptable de Meta) que deben revisarse antes de desplegar en produccion.
- No se han publicado benchmarks especificos de esta cuantizacion i1-GGUF.
- El modelo no incluye capacidades de vision ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Repo hermano con K-quants: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
