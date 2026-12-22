# ggufvault/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini-GGUF es la version cuantizada en formato GGUF del modelo Bienenelfe-Mini desarrollado por Aleph-Alpha, preparada por el usuario ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio y otros runtimes compatibles. Se trata de un modelo de lenguaje de 11.924 millones de parametros con arquitectura Bienenelfe1ForCausalLM, etiquetada como MoE en los tags del repositorio, y una ventana de contexto maxima de 262.144 tokens.

El modelo esta disenado para generacion de texto conversacional en aleman e ingles, con soporte de plantilla ChatML estilo Qwen y modo de razonamiento configurable mediante esfuerzo de razonamiento (reasoning effort). Su relevancia actual radica en que ofrece un contexto extremadamente largo (256K tokens) en un tamano que puede ejecutarse en hardware de consumo con cuantizaciones K-Quant, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

Este repositorio concreto proporciona cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) calibradas con un corpus hibrido multi-dominio, pensadas para reducir el uso de memoria manteniendo calidad en tareas de chat, tool calling, codigo y razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (MoE segun tags del repositorio) |
| Parametros totales | 11.924.513.024 (11,92B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado; FP8 mencionado en tags |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura propietaria Bienenelfe1ForCausalLM, etiquetada como MoE (mixture of experts) en los tags del repositorio, aunque no se especifican el numero de expertos ni los parametros activos por token. La ventana de contexto alcanza 262.144 tokens, lo que lo situa en la categoria de modelos de contexto largo. La plantilla de chat es ChatML estilo Qwen con soporte de modo thinking y niveles de esfuerzo de razonamiento (minimal, low, medium, high, xhigh, max) configurables mediante parametros de la plantilla Jinja2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion de este repositorio se realizo con llama.cpp mediante conversion K-Quant estatica, usando un corpus de calibracion hibrido denominado `bartowski_v6` que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Los parametros de muestreo por defecto son temperature=1.0, top_p=0.99, top_k=128 y min_p=0.0.

## Capacidades

- Generacion de texto conversacional multi-turno en aleman e ingles.
- Modo de razonamiento configurable mediante esfuerzo de razonamiento (desde desactivado hasta alto), con etiquetas think embebidas en la plantilla.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` en la plantilla ChatML.
- Contexto de 262.144 tokens, adecuado para documentos largos y conversaciones extensas.
- Capacidad de generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K y Python code instructions).
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades de vision, audio u otras modalidades: no disponible.

## Casos de uso

- Atencion al cliente automatizada en aleman o ingles: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens, manteniendo el historial completo de la interaccion sin truncar.
- Analisis de documentos extensos: con 256K de contexto puede procesar contratos, informes o articulos tecnicos completos y responder preguntas sobre ellos sin necesidad de chunking.
- Asistentes con tool calling en entornos locales: la plantilla ChatML con bloques `<tool_call>` permite integrarlo en agentes que invocan funciones externas, con despliegue en Ollama o llama.cpp sin dependencia de la nube.
- Generacion de codigo asistida en IDE local: al soportar codigo Python en su calibracion y tool calling, puede integrarse en asistentes de programacion que ejecutan herramientas y consultan documentacion.
- Razonamiento matematico con modo thinking: los niveles de esfuerzo de razonamiento permiten ajustar la profundidad del razonamiento en tareas de GSM8K y problemas de varios pasos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo con VRAM limitada para prototipado y uso personal.
- Traduccion y generacion bilingue aleman-ingles: el soporte nativo de ambos idiomas lo hace adecuado para tareas de traduccion y contenido bilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar KV cache): Q8_0 ~12,5-13 GB; Q6_K ~10-10,5 GB; Q5_K_M ~8,5-9 GB; Q4_K_M ~7-7,5 GB. La KV cache para 256K tokens puede requerir decenas de GB adicionales segun la implementacion y el uso de cuantizacion de cache.
- GPU recomendadas: A100 40GB/80GB, H100 para contexto completo de 256K; RTX 4090 (24 GB) para cuantizaciones Q4_K_M a Q8_0 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M a Q8_0 y contexto moderado; en GPUs de 12-16 GB con Q4_K_M y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; vLLM mencionado en tags (compatibilidad con GGUF no confirmada en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini (GGUF) | 11,92B | 262.144 | Apache 2.0 | GGUF en ggufvault; base en Aleph-Alpha |
| Alternativas de ~12B | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman e ingles; no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- No se especifican parametros activos ni numero de expertos, lo que dificulta estimar el coste real de inferencia del componente MoE.
- La KV cache para el contexto completo de 262.144 tokens puede consumir una cantidad de memoria muy superior a la de los pesos, limitando el uso practico del contexto maximo en hardware de consumo.
- El modelo base no documenta en esta ficha el proceso de entrenamiento (datos, RLHF/DPO), lo que limita la evaluacion de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las cuantizaciones deben verificarse por separado en sus respectivos repositorios.
- Las cuantizaciones K-Quant introducen perdida de precision; Q4_K_M es la mas agresiva del conjunto y puede degradar tareas de razonamiento complejo.
- No se han publicado benchmarks que permitan validar el rendimiento de las cuantizaciones frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Variantes iQuant: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
