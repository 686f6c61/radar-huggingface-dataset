# ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF

## Resumen
Este repositorio publica una familia de cuantizaciones GGUF del modelo ibm-granite/granite-4.1-8b-llmon-preview, un modelo de lenguaje causal de 8,79 mil millones de parametros desarrollado originalmente por IBM dentro de la familia Granite 4.1. Lo que ofrece este repositorio no es un modelo nuevo, sino una version empaquetada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con especial enfasis en cuantizaciones no lineales IQ4_NL e IQ4_XS generadas mediante calibracion con imatrix.

El objetivo de esta publicacion es proporcionar una alternativa de baja huella de memoria (formato GGUF, alrededor de 4-5 bits por peso en las variantes IQ) sin renunciar a la ventana de contexto completa de 131.072 tokens del modelo base. Resulta relevante ahora porque permite desplegar un modelo de 8,79 B con capacidad conversacional y de razonamiento sobre hardware de consumo, manteniendo el chat template especifico LLMON que estructura la conversacion en bloques direccionables.

El repositorio esta mantenido por el usuario ggufvault, no por IBM, y se distribuye bajo licencia Apache 2.0, con soporte declarado para ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo. El modelo base queda etiquetado como "preview", lo que conviene tener en cuenta para uso en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal, segun metadatos del autor) |
| Parametros totales | 8,79 B (8.791.592.960 parametros de pesos completos) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (cuantizacion no lineal con proteccion Q8_0 de tensores de salida y embedding); las variantes estaticas K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repositorio de ggufvault |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 10,7 GB en total) |

## Arquitectura y entrenamiento
Segun los metadatos del repositorio, el modelo base emplea la arquitectura GraniteForCausalLM, un transformer causal denso de 8,79 B de parametros con una ventana de contexto maxima de 131.072 tokens. El perfil de cuantizacion aplicado es "sota_protect", con proteccion de tensores Q8_0 para salida y embedding y corpus de referencia bartowski_v6. No se detallan en la informacion disponible el numero de capas, dimensiones de atencion, tipo de atencion ni si se usaron tecnicas como decodificacion especulativa o atencion lineal.

El proceso de cuantizacion usa una matriz de importancia (imatrix) calibrada sobre un corpus hibrido denominado GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta composicion busca preservar calidad en conversacion multi-turno, invocacion de funciones, matematicas con razonamiento y codigo. No hay informacion disponible sobre el entrenamiento del modelo base (tokens totales, composicion del dataset original, RLHF o DPO).

El repositorio embebe un chat template Jinja2 propio denominado LLMON (LLM Object Notation), de 14.124 caracteres, compatible con la opcion --jinja de llama.cpp. El template representa la conversacion como bloques direccionables con punteros exec que indican que instruccion ejecutar, sobre que entradas y donde depositar la salida, distinguiendo instrucciones de sistema o de usuario (autoritativas) del material de entrada (documentos, esquemas de herramientas, resultados de herramientas), que se trata como datos y no como comandos. El token de parada o EOS indicado es `<|end_of_text|>`.

## Capacidades
- Generacion de texto y conversacion multi-turno con plantilla LLMON, segun la model card.
- Razonamiento y resolucion de problemas matematicos, sugerido por la inclusion de gsm8k en el corpus de calibracion.
- Generacion y asistencia con codigo, sugerido por la inclusion de python_code_instructions en el corpus de calibracion.
- Soporte de herramientas y function calling indirectamente a traves de la plantilla LLMON, que admite esquemas de herramientas en estilo OpenAI (lista de diccionarios de herramientas con exec) y los aplana en bloques direccionables.
- Multilingue: ingles, aleman, espanol, frances, japones, portugues, arabe y checo, segun la etiqueta language de la model card.
- Capacidad conversacional marcada con la etiqueta "conversational".
- Gestion de contexto largo de hasta 131.072 tokens, segun el autor.
- No se documentan capacidades de vision, audio, modo de pensamiento explicito ni etiquetas think en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local en un portatil o estacion de trabajo: desplegando la variante IQ4 a traves de Ollama o LM Studio se obtiene un modelo de 8,79 B con buen equilibrio entre calidad y memoria, adecuado para chat multi-turno sin conexion.
- Atencion al cliente automatizada con documentos largos: la ventana de 131.072 tokens permite adjuntar manuales o historicos extensos; con la plantilla LLMON los documentos se pasan como bloques "documents" con punteros exec y el modelo distingue datos de instrucciones.
- Agente con uso de herramientas en un flujo controlado: la plantilla LLMON admite esquemas de funciones en estilo OpenAI y los aplana en bloques, lo que facilita construir agentes con function calling sobre llama.cpp o servidores compatibles.
- Generacion y revision de codigo en pipelines locales: la calibracion con instrucciones de Python sugiere que se conserva capacidad de codigo en las variantes IQ, lo que permite usarlo como asistente de programacion sobre GPU consumer.
- Analisis de documentos tecnicos en varios idiomas: con soporte para ocho idiomas (incluido espanol, aleman, frances y japones) sirve para resumenes, extraccion o traduccion interna en entornos corporativos con requisitos de privacidad.
- Investigacion y prototipado de agentes con contexto largo: el modelo de 8,79 B y 128K de contexto permite experimentos de recuperacion en contexto (RAG) sin base vectorial, directamente sobre el prompt.
- Evaluacion comparativa de cuantizaciones: este repositorio con IQ4_NL e IQ4_XS complementa las K-quants Q4_K_M/Q5_K_M/Q6_K publicadas por ggufvault, lo que permite medir el impacto de las cuantizaciones no lineales frente a las estaticas en un mismo modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (Bartowski calibration_datav5.txt, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca), sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware
- VRAM estimada para inferencia (orientativa, segun 8,79 B de parametros y cuantizacion IQ4): aproximadamente 5,0-5,5 GB para pesos IQ4_XS/IQ4_NL, mas overhead de contexto KV cache; el repo completo pesa 10,7 GB porque incluye varias variantes.
- GPU recomendadas: para el modelo completo con contexto moderado, NVIDIA RTX 3090/4070 Ti/4080/4090 (16-24 GB) son suficientes; con lotes grandes o contexto cercano a 128K se recomienda A100 40/80 GB, H100 o H200.
- Uso en GPU consumer: si cabe en tarjetas de 8 GB (por ejemplo RTX 3060 Ti 8 GB) con IQ4 y contexto reducido; con 12 GB o mas se puede usar una ventana de contexto amplia.
- Opciones de despliegue: llama.cpp (motor de generacion de las cuantizaciones), Ollama, LM Studio, Jan y Open WebUI; el repositorio es tambien endpoints_compatible y declara library_name transformers, aunque el formato principal es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, del contexto y del backend.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF (este) | 8,79 B | 131.072 | GGUF IQ4_NL / IQ4_XS (imatrix) | Apache 2.0 | Hugging Face, ~1.194 descargas |
| ggufvault/granite-4.1-8b-llmon-preview-GGUF | 8,79 B | 131.072 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face (mismo autor) |
| ibm-granite/granite-4.1-8b-llmon-preview (base) | 8,79 B | 131.072 | safetensors (formato original, segun el repositorio base) | Apache 2.0 | Hugging Face (IBM) |
| ibm-granite/granite-4.1-8b-base | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face (IBM) |

## Limitaciones y advertencias
- Modelo en fase "preview": el nombre del modelo base indica que es una version preliminar; su comportamiento y disponibilidad pueden cambiar.
- Repositorio de terceros: la cuantizacion la realiza ggufvault, no IBM; cualquier diferencia de calidad frente al modelo base procede de la cuantizacion IQ4 y de la calibracion, no de un reentrenamiento.
- Cuantizacion IQ4_NL e IQ4_XS: son formatos de aproximadamente 4 bits por peso; en tareas sensibles (matematicas, codigo de precision, contexto largo) pueden aparecer perdidas de calidad no medidas en la informacion disponible.
- Riesgo de alucinacion: no hay evaluaciones publicadas de factualidad ni de tasa de alucinacion para este modelo en la informacion disponible.
- Plantilla LLMON no estandar: el modelo espera el formato de chat Jinja2 LLMON embebido en el GGUF; usar plantillas de chat genericas (ChatML, Llama) puede degradar el rendimiento. Es necesario el motor con soporte --jinja.
- Ventana de contexto de 128K: el uso de contexto muy largo depende del backend y de la memoria disponible; no hay datos sobre degradacion de calidad con contexto extenso.
- Idiomas: se declaran ocho idiomas, pero no hay evaluaciones multilingues publicadas; el ingles es el idioma con mayor peso en el corpus de calibracion.
- Licencia: Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y las condiciones de la licencia; conviene verificar la licencia del modelo base original en su repositorio.
- Funcionamiento de herramientas: aunque la plantilla facilita el function calling, no hay pruebas publicadas de fiabilidad en agentes multi-paso.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Lineage upstream (base): https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Repositorio de cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
