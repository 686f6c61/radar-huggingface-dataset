# ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-BF16 (i1-GGUF) es una version cuantizada en formato GGUF del modelo instructivo Ministral-3-3B-Instruct-2512-BF16 desarrollado por Mistral AI, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de aproximadamente 3,4-3,85 mil millones de parametros, orientado a despliegue local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio y Jan.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con el metodo iMatrix, una tecnica de calibracion por importancia que preserva mejor la calidad que las cuantizaciones estaticas clasicas en modelos de este tamano. El modelo base emplea una arquitectura Mistral3 (Mistral3ForConditionalGeneration), por lo que hereda el formato de chat Mistral con soporte para tool calling y una ventana de contexto que, segun los estandares de la familia, permite conversaciones multi-turno.

Con licencia Apache 2.0 y soporte para ocho idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino), este modelo encaja en escenarios de inference local para desarrollo, prototipado y aplicaciones de asistente sin dependencia de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer, familia Mistral) |
| Parametros totales | 3,429,006,336 (metadatos Hub); 3,85B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF generado con iMatrix); cuantizaciones K estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) disponibles en repositorio separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado a partir de BF16 original) |

## Arquitectura y entrenamiento

El modelo base es Ministral-3-3B-Instruct-2512-BF16, derivado de la linea Mistral3 de Mistral AI y clasificado como Mistral3ForConditionalGeneration. Se trata de un transformer decoder-only, aunque los detalles concretos (atencion, capas, dimensiones) no se detallan en la informacion disponible. El repositorio cuantizado incluye la plantilla de chat Mistral embebida (14.528 caracteres, compatible con `--jinja`) con soporte para system prompt, herramientas y formato de tool calling.

La cuantizacion se realizo con el metodo i1-GGUF de ggufvault, basado en iMatrix y con proteccion de tensores de salida y embedding mediante Q8_0. El corpus de calibracion empleado (`bartowski_v6`, GGUFVault v6 Hybrid) combina conversacion multi-turno, tool calling, cadena de pensamiento matematica y codigo, a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de proteccion de tensores es `sota_protect`. No se especifica en la informacion el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional con plantilla Mistral y system prompt.
- Razonamiento de tipo cadena de pensamiento, segun el eje de calibracion del corpus (incluye `openai/gsm8k`).
- Aritmetica y resolucion de problemas matematicos basicos, alineada con la calibracion en GSM8K.
- Generacion y asistencia de codigo, reflejada en el corpus (`python_code_instructions_18k_alpaca`).
- Tool calling / function calling con formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`.
- Soporte multi-turno y comportamiento de asistente con system prompt por defecto (identidad Ministral, Le Chat).
- Capacidad multilingue en ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (tag `vllm`, `mistral-common`).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible, aunque la clase de arquitectura es ConditionalGeneration.

## Casos de uso

- Asistente conversacional local para escritorio: el modelo puede ejecutarse en LM Studio o Ollama en un portatil con GPU consumer, ofreciendo chat multi-turno con system prompt Mistral sin depender de servicios en la nube.
- Prototipado de agentes con tool calling: gracias al formato `[AVAILABLE_TOOLS]`/`[TOOL_CALLS]` y la plantilla Jinja compatible con `--jinja`, se puede montar un agente con dos o tres herramientas (busqueda, calculadora, consulta a API) en una maquina local.
- Generacion de codigo asistida en editor: integracion con extensiones tipo continuacion de codigo o chat sobre repositorio, apoyandose en la calibracion con instrucciones Python y datos de codigo.
- Atencion al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse en local, los datos de conversacion no salen de la infraestructura, lo que resulta adecuado para dominios con datos sensibles.
- Resolucion de problemas matematicos en tutoria educativa: la calibracion incluye GSM8K, lo que permite respuestas razonadas paso a paso para ejercicios escolares en varios idiomas europeos.
- Traduccion y atencion multilingue en PYME: cobertura de ocho idiomas con especial presencia europea (es, fr, de, it, pt, nl), adecuada para atencion en varios mercados simultaneamente.
- Evaluacion y benchmarking de cuantizaciones: util como modelo pequeno para comparar calidad entre IQ4_NL, IQ4_XS e IQ3_M en pipelines de investigacion sobre metodos iMatrix.
- Servicio de chat low-latency en contenedor: con llama.cpp en un contenedor Docker, puede servirse un endpoint `/v1/chat/completions` en un servidor modesto o incluso CPU con cuantizaciones IQ3_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica unicamente el corpus de calibracion y el metodo (iMatrix, `sota_protect`, Q8_0 en tensores de salida/embedding), sin tablas comparativas de MMLU, HumanEval, GSM8K ni metricas de perplejidad.

## Requisitos de hardware

- VRAM estimada en cuantizacion IQ4_XS / IQ4_NL (tamano del repo: 6,1 GB repartido entre variantes): cada variante IQ4 ronda entre 1,9 y 2,3 GB cuando coinciden con el rango tipico de estas cuantizaciones para un modelo de ~3,5B parametros.
- Variante IQ3_M: alrededor de 1,5-1,8 GB, apta para GPUs de 4 GB o incluso CPU con RAM suficiente.
- Cabe en GPUs consumer: RTX 3060 (6-12 GB), RTX 4060, RTX 4070, RTX 4090; tambien en Apple Silicon con 8 GB unificados o mas.
- GPU de datacenter recomendadas si se busca throughput: A10, L4, L40S, A100, H100, aunque para este tamano son sobredimensionadas.
- Opciones de despliegue: llama.cpp (runtime principal con soporte iMatrix), Ollama, LM Studio, Jan, Open WebUI; vLLM segun los tags de la model card; transformers como libreria de referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada (dependen de la GPU, la cuantizacion y el driver).
- Compatible con CPU pura para cuantizaciones IQ3_M e IQ4_XS en configuraciones con 8-16 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF | 3,43B / 3,85B | no disponible | apache-2.0 | GGUF en HF; llama.cpp, Ollama, LM Studio | Cuantizaciones IQ (iMatrix), 8 idiomas |
| ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF | 3,43B / 3,85B | no disponible | apache-2.0 | GGUF en HF | Variante con cuantizaciones estaticas K (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3,43B / 3,85B | no disponible | apache-2.0 | BF16 en HF, transformers | Modelo original sin cuantizar, mismo arquitectura y licencia |
| mistralai/Ministral-3-3B-Base-2512 | 3,43B / 3,85B | no disponible | apache-2.0 | en HF | Version base pre-instruct de la que deriva este modelo |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo pequeno y entrenado con datos web multilingues, es razonable esperar sesgos de dominio publico, pero no hay evidencias explicitas en la informacion disponible.
- Riesgo de alucinacion: al tener aproximadamente 3,5B parametros y una base de conocimiento declarada hasta 2023-10-01 (segun la plantilla de system prompt por defecto), puede inventar datos cuando la pregunta requiere informacion reciente o especifica; el propio system prompt recomienda el uso de herramientas.
- Limitaciones de contexto: la model card por defecto declara solo hasta 2023-10-01 como corte de conocimiento; la longitud de contexto no esta documentada en la informacion proporcionada.
- Idiomas: cobertura declarada en 8 idiomas; el rendimiento en espanol, portugues o neerlandes puede ser inferior al de ingles o frances por distribucion de datos de entrenamiento.
- Cuantizaciones IQ4/IQ3: introducen perdida de calidad medible respecto a BF16; IQ3_M es especialmente agresiva, recomendada para entornos con VRAM muy ajustada, no para tareas exactas (matematicas estrictas, codigo de precision).
- Licencia: Apache 2.0 permite uso comercial sin restriccion, siempre que se mantengan los avisos de copyright y atribucion correspondientes.
- Repositorio cuantizado por un tercero (ggufvault), no por Mistral AI; conviene verificar la integridad de los archivos GGUF y el hash del modelo base antes de uso en produccion.
- Etiquetas de razonamiento think: la informacion disponible no menciona un modo thinking explicito, por lo que no debe asumirse tal capacidad.
- No esta documentado si el modelo soporta atencion lineal, decodificacion especulativa o tecnicas similares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Version BF16 base de la linea (upstream lineage): https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio con cuantizaciones estaticas K: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
