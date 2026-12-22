# ggufvault/s2-pro-i1-GGUF

## Resumen

s2-pro-i1-GGUF es la version cuantizada en formato GGUF del modelo fishaudio/s2-pro, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto y sintesis de voz (text-to-speech) de aproximadamente 4.000 millones de parametros, construido sobre la arquitectura fish_qwen3_omni, que combina el backbone de la familia Qwen3 con modulos orientados a audio. El modelo base lo desarrolla Fish Audio, empresa especializada en modelos de voz, y esta pensado para tareas conversacionales, instrucciones y generacion de habla.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) calibradas con iMatrix, lo que permite ejecutar un modelo multimodal de 4.000 millones de parametros en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, sin depender de GPU de datacenter. El repositorio ocupa 7,0 GB e incluye plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con tool calling.

El modelo soporta ocho idiomas (chino, ingles, japones, coreano, espanol, portugues, arabe y ruso) y esta etiquetado como instruction-following y conversational. Su licencia es "other", por lo que las condiciones de uso comercial deben consultarse en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fish_qwen3_omni (transformer con modulos de audio/voz) |
| Parametros totales | 4.032.298.496 (metadatos del Hub); la model card indica 4,56B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (calibracion iMatrix); las K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en ggufvault/s2-pro-GGUF |
| Idiomas soportados | zh, en, ja, ko, es, pt, ar, ru |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors via transformers |
| Plantilla de chat | ChatML (Qwen / thinking-ready), con soporte de tools |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 7,0 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es fish_qwen3_omni, una variante de la familia Qwen3 adaptada por Fish Audio para tareas de voz y texto. El modelo emplea una plantilla de chat ChatML con soporte de modo de razonamiento (etiquetas think) y de llamadas a herramientas mediante bloques `<tool_call>` en XML, integrados en la plantilla Jinja2 embebida en el GGUF. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni sobre el corpus de preentrenamiento del modelo base.

En cuanto al proceso de cuantizacion, ggufvault aplica cuantizaciones no lineales IQ con proteccion de tensores de salida y embeddings en Q8_0, bajo un perfil denominado sota_protect. La calibracion se realiza con el corpus bartowski_v6 (mezcla hibrida de chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parametros de calibracion son `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. No se indica si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional e instrucciones en ocho idiomas.
- Sintesis de voz (text-to-speech) heredada del modelo base fishaudio/s2-pro, segun las etiquetas del repositorio.
- Modo de razonamiento con etiquetas think, soportado por la plantilla ChatML.
- Tool calling y function calling mediante bloques `<tool_call>` en XML con argumentos JSON.
- Razonamiento multi-paso con tool responses, segun la plantilla Jinja2 embebida.
- Capacidad multilingue: chino, ingles, japones, coreano, espanol, portugues, arabe y ruso.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistentes de voz locales: el modelo puede generar respuestas textuales y audio en un mismo pipeline, integrandose en aplicaciones de asistente personal que corren en un portatil con GPU de consumo gracias a las cuantizaciones IQ4.
- Atencion al cliente multilingue: con soporte para ocho idiomas y plantilla ChatML con tool calling, puede gestionar conversaciones multi-turno y consultar APIs externas (pedidos, tickets) mediante function calling.
- Agentes conversacionales con herramientas: la plantilla incluye manejo de `<tool_call>` y `<tool_response>`, lo que permite construir agentes que encadenan varias llamadas a funciones en una misma conversacion.
- Generacion de codigo asistida: la calibracion incluye instrucciones de codigo Python (python_code_instructions_18k_alpaca) y el modelo soporta tool calling, por lo que es utilizable en asistentes de programacion locales.
- Razonamiento matematico con modo think: la calibracion con GSM8K y la plantilla thinking-ready permiten usar el modelo para resolver problemas paso a paso en entornos sin conexion.
- Prototipado de TTS en investigacion: al derivar de fishaudio/s2-pro, sirve para experimentar con sintesis de voz multilingue en local sin depender de servicios en la nube.
- Despliegue en entornos con privacidad estricta: al ejecutarse via llama.cpp u Ollama, los datos no salen de la maquina, lo que encaja en escenarios sanitarios, legales o industriales con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el proceso de calibracion (corpus bartowski_v6, 40 chunks de 512 tokens) y no incluye metricas de calidad (MMLU, HumanEval, GSM8K, WER de TTS, etc.) ni comparaciones frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: con IQ4_NL o IQ4_XS, alrededor de 2,5-3 GB de pesos mas overhead de contexto; con IQ3_M, en torno a 2-2,5 GB. El repositorio completo ocupa 7,0 GB porque incluye varias cuantizaciones.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente para IQ4; RTX 3060, RTX 4060, RTX 4070 o superiores ofrecen margen para contextos largos. En datacenter, A100, H100 o L40S permiten mayor throughput y batching.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, etc.) usando IQ3_M o IQ4_XS; en CPU tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/s2-pro-i1-GGUF | ~4,0B (4,56B segun card) | no disponible | other | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix de fishaudio/s2-pro |
| ggufvault/s2-pro-GGUF | ~4,0B | no disponible | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticas del mismo modelo base |
| fishaudio/s2-pro | ~4,0B | no disponible | other | safetensors | Modelo base original, multimodal texto/voz |
| Qwen3 4B (referencia de familia) | ~4B | no disponible en esta ficha | no disponible | safetensors / GGUF | Backbone de la familia Qwen3; no es equivalente funcional por los modulos de audio |

La comparativa se limita a variantes del mismo modelo base y a la familia Qwen3 como referencia arquitectonica; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas de uso comercial no se detallan en la model card y deben verificarse en fishaudio/s2-pro antes de desplegar en produccion.
- Riesgo de alucinacion: como todo modelo generativo de ~4B, puede producir contenido incorrecto, especialmente en tareas de razonamiento o codigo; se recomienda validacion humana o verificacion con herramientas.
- La cuantizacion IQ3_M introduce perdida adicional de precision frente a IQ4; para tareas sensibles conviene usar IQ4_NL o IQ4_XS, o las K-quants del repositorio hermano.
- No se han publicado benchmarks del modelo base ni de las cuantizaciones, por lo que no hay evidencia cuantitativa de calidad ni de degradacion por cuantizacion.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones muy largas sin pruebas propias.
- El soporte de TTS heredado del modelo base no esta documentado en detalle en esta ficha (no se indica como invocar la salida de audio desde GGUF); es posible que las cuantizaciones GGUF solo cubran la parte de texto.
- Sesgos: no se documentan sesgos conocidos; al entrenarse con corpus multilingues diversos, es esperable sesgo cultural y linguistico no cuantificado.
- El modelo se publica bajo el usuario ggufvault, no bajo Fish Audio; la trazabilidad de la cuantizacion depende de la reputacion del publicador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/s2-pro-i1-GGUF
- Repositorio de K-quants estaticas: https://huggingface.co/ggufvault/s2-pro-GGUF
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibracion bartowski: https://huggingface.co/bartowski
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
