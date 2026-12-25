# ggufvault/Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat-GGUF es la version cuantizada en formato GGUF de Relic-Y2K-20B-Chat, un modelo de lenguaje de 20,36 mil millones de parametros desarrollado por GeneralReasoning y cuantizado por ggufvault. El modelo base emplea la arquitectura Y2kSwaForCausalLM (familia qwen3) con una ventana de contexto maxima de 131.072 tokens, y esta especializado en tareas conversacionales con un enfoque tematico en datos historicos de "punto en el tiempo" (point-in-time) y el cambio de milenio (Y2K), segun indican las etiquetas del repositorio.

La relevancia de este repositorio radica en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutar un modelo de 20B en hardware local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. Incluye una plantilla de chat ChatML compatible con razonamiento (etiquetas think) y llamadas a herramientas (tool calling) en formato XML, embebida en los metadatos del GGUF.

El modelo esta distribuido bajo licencia Apache 2.0, solo soporta ingles segun los metadatos, y el repositorio ocupa 58,0 GB. Con 1.678 descargas desde su creacion el 21 de diciembre de 2026, es un lanzamiento reciente pensado para despliegues locales de inferencia con requisitos de contexto largo y capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Y2kSwaForCausalLM (familia qwen3) |
| Parametros totales | 20.356.438.400 (20,36B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura Y2kSwaForCausalLM, identificada en las etiquetas del repositorio como perteneciente a la familia qwen3. La plantilla de chat embebida en el GGUF describe el formato "chaty2k" (Lightcone-2000), que segun los comentarios del template fue el formato empleado en el midtraining y el entrenamiento por refuerzo (RL) del modelo. El template implementa un bloque de herramientas XML inspirado en Qwen3-Coder, con definiciones normalizadas y llamadas a funciones representadas en XML en lugar de JSON.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO en el modelo base. En cuanto a la cuantizacion, ggufvault realizo una conversion estatica K-Quant mediante llama.cpp. La calibracion empleo el corpus "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multiturno, llamadas a herramientas, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Existen cuantizaciones iMatrix ponderadas (IQ4_NL, IQ4_XS, IQ3_M) en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML (Qwen).
- Razonamiento con cadena de pensamiento mediante etiquetas think; el modelo abre su propio bloque de razonamiento.
- Soporte de tool calling / function calling en formato XML (bloque `<tool_call>` con `<function>` y `<parameter>`), compatible con `--jinja` en llama.cpp.
- Soporte de agentes y razonamiento multi-paso gracias al formato de turnos con `<tool_response>` para resultados de herramientas.
- Ventana de contexto larga de 131.072 tokens, adecuada para conversaciones extensas y documentos largos.
- Enfoque tematico declarado en forecasting y datos historicos de punto en el tiempo (relic, point-in-time, historical, y2k), segun las etiquetas del repositorio.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con hasta 131.072 tokens de contexto, lo que permite mantener historial extenso de interacciones y documentos de referencia en la misma ventana.
- Agentes con llamadas a herramientas: el formato XML de tool calling y el manejo de `<tool_response>` lo hacen adecuado para pipelines de agentes que invocan APIs y procesan resultados en multiples pasos.
- Analisis de datos historicos y previsiones: dado su enfoque tematico en datos de punto en el tiempo y forecasting, puede emplearse para consultas sobre series historicas y escenarios contrafactuales, siempre con supervision humana por el riesgo de alucinacion.
- Generacion y asistencia de codigo con calibracion orientada a codigo (python_code_instructions): util en entornos de desarrollo locales integrados via LM Studio u Ollama.
- Asistente de razonamiento matematico: la calibracion incluye gsm8k y el modelo dispone de modo de pensamiento, lo que facilita la resolucion de problemas paso a paso.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q6_K permiten ejecutar el modelo en GPUs de consumo con llama.cpp u Ollama, sin depender de servidores externos.
- Document Q&A con contexto largo: los 128K tokens permiten incluir manuales o informes extensos en el prompt para preguntas y respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (20,36B parametros, aproximada): Q8_0 en torno a 21-22 GB, Q6_K en torno a 16-17 GB, Q5_K_M en torno a 14-15 GB, Q4_K_M en torno a 12-13 GB. Cifras orientativas; no proporcionadas en la informacion disponible.
- GPU recomendadas: A100 40GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q6_K/Q8_0; GPUs de 16 GB para Q5_K_M/Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 con Q8_0/Q6_K y en GPUs de 12-16 GB con Q4_K_M, segun estimacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card) y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-GGUF | 20,36B | 128K | Apache 2.0 | GGUF | Cuantizado por ggufvault; ingles |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20,36B | 128K | Apache 2.0 | Pesos originales | Modelo base del anterior |
| ggufvault/Relic-Y2K-20B-Chat-i1-GGUF | 20,36B | 128K | Apache 2.0 | GGUF (iQuants) | Variante con cuantizaciones iMatrix ponderadas |
| Modelos de ~20B de la familia qwen3 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos para comparar |

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no hay datos sobre otros idiomas.
- Riesgo de alucinacion inherente a modelos de 20B, especialmente en tareas de forecasting y datos historicos, donde las respuestas deben verificarse.
- No se han publicado benchmarks oficiales, por lo que el rendimiento real no es verificable con datos publicos.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales; en tareas sensibles conviene usar Q8_0 o los pesos base.
- El modelo requiere plantilla de chat con soporte Jinja (`--jinja`) para el tool calling XML; el texto usa etiquetas think que deben gestionarse con un parser de razonamiento que no fuerce razonamiento.
- El modelo base emplea `custom_code` (Y2kSwaForCausalLM), por lo que puede no cargar en runtimes que no soporten esa arquitectura; el GGUF mitiga esto al ir dirigido a llama.cpp.
- Licencia Apache 2.0 permite uso comercial con atribucion; verificar condiciones del modelo base y de los pesos cuantizados.
- El repositorio ocupa 58,0 GB; descargar solo los archivos de cuantizacion necesarios.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Variante iQuants: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
