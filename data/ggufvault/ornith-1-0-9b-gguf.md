# ggufvault/Ornith-1.0-9B-GGUF

## Resumen

Ornith-1.0-9B-GGUF es la edicion cuantizada en formato GGUF del modelo multimodal Ornith-1.0-9B, desarrollado por ornith-ai y cuantizado por el repositorio ggufvault. El modelo base es un modelo de vision-lenguaje de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration, pensado para generacion de texto e interaccion conversacional con entrada de imagenes, y esta distribuido bajo licencia MIT.

La relevancia practica de esta ficha no esta en el modelo original, sino en su empaquetado para inferencia local. ggufvault ofrece cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto a un proyector multimodal (`mmproj`), lo que permite ejecutar el modelo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de infraestructura de servidor. El repositorio ocupa 32,0 GB e incluye una plantilla de chat ChatML con soporte de "thinking" y de tool calling.

El modelo declara aproximadamente 8,95 mil millones de parametros completos segun los metadatos del Hub, si bien la model card del cuantizador indica de forma inconsistente "1M" en su insignia de parametros. Con una licencia permisiva MIT y variantes de 4 a 8 bits, es una opcion candidata para prototipado local de aplicaciones multimodal y para despliegues en GPU de consumo, siempre que se valide su calidad frente a alternativas del mismo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | ~8.953.803.264 (metadatos del Hub); la model card indica "1M" de forma inconsistente |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estatico); quants ponderados IQ4_NL, IQ4_XS, IQ3_M en repositorio separado `ggufvault/Ornith-1.0-9B-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) con `mmproj` para vision; el modelo base proporciona safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, una familia de transformers condicionales multimodal orientada a image-text-to-text. La plantilla Jinja2 incrustada en el GGUF confirma soporte de contenido mixto: mensajes con texto, imagenes y video, con tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`. La plantilla de chat es ChatML de 7.593 caracteres, pensada para uso con `--jinja` en llama.cpp, con tokens de parada `<|im_end|>` y `<|im_start|>`, y con un modo de razonamiento ("Thinking-Ready") que emplea etiquetas think.

Sobre el entrenamiento del modelo base no hay informacion en la documentacion disponible: se desconocen el volumen de tokens, la composicion del dataset y si hubo entrenamiento por preferencias o refuerzo. Lo unico documentado es el proceso de cuantizacion: corpus de calibracion `bartowski_v6` (combinacion hibrida de chat, tool calling, codigo y chain-of-thought) formado por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512`, lo que suma aproximadamente 20.480 tokens de calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Entrada multimodal: imagenes (y potencialmente video segun la plantilla), con proyector visual `mmproj`.
- Tool calling / function calling nativo en la plantilla, con formato `<tool_call>` y `<function=...>` con parametros.
- Modo de razonamiento ("thinking") en la plantilla de chat.
- Capacidades de codigo y matematicas inferidas por la composicion del corpus de calibracion (cadena de pensamiento, instrucciones de codigo Python, GSM8K), no por datos de evaluacion.
- Idiomas soportados: no disponible.
- Capacidad de agentes y razonamiento multi-paso: no documentada explicitamente; el soporte de tool calling es el unico indicio.

## Casos de uso

- Asistente conversacional local con imagenes: el modelo procesa entradas texto-imagen mediante `mmproj` y responde en formato ChatML, ejecutable en LM Studio o Ollama sin servidor.
- Clasificacion y descripcion de imagenes en lote: aprovechando la variante Q4_K_M (menor huella) para generar etiquetas o descripciones sobre conjuntos de capturas y documentos escaneados.
- Integracion en agentes con herramientas: la plantilla define un formato `<tool_call>` explicito, lo que permite conectar llamadas a funciones (busqueda, calculo, APIs) desde runners compatibles con llama.cpp y `--jinja`.
- Prototipado de aplicaciones RAG multimodal: descripcion de imagenes o tablas extraidas de documentos y combinacion con texto en un flujo local.
- Suplantacion o evaluacion de modelos base: al ser un cuantizado, sirve para comparar degradacion Q8_0 frente a Q4_K_M en tareas de codigo y matematicas antes de desplegar.
- Herramientas de asistencia a desarrolladores con soporte de codigo: inferencia local en estaciones de trabajo con una GPU de gama alta de consumo, integrada en IDE o pipelines mediante la API de Ollama/OpenAI-compatible.
- Evaluacion de modelos en entornos sin red: despliegue en equipos aislados gracias a la licencia MIT y al formato GGUF, sin dependencias cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se han proporcionado tablas con valores de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada (según cuantizacion, para ~8,95 B de parametros): Q8_0 alrededor de 9-10 GB; Q6_K en torno a 7-8 GB; Q5_K_M en torno a 6,5-7 GB; Q4_K_M en torno a 5,5-6 GB. Debe anadirse el coste del proyector multimodal `mmproj` (no cuantificado en los datos disponibles) y el de la cache KV, cuya longitud de contexto no se conoce.
- GPUs recomendadas: A100 o H100 para servir en produccion con contextos largos; RTX 4090 (24 GB) o RTX 5090 para Q8_0 con holgura; RTX 4080/3090 (16-24 GB) para Q6_K y Q5_K_M.
- GPU de consumo: cabe en RTX 4090, 4080, 3090 y tarjetas de 16 GB en Q4_K_M; en 12 GB puede entrar Q4_K_M ajustado de contexto; en 8 GB, el Q4_K_M completo es dificil salvo con offload a CPU.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan y Open WebUI, todos ellos indicados en la model card. vLLM y TGI no constan como soportados para este artefacto GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento para establecer comparativas cuantitativas. Se ofrece la comparativa estructural frente a alternativas de rango similar.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Ornith-1.0-9B-GGUF | ~8,95 B | no disponible | MIT | GGUF + mmproj | no disponible |
| Modelo base ornith-ai/Ornith-1.0-9B | ~8,95 B | no disponible | MIT | safetensors | no disponible |
| Qwen2.5-VL-7B | ~7,6 B | 32.768 | Apache 2.0 | safetensors / GGUF | no comparado |
| InternVL 2.5 8B | ~8 B | 32.768 | Apache 2.0 (variantes) | safetensors / GGUF | no comparado |

## Limitaciones y advertencias

- No hay datos de evaluacion publicados en el repositorio, por lo que el rendimiento real en tareas de vision, codigo o matematicas no puede verificarse antes de desplegar.
- Los metadatos de parametros se contradicen: el Hub reporta ~8,95 B y la model card muestra una insignia de "1M". Debe verificarse el tamano real antes de dimensionar hardware.
- No constan los idiomas soportados ni la longitud de contexto; ambos limitan el diseno de productos multilingues y de contexto largo.
- Riesgo de alucinacion inherente a los modelos generativos de 9 B, agravado en las cuantizaciones de 4 y 5 bits por la perdida de precision fruto de la calibracion.
- La cuantizacion puede degradar capacidades sensibles, en especial tool calling, cadena de pensamiento y reconocimiento de texto en imagenes; conviene evaluar Q4_K_M frente a Q8_0 antes de usar en produccion.
- Aunque la licencia MIT es permisiva para uso comercial, debe revisarse la licencia del modelo base y cualquier documento de terminos asociado a los datos de entrenamiento no publicado.
- El proyector multimodal `mmproj` es necesario para las capacidades de vision y no se ha detallado su formato ni su precision.
- La compatibilidad con runners queda limitada a los ecosistemas de llama.cpp y afines; no se documenta soporte para vLLM ni TGI.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
