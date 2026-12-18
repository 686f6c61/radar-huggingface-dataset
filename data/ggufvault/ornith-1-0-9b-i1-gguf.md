# ggufvault/Ornith-1.0-9B-i1-GGUF

## Resumen

Ornith-1.0-9B-i1-GGUF es una cuantizacion en formato GGUF del modelo multimodal Ornith-1.0-9B, desarrollado originalmente por ornith-ai y convertida por el usuario ggufvault. El modelo base es un modelo de generacion de texto e imagen (pipeline image-text-to-text) de aproximadamente 8.950 millones de parametros, orientado a tareas conversacionales, razonamiento, codigo y comprension visual. Esta version i1-GGUF emplea cuantizacion con matrices de importancia (iMatrix) en perfiles IQ4_NL e IQ4_XS, pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de casi 9B parametros en hardware de consumo con cuantizaciones de 4 bits, manteniendo un formato de chat compatible con Qwen (ChatML) y soporte de tool calling. El repositorio incluye ademas el archivo mmproj necesario para la parte de vision y una plantilla Jinja2 embebida en el tokenizer que gestiona imagenes y videos.

La licencia MIT del modelo base facilita su uso comercial, aunque conviene verificar las condiciones del modelo original. El repositorio tiene 785 descargas y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix GGUF); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje para tareas image-text-to-text. La plantilla de chat embebida en el GGUF gestiona mensajes de sistema, usuario y asistente, asi como contenido multimodal con marcadores especificos de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`). El formato de prompt es ChatML compatible con Qwen, con tokens de parada `<|im_end|>` y `<|im_start|>`, y admite modo thinking.

La cuantizacion i1-GGUF se genero con llama.cpp usando matrices de importancia (iMatrix) y un corpus de calibracion estratificado denominado bartowski_v6, que combina Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python Code Instructions. Se aplico un perfil de proteccion de tensores (`sota_protect`) con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante el archivo mmproj.
- Procesamiento de video segun la plantilla Jinja2 (marcadores de video).
- Tool calling y function calling con formato `<tool_call>` y parametros estructurados.
- Razonamiento multi-paso y modo thinking (etiquetas think) segun la plantilla "Thinking-Ready".
- Generacion de codigo y matematicas, segun el corpus de calibracion (Python Code Instructions, GSM8K).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con plantilla ChatML y tool calling para consultar sistemas internos, aunque la longitud de contexto no esta documentada y debe verificarse antes de produccion.
- Analisis de imagenes en local: gracias al mmproj y a la cuantizacion IQ4, se puede desplegar en un portatil con GPU de consumo para describir capturas, extraer texto de imagenes o clasificar contenido visual sin enviar datos a la nube.
- Asistente de codigo en IDE: el soporte de tool calling y la calibracion con codigo Python permiten integrarlo en flujos de autocompletado y refactorizacion mediante llama.cpp u Ollama.
- Agentes automatizados: la plantilla incluye formato de herramientas y razonamiento multi-paso, adecuado para agentes que encadenan llamadas a funciones en entornos controlados.
- Procesamiento de documentacion tecnica con imagenes: combinacion de vision y texto para extraer informacion de diagramas, graficos o capturas en pipelines de documentacion.
- Prototipado de investigacion en vision-lenguaje: al ser un GGUF cuantizado con licencia MIT, sirve para experimentar con modelos multimodales en entornos sin acceso a GPU de datacenter.
- Despliegue en estaciones de trabajo sin conexion: compatible con Ollama, LM Studio, Jan y Open WebUI, util en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~9B en IQ4_NL/IQ4_XS se estima aproximadamente 5-6 GB de pesos mas overhead de contexto y vision, pero no hay cifras oficiales en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM para cuantizaciones IQ4, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-9B-i1-GGUF | ~9B | no disponible | MIT | GGUF (IQ4_NL, IQ4_XS) | Hugging Face (ggufvault) |
| Ornith-1.0-9B-GGUF | ~9B | no disponible | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face (ggufvault) |
| Ornith-1.0-9B (base) | ~9B | no disponible | MIT | safetensors/transformers | Hugging Face (ornith-ai) |

No se dispone de datos de rendimiento ni de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje de ~9B, puede generar contenido incorrecto, especialmente en tareas de vision o tool calling complejas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha; deben verificarse en el modelo base.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base ornith-ai/Ornith-1.0-9B.
- Caveats para produccion: la cuantizacion IQ4 introduce perdida de precision frente a los pesos originales; el archivo mmproj es imprescindible para vision y debe desplegarse junto al GGUF; la plantilla Jinja2 requiere `--jinja` en llama.cpp para funcionar correctamente; el modelo fue creado en diciembre de 2026 y tiene pocas descargas, por lo que la validacion comunitaria es limitada.
- La model card indica "Parameters: 1M" en la insignia, lo que contradice los metadatos del Hub (~8.95B); se debe tomar como un error de la insignia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio de cuantizaciones estandar: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
