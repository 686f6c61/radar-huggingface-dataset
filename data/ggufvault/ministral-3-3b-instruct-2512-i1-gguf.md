# ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF

## Resumen
Ministral-3-3B-Instruct-2512-i1-GGUF es la version cuantizada en formato GGUF del modelo Ministral-3-3B-Instruct-2512, desarrollado originalmente por Mistral AI y cuantizado por el usuario ggufvault. El modelo base pertenece a la familia Ministral-3 de Mistral AI, una serie de modelos de lenguaje de ~3.85B de parametros con arquitectura Mistral3 orientada a generacion de texto conversacional, tool calling y despliegue local eficiente.

Esta ficha concreta corresponde a la edicion "i1-GGUF" con cuantizaciones no lineales iMatrix (IQ4_NL, IQ4_XS, IQ3_M) disenadas para reducir el tamano de los pesos manteniendo calidad mediante proteccion de tensores de salida y embeddings con Q8_0. El repositorio incluye plantilla de chat Mistral completa con soporte de herramientas, lo que permite su uso directo en llama.cpp, Ollama, LM Studio o vLLM.

Su relevancia actual reside en que ofrece un modelo de ~3.4-3.9B parametros con licencia Apache-2.0, soporte multilingue para 8 idiomas y opciones de cuantizacion de hasta ~3 bits, permitiendo inferencia local en GPU de consumo o incluso CPU con requisitos de memoria reducidos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (`Mistral3ForConditionalGeneration`) |
| Parametros totales | 3.429.006.336 (metadatos del Hub); la model card indica 3.85B |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura Mistral3 tal como se identifica en la model card (`Mistral3ForConditionalGeneration`), un transformer decoder-only de ~3.4-3.85B de parametros orientado a generacion de texto y conversacion. La cuantizacion de esta edicion se realizo con llama.cpp empleando cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) con proteccion de tensores de salida y embeddings en Q8_0 mediante un perfil "sota_protect".

El corpus de calibracion utilizado es `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada que combina chat multi-turno, tool calling, codigo y cadenas de razonamiento, construida a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se proporciona informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset original ni si hubo fases de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla de chat Mistral.
- Soporte de tool calling / function calling mediante etiquetas `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` en la plantilla de chat.
- Razonamiento tipo chain-of-thought, reflejado en el corpus de calibracion (q
- Generacion de codigo, orientada por ejemplos de instrucciones de Python presentes en la calibracion.
- Capacidades matematicas basicas, con ejemplos de GSM8K en el corpus.
- Soporte multilingue en 8 idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatibilidad con los runtimes llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiqueta `vllm`).
- No se mencionan capacidades de vision, audio ni modos de razonamiento explicito (tipo thinking mode) en la informacion disponible.

## Casos de uso
- Asistentes conversacionales locales: el modelo puede gestionar conversaciones multi-turno en 8 idiomas con una huella de memoria reducida gracias a las cuantizaciones IQ, ideal para ejecucion en portatiles o estaciones de trabajo sin GPU dedicada.
- Automatizacion con tool calling: al incluir plantilla de chat con `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`, puede integrarse en agentes que invocan APIs, consultas a bases de datos o funciones externas desde llama.cpp o vLLM.
- Generacion de codigo asistida en IDE local: con ~3.4B de parametros cuantizados a IQ4_NL o IQ4_XS, es viable como autocompletado o chat en herramientas tipo LM Studio o continuacion en Open WebUI.
- Atencion al cliente multilingue de bajo coste: soporta espanol, frances, aleman, italiano, portugues, neerlandes, ingles y chino, lo que permite desplegar un unico modelo para varios mercados europeos.
- Prototipado rapido de agentes en entornos sin conectividad: al ejecutarse con Ollama o llama.cpp, sirve para validar flujos de razonamiento multi-paso antes de migrar a modelos mayores.
- Investigacion sobre cuantizacion: la disponibilidad de IQ3_M, IQ4_XS e IQ4_NL con iMatrix permite comparar perdida de calidad frente a K-quants estandar en tareas de chat, codigo y matematicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (`bartowski_v6`), sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el tamano del repositorio completo es de 6.1 GB, por lo que las variantes individuales IQ3_M, IQ4_XS e IQ4_NL ocupan fracciones de ese total.
- GPU recomendadas: no disponible; el modelo esta marcado como compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM, por lo que es desplegable tanto en GPU de consumo como en GPU de datacenter.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB de VRAM en cuantizaciones IQ3_M/IQ4_XS (dato no confirmado en la informacion disponible).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-i1-GGUF (esta ficha) | 3.429.006.336 (Hub) / 3.85B (model card) | no disponible | Apache-2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M), 8 idiomas, tool calling |
| Ministral-3-3B-Instruct-2512 (base original) | ~3.4B | no disponible | Apache-2.0 | Pesos originales sin cuantizar; misma arquitectura Mistral3 |
| ggufvault/Ministral-3-3B-Instruct-2512-GGUF (K-quants) | ~3.4B | no disponible | Apache-2.0 | Variante con Q8_0, Q6_K, Q5_K_M y Q4_K_M estandar |
| no disponible | no disponible | no disponible | no disponible | No se han identificado otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: la plantilla de sistema por defecto instruye al modelo a reconocer cuando no dispone de informacion, pero el modelo carece de datos actualizados tras la fecha de corte indicada (2023-10-01) y puede alucinar hechos recientes.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la model card; el multilingue esta limitado a los 8 idiomas declarados y no se ha evaluado el rendimiento en el resto.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion y inclusion de aviso de licencia; no se identifican restricciones adicionales.
- Caveats para produccion: la cuantizacion IQ3_M puede degradar tareas de razonamiento y codigo comparado con el modelo base; conviene validar en el caso de uso concreto. La fecha de creacion (2026-12-21) y el bajo numero de descargas (1931) sugieren un modelo reciente con poca validacion comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF
- Modelo base original: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Linea base upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Variante con K-quants estandar: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-GGUF
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
