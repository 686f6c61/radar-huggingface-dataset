# ggufvault/Shield-Jev-1.0-9B-i1-GGUF

## Resumen

Shield-Jev-1.0-9B-i1-GGUF es la edicion cuantizada en formato GGUF del modelo Shield-Jev-1.0-9B de ant-intl, publicada por ggufvault el 20 de diciembre de 2026. Se trata de una cuantizacion no lineal de tipo IQ4_XS generada con llama.cpp mediante calibracion iMatrix (perfil de proteccion de tensores de salida/embeddings con Q8_0), pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base parte de la arquitectura Qwen3_5ForConditionalGeneration (linaje baselabs/elephant-1) con 8.953.803.264 parametros en los metadatos del Hub y 9,41B declarados en la model card. Esta orientado a generacion de texto conversacional con enfasis en dominios de gestion de riesgos, compliance y modelos de decision, segun las etiquetas del repositorio.

Su relevancia actual es practica: permite ejecutar un modelo de casi 9B en hardware de consumo con una huella de disco de aproximadamente 6,1 GB (tamano del repo), manteniendo la plantilla de chat ChatML de Qwen y soporte de tool calling, sin depender de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 8.953.803.264 (9,41B segun la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix / i1-GGUF); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano ggufvault/Shield-Jev-1.0-9B-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado con llama.cpp); libreria declarada: transformers |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML estilo Qwen etiquetada como "thinking-ready" (7.756 caracteres, compatible con `--jinja`). El linaje upstream es baselabs/elephant-1 y el modelo base es ant-intl/Shield-Jev-1.0-9B. La model card menciona un framework CMDA y figuras de resultados por pilares (grc_9b_dual), pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

La informacion disponible no describe el proceso de entrenamiento del modelo base (RLHF, DPO, SFT) ni innovaciones tecnicas especificas mas alla de la familia Qwen3.5. Lo que si se documenta es el proceso de cuantizacion: cuantizacion no lineal compacta IQ* con proteccion de tensores de salida y embeddings en Q8_0, usando el corpus de calibracion "bartowski_v6" (GGUFVault v6 Hybrid: chat + tool + code + CoT). Ese dataset de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de preservar rendimiento en conversacion multi-turno, function calling, razonamiento matematico y codigo tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON, segun la plantilla documentada.
- Modo "thinking-ready" en la plantilla de chat (etiquetas think) heredado del modelo base.
- Razonamiento y matemeticas basicas: el corpus de calibracion incluye gsm8k, lo que sugiere preservacion de capacidades de chain-of-thought, aunque no hay benchmarks publicados del modelo cuantizado.
- Generacion de codigo: el corpus de calibracion incluye python_code_instructions.
- Aplicabilidad declarada en gestion de riesgos, compliance y modelos de decision (etiquetas risk-management, compliance, decision-model).
- Capacidad multimodal potencial por la plantilla Jinja (referencias a imagen y video con tokens vision_start/image_pad/vision_end), si bien los idiomas declarados se limitan al ingles y no se confirma soporte efectivo de vision en la informacion disponible.

## Casos de uso

- Asistencia en evaluacion de riesgos y compliance: el modelo esta etiquetado especificamente para risk-management y compliance, y puede integrarse en flujos internos que redacten o revisen informes de cumplimiento normativo en ingles.
- Despliegue local en estaciones de trabajo: gracias a la cuantizacion IQ4_XS (repo de 6,1 GB) cabe en GPUs de consumo y permite inferencia sin conexion con Ollama o LM Studio, util para entornos con requisitos de privacidad de datos.
- Chat multi-turno con function calling: la plantilla documentada soporta herramientas en JSON, lo que permite construir agentes que consulten APIs internas (por ejemplo, sistemas de ticketing o bases de conocimiento de politicas) desde llama.cpp.
- Generacion de codigo en pipelines de desarrollo: el corpus de calibracion incluye instrucciones de codigo Python, por lo que puede usarse para autocompletado o generacion de scripts en entornos donde no se permite enviar codigo a la nube.
- Razonamiento matematico asistido: con datos de calibracion de gsm8k, es adecuado para resolver problemas aritmeticos paso a paso en cuadernos o herramientas educativas en ingles.
- Clasificacion y toma de decisiones automatizada: la etiqueta decision-model sugiere su uso en sistemas de scoring o enrutamiento de solicitudes con justificacion textual.
- Prototipado rapido de asistentes conversacionales: la plantilla ChatML y el soporte de `--jinja` permiten levantarlo en minutos con llama.cpp u Open WebUI para pruebas de concepto.

## Benchmarks y rendimiento

La model card incluye figuras de resultados del modelo base (overview_paradigm, cmda_framework y grc_9b_dual) copiadas de ant-intl/Shield-Jev-1.0-9B, pero no se proporcionan cifras numericas en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,1 GB en disco, por lo que con IQ4_XS se espera una huella en VRAM del orden de 5-6 GB mas margen para la cache KV (no confirmado en la informacion).
- GPU recomendadas: no disponible en la informacion. Por tamano (9B cuantizado a IQ4_XS), cabe previsiblemente en GPUs de consumo con 8 GB o mas, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, aunque no hay validacion publicada.
- Cabe en consumer GPU: si, segun el tamano del repo, en GPUs de 8 GB o superiores; confirmacion no disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Shield-Jev-1.0-9B-i1-GGUF | 9,41B (8,95B metadatos Hub) | no disponible | GGUF (IQ4_XS) | other | Hugging Face, 1.771 descargas, 0 likes |
| ant-intl/Shield-Jev-1.0-9B | 9,41B | no disponible | pesos originales | other | Hugging Face (modelo base) |
| ggufvault/Shield-Jev-1.0-9B-GGUF | 9,41B | no disponible | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | other | Hugging Face (repo hermano) |
| baselabs/elephant-1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (linaje upstream) |

El principal punto de comparacion es el repo hermano de cuantizacion estandar K-Quants, que ofrece mayor calidad de cuantizacion (Q8_0, Q6_K) a cambio de mayor tamano de archivo, frente al IQ4_XS de menor huella.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar los terminos exactos del modelo base antes de uso comercial; no se detallan restricciones en la informacion disponible.
- Idioma: solo ingles declarado, lo que limita su uso en castellano sin evaluacion adicional.
- Riesgo de alucinacion: como cualquier modelo de 9B, especialmente tras cuantizacion IQ4_XS, puede generar contenido incorrecto en dominios regulados como compliance y gestion de riesgos; requiere validacion humana.
- La cuantizacion IQ4_XS introduce perdida de precision respecto a los pesos originales; no hay benchmarks publicados que cuantifiquen esa perdida.
- Longitud de contexto no documentada en la informacion disponible.
- Etiquetas de dominio (risk-management, compliance) no implican garantias de exactitud normativa; el modelo es de proposito general con enfoque tematico.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Linaje upstream: https://huggingface.co/baselabs/elephant-1
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
