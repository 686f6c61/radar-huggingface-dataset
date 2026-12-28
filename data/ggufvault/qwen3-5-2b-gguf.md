# ggufvault/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen3.5-2B, desarrollado originalmente por Alibaba Qwen y empaquetado por ggufvault con llama.cpp. Se trata de un modelo de generacion condicionada por imagen y texto (pipeline image-text-to-text) de aproximadamente 2,27 mil millones de parametros, pensado para ejecucion local en hardware modesto mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

El modelo resuelve el problema de desplegar un VLM (vision-language model) de gama media en equipos sin GPU de datacenter, ofreciendo cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) con modulo de proyeccion visual (mmproj) separado. Su relevancia actual radica en que combina capacidades de vision, conversacion multi-turno y tool calling en un tamano que cabe en GPU de consumo, con licencia Apache 2.0 y plantilla ChatML lista para razonamiento con etiquetas think.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con modulo de vision mmproj) |
| Parametros totales | 2,27B segun model card; 1.942.653.248 segun metadatos del Hub (pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj para vision; safetensors no disponible en este repo |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de imagen y texto. El repositorio incluye un modulo de proyeccion visual (mmproj) que acompana a los pesos cuantizados del modelo de lenguaje, y la plantilla Jinja2 incrustada en el GGUF contempla marcadores de vision y video (`vision_start`, `image_pad`, `video_pad`, `vision_end`) y un contador de imagenes por conversacion, lo que confirma soporte de imagenes y, a nivel de plantilla, de video.

En cuanto al entrenamiento, no se han publicado en la informacion disponible datos sobre volumen de tokens, composicion del dataset, ni uso de RLHF o DPO. La unica informacion de calibracion corresponde al proceso de cuantizacion realizado por ggufvault: corpus `bartowski_v6` (GGUFVault v6 Hybrid, combinacion de chat, tool y codigo), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Esta calibracion afecta a la fidelidad de las cuantizaciones, no al entrenamiento del modelo base.

## Capacidades

- Generacion condicionada por imagen y texto (pipeline image-text-to-text), con procesamiento de imagenes y de video a nivel de plantilla de chat.
- Conversacion multi-turno mediante plantilla ChatML (Qwen) con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Soporte de tool calling / function calling segun el formato documentado en la model card (`tools` JSON y etiquetas `tool_call`).
- Modo de razonamiento: la plantilla se presenta como "Thinking-Ready", lo que indica compatibilidad con etiquetas think.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python, lo que sugiere capacidad de generacion de codigo (sin benchmark publicado).
- Razonamiento matematico: el corpus de calibracion incluye GSM8K (sin benchmark publicado).
- Capacidades multilingues: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente con imagenes adjuntas: el modelo acepta mensajes con imagenes y texto en una conversacion multi-turno, por lo que puede atender consultas de usuarios que envian capturas o fotografias (por ejemplo, incidencias de producto) mediante Ollama o llama.cpp en infraestructura propia.
- Extraccion de informacion de documentos escaneados: al soportar image-text-to-text, puede recibir una imagen de factura o albaran y devolver campos estructurados; su tamano de 2,27B permite desplegarlo en una sola GPU de consumo.
- Asistentes de escritorio locales integrados en LM Studio, Jan u Open WebUI: la disponibilidad de cuantizaciones Q4_K_M y Q5_K_M permite ejecucion en portatiles con 8-16 GB de RAM/VRAM, sin envio de datos a terceros.
- Automatizacion con tool calling: la plantilla de chat define un formato explicito de `<tools>` y `tool_call`, adecuado para integrar el modelo en agentes que invocan funciones locales (ficheros, APIs internas) en pipelines de automatizacion.
- Clasificacion y moderacion de imagenes en entornos cerrados: mediante prompts de sistema y clasificaciones de texto generadas a partir de imagenes, desplegable en contenedores con llama.cpp y sin dependencias de la nube.
- Prototipado de asistentes de accesibilidad: descripcion de escenas o de contenido visual para usuarios, ejecutada localmente y con licencia Apache 2.0 que permite uso comercial y modificaciones.
- Evaluacion de tecnicas de razonamiento: la plantilla "Thinking-Ready" permite comparar respuestas con y sin trazas de razonamiento mediante el control de mensajes de sistema, usandolo como banco de pruebas de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se acompaña de tablas ni cifras (MMLU, HumanEval, GSM8K u otros) en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia orientativa basada en los 2,27B de parametros (no publicado por el autor), Q4_K_M ocuparia del orden de 1,5-2 GB de pesos, Q8_0 del orden de 2,5 GB, mas la memoria del proyecto visual (mmproj) y la cache KV, cuyo tamano depende de una longitud de contexto no documentada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada de forma explicita; el repositorio se presenta como apto para despliegue local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con plantilla Jinja2 compatible con `--jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GGUF (esta ficha) | 2,27B (model card); 1,94B (metadatos Hub) | no disponible | Si (image-text-to-text) | Apache 2.0 | Repo GGUF en Hugging Face; Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3.5-2B (base original) | 2,27B | no disponible | Si | Apache 2.0 | Repositorio original en safetensors (no disponible en la info de esta ficha) |
| ggufvault/Qwen3.5-2B-i1-GGUF | mismos pesos | no disponible | Si | Apache 2.0 | Variante iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Otros VLM de ~2B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de terceras familias (por ejemplo, modelos Llama, Gemma o Phi-Vision de tamano similar) no estan disponibles en la informacion proporcionada, por lo que no se compara su rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el modelo base es de terceros y los sesgos de los datos de entrenamiento originales no se detallan.
- Riesgo de alucinacion: propio de los modelos generativos; no se publica ningun informe de evaluacion de fiabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; no se debe asumir un contexto largo sin verificar la configuracion en el GGUF.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo es una redistribucion cuantizada de Qwen/Qwen3.5-2B y conviene conservar los avisos de licencia del repo original.
- Caveats de produccion: las cuantizaciones de 4 bits y 5 bits introducen degradacion respecto al modelo original, especialmente en tareas de vision y reasoning; la calibracion se realizo sobre un corpus de chat, tool y codigo, no especifico de vision.
- Diferencia de parametros: la model card indica 2,27B y los metadatos del Hub 1.942.653.248; la discrepancia no se explica en la informacion disponible.
- El despliegue con video solo esta documentado a nivel de plantilla de chat; no hay pruebas ni benchmarks de procesamiento de video.
- La etiqueta `eval-results` aparece en el repo, pero no acompanan datos; no utilizar el repo como fuente de metricas de rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Repositorio iQuant separado: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Linea upstream (base): https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
