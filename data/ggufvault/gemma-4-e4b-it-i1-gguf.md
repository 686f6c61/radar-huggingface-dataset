# ggufvault/gemma-4-E4B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por el usuario ggufvault a partir del modelo base `google/gemma-4-E4B-it`, un modelo multimodal de Google capaz de procesar texto e imagen (pipeline `image-text-to-text`). La cuantizacion se ha realizado con llama.cpp mediante el metodo iMatrix, con perfiles concretos `IQ4_NL`, `IQ4_XS` e `IQ3_M`, y con proyector multimodal (`mmproj`) para conservar la capacidad de vision.

El modelo base pertenece a la familia Gemma 4 y se distribuye bajo licencia Apache 2.0, con aproximadamente 7.518 millones de parametros segun los metadatos del Hub (la model card del cuantizador indica 8.00B). Su relevancia practica radica en que permite ejecutar localmente un modelo multimodal de ~8B en GPUs de consumo mediante llama.cpp, Ollama, LM Studio o Jan, manteniendo el formato de chat Gemma 4 Turn Format y soporte de tool calling.

El repositorio ocupa 17,5 GB e incluye plantilla Jinja2 embebida en los metadatos del GGUF, lista para `--jinja`. No se dispone de informacion sobre el contexto maximo, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 7.518.069.290 (metadatos Hub); la model card indica 8.00B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es `Gemma4ForConditionalGeneration`, una arquitectura transformer multimodal de la familia Gemma 4 de Google, con capacidad `image-text-to-text` y `any-to-any` segun los tags. El cuantizador no documenta detalles sobre el entrenamiento del modelo original (datos, tokens, RLHF/DPO), por lo que esa informacion no esta disponible en este repositorio.

La aportacion tecnica del repositorio es la cuantizacion iMatrix con proteccion de tensores (`sota_protect`, corpus de referencia `bartowski_v6`). El corpus de calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion), orientado a chat multi-turno, tool calling, razonamiento matematico y codigo. Se incluye el proyector multimodal `mmproj` para mantener la vision en llama.cpp. La plantilla de chat Gemma 4 Turn Format (18.566 caracteres) esta embebida en `tokenizer.chat_template`, con tokens EOS `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Gemma 4 Turn Format.
- Procesamiento de imagen y texto (`image-text-to-text`, `any-to-any`) mediante el proyector `mmproj`.
- Tool calling / function calling, con plantilla Jinja2 que formatea parametros de herramientas y bucles de llamadas.
- Razonamiento de tipo chain-of-thought (la plantilla menciona ordenacion de contenido de "thinking"; etiquetas think gestionadas por la plantilla).
- Generacion de codigo y resolucion de problemas matematicos (corpus de calibracion incluye GSM8K y codigo Python).
- Compatibilidad con endpoints y ecosistema llama.cpp (Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local con imagenes: el modelo puede recibir una captura o foto junto a una pregunta y responder en local mediante llama.cpp con `mmproj`, util para prototipos sin enviar datos a la nube.
- Atencion al cliente automatizada en intranet: con el formato de turnos Gemma 4 y tool calling, se puede integrar en un backend que consulte APIs internas (pedidos, tickets) sin exponer datos fuera de la organizacion.
- Generacion de codigo asistida en IDE: la cuantizacion IQ4_NL/IQ4_XS reduce el peso para ejecutarse en una GPU de consumo, permitiendo autocompletado y explicacion de codigo local con el corpus de calibracion orientado a Python.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando vision y texto en un pipeline local.
- Razonamiento matematico asistido: el modelo se calibro con GSM8K, por lo que es adecuado para resolver problemas aritmeticos paso a paso en herramientas educativas o de validacion.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes IQ3_M e IQ4_XS permiten inferencia en CPU con llama.cpp u Ollama para pruebas y demos.
- Agentes multi-paso: con tool calling y plantilla Jinja2 (`--jinja`), se puede usar como cerebro de agentes que encadenan llamadas a funciones en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el tag `eval-results`, pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K, etc.) en la model card ni en los metadatos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de ~7,5-8B en GGUF, IQ4_NL/IQ4_XS suelen ocupar del orden de 4-5 GB y IQ3_M algo menos, mas el proyector `mmproj` para vision.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: las cuantizaciones IQ4/IQ3 estan pensadas para caber en GPUs de consumo, aunque el repositorio no detalla modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos. Como referencia estructural, el propio autor publica una variante con K-Quants estandar (`ggufvault/gemma-4-E4B-it-GGUF`) y el modelo base es `google/gemma-4-E4B-it`, pero no se aportan metricas comparativas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion no cuantificado; al ser una cuantizacion agresiva (IQ3_M, IQ4_XS), puede degradar la precision respecto al modelo original en tareas de razonamiento y codigo.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar comportamiento multilenguaje.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base `google/gemma-4-E4B-it` y de Gemma 4.
- El repositorio ocupa 17,5 GB por incluir multiples variantes; descargar solo el archivo GGUF y el `mmproj` necesarios.
- La cuantizacion iMatrix depende de llama.cpp reciente; versiones antiguas pueden no soportar los tipos IQ.
- La plantilla de chat requiere `--jinja` para tool calling correcto; sin ella, el formato de herramientas puede fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E4B
- Variante K-Quants: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
