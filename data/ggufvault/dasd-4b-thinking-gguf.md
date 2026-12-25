# ggufvault/DASD-4B-Thinking-GGUF

## Resumen

DASD-4B-Thinking-GGUF es la version cuantizada en formato GGUF del modelo Alibaba-Apsara/DASD-4B-Thinking, un modelo de lenguaje de 4.022 millones de parametros orientado a razonamiento y generacion de codigo. La cuantizacion ha sido realizada por el usuario ggufvault mediante llama.cpp, con el objetivo de facilitar el despliegue local en herramientas como Ollama, LM Studio, llama.cpp, Jan y Open WebUI sin necesidad de GPUs de datacenter.

El modelo base emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto de 262.144 tokens y un template de chat ChatML preparado para modo thinking con etiquetas think. Se ha entrenado sobre los datasets Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y su variante con logprob, lo que lo posiciona como una alternativa compacta para tareas de razonamiento matematico, resolucion de problemas y programacion competitiva.

Su relevancia actual radica en que ofrece resultados competitivos frente a modelos notablemente mas grandes en benchmarks como AIME24, AIME25, LiveCodeBench y GPQA-D: el modelo base reporta 88.5 en AIME24 y 83.3 en AIME25, superando a propuestas de 7B, 8B, 14B y hasta 32B en varias de estas metricas. Esta version GGUF permite acceder a esas capacidades con requisitos de hardware reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3 (Qwen3ForCausalLM) con 4.022 millones de parametros. El modelo esta disenado para razonamiento explicito mediante modo thinking, con etiquetas think gestionadas a traves del template ChatML. La ventana de contexto alcanza 262.144 tokens, lo que permite procesar documentos extensos y conversaciones multi-turno de gran longitud. El template de chat (4.040 caracteres) se ha copiado del modelo original y es compatible con la opcion --jinja de llama.cpp, incluyendo soporte de llamadas a herramientas mediante etiquetas XML `<tools>` y `<tool_call>`.

El entrenamiento del modelo base se ha realizado sobre los datasets Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob, orientados a Supervised Fine-Tuning de razonamiento. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni sobre el uso de tecnicas de RLHF o DPO. La cuantizacion GGUF se ha generado con llama.cpp mediante K-Quants estaticos, usando como corpus de calibracion bartowski_v6 (mezcla de chat multi-turno, llamadas a herramientas, cadenas de pensamiento matematicas y codigo), combinando Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parametros de muestreo por defecto del modelo original son temperature=1.0 y top_p=1.0.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Razonamiento explicito en modo thinking mediante etiquetas think.
- Razonamiento matematico avanzado y resolucion de problemas de competicion (AIME, GPQA).
- Generacion y resolucion de codigo, incluyendo tareas de programacion competitiva (LiveCodeBench).
- Soporte de llamadas a herramientas y function calling mediante etiquetas XML `<tools>` y `<tool_call>`.
- Gestion de conversaciones multi-turno con contexto largo (hasta 262.144 tokens).
- Compatibilidad con runtimes locales de inferencia: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con la API de endpoints de Hugging Face (tag endpoints_compatible).
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Asistencia en programacion competitiva: el modelo puede resolver problemas de algoritmos y matematicas discretas con razonamiento paso a paso gracias a su modo thinking y a su rendimiento en LiveCodeBench (69.3 en v5 y 67.5 en v6), lo que lo hace util en plataformas de entrenamiento o generacion de soluciones de referencia.
- Generacion de codigo en pipelines de CI/CD: al soportar tool calling y ejecutarse en llama.cpp u Ollama, puede integrarse en flujos de revision automatica, generacion de tests o sugerencias de parches dentro de entornos de desarrollo locales o contenedores ligeros.
- Tutoria matematica interactiva: con 262.144 tokens de contexto, puede mantener sesiones largas resolviendo problemas de algebra, calculo o probabilidad con cadenas de razonamiento explicitas, utiles en aplicaciones educativas con historial extenso.
- Agente local con function calling: el template ChatML con soporte de `<tools>` y `<tool_call>` permite construir agentes que invocan APIs locales o scripts en entornos de escritorio sin depender de servicios en la nube, aprovechando la ejecucion en Ollama o LM Studio.
- Analisis de documentos largos con razonamiento: la ventana de 262.144 tokens permite ingerir informes, articulos o bases de codigo completas y realizar preguntas de sintesis con razonamiento intermedio, en despliegues donde no se quiere enviar datos a terceros.
- Prototipado rapido de asistentes conversacionales: el formato ChatML y la compatibilidad con Open WebUI o Jan permiten montar un chatbot local en cuestion de minutos para pruebas internas, evaluacion de prompts o demos, con un modelo de 4B que cabe en GPU de consumo.
- Generacion de datos sinteticos de razonamiento: el modelo puede utilizarse para producir cadenas de pensamiento y soluciones etiquetadas en tareas de matematicas o programacion dentro de procesos de destilacion o ampliacion de datasets.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base Alibaba-Apsara/DASD-4B-Thinking antes de la cuantizacion, copiados de su model card:

| Modelo | Data | AIME24 | AIME25 | LiveCodeBench v5 | LiveCodeBench v6 | GPQA-D |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | No | - | 81,3 | - | 55,2 | 65,8 |
| Qwen3-14B | No | 79,3 | 70,4 | 63,5 | - | 64,0 |
| Qwen3-32B | No | 81,4 | 72,9 | 65,7 | - | 68,4 |
| DeepSeek-R1-0528-Qwen3-8B | No | 86,0 | 76,3 | 60,5 | - | 61,1 |
| GLM-Z1-32B-0414 | No | 80,8 | 63,6 | 59,1 | - | 66,1 |
| GLM-Z1-9B-0414 | No | 76,4 | 56,6 | 51,8 | - | 58,5 |
| Mistral3-3B | No | - | 72,1 | 54,8 | - | 53,4 |
| Mistral3-8B | No | - | 78,7 | 61,6 | - | 66,8 |
| AM-thinking-v1 | Si | 85,3 | 74,4 | 70,3 | - | - |
| POLARIS-4B-Preview | Si | 81,2 | 79,4 | - | - | - |
| OpenThoughts3-7B | Si | 69,0 | 53,3 | 51,7 | - | 53,7 |
| Pai-DistillQwen-ThoughtY-4B | Si | 76,7 | - | - | - | 56,1 |
| Pai-DistillQwen-ThoughtY-8B | Si | 76,7 | - | - | - | 62,1 |
| NVIDIA-OpenReasoning-Nemotron-7B | Si | 84,7 | 78,2 | 63,9 | - | 61,4 |
| NVIDIA-Nemotron-Ultra-253B | Si | 80,8 | 72,5 | 68,1 | - | 76,0 |
| DASD-4B-Thinking (original) | Si | 88,5 | 83,3 | 69,3 | 67,5 | 68,4 |

No se han publicado resultados de benchmarks específicos para las versiones cuantizadas GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 4,02B en K-Quants ocupa aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M (estimaciones por regla general; el tamano total del repo GGUF es de 9,0 GB con todas las variantes).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM puede ejecutar las variantes Q4_K_M y Q5_K_M con margen para la ventana de contexto; con 12-16 GB se puede usar Q6_K o Q8_0 y contextos mas largos.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y GPUs integradas con 8 GB compartidos para cuantizaciones bajas. En GPUs de 6 GB puede funcionar con Q4_K_M si se limita el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME24 | AIME25 | LiveCodeBench v5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| DASD-4B-Thinking (base) | 4,02B | 262.144 | 88,5 | 83,3 | 69,3 | Apache 2.0 | HF (original + GGUF) |
| Qwen3-4B-Thinking-2507 | 4B (aprox.) | no disponible | - | 81,3 | - | Apache 2.0 | HF |
| POLARIS-4B-Preview | 4B (aprox.) | no disponible | 81,2 | 79,4 | - | no disponible | HF |
| DeepSeek-R1-0528-Qwen3-8B | 8B (aprox.) | no disponible | 86,0 | 76,3 | 60,5 | no disponible | HF |
| NVIDIA-OpenReasoning-Nemotron-7B | 7B (aprox.) | no disponible | 84,7 | 78,2 | 63,9 | no disponible | HF |

El modelo destaca por superar a alternativas de mayor tamano en AIME24, AIME25 y LiveCodeBench v5, manteniendo el requisito de hardware en el rango de 4B y una licencia permisiva Apache 2.0. La principal ventaja practica de esta version GGUF es la disponibilidad en formatos optimizados para inferencia local en un solo archivo y con herramientas ampliamente extendidas.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha documentado informacion sobre sesgos especificos en la model card ni en los metadatos disponibles.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 4B con modo thinking, puede producir razonamientos plausibles pero incorrectos; no se ha evaluado la tasa de alucinacion en la informacion proporcionada.
- Limitaciones de contexto o idioma: aunque la ventana es de 262.144 tokens, los modelos de 4B suelen degradar su calidad en rangos muy altos de contexto; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Alibaba-Apsara/DASD-4B-Thinking al redistribuir.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision que puede afectar a tareas de razonamiento matematico de alta exigencia; se recomienda validar tareas criticas con Q6_K o Q8_0. El modelo requiere el template ChatML con modo thinking correctamente configurado (etiquetas think); una configuracion incorrecta puede degradar significativamente la calidad de las respuestas. Los resultados de benchmarks son del modelo base sin cuantizar y no se han medido para las variantes GGUF.
- Idiomas no disponibles en los metadatos: puede no estar optimizado para castellano u otros idiomas distintos del ingles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DASD-4B-Thinking-GGUF
- Repositorio de iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/DASD-4B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset Superior-Reasoning-SFT-gpt-oss-120b: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset Superior-Reasoning-SFT-gpt-oss-120b-Logprob: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking/resolve/main/assets/size_4b-performance-img.jpg
