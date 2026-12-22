# ggufvault/OmniCoder-9B-GGUF

## Resumen
OmniCoder-9B-GGUF es la version cuantizada en formato GGUF del modelo Tesslate/OmniCoder-9B, un modelo multimodal de tipo image-text-to-text de 9.410 millones de parametros (8.953.803.264 en los metadatos del Hub) basado en la arquitectura Qwen3_5ForConditionalGeneration y derivado a su vez de Qwen/Qwen3.5-9B. Lo publica el usuario ggufvault, que aplica cuantizacion estatica con llama.cpp y genera tambien los ficheros mmproj necesarios para el procesamiento de imagen.

El modelo esta orientado a tareas de codigo y uso como agente, con soporte de tool calling mediante plantilla ChatML compatible con el modo de razonamiento (etiquetas think) de la familia Qwen. Su relevancia practica reside en que permite desplegar localmente un modelo multimodal de ~9B con cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin depender de infraestructura en la nube.

La licencia es Apache 2.0 y el unico idioma declarado es ingles. El repositorio ocupa 32,0 GB e incluye los distintos niveles de cuantizacion, lo que facilita elegir el equilibrio entre calidad y huella de memoria segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal capaz de procesar entradas de texto e imagen (pipeline image-text-to-text). La model card incluye una plantilla Jinja2 que gestiona contenido con imagenes y videos mediante tokens especiales de vision, lo que confirma el soporte de entrada visual ademas de texto. El modelo base Tesslate/OmniCoder-9B se presenta como un modelo afinado con SFT sobre Qwen/Qwen3.5-9B, orientado a codigo y agentes.

La cuantizacion se realizo con llama.cpp usando cuantizaciones estaticas K-quants. El corpus de calibracion es "bartowski_v6" (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multi-turno, function/tool calling, razonamiento matematico chain-of-thought y fragmentos de codigo. Los parametros de calibracion indicados son --chunks 40 y --chunk 512, aproximadamente 20.480 tokens. No se detallan en la informacion disponible el numero total de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) heredado de la familia Qwen.
- Generacion y asistencia de codigo, con enfasis en tareas de programacion (el corpus de calibracion incluye instrucciones de codigo Python).
- Razonamiento matematico, con datos de calibracion procedentes de GSM8K y benchmarks AIME 2025 reportados por el modelo base.
- Capacidad multimodal image-text-to-text: procesa imagenes (y videos segun la plantilla Jinja2) junto con texto.
- Soporte de tool calling / function calling mediante el formato <tool_call> con argumentos JSON y seccion <tools> en el mensaje de sistema.
- Uso como agente y razonamiento multi-paso, con plantilla ChatML "Thinking-Ready".
- Capacidades multilingues limitadas al ingles segun el campo language.
- Compatibilidad con endpoints (tag endpoints_compatible) y modo conversacional.

## Casos de uso
- Asistente de codigo en local: el modelo puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletar, explicar y refactorizar codigo sin enviar datos a la nube, gracias a su cuantizacion Q4_K_M/Q5_K_M ejecutable en GPU de consumo.
- Agente con tool calling: usando la plantilla ChatML con seccion <tools>, el modelo puede decidir que funcion invocar y emitir llamadas <tool_call> en JSON, adecuado para pipelines de automatizacion que consultan APIs o ejecutan comandos.
- Razonamiento matematico asistido: los datos de AIME 2025 del modelo base (pass@1 de 83,8) indican capacidad para resolver problemas matematicos paso a paso, util en tutoria o validacion de calculos.
- Analisis de imagenes tecnicas: al ser image-text-to-text con mmproj, puede describir capturas de pantalla, diagramas o errores visuales en flujos de soporte tecnico.
- Chat multi-turno de atencion al cliente tecnica: la plantilla soporta conversaciones con historial y system prompt, apto para asistentes de soporte en ingles.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M permiten ejecucion en CPU con llama.cpp u Ollama para prototipado y pruebas de agentes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece varios niveles (Q8_0 a Q4_K_M) para medir el impacto de la cuantizacion en calidad antes de fijar una version de produccion.

## Benchmarks y rendimiento
La model card recoge los benchmarks reportados por el modelo base Tesslate/OmniCoder-9B:

| Benchmark | Resultado |
|---|---|
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (pass@3) | 86,4 |
| AIME 2025 (pass@1) | 83,8 |
| AIME 2025 (Pass Rate) | 28,1 |

No se han publicado en la informacion disponible resultados de benchmarks propios de las cuantizaciones GGUF (MMLU, HumanEval, GSM8K u otros) ni comparativas medidas del impacto de cada nivel de cuantizacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de ~9,4B en Q4_K_M suele requerir del orden de 5-6 GB de memoria para los pesos, y en Q8_0 del orden de 9-10 GB, mas el overhead del contexto y del proyector multimodal (mmproj).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabria en GPU de consumo con 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070) en cuantizaciones Q4_K_M/Q5_K_M, y en GPU de datacenter (A100, H100) para Q8_0 con contextos largos.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q5_K_M segun la VRAM disponible; no se confirma el minimo exacto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; tambien transformers (library_name: transformers) y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniCoder-9B-GGUF (este) | 9,41B | no disponible | Si (image-text-to-text) | apache-2.0 | GGUF en Hugging Face |
| Tesslate/OmniCoder-9B | 9,41B | no disponible | Si | apache-2.0 | Pesos originales en Hugging Face |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| ggufvault/OmniCoder-9B-i1-GGUF | 9,41B | no disponible | Si | apache-2.0 | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento ni de contexto de las alternativas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias
- Idioma: solo se declara ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de codigo y agentes, conviene validar las llamadas a herramientas y el codigo generado antes de ejecutarlo.
- Contexto: la longitud de contexto no se indica en la ficha, lo que impide planificar cargas con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de calibracion.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M pueden degradar la calidad frente a Q8_0; no hay benchmarks publicados que midan esa perdida.
- Multimodalidad: la plantilla rechaza imagenes o videos en mensajes de sistema; el soporte de video depende del runtime (llama.cpp/Ollama) y no esta confirmado en la informacion disponible.
- Produccion: no hay datos de latencia, throughput ni estabilidad publicados para estas cuantizaciones.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
