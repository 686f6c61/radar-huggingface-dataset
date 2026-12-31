# ggufvault/gemma-4-E2B-i1-GGUF

## Resumen

Gemma 4 E2B i1-GGUF es una version cuantizada en formato GGUF del modelo multimodal google/gemma-4-E2B, publicada por el usuario ggufvault. El modelo base es un modelo de generacion de texto a partir de imagen y texto (`image-text-to-text`) de la familia Gemma 4 de Google, con arquitectura `Gemma4ForConditionalGeneration` y aproximadamente 5,12B parametros segun la model card (los metadatos del Hub reportan 4.647.450.147 parametros en los pesos). Esta cuantizacion esta pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que ofrece variantes de cuantizacion con calibracion iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) que comprimen el modelo a entre 3,80 y 4,03 GB, permitiendo ejecutarlo en GPU de consumo con unos 4,9 GB de VRAM. La licencia declarada es Apache 2.0. El repositorio tiene 11,8 GB y acumula 6.826 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 5,12B segun model card; 4.647.450.147 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de Ollama usa `num_ctx 8192`) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); K-quants estandar disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con soporte `mmproj` para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Gemma4ForConditionalGeneration`, un transformer multimodal capaz de procesar imagen y texto (`any-to-any` segun los tags del repositorio). La cuantizacion se realizo con llama.cpp usando calibracion iMatrix y el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y cadena de pensamiento). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parametros de calibracion `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset original ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La cuantizacion emplea proteccion de tensores (`sota_protect`) con el corpus de referencia `bartowski_v6` para preservar los tensores mas sensibles.

## Capacidades

- Generacion de texto multimodal: procesa entradas de imagen y texto (`image-text-to-text`, `any-to-any`).
- Razonamiento y matematicas: el corpus de calibracion incluye GSM8K, lo que sugiere soporte para razonamiento matematico.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python.
- Soporte de tool calling / function calling: la model card menciona `--jinja` para tool calling nativo en llama-server y el corpus incluye datos de tool calling.
- Soporte de agentes y razonamiento multi-paso: el corpus de calibracion incluye CoT (cadena de pensamiento).
- Capacidades multilingues: no disponible.
- Capacidad especial de vision: soporta `mmproj` para inferencia multimodal en llama.cpp (`llama-mtmd-cli`).
- Formato de prompt Gemma 4 Turn Format con tokens de parada `<turn|>` y `<eos>`.

## Casos de uso

- Asistente multimodal local: el modelo puede describir imagenes, responder preguntas sobre capturas o fotografias y mantener conversaciones multi-turno en local con llama.cpp o Ollama, gracias a su soporte `mmproj` y su tamano de ~4 GB que cabe en GPU de consumo.
- Atencion al cliente con vision: integrado via API OpenAI-compatible de llama-server, puede procesar imagenes enviadas por usuarios (capturas de error, productos) y responder con contexto conversacional.
- Generacion de codigo asistida: el modelo fue calibrado con datos de codigo e instrucciones Python y soporta tool calling nativo con `--jinja`, por lo que puede integrarse en asistentes de programacion o pipelines de revision.
- Automatizacion agentica ligera: el soporte de tool calling y CoT permite construir agentes que llamen a funciones externas y razonen en varios pasos, ejecutandose en una sola GPU de 6-8 GB.
- Procesamiento de documentos con OCR asistido: el modelo puede extraer informacion de imagenes de documentos y responder preguntas sobre ellas en un flujo local sin enviar datos a la nube.
- Prototipado rapido con Ollama o LM Studio: los ficheros GGUF se cargan directamente con `ollama create` o mediante la interfaz de LM Studio, lo que facilita pruebas de concepto y evaluacion local en portatiles o equipos de sobremesa.
- Analisis de imagenes en entornos aislados: al ser un modelo local con licencia Apache 2.0, es adecuado para entornos con requisitos de privacidad donde no se puede usar un servicio en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: ~4,9 GB para IQ4_NL e IQ4_XS, y ~4,6 GB para IQ3_M.
- Tamano de los pesos: 4,03 GB (IQ4_NL), 3,98 GB (IQ4_XS), 3,80 GB (IQ3_M).
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 2060 6GB, RTX 3060 12GB, RTX 4060 8GB, RTX 4090 24GB). No se recomienda en tarjetas de 4 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; en entornos profesionales, A100, H100 o similares para mayor throughput, aunque el modelo es pequeno y no los requiere.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (Modelfile), LM Studio, Jan, Open WebUI via API OpenAI-compatible, llama-swap.
- Latencia y throughput: no disponibles numericamente; la model card no reporta mediciones.
- Configuracion de ejemplo: `llama-mtmd-cli -hf ggufvault/gemma-4-E2B-i1-GGUF:IQ4_XS --mmproj-auto -ngl 99` y `llama-server ... -ngl 99 -c 8192 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-i1-GGUF (iMatrix) | 5,12B segun card | no disponible | Apache 2.0 | GGUF para llama.cpp/Ollama/LM Studio | Cuantizacion iMatrix con calibracion multi-dominio |
| ggufvault/gemma-4-E2B-GGUF (K-quants) | 5,12B (mismo base) | no disponible | Apache 2.0 | GGUF | Q8_0, Q6_K, Q5_K_M, Q4_K_M estandar |
| google/gemma-4-E2B (base) | 5,12B | no disponible | Apache 2.0 | Pesos originales, transformers | Modelo base sin cuantizar |

No se dispone de informacion sobre modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos generativos; no se reportan evaluaciones especificas de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto oficial no esta documentada; los idiomas soportados no estan disponibles. El ejemplo de Ollama configura `num_ctx 8192`, pero esto es una configuracion de ejemplo, no la ventana maxima del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, segun la licencia declarada.
- Caveats para produccion: las cuantizaciones de 3 y 4 bits pueden degradar el rendimiento respecto al modelo base; la cuantizacion IQ3_M es la mas agresiva (~3,66 bpw) y puede afectar la precision en tareas complejas. El formato GGUF con `mmproj` requiere runtime compatible (llama.cpp reciente, Ollama o LM Studio actualizado).
- El repositorio tiene un total de 11,8 GB porque alberga multiples variantes; descargar solo el fichero deseado.
- El modelo base y esta cuantizacion son contribuciones de terceros sobre el modelo de Google; no se documentan resultados de benchmarks que validen la calidad de las cuantizaciones frente al original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
