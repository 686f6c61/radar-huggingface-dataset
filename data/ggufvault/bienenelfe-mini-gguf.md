# ggufvault/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini-GGUF es la version cuantizada en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto conversacional de arquitectura `Bienenelfe1ForCausalLM` con 11,92 mil millones de parametros y una ventana de contexto maxima de 262.144 tokens. Su proposito es ofrecer una distribucion ligera y portable del modelo original para su ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de infraestructura de servidor dedicada.

El paquete incluye cuantizaciones estaticas K-Quant en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M), calibradas con un corpus hibrido multidominio que combina conversacion multi-turno, llamadas a herramientas, razonamiento matematico de cadena de pensamiento y codigo. El modelo base soporta etiquetas `think` con esfuerzo de razonamiento configurable (none, low, medium, high), lo que permite desactivar el modo de razonamiento cuando se prioriza la latencia en produccion.

Su relevancia actual radica en que permite desplegar un modelo de 11,92B con contexto de 256K en hardware de consumo mediante cuantizacion de 4 bits, manteniendo compatibilidad con los principales runtimes locales y con un template de chat ChatML listo para function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (MoE, segun tags del repositorio) |
| Parametros totales | 11.924.513.024 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant via llama.cpp) |
| Idiomas soportados | de, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Bienenelfe1ForCausalLM, identificada como Mixture of Experts (MoE) en las etiquetas del repositorio, aunque no se detalla el numero de expertos ni de parametros activos por token. El modelo base fue desarrollado por Aleph-Alpha y esta orientado a generacion de texto conversacional con soporte de function calling y modo de razonamiento por esfuerzo configurable.

Esta version GGUF es un proceso de cuantizacion estatica mediante llama.cpp. La calibracion se realizo con el corpus `bartowski_v6`, concretamente el mix GGUFVault v6 Hybrid que integra el fichero `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5` (conversacion multi-turno), `openai/gsm8k` (matematicas con cadena de pensamiento) e `iamtarun/python_code_instructions_18k_alpaca` (instrucciones de codigo Python). Los parametros de calibracion empleados son `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibracion. El modelo incluye un template Jinja2 de chat embebido en `tokenizer.chat_template` (unos 6.236 caracteres) preparado para `--jinja` y con soporte explicito de niveles de esfuerzo de razonamiento (none, low, medium, high, xhigh, max).

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Modo de razonamiento con etiquetas `think` y esfuerzo configurable (`reasoning_effort`), desactivable por peticion.
- Llamadas a funciones/herramientas mediante `tool_call` en formato JSON dentro del template de chat.
- Razonamiento matematico de cadena de pensamiento (presente en la calibracion con gsm8k).
- Generacion y asistencia de codigo Python (presente en la calibracion con python_code_instructions_18k_alpaca).
- Soporte multilingue limitado a aleman (de) e ingles (en).
- Compatible con los endpoints y runtimes orientados a GGUF: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM.

## Casos de uso

- Asistencia conversacional local en escritorio: el modelo puede ejecutarse en LM Studio o Jan con cuantizacion Q4_K_M para atencion al usuario en aleman e ingles sin conexion a la nube.
- Generacion de codigo asistida en IDE local: la cuantizacion Q8_0 conserva mas fidelidad para autocompletado y explicacion de codigo Python, integrable via extensiones que hablen con llama.cpp.
- Agentes con function calling: el template ChatML con bloque `<tools>` permite construir agentes que invoquen funciones locales o remotas con planificacion multi-paso.
- Analisis de documentos largos: con 262.144 tokens de contexto se pueden procesar informes, expedientes legales o libros tecnicos completos en una sola pasada.
- Sumarizacion y clasificacion de soporte al cliente: conversaciones multi-turno con contexto largo permiten mantener historial extenso y personalizacion por usuario.
- Evaluacion offline de prototipos: ideal para tests de pipelines de razonamiento con esfuerzo controlado (low/medium/high) antes de migrar a despliegues en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (aprox., 11,92B parametros): Q4_K_M ~7-8 GB, Q5_K_M ~8,5-9,5 GB, Q6_K ~10-11 GB, Q8_0 ~13-14 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o superior para Q6_K y Q8_0 con contexto largo; A100 40/80 GB o H100 para despliegues en servidor con 256K de contexto; GPUs con 8-12 GB para Q4_K_M con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 o GPUs con 12 GB o mas (cuantizaciones bajas y contexto moderado).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con vLLM segun etiquetas del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini-GGUF | 11,92B | 262.144 tokens | no disponible | apache-2.0 | GGUF (este repo) |
| Aleph-Alpha/Bienenelfe-Mini | 11,92B | 262.144 tokens | no disponible | apache-2.0 | Modelo base en transformers |
| ggufvault/Bienenelfe-Mini-i1-GGUF | 11,92B | 262.144 tokens | no disponible | apache-2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M, ...) |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- El modelo solo soporta de y en; solicitudes en caste llano u otros idiomas pueden degradar la calidad.
- Es una cuantizacion: las versiones K-Quant introducen perdida de precision frente al original en safetensors, especialmente en Q4_K_M y Q5_K_M.
- Riesgo de alucinacion propio de los modelos generativos; no hay informacion publica sobre tasas de alucinacion.
- No se han publicado resultados de benchmarks para verificar la calidad tras la cuantizacion.
- El idioma espanol no esta entre los idiomas soportados: no apto para produccion en castellano.
- Licencia Apache 2.0 permite uso comercial con las obligaciones estandar (incluir aviso de licencia y NOTICE si existe).
- El tamaño del repositorio (40,9 GB) implica necesidad de descarga completa o descarga selectiva por fichero GGUF.
- Los parametros activos del MoE no estan detallados, lo que dificulta estimar el coste real por token en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Variante iQuant: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
