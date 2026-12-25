# ggufvault/gpt-oss-20b-i1-GGUF

## Resumen

`ggufvault/gpt-oss-20b-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `openai/gpt-oss-20b`, publicadas por el usuario ggufvault. No es un modelo nuevo: es una distribucion de pesos comprimidos del modelo base de OpenAI, generada con `llama.cpp` y orientada al despliegue local en runtimes como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 20,91 mil millones de parametros (20.914.757.184 en los metadatos del Hub), una ventana de contexto de 131.072 tokens (128K) y arquitectura `GptOssForCausalLM`. Esta edicion concreta se distingue por usar cuantizaciones no lineales de la familia IQ (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, `IQ2_M`) generadas con matrices de importancia (iMatrix), en lugar de los K-Quants estaticos clasicos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), que el propio autor distribuye en otro repositorio.

La relevancia de este repositorio reside en que permite ejecutar un modelo conversacional de 20B con plantilla de chat Harmony, soporte de herramientas y contexto de 128K en hardware de consumo, sacrificando calidad de forma controlada mediante cuantizacion con proteccion de tensores de embedding y salida en `Q8_0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GptOssForCausalLM` (`gpt_oss`), transformer |
| Parametros totales | 20.914.757.184 (20,91B) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M, IQ2_M (imatrix, con proteccion `Q8_0` en embedding/salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 49,9 GB con todos los archivos) |

## Arquitectura y entrenamiento

El modelo procede de `openai/gpt-oss-20b`, con arquitectura `GptOssForCausalLM` y 20,91B de parametros. La informacion disponible no detalla el regimen de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento), por lo que no es posible caracterizarlo aqui mas alla del identificador de arquitectura y el tamano.

Lo que si documenta este repositorio es el proceso de cuantizacion: cuantizaciones no lineales `IQ*` calculadas con matrices de importancia (iMatrix) mediante `llama.cpp`, con perfil de proteccion de tensores denominado `kaggle_27b_q8` y corpus de referencia `bartowski_v6`. La calibracion se realizo con `bartowski calibration_datav5.txt` combinado con `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de conversacion multi-turno, tool/function calling, razonamiento matematico con cadena de pensamiento y codigo Python. El repositorio incluye la plantilla Jinja2 completa de Harmony embebida en `tokenizer.chat_template` (16.714 caracteres, compatible con `--jinja`), con soporte de `builtin_tools` (`browser`, `python`), `model_identity` y `reasoning_effort` (por defecto `medium`).

## Capacidades

- Generacion de texto conversacional multi-turno con la plantilla Harmony de OpenAI/GPT-OSS.
- Razonamiento con cadena de pensamiento y control de esfuerzo mediante el parametro `reasoning_effort`.
- Tool calling / function calling: la plantilla declara esquemas de herramientas y las convierte a tipos TypeScript, con soporte de parametros `required`, `nullable`, `oneOf` y arrays.
- Uso de herramientas integradas (`browser`, `python`) declaradas por la plantilla.
- Razonamiento matematico orientado a problemas tipo GSM8K (el corpus de calibracion incluye `openai/gsm8k`).
- Generacion de codigo: el corpus incluye instrucciones de programacion en Python (`iamtarun/python_code_instructions_18k_alpaca`).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio tambien etiqueta compatibilidad con vLLM y endpoints compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: el modelo puede servir como backend de un chat multi-turno con 128K tokens de contexto, ejecutandose en llama.cpp u Ollama sin depender de API externa, adecuado para prototipado y demos privadas.
- Agentes con acceso a herramientas: la plantilla Harmony permite declarar funciones y Herramientas internas (`browser`, `python`), y el modelo puede emitir llamadas estructuradas, lo que facilita agentes de investigacion o automatizacion de tareas.
- Automatizacion de flujos con Python: el soporte de `python` como herramienta integrada permite generar y ejecutar codigo en cadenas de procesamiento de datos, con el modelo actuando como ejecutor de pasos intermedios.
- Analisis de documentos largos: los 131.072 tokens de contexto admiten resumen, extraccion de informacion y preguntas sobre documentacion extensa (codigo fuente, informes, contratos) en una sola pasada.
- Resolucion de problemas matematicos paso a paso: el modo de razonamiento con esfuerzo configurable (`reasoning_effort`) permite ajustar la profundidad del razonamiento en funcion del coste computacional.
- Despliegue en hardware de consumo: las variantes IQ2_M e IQ3_M permiten ejecutar un modelo de 20,91B en GPU de gama media o incluso en CPU, util para entornos educativos o de desarrollo sin acceso a A100/H100.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la etiqueta `eval-results` y varias familias IQ, lo que permite comparar calidad frente a los K-Quants clasicos del mismo autor en el mismo modelo base.
- Integracion en pipelines de codigo: la calibracion con instrucciones de Python y el soporte de tool calling hacen viable su uso como asistente de desarrollo interno en CI/CD, siempre que la latencia lo permita.

## Benchmarks y rendimiento

El repositorio incluye la etiqueta `eval-results`, pero la informacion proporcionada no contiene valores numericos de benchmarks (MMLU, HumanEval, GSM8K u otros) ni tablas comparativas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 49,9 GB, lo que corresponde al conjunto de todos los archivos GGUF de las cuatro familias de cuantizacion.
- Tamano de inferencia por variante: no disponible de forma explicita; puede estimarse a partir de 20,91B de parametros y el regimen de cuantizacion, pero no se han proporcionado cifras concretas de GB por archivo.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el autor implica que las variantes IQ2_M e IQ3_M estan pensadas para despliegue local, pero no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue mencionadas: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | ggufvault/gpt-oss-20b-i1-GGUF | ggufvault/gpt-oss-20b-GGUF (K-Quants) | openai/gpt-oss-20b (base) |
|---|---|---|---|
| Parametros | 20,91B | 20,91B | 20,91B |
| Contexto | 131.072 tokens | no disponible | 131.072 tokens |
| Cuantizacion | IQ4_NL, IQ4_XS, IQ3_M, IQ2_M (imatrix) | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas) | pesos completos |
| Formato | GGUF | GGUF | safetensors/transformers (no detallado) |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Entorno de ejecucion | llama.cpp, Ollama, LM Studio, Jan, Open WebUI | llama.cpp, Ollama, LM Studio | transformers, vLLM |
| Rendimiento reportado | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones IQ2_M e IQ3_M son agresivas: para 20,91B pueden degradar de forma significativa el razonamiento y la fidelidad de tool calling frente a `Q4_K_M` o `Q8_0`.
- No hay datos publicados de disparidad de rendimiento respecto al modelo base, por lo que la perdida de calidad debe evaluarse empiricamente antes de usar en produccion.
- Idioma: no se declaran idiomas soportados; la plantilla y el corpus de calibracion son mayoritariamente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente al modelo base y agravado por cuantizaciones de baja precision.
- La plantilla de chat requiere los tokens EOS/stop `<|return|>` y `<|end|>`; no aplicar correctamente la plantilla Harmony provoca respuestas mal formateadas o truncadas.
- El repositorio lo mantiene un tercero (ggufvault), no OpenAI; la responsabilidad sobre cambios y compatibilidad recae en el autor de la cuantizacion.
- Fecha de creacion del repositorio (2026-12-21) y actualizacion (2026-12-24) indican que es reciente y puede seguir evolucionando.
- Aunque la licencia es Apache 2.0, no se incluya informacion adicional sobre atribuciones o restricciones particulares del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gpt-oss-20b-i1-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio K-Quants del mismo autor: https://huggingface.co/ggufvault/gpt-oss-20b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
