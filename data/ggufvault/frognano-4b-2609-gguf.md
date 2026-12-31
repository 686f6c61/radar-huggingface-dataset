# ggufvault/FrogNano-4B-2609-GGUF

## Resumen

FrogNano-4B-2609-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal microsoft/FrogNano-4B-2609, publicada por el usuario ggufvault el 28 de diciembre de 2026. Se trata de un modelo de 4,66 mil millones de parametros (4.326.350.848 segun los metadatos del Hub) con arquitectura Qwen3_5ForConditionalGeneration, orientado a tareas de image-text-to-text, es decir, comprension conjunta de imagen y texto con generacion de respuestas conversacionales.

El modelo resuelve el problema de desplegar localmente un modelo multimodal de tamano contenido sin necesidad de GPU de gran formato, ofreciendo conversiones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp y compatibles con Ollama, LM Studio, Jan, Open WebUI y la propia libreria llama.cpp. La relevancia inmediata reside en que permite inferencia multimodal en hardware de consumo con un peso de repositorio de 10,4 GB y licencia Apache 2.0, lo que facilita su adopcion tanto en entornos de investigacion como en productos comerciales.

El repositorio incluye la plantilla de chat ChatML heredada del modelo base, con soporte declarado para tool calling y una variante separada de cuantizaciones ponderadas del tipo iMatrix (IQ4_NL, IQ4_XS, IQ3_M) publicada en otro repositorio del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, familia Qwen3.5) |
| Parametros totales | 4,66 B (4.326.350.848 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos mmproj para el componente de vision) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, una variante multimodal de la familia Qwen3.5 que combina un backbone de lenguaje con un componente de vision, tal como evidencian la pipeline image-text-to-text, el tag mmproj y los tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) presentes en la plantilla Jinja2 incrustada en el GGUF. La plantilla admite tambien contenido de tipo video mediante `<|video_pad|>`, aunque no se detalla si el modelo base fue entrenado especificamente para video o solo lo soporta a nivel de plantilla.

Esta ficha corresponde a la cuantizacion, no al entrenamiento del modelo base: no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones tecnicas del entrenamiento original. Lo que si se documenta es el corpus de calibracion empleado para generar los K-Quants: GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), formado por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de preservar calidad en conversacion multiturno, function calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con plantilla lista para modo thinking (etiquetas think) heredada del modelo base.
- Comprension de imagenes y respuesta en texto (image-text-to-text) mediante el componente de vision empaquetado en archivos mmproj.
- Soporte de video a nivel de plantilla de chat, con marcadores especificos para contenido de video.
- Tool calling y function calling estructurado segun el formato `<tool_call>` con parametros `<function=...>` y `<parameter=...>`.
- Razonamiento paso a paso y resolucion de problemas matematicos, reforzado por la inclusion de gsm8k en el corpus de calibracion.
- Generacion de codigo y asistencia de programacion, con instrucciones de Python incluidas en la calibracion.
- Ejecucion local en multiples runtimes: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de `--jinja` para la plantilla embebida.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente con imagenes adjuntas: el modelo permite conversaciones multiturno donde el usuario envia una captura de pantalla, una foto de un producto o un recibo y el asistente responde en texto, con la ventaja de ejecutarse en local sin exponer datos a terceros.
- Accesibilidad y descripcion automatica de imagenes: generacion de alt-text y descripciones detalladas para catalogos, redes sociales o documentos internos, desplegable sobre llama.cpp en un servidor modesto.
- Extraccion de informacion de documentos escaneados: lectura de facturas, formularios o etiquetas en combinacion con tool calling para volcar los campos extraidos en JSON estructurado y encadenarlos a un backend.
- Asistentes de codigo con soporte visual: revision de capturas de errores, diagramas de arquitectura o interfaces de usuario para diagnosticar problemas y proponer parches, aprovechando la calibracion en codigo Python.
- Agentes locales con function calling: construccion de flujos multi-paso en los que el modelo invoca herramientas del sistema (busqueda, bases de datos, APIs internas) usando el formato de tool calls de la plantilla Qwen.
- Prototipado e investigacion multimodal sin GPU profesional: evaluacion rapida de modelos vision-lenguaje en portatiles o estaciones con GPU de consumo, gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Clasificacion y moderacion de contenido visual: analisis de imagenes con instrucciones textuales para etiquetar contenido sensible en pipelines internos, con la garantia de licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el tag eval-results y menciona la calibracion con gsm8k y python_code_instructions, pero no se aportan puntuaciones numericas para MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia (4,66 B de parametros mas el proyector de vision, cifras aproximadas): Q8_0 en torno a 5-6 GB; Q6_K en torno a 4-5 GB; Q5_K_M en torno a 3,5-4,5 GB; Q4_K_M en torno a 3-3,5 GB. Hay que sumar el archivo mmproj correspondiente y el espacio de contexto (KV cache).
- GPU recomendadas para produccion: A100 40/80 GB, H100 o L40S para despliegues concurrentes de alto rendimiento con vLLM u otros servidores de inferencia.
- GPU de consumo: cabe con holgura en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4060 Ti (16 GB), RTX 3060 (12 GB) y, en Q4_K_M con contexto moderado, en tarjetas de 8 GB como RTX 4060.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers con los archivos GGUF; el modelo base tambien esta disponible para servidores tipo TGI o vLLM en formato original.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrogNano-4B-2609-GGUF (esta ficha) | 4,66 B | no disponible | Si (imagen/video en plantilla) | Apache 2.0 | GGUF en HF (K-Quants e iMatrix) |
| microsoft/FrogNano-4B-2609 (base) | 4,66 B | no disponible | Si | Apache 2.0 | Pesos originales en HF |
| ggufvault/FrogNano-4B-2609-i1-GGUF | 4,66 B | no disponible | Si | Apache 2.0 | GGUF con cuantizaciones iMatrix ponderadas |
| Otras cuantizaciones GGUF de modelos Qwen3.5 de ~4B | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a otros modelos no puede verificarse con datos de la informacion disponible.
- La longitud de contexto no esta indicada; conviene consultar la model card del modelo base antes de disenar flujos con contextos largos.
- No se detallan los idiomas soportados; el modelo base puede estar orientado principalmente al ingles y al chino, pero esta ficha no puede confirmarlo.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripciones de imagenes ambiguas o en tool calling con argumentos mal formados.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente a los pesos originales; en tareas de vision fina o codigo puede ser preferible Q6_K u Q8_0.
- El soporte de video aparece solo en la plantilla de chat; no hay evidencia en la informacion disponible de entrenamiento especifico para video.
- La licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero al tratarse de una cuantizacion de terceros conviene verificar la procedencia de los pesos base.
- El repo pesa 10,4 GB porque incluye todas las variantes de cuantizacion y los archivos mmproj; al descargar hay que seleccionar los archivos concretos que se vayan a usar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/FrogNano-4B-2609-GGUF
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/FrogNano-4B-2609-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: calibration_datav5.txt (referenciado en la model card)
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
